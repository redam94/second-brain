#!/usr/bin/env python3
"""Check a note's numbers and quotations against its raw source.

    python3 scripts/vault/ground.py NOTE... [--mark] [--dry-run] [--json]

For each note whose source field links a raw file, collect the checkable facts
in the body (numbers that carry information, and quotations of five words or
more) and look each one up in the text of the source. A fact that is not there
is reported with its line. --mark sets status: grounded on notes that pass.

Exit 0 when every fact was found, 1 when a fact is missing or a source cannot
be read, 2 on a usage error.
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import re
import sys
import unicodedata
from decimal import ROUND_HALF_DOWN, ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path

import common

MIN_QUOTE_WORDS = 5
#: How far apart (in letters) the two halves of a quotation may sit in the extracted source text.
#: A page break puts a running header between them; a two-column page puts the other column there.
QUOTE_GAP_LETTERS = 600
#: Each half must be long enough that finding it is not a coincidence.
QUOTE_HALF_LETTERS = 12
#: Marks text taken out of a line (math, links, references) so nothing joins up across the gap.
GAP = "\x00"

_DASHES = dict.fromkeys(map(ord, "\u2010\u2011\u2012\u2013\u2014\u2015\u2212\ufe58\ufe63\uff0d"), "-")
_QUOTES = {ord("\u201c"): '"', ord("\u201d"): '"', ord("\u201e"): '"', ord("\u00ab"): '"', ord("\u00bb"): '"',
           ord("\u2018"): "'", ord("\u2019"): "'", ord("\u00ad"): None, ord("\u00b7"): "."}
_THIN_SPACE_IN_NUMBER_RE = re.compile(r"(?<=\d)[\u00a0\u2009\u202f](?=\d{3}(?!\d))")
_LINE_HYPHEN_RE = re.compile(r"(?<=[A-Za-z])-[ \t]*\n\s*(?=[a-z])")
_THOUSANDS_RE = re.compile(r"(?<=\d),(?=\d{3}(?!\d))")
_SOURCE_NUMBER_RE = re.compile(r"\d+(?:\.\d+)?|\.\d+")
_SOURCE_PERCENT_RE = re.compile(r"(\d+(?:\.\d+)?|\.\d+)\s?(?:%|percent\b|per cent\b)")

# ---- what is taken out of a note line before facts are collected ----------
_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
_QUOTE_PREFIX_RE = re.compile(r"^([ \t]*(?:>[ \t]*)*)(.*)$")
_HEADING_RE = re.compile(r"^#{1,6}\s")
_TABLE_RULE_RE = re.compile(r"^\s*\|?[\s:|-]+\|[\s:|-]*$")
_DISPLAY_RE = re.compile(r"\$\$.*?\$\$")
_INLINE_MATH_RE = re.compile(r"(?<![\\$])\$(?![\s$])(?:\\.|[^$\\\n])*?(?<![\s\\])\$(?!\d)")
_CALLOUT_MARK_RE = re.compile(r"^\[![\w-]+\][+-]?[ \t]*")
_LIST_MARK_RE = re.compile(r"^(?:\d+[.)]|\(\d+\)|[-*+])[ \t]+")
_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
_MD_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_URL_RE = re.compile(r"<?\b(?:https?://|www\.)[^\s>)]+>?")
_HTML_TAG_RE = re.compile(r"</?[A-Za-z][^>]*>")
_FOOTNOTE_RE = re.compile(r"\[\^[^\]]+\]:?")
_BLOCK_ID_RE = re.compile(r"(?:^|\s)\^[A-Za-z0-9-]+\s*$")
_IDENTIFIER_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b|\b\d{4}\.\d{4,5}(?:v\d+)?\b|\b10\.\d{4,9}/\S+")
#: Words that number the parts of a document. Kept to nouns that are not also everyday verbs
#: ("notes 0.5", "claims 12%"), so a figure after them is not thrown away.
_REF_WORDS = (
    r"sections?|secs?|chapters?|chaps?|ch|appendix|appendices|app|pages?|pp?|figures?|figs?|tables?|tabs?|"
    r"equations?|eqs?|eqns?|theorems?|thms?|lemmas?|propositions?|props?|corollary|corollaries|cor|"
    r"definitions?|defs?|examples?|exercises?|algorithms?|algs?|remarks?|assumptions?|"
    r"boxes|box|listings?|lines?|footnotes?|volumes?|vol|exhibits?|panels?|lectures?"
)
_REF_NUMBER = r"\(?[A-Z]?\.?\d+(?:\.\d+)*[a-z]?\)?"
#: "Section 3.2", "pp. 4-7", "Eq. (12)", "Theorems 2.1 and 2.3": numbering, not content.
_REFERENCE_RE = re.compile(
    rf"(?<![A-Za-z])(?:(?:{_REF_WORDS})\b\.?|nos?\.|\u00a7+)\s*{_REF_NUMBER}(?:\s*(?:-|,|and|&|to)\s*{_REF_NUMBER})*", re.I)
#: "Gelman et al. (2013)", "Blei 2017b": a citation year says nothing the source has to contain.
_CITATION_YEAR_RE = re.compile(
    r"(?:\b[A-Z][\w'.-]*|\bal\.?),?\s*\(?(?:1[5-9]|20)\d{2}[a-z]?\b\)?(?:\s*[,;]\s*(?:1[5-9]|20)\d{2}[a-z]?\b\)?)*")

# ---- numbers ---------------------------------------------------------------
_MAGNITUDES = {"thousand": 3, "k": 3, "K": 3, "million": 6, "M": 6, "billion": 9, "bn": 9, "B": 9, "trillion": 12}
_UNIT_WORDS = (
    "percent|per cent|pp|bps?|thousand|million|billion|trillion|bn|"
    "ms|secs?|seconds?|mins?|minutes?|hours?|hrs?|days?|weeks?|months?|years?|"
    "kg|mg|lbs?|km|cm|mm|miles?|GB|MB|KB|TB|Hz|kHz|dB|USD|EUR|GBP|dollars?|euros?|times"
)
_NUMBER_RE = re.compile(
    r"(?<![\w.,/^])"
    r"(?P<currency>\\?[$\u20ac\u00a3][ \t]?)?"
    r"(?P<number>\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?|\.\d+)"
    rf"(?P<unit>[ \t]?%|[ \t]?(?:{_UNIT_WORDS})\b|[kKMBx]\b|\u00d7)?"
)
_DOUBLE_QUOTED_RE = re.compile(r'"([^"\n]+)"')
_QUOTE_BREAK_RE = re.compile(rf"{GAP}|\.{{3,}}|\u2026|\[[^\]]*\]")
_ATTRIBUTION_RE = re.compile(r"^\s*(?:-{1,3}|\u2014|\u2013)\s")
#: A word for the five-word rule: letters, with inner hyphens and apostrophes ("pre-period" is one word, "3.00" none).
_WORD_RE = re.compile(r"[^\W\d_]+(?:['-][^\W\d_]+)*")
_HEADING_PARTS_RE = re.compile(r"^(#{1,6})\s+(.*?)[\s#]*$")
#: Where a note's own worked examples live: this callout kind, and the section under this heading.
EXAMPLE_CALLOUT = "example"
EXAMPLE_HEADING = "examples"
_YEAR_RE = re.compile(r"(?:19|20)\d{2}")
_ASSIGNED_RE = re.compile(r"[=<>~\u2248\u2264\u2265]\s*$")


@dataclasses.dataclass(frozen=True)
class Fact:
    kind: str  # "number" or "quote"
    text: str  # as the note writes it
    line: int  # 1-based line in the note file
    #: number: any of these values grounds it. quote: every piece (its words, space-separated) must be found.
    keys: tuple[str, ...] = ()
    percent_keys: tuple[str, ...] = ()  # number: values that ground it when the source gives them as a percentage
    example: bool = False  # in a worked example, which the note computes itself: counted, not checked


@dataclasses.dataclass(frozen=True)
class SourceText:
    numbers: frozenset[str]  # every number in the source, and every rounding of it to fewer decimals
    percents: frozenset[str]  # the same for numbers the source gives as a percentage
    letters: str  # the text reduced to lower-case letters and digits, for quotation lookup


def normalise(text: str) -> str:
    """Flatten what PDF extraction and typography vary: ligatures, dashes, quotes, line-break hyphens,
    thousands separators and whitespace."""
    text = _THIN_SPACE_IN_NUMBER_RE.sub("", text)
    text = unicodedata.normalize("NFKC", text).translate(_DASHES).translate(_QUOTES)
    text = _LINE_HYPHEN_RE.sub("", text)
    text = _THOUSANDS_RE.sub("", text)
    return re.sub(r"\s+", " ", text)


def letters_only(text: str) -> str:
    """Lower-case letters and digits only, accents dropped: how quotations are compared."""
    text = unicodedata.normalize("NFKD", normalise(text)).replace("\u0131", "i").replace("\u0237", "j")
    return re.sub(r"[^a-z0-9]", "", text.lower())


def canonical(number: str) -> str:
    """One spelling per value: no separators, no leading zeros, no trailing zeros (0.50 and .5 are 0.5)."""
    number = number.replace(",", "")
    whole, _, fraction = number.partition(".")
    whole = whole.lstrip("0") or "0"
    fraction = fraction.rstrip("0")
    return f"{whole}.{fraction}" if fraction else whole


def _scaled(number: str, exponent: int) -> str | None:
    try:
        value = Decimal(number.replace(",", "")).scaleb(exponent)
    except InvalidOperation:
        return None
    return canonical(format(value, "f"))


def _with_roundings(numbers: set[str]) -> frozenset[str]:
    """The numbers plus each one rounded to fewer decimals (a tie may go either way).

    A note that writes 0.23 where the source has 0.2314 states the source's figure, so it is grounded.
    Truncation is not accepted: 0.5 does not state 0.57.
    """
    out = set()
    for number in numbers:
        out.add(canonical(number))
        places = len(number.partition(".")[2])
        if not 0 < places <= 12:
            continue
        value = Decimal(number if not number.startswith(".") else "0" + number)
        for keep in range(places):
            step = Decimal(1).scaleb(-keep)
            for mode in (ROUND_HALF_UP, ROUND_HALF_DOWN):
                out.add(canonical(format(value.quantize(step, rounding=mode), "f")))
    return frozenset(out)


def read_source(path: Path) -> SourceText:
    text = normalise(common.extract_text(path))
    return SourceText(
        numbers=_with_roundings({m.group(0) for m in _SOURCE_NUMBER_RE.finditer(text)}),
        percents=_with_roundings({m.group(1) for m in _SOURCE_PERCENT_RE.finditer(text)}),
        letters=letters_only(text),
    )


def _prepared_lines(note: common.Note) -> list[tuple[int, str, bool, bool]]:
    """(file line, text with code, math, links and references taken out, is a block-quote line,
    is in a worked example) for each line of the body."""
    offset = note.text[: len(note.text) - len(note.body)].count("\n")
    body = common.strip_code(note.body)
    body = _COMMENT_RE.sub(lambda m: "\n" * m.group(0).count("\n"), body)
    callout_lines: set[int] = set()
    quote_callout_lines: set[int] = set()
    example_lines: set[int] = set()
    for callout in common.iter_callouts(body):
        span = range(callout.start_line, callout.end_line + 1)
        (quote_callout_lines if callout.kind in ("quote", "cite") else callout_lines).update(span)
        if callout.kind == EXAMPLE_CALLOUT:
            example_lines.update(span)
    out, in_display = [], False
    examples_level = 0  # heading level of the open Examples section, 0 when outside one
    for number, raw in enumerate(body.split("\n"), 1):
        prefix, text = _QUOTE_PREFIX_RE.match(raw).groups()
        text = _DISPLAY_RE.sub(GAP, text)
        if "$$" in text:  # a fence: keep what is outside the display block
            before, _, after = text.partition("$$")
            text = after if in_display else before
            in_display = not in_display
        elif in_display:
            continue
        if (heading := _HEADING_PARTS_RE.match(text)) and ">" not in prefix:
            level, title = len(heading.group(1)), heading.group(2).strip("*_ ").lower()
            if examples_level and level <= examples_level:
                examples_level = 0  # the section ends at a heading of the same or a higher level
            if title == EXAMPLE_HEADING:
                examples_level = level
        if _HEADING_RE.match(text) or _TABLE_RULE_RE.match(text):
            continue
        is_title = bool(_CALLOUT_MARK_RE.match(text))
        text = _CALLOUT_MARK_RE.sub("", text)
        text = _LIST_MARK_RE.sub("", text)
        text = _INLINE_MATH_RE.sub(GAP, text)
        text = common.WIKILINK_RE.sub(GAP, text)
        text = _IMAGE_RE.sub(GAP, text)
        text = _MD_LINK_RE.sub(r"\1", text)
        text = _URL_RE.sub(GAP, text)
        text = _HTML_TAG_RE.sub("", text)
        text = _FOOTNOTE_RE.sub("", text)
        text = _BLOCK_ID_RE.sub("", text)
        text = text.translate(_DASHES).translate(_QUOTES)
        text = _IDENTIFIER_RE.sub(GAP, text)
        text = _REFERENCE_RE.sub(GAP, text)
        text = _CITATION_YEAR_RE.sub(GAP, text)
        quoted = ">" in prefix and not is_title and (number in quote_callout_lines or number not in callout_lines)
        out.append((offset + number, text, quoted, bool(examples_level) or number in example_lines))
    return out


def _number_facts(line: int, text: str) -> list[Fact]:
    facts = []
    for m in _NUMBER_RE.finditer(text):
        number, unit = m.group("number"), (m.group("unit") or "").strip()
        before, after = text[: m.start()], text[m.end():]
        if re.search(r"[A-Za-z]-$", before):  # GPT-4, top-10: part of a name
            continue
        if re.match(r"[A-Za-z_]|\.\d", after):  # 3D, 2nd, 1.2.3
            continue
        marked = "." in number or "," in number or bool(unit) or bool(m.group("currency"))
        if not marked and len(number) < 3:
            continue  # a small bare integer carries no checkable information
        if not marked and _YEAR_RE.fullmatch(number) and not _ASSIGNED_RE.search(before):
            continue  # a year ("the 2026 edition", "seed 2026"); "n = 2000" is still checked
        keys, percent_keys = [canonical(number)], []
        if unit in ("%", "percent", "per cent"):
            keys.append(_scaled(number, -2))  # 25% is also 0.25
        elif unit in _MAGNITUDES:
            keys.append(_scaled(number, _MAGNITUDES[unit]))  # 2.5 million is also 2500000
        elif not unit and "." in number and number.replace(",", "").lstrip("0").startswith("."):
            percent_keys.append(_scaled(number, 2))  # 0.05 is also "5%"
        facts.append(Fact("number", m.group(0).strip().lstrip("\\"), line, tuple(k for k in keys if k),
                          tuple(k for k in percent_keys if k)))
    return facts


def _quote_fact(line: int, text: str) -> Fact | None:
    pieces = [p for p in _QUOTE_BREAK_RE.split(text) if len(_WORD_RE.findall(p)) >= MIN_QUOTE_WORDS]
    keys = tuple(k for k in (" ".join(w for w in map(letters_only, p.split()) if w) for p in pieces) if k)
    if not keys:
        return None
    shown = " ".join(text.replace(GAP, "\u2026").split())
    return Fact("quote", shown, line, keys)


def note_facts(note: common.Note) -> list[Fact]:
    """The facts of a note body, in reading order. Those in a worked example carry example=True."""
    facts: list[Fact] = []
    block: list[tuple[int, str, bool]] = []

    def add(found: list[Fact], example: bool) -> None:
        facts.extend(dataclasses.replace(f, example=True) if example else f for f in found)

    def close_block() -> None:
        kept = [(n, t, e) for n, t, e in block if t.strip() and not _ATTRIBUTION_RE.match(t)]
        if kept and (fact := _quote_fact(kept[0][0], " ".join(t.strip() for _, t, _ in kept))):
            add([fact], kept[0][2])
        block.clear()

    for line, text, quoted, example in _prepared_lines(note):
        if quoted:
            block.append((line, text, example))
        else:
            close_block()
            add([f for m in _DOUBLE_QUOTED_RE.finditer(text) if (f := _quote_fact(line, m.group(1)))], example)
        add(_number_facts(line, text), example)
    close_block()
    return sorted(facts, key=lambda f: f.line)


def piece_in_source(piece: str, letters: str) -> bool:
    """Is this run of words in the source, verbatim, allowing one interruption by page furniture?"""
    words = piece.split()
    if "".join(words) in letters:
        return True
    for cut in range(1, len(words)):
        head, tail = "".join(words[:cut]), "".join(words[cut:])
        if len(head) < QUOTE_HALF_LETTERS or len(tail) < QUOTE_HALF_LETTERS:
            continue
        at = letters.find(head)
        while at != -1:
            end = at + len(head)
            if tail in letters[end:end + QUOTE_GAP_LETTERS + len(tail)]:
                return True
            at = letters.find(head, at + 1)
    return False


def is_grounded(fact: Fact, sources: list[SourceText]) -> bool:
    if fact.kind == "quote":
        return all(any(piece_in_source(piece, s.letters) for s in sources) for piece in fact.keys)
    return any(k in s.numbers for s in sources for k in fact.keys) or \
        any(k in s.percents for s in sources for k in fact.percent_keys)


def is_raw(rel: str) -> bool:
    """Raw sources live in a raw/ folder; a source field that links another note is not one."""
    return "raw" in rel.split("/")[:-1]


def source_targets(note: common.Note) -> list[str]:
    """Wikilink targets of the source field; prose such as "no raw source" is not a link."""
    value = note.fm.get("source")
    items = [value] if isinstance(value, str) else list(value or []) if isinstance(value, (list, tuple)) else []
    return common.as_link_targets([str(i) for i in items if i is not None and "[[" in str(i)])


def check_note(note: common.Note, index: common.LinkIndex, cache: dict[str, SourceText]) -> dict:
    result = {"path": note.rel, "state": "ok", "sources": [], "checked": 0, "found": 0, "missing": [],
              "skipped_example_facts": 0, "marked": False}
    targets = source_targets(note)
    if not targets:
        return {**result, "state": "skipped"}
    sources = []
    for target in targets:
        rel = index.resolve(target, note.rel)
        if rel is None:
            return {**result, "state": "unreadable", "error": f"source [[{target}]] does not resolve"}
        if not is_raw(rel):
            continue
        if rel not in cache:
            try:
                cache[rel] = read_source(index.root / rel)
            except (RuntimeError, OSError) as exc:
                return {**result, "state": "unreadable", "error": f"cannot read {rel}: {exc}"}
        result["sources"].append(rel)
        sources.append(cache[rel])
    if not sources:
        return {**result, "state": "skipped"}
    every = note_facts(note)
    facts = [f for f in every if not f.example]  # worked examples are the note's own figures
    missing = [f for f in facts if not is_grounded(f, sources)]
    result.update(checked=len(facts), found=len(facts) - len(missing), state="missing" if missing else "ok",
                  missing=[{"line": f.line, "kind": f.kind, "text": f.text} for f in missing],
                  skipped_example_facts=len(every) - len(facts))
    return result


def may_mark(note: common.Note, result: dict) -> bool:
    """--mark only lifts an ingested note with at least one fact that was actually checked (a skipped
    worked-example fact does not count); it never touches a later or an exception status."""
    return result["state"] == "ok" and result["checked"] > 0 and note.status == common.DEFAULT_STATUS


def collect_notes(root: Path, paths: list[str]) -> list[Path]:
    found: dict[Path, None] = {}
    for p in paths:
        candidates = [Path(p)] if Path(p).is_absolute() else [Path.cwd() / p, root / p]
        hit = next((c.resolve() for c in candidates if c.exists()), None)
        if hit is None:
            raise ValueError(f"no such note: {p}")
        if root not in (hit, *hit.parents):
            raise ValueError(f"path is outside the vault: {p}")
        if hit.is_dir():
            for note_path in common.iter_note_paths(root, [hit.relative_to(root).as_posix()]):
                found.setdefault(note_path.resolve())
        elif hit.suffix == ".md":
            found.setdefault(hit)
        else:
            raise ValueError(f"not a markdown note: {p}")
    return list(found)


def _plural(n: int, word: str) -> str:
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def print_report(results: list[dict], summary: dict, args, limit: int = 30) -> None:
    extras = "".join(f"; {text}" for key, text in (
        ("skipped_example_facts", f"{_plural(summary['skipped_example_facts'], 'worked-example fact')} skipped"),
        ("skipped", f"{_plural(summary['skipped'], 'note')} skipped (no raw source)"),
        ("unreadable", f"{summary['unreadable']} with an unreadable source"),
    ) if summary[key])
    print(f"{_plural(summary['notes'], 'note')}: {_plural(summary['checked'], 'fact')} checked, "
          f"{summary['found']} found, {summary['missing']} missing{extras}")
    shown = 0
    for r in results:
        if r["state"] == "unreadable":
            print(f"{r['path']}: {r['error']}")
            shown += 1
        elif r["missing"]:
            examples = f"; {_plural(r['skipped_example_facts'], 'worked-example fact')} skipped" if r["skipped_example_facts"] else ""
            print(f"{r['path']}: {len(r['missing'])} of {r['checked']} not found in {', '.join(r['sources'])}{examples}")
            shown += 1
            for m in r["missing"]:
                if shown >= limit:
                    break
                text = m["text"] if len(m["text"]) <= 100 else m["text"][:97] + "..."
                print(f"  line {m['line']}: {m['kind']} {json.dumps(text, ensure_ascii=False) if m['kind'] == 'quote' else text}")
                shown += 1
        elif r["skipped_example_facts"]:
            print(f"{r['path']}: {_plural(r['skipped_example_facts'], 'worked-example fact')} skipped")
            shown += 1
        if shown >= limit:
            print("... more not shown (--json lists all)")
            break
    if args.mark:
        verb, tail = ("Would mark", " (dry run: nothing written)") if args.dry_run else ("Marked", "")
        print(f"{verb} {_plural(summary['marked'], 'note')} as grounded{tail}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="ground.py",
        description="Check that every number and quotation in a note exists in its raw source.",
        epilog="Checked: decimals, percentages, integers of three or more digits, numbers with units or thousands "
               "separators, and quotations of five words or more (double quotes or > quote lines). Frontmatter, code, "
               "math, wikilinks, headings, list numbering and section/page references are not checked. Facts in a "
               "[!example] callout or under an Examples heading are the note's own worked examples: they are counted "
               "as skipped, not checked. "
               "exit: 0 all found, 1 a fact is missing or a source cannot be read, 2 usage error.")
    parser.add_argument("notes", nargs="+", metavar="NOTE", help="notes to check (a folder checks every note in it)")
    parser.add_argument("--root", help="vault root (default: found from the current directory)")
    parser.add_argument("--mark", action="store_true",
                        help="set status: grounded on ingested notes with nothing missing and at least one fact")
    parser.add_argument("--dry-run", action="store_true", help="with --mark: report what would be marked, write nothing")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = Path(args.root).resolve() if args.root else common.vault_root()  # exits 2 itself when there is no vault
    try:
        if not root.is_dir():
            raise ValueError(f"vault root is not a directory: {root}")
        paths = collect_notes(root, args.notes)
    except ValueError as exc:
        print(f"ground.py: {exc}", file=sys.stderr)
        return 2
    index = common.LinkIndex(root)
    cache: dict[str, SourceText] = {}
    results = []
    for path in paths:
        note = common.read_note(path, root)
        result = check_note(note, index, cache)
        if args.mark and may_mark(note, result):
            result["marked"] = True
            if not args.dry_run:
                common.write_if_changed(note.path, common.set_frontmatter_field(note.text, "status", "grounded"))
        results.append(result)
    summary = {
        "notes": len(results),
        "checked": sum(r["checked"] for r in results),
        "found": sum(r["found"] for r in results),
        "missing": sum(len(r["missing"]) for r in results),
        "skipped_example_facts": sum(r["skipped_example_facts"] for r in results),
        "skipped": sum(r["state"] == "skipped" for r in results),
        "unreadable": sum(r["state"] == "unreadable" for r in results),
        "marked": sum(r["marked"] for r in results),
    }
    if args.json:
        print(json.dumps({"root": str(root), "dry_run": bool(args.mark and args.dry_run), "summary": summary,
                          "notes": results}, ensure_ascii=False, indent=2))
    else:
        print_report(results, summary, args)
    return 1 if summary["missing"] or summary["unreadable"] else 0


if __name__ == "__main__":
    sys.exit(main())
