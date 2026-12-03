#!/usr/bin/env python3
"""Ranked full-text search over the vault's knowledge notes.

    python3 scripts/vault/search.py "how do I choose the number of lags" -k 5

BM25 weighted by field (BM25F): a term counts most in the title and aliases,
then in headings, tags and the summary callout, and least in the body. Queries
are expanded with the vault's own aliases: when a phrase of the query equals a
note's alias, that note's title terms join the query at a lower weight. Tokens
are lightly stemmed. No embeddings, no network, no dependency beyond common.py.

Only the knowledge folders are read (common.iter_note_paths), so raw/,
Flashcards/, Templates/, content/ and public/ are never searched. Index and
generated notes are left out unless --include-indexes is given. Code blocks
and LaTeX are not indexed.

The parsed notes are cached in .vault-cache/search-index.json. A note is
re-read when its size or modification time changes; additions and deletions
are picked up on every run, and the whole cache is rebuilt when this script
or common.py changes. The cache is the only file this script writes.

Exit status: 0 when notes matched, 1 when none did, 2 on a usage error.
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import math
import os
import re
import sys
import tempfile
import unicodedata
from pathlib import Path

import common

# Format of the cache file. Bump when the cached record changes shape.
INDEX_VERSION = 2
CACHE_FILE = "search-index.json"

FIELDS = ("title", "aliases", "headings", "tags", "summary", "body")
#: Title and aliases highest, then headings, tags, the summary callout, then body.
FIELD_WEIGHTS = {"title": 5.0, "aliases": 5.0, "headings": 3.0, "tags": 2.5, "summary": 2.0, "body": 1.0}
#: Fields of the title-only baseline (the title field also holds the file name).
TITLE_FIELDS = ("title", "aliases")
#: Saturation and length normalisation. K1 is larger than the textbook 1.2 because
#: the field weights scale the term frequency up before it saturates; on the
#: question set anything from 3 to 6 scores alike and 1.2 clearly worse.
K1 = 4.0
B = 0.75
#: Weight of a title term added because the query named that note's alias.
EXPANSION_WEIGHT = 0.5
#: An alias shared by more notes than this says too little to expand on.
MAX_ALIAS_OWNERS = 3
#: A one-word alias is too common to expand on when more notes than this use the word:
#: a share of the vault, with a floor so that small vaults still expand.
COMMON_WORD_SHARE = 0.05
COMMON_WORD_FLOOR = 5
#: Obsidian treats these callout types as one.
SUMMARY_KINDS = ("summary", "abstract", "tldr")
SUMMARY_LIMIT = 300
MIN_SENTENCE_WORDS = 3

STOPWORDS = frozenset("""
a about after all also am an and any are as at be because been before being between both but by can
could did do does doing done each either else for from had has have having he her here hers him his
how i if in into is it its itself just me more most my no nor not of off on once one only or other our
ours out over own same she should so some such than that the their theirs them then there these they
this those through to too under until up us very was we were what when where whether which while who
whom whose why will with would you your yours
""".split())


# --------------------------------------------------------------------------
# Tokens
# --------------------------------------------------------------------------

_TOKEN_RE = re.compile(r"[a-z0-9]+")
_STEMS: dict[str, str] = {}


def _undouble(word: str) -> str:
    """runn -> run, modell -> model; keeps ss/zz and short ll words (call, sell)."""
    if len(word) > 3 and word[-1] == word[-2] and word[-1] not in "aeiousz":
        if word[-1] != "l" or len(word) > 5:
            return word[:-1]
    return word


def _stem(word: str) -> str:
    if len(word) <= 3 or word.isdigit():
        return word
    # Plurals.
    if word.endswith("ies") and len(word) > 4:
        word = word[:-3] + "y"
    elif word.endswith("sses") or word.endswith(("ches", "shes", "xes", "zes")):
        word = word[:-2]
    elif word.endswith("s") and not word.endswith(("ss", "us", "is")):
        word = word[:-1]
    # British and American spellings: optimise/optimize, analyse/analyze.
    word = re.sub(r"is(e|ed|ing|ation|er)$", r"iz\1", word) if len(word) > 5 else word
    word = re.sub(r"yz(e|ed|ing|er)$", r"ys\1", word)
    # A few productive endings; anything subtler is left alone on purpose.
    if word.endswith("ization"):
        word = word[:-5]
    elif word.endswith("ation") and len(word) > 7:
        word = word[:-3]
    elif word.endswith("tion") and len(word) > 6:
        word = word[:-3]
    elif word.endswith("sis") and len(word) > 5:
        word = word[:-2]
    elif word.endswith("ing") and len(word) > 5:
        word = _undouble(word[:-3])
    elif word.endswith("ed") and len(word) > 4:
        word = _undouble(word[:-2])
    elif word.endswith("ly") and len(word) > 4:
        word = word[:-2]
    if word.endswith("e") and len(word) > 4:
        word = word[:-1]
    return word


def stem(word: str) -> str:
    """Light suffix stripping: joins plurals and common verb forms, nothing aggressive."""
    cached = _STEMS.get(word)
    if cached is None:
        cached = _STEMS[word] = _stem(word)
    return cached


def _fold(text: str) -> str:
    if not text.isascii():
        text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return text.lower()


def tokenize(text: str) -> list[str]:
    """Stemmed search terms of a text, in order, without stop words or single letters."""
    return [stem(w) for w in _TOKEN_RE.findall(_fold(text))
            if w not in STOPWORDS and (len(w) > 1 or w.isdigit())]


def phrase_key(text: str) -> str:
    """Every word of a phrase, stemmed and joined: the form in which aliases are compared.

    Stop words and single letters stay, so "A/A tests" never equals "tests".
    """
    return " ".join(stem(w) for w in _TOKEN_RE.findall(_fold(text)))


# --------------------------------------------------------------------------
# Note text
# --------------------------------------------------------------------------

_DISPLAY_MATH_LINE_RE = re.compile(r"\$\$.*?\$\$")
_INLINE_MATH_RE = re.compile(r"\$[^$\n]+\$")
_FENCE_LINE_RE = re.compile(r"^((?:>[ \t]*)*)\$\$[ \t]*$")
_NOISE_RE = re.compile(r"<!--.*?-->|https?://\S+", re.S)
_HEADING_RE = re.compile(r"^#{1,6}[ \t]+(.*)$")
_BLOCK_ID_LINE_RE = re.compile(r"^(?:>[ \t]*)*\^[A-Za-z0-9-]+[ \t]*$")
_WIKILINK_TEXT_RE = re.compile(r"!?\[\[([^\[\]\n]+?)\]\]")
_MD_LINK_RE = re.compile(r"\[([^\]\n]+)\]\([^)\n]*\)")
_EMPHASIS_RE = re.compile(r"(?<![\\\w*])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\w*])")
_SENTENCE_END_RE = re.compile(r"[.!?][\"')\]]*(?=\s+[\"'(\[$]*[A-Z0-9]|\s*$)")
_ABBREVIATIONS = frozenset(
    "e.g. i.e. al. vs. cf. eq. eqs. fig. figs. sec. secs. no. approx. resp. ch. p. pp. thm. def. ca. st. "
    "proc. vol. ed. eds. dept. univ.".split())


def _strip_math(text: str) -> str:
    """Blank out LaTeX so symbol names do not become search terms. Line count is kept."""
    lines = text.replace("\\$", " ").split("\n")
    open_at = None
    for i, line in enumerate(lines):
        fence = _FENCE_LINE_RE.match(line)
        if fence:
            if open_at is None:
                open_at = i
            else:
                for j in range(open_at, i + 1):
                    lines[j] = _FENCE_LINE_RE.sub(r"\1", lines[j]) if j in (open_at, i) else \
                        re.match(r"(?:>[ \t]*)*", lines[j]).group(0)
                open_at = None
            continue
        if open_at is None:
            lines[i] = _INLINE_MATH_RE.sub(" ", _DISPLAY_MATH_LINE_RE.sub(" ", line))
    if open_at is not None:  # a fence that never closes hides nothing
        for i in range(open_at + 1, len(lines)):
            lines[i] = _INLINE_MATH_RE.sub(" ", _DISPLAY_MATH_LINE_RE.sub(" ", lines[i]))
    return "\n".join(lines)


def _plain(text: str) -> str:
    """Markdown to readable text: wikilinks become their label, emphasis marks go."""
    def label(match: re.Match) -> str:
        target, heading, _block, alias = common.parse_link(match.group(1))
        return alias or target.rsplit("/", 1)[-1] or heading or ""

    text = _WIKILINK_TEXT_RE.sub(label, text)
    text = _MD_LINK_RE.sub(r"\1", text)
    text = re.sub(r"\*\*|__|==|`", "", text)
    return _EMPHASIS_RE.sub(r"\1", text)


def first_sentence(text: str) -> str:
    """First sentence of a summary callout as one plain line."""
    flat = " ".join(_plain(text).split())
    for match in _SENTENCE_END_RE.finditer(flat):
        head = flat[:match.end()]
        last_word = head.rsplit(" ", 1)[-1].lower().strip("()[]\"'")
        if last_word in _ABBREVIATIONS or re.fullmatch(r"(?:[a-z]\.)+", last_word):
            continue  # "e.g.", "et al.", "J.", "U.S."
        if head.count("$") % 2:  # inside inline math
            continue
        if len(head.split()) < MIN_SENTENCE_WORDS and match.end() < len(flat):
            continue  # a label such as "Question." says nothing alone
        flat = head
        break
    return flat if len(flat) <= SUMMARY_LIMIT else flat[:SUMMARY_LIMIT - 1].rstrip() + "…"


@dataclasses.dataclass
class Doc:
    """One searchable note: display fields plus term frequencies per field."""
    rel: str
    sig: list  # [mtime_ns, size] of the file this record was built from
    title: str
    aliases: list
    summary: str  # first sentence, plain text
    status: str
    roles: list  # type/* tags without the prefix
    topic: str
    skip: bool  # index or generated note
    tf: dict  # field -> {term: count}
    length: dict  # field -> number of terms


def _counts(text: str) -> dict:
    out: dict[str, int] = {}
    for term in tokenize(text):
        out[term] = out.get(term, 0) + 1
    return out


def build_doc(note: common.Note, sig: list) -> Doc:
    # Terms come from the text without code, math, comments and URLs. Each of
    # these steps keeps the line count, so the summary callout found in the
    # cleaned text sits on the same lines of the note as written.
    body = _NOISE_RE.sub(lambda m: "\n" * m.group(0).count("\n"), _strip_math(common.strip_code(note.body)))
    lines = body.split("\n")
    summary_text, shown, summary_lines = "", "", range(0)
    for callout in common.iter_callouts(body):
        if callout.kind in SUMMARY_KINDS:
            summary_text = callout.body
            summary_lines = range(callout.start_line - 1, callout.end_line)
            written = "\n".join(note.body.split("\n")[summary_lines.start:summary_lines.stop])
            shown = next((c.body for c in common.iter_callouts(written)), "")
            break
    headings, rest = [], []
    for i, line in enumerate(lines):
        if i in summary_lines or _BLOCK_ID_LINE_RE.match(line):
            continue
        heading = _HEADING_RE.match(line)
        (headings if heading else rest).append(heading.group(1) if heading else line)
    title_text = note.title if tokenize(note.name) == tokenize(note.title) else f"{note.title} {note.name}"
    texts = {
        "title": title_text, "aliases": "\n".join(note.aliases), "headings": "\n".join(headings),
        "tags": " ".join(note.tags), "summary": summary_text, "body": "\n".join(rest),
    }
    tf = {field: _counts(text) for field, text in texts.items()}
    return Doc(
        rel=note.rel, sig=sig, title=note.title, aliases=note.aliases, summary=first_sentence(shown),
        status=note.status, roles=[t.split("/", 1)[1] for t in note.types], topic=note.top_folder,
        skip=note.is_index or note.is_generated, tf=tf,
        length={field: sum(counts.values()) for field, counts in tf.items()},
    )


# --------------------------------------------------------------------------
# Index and cache
# --------------------------------------------------------------------------

def _cache_path(root: Path) -> Path:
    return root / common.CACHE_DIR / CACHE_FILE


def _code_signature() -> list:
    """Size and mtime of the code that decides what a cached record holds."""
    out = []
    for module in (sys.modules[__name__], common):
        stat = Path(module.__file__).stat()
        out.append([Path(module.__file__).name, stat.st_mtime_ns, stat.st_size])
    return out


def _read_cache(root: Path) -> tuple[dict[str, Doc], dict[str, list[str]]]:
    """Cached (records by path, alias owners); both empty when the cache is missing, outdated or damaged."""
    try:
        data = json.loads(_cache_path(root).read_text(encoding="utf-8"))
        if data["version"] != INDEX_VERSION or data["code"] != _code_signature():
            return {}, {}
        docs = {rel: Doc(**fields) for rel, fields in data["docs"].items()}
        for rel, doc in docs.items():
            if doc.rel != rel or set(doc.tf) != set(FIELDS) or set(doc.length) != set(FIELDS):
                return {}, {}
        aliases = data["aliases"]
        if not all(isinstance(owners, list) for owners in aliases.values()):
            return {}, {}
        return docs, aliases
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return {}, {}


def _write_cache(root: Path, docs: dict[str, Doc], aliases: dict[str, list[str]]) -> None:
    """Replace the cache atomically. A cache that cannot be written is not an error."""
    path = _cache_path(root)
    payload = {"version": INDEX_VERSION, "code": _code_signature(), "aliases": aliases,
               "docs": {rel: dataclasses.asdict(doc) for rel, doc in docs.items()}}
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        handle, tmp = tempfile.mkstemp(dir=path.parent, prefix=CACHE_FILE + ".", suffix=".tmp")
        try:
            with os.fdopen(handle, "w", encoding="utf-8") as fh:
                json.dump(payload, fh, ensure_ascii=False, separators=(",", ":"))
            os.replace(tmp, path)
        except BaseException:
            Path(tmp).unlink(missing_ok=True)
            raise
    except OSError:
        pass


@dataclasses.dataclass(frozen=True)
class Result:
    rank: int
    score: float
    path: str
    title: str
    summary: str
    status: str


@dataclasses.dataclass(frozen=True)
class Outcome:
    results: list  # the top k, as Result
    matched: int  # notes with a non-zero score after the filters
    searched: int  # notes the filters let through
    expansions: list  # [{"alias": ..., "titles": [...]}]


class Index:
    """All searchable notes of one vault, ready to rank."""

    def __init__(self, docs: dict[str, Doc], alias_owners: dict[str, list[str]]):
        """alias_owners maps an alias to the paths of the notes carrying it (LinkIndex.aliases)."""
        self.docs = docs
        # Normalised alias phrase -> notes carrying it.
        self._alias_owners: dict[str, list[str]] = {}
        for alias, rels in alias_owners.items():
            key = phrase_key(alias)
            if key and tokenize(alias):
                owners = self._alias_owners.setdefault(key, [])
                owners.extend(r for r in rels if r not in owners)
        self._max_phrase = max((key.count(" ") + 1 for key in self._alias_owners), default=0)

    def pool(self, include_indexes: bool = False) -> list[Doc]:
        return [d for d in self.docs.values() if include_indexes or not d.skip]

    def topics(self, include_indexes: bool = False) -> list[str]:
        return sorted({d.topic for d in self.pool(include_indexes) if d.topic})

    def _expand(self, query: str, pool: list[Doc]) -> tuple[dict[str, float], list[dict]]:
        """Title terms of the notes whose alias appears as a phrase of the query.

        Longer phrases win over the shorter ones inside them. A one-word alias
        expands only when the word is uncommon in the vault: "MMM" does,
        "product" does not.
        """
        words = phrase_key(query).split()
        allowed = {d.rel for d in pool}
        extra: dict[str, float] = {}
        expansions: list[dict] = []
        taken = [False] * len(words)
        for size in range(min(self._max_phrase, len(words)), 0, -1):
            for start in range(len(words) - size + 1):
                if any(taken[start:start + size]):
                    continue
                key = " ".join(words[start:start + size])
                owners = sorted(r for r in self._alias_owners.get(key, ()) if r in allowed)
                if not owners or len(owners) > MAX_ALIAS_OWNERS:
                    continue
                if size == 1 and self._frequency(key, pool) > max(COMMON_WORD_FLOOR, COMMON_WORD_SHARE * len(pool)):
                    continue
                taken[start:start + size] = [True] * size
                written = next(a for a in self.docs[owners[0]].aliases if phrase_key(a) == key)
                entry = {"alias": written, "titles": [self.docs[r].title for r in owners]}
                if entry not in expansions:
                    expansions.append(entry)
                for rel in owners:
                    for term in self.docs[rel].tf["title"]:
                        extra[term] = EXPANSION_WEIGHT
        return extra, expansions

    @staticmethod
    def _frequency(term: str, pool: list[Doc]) -> int:
        """Number of notes that use a term anywhere."""
        return sum(1 for d in pool if any(term in d.tf[f] for f in FIELDS))

    def search(self, query: str, k: int = 10, topic: str | None = None, role: str | None = None,
               include_indexes: bool = False, fields: tuple = FIELDS, expand: bool = True) -> Outcome:
        """Rank notes for a query. Term statistics come from the whole pool, so a
        topic or type filter narrows the results without changing their scores."""
        pool = self.pool(include_indexes)
        terms = list(dict.fromkeys(tokenize(query)))
        weights = dict.fromkeys(terms, 1.0)
        expansions: list[dict] = []
        if expand and terms:
            extra, expansions = self._expand(query, pool)
            weights = {**extra, **weights}
        count = len(pool) or 1
        average = {f: (sum(d.length[f] for d in pool) / count) or 1.0 for f in fields}
        scores: dict[str, float] = {}
        for term, weight in weights.items():
            hits = []
            for doc in pool:
                pseudo = 0.0
                for field in fields:
                    tf = doc.tf[field].get(term)
                    if tf:
                        pseudo += FIELD_WEIGHTS[field] * tf / (1 - B + B * doc.length[field] / average[field])
                if pseudo:
                    hits.append((doc.rel, pseudo))
            if not hits:
                continue
            idf = math.log(1 + (count - len(hits) + 0.5) / (len(hits) + 0.5))
            for rel, pseudo in hits:
                scores[rel] = scores.get(rel, 0.0) + weight * idf * pseudo / (K1 + pseudo)
        wanted_topic = topic.lower() if topic else None
        kept = [d for d in pool
                if (wanted_topic is None or d.topic.lower() == wanted_topic) and (role is None or role in d.roles)]
        ranked = sorted(((scores[d.rel], d) for d in kept if d.rel in scores), key=lambda pair: (-pair[0], pair[1].rel))
        results = [Result(rank, round(score, 3), doc.rel, doc.title, doc.summary, doc.status)
                   for rank, (score, doc) in enumerate(ranked[:k], 1)]
        return Outcome(results, len(ranked), len(kept), expansions)


def load_index(root: Path, use_cache: bool = True) -> Index:
    """Build the index, re-reading only the notes whose size or mtime changed."""
    cached, aliases = _read_cache(root) if use_cache else ({}, {})
    docs: dict[str, Doc] = {}
    dirty = False
    for path in common.iter_note_paths(root):
        rel = path.relative_to(root).as_posix()
        stat = path.stat()
        sig = [stat.st_mtime_ns, stat.st_size]
        doc = cached.get(rel)
        if doc is None or doc.sig != sig:
            doc = build_doc(common.read_note(path, root), sig)
            dirty = True
        docs[rel] = doc
    if dirty or cached.keys() != docs.keys():
        # The vault's alias map comes from the shared link index; a Doc carries
        # the two attributes (rel, aliases) that add_aliases reads from a note.
        links = common.LinkIndex(root)
        links.add_aliases(docs.values())
        aliases = links.aliases
        if use_cache:
            _write_cache(root, docs, aliases)
    return Index(docs, aliases)


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

ROLES = tuple(tag.split("/", 1)[1] for tag in common.NOTE_TYPE_TAGS)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Ranked full-text search over the vault's knowledge notes (raw sources are never searched).",
        epilog="Exit status: 0 when notes matched, 1 when none did, 2 on a usage error.")
    parser.add_argument("query", nargs="+", metavar="QUERY", help="the question or keywords")
    parser.add_argument("--root", type=Path, default=None, metavar="PATH", help="vault root (default: found from the current directory)")
    parser.add_argument("-k", type=int, default=10, metavar="N", help="number of results (default 10)")
    parser.add_argument("--topic", metavar="NAME", help="only notes of this topic folder, e.g. \"Econometrics\"")
    parser.add_argument("--type", dest="role", metavar="ROLE",
                        help="only notes with this type/* tag: " + ", ".join(ROLES))
    parser.add_argument("--include-indexes", action="store_true", help="also search index and generated notes")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    return parser


def resolve_root(parser: argparse.ArgumentParser, given: Path | None) -> Path:
    if given is not None:
        if not given.is_dir():
            parser.error(f"vault root not found: {given}")
        return given.resolve()
    try:
        return common.vault_root()
    except SystemExit as exc:
        parser.error(str(exc))


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    query = " ".join(args.query).strip()
    if args.k < 1:
        parser.error("-k must be at least 1")
    if not tokenize(query):
        parser.error("the query has no searchable terms")
    role = args.role[len("type/"):] if args.role and args.role.startswith("type/") else args.role
    if role is not None and role not in ROLES:
        parser.error(f"unknown --type {args.role!r}; expected one of: {', '.join(ROLES)}")
    root = resolve_root(parser, args.root)
    index = load_index(root)
    if args.topic:
        topics = index.topics(args.include_indexes)
        if args.topic.lower() not in {t.lower() for t in topics}:
            parser.error(f"unknown --topic {args.topic!r}; expected one of: {', '.join(topics)}")
    outcome = index.search(query, k=args.k, topic=args.topic, role=role, include_indexes=args.include_indexes)
    if args.json:
        json.dump({"query": query, "count": len(outcome.results), "matched": outcome.matched,
                   "searched": outcome.searched, "expansions": outcome.expansions,
                   "results": [dataclasses.asdict(r) for r in outcome.results]},
                  sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    elif not outcome.results:
        print(f'0 notes match "{query}" ({outcome.searched} searched)')
    else:
        print(f'{len(outcome.results)} of {outcome.matched} matching notes for "{query}" ({outcome.searched} searched)')
        for r in outcome.results:
            print(f"{r.rank:>2}. {r.score:6.2f}  {r.title}  [{r.status}]")
            print(f"    {r.path}")
            if r.summary:
                print(f"    {r.summary}")
    return 0 if outcome.results else 1


if __name__ == "__main__":
    sys.exit(main())
