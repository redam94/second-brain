#!/usr/bin/env python3
"""Shared helpers for the vault tooling in scripts/vault/.

Every script in this directory builds on these helpers. Do not re-implement
frontmatter parsing, note discovery, wikilink resolution, generated blocks, the
source registry file format, or the log format anywhere else: a second
implementation with a slightly different shape is how the vault drifts.

Requires PyYAML (see requirements.txt). PDF text extraction needs pdftotext.
"""
from __future__ import annotations

import dataclasses
import datetime as _dt
import hashlib
import json
import os
import posixpath
import re
import subprocess
import sys
import unicodedata
from pathlib import Path
from typing import Any, Iterable, Iterator

import yaml

# --------------------------------------------------------------------------
# Layout
# --------------------------------------------------------------------------

ROOT_MARKER = "_Vault_Index.md"

#: Folders holding knowledge notes (linted, searched, indexed).
KNOWLEDGE_DIRS = ("Research", "Synthesis", "Questions-and-Answers", "Notes")
#: Folders holding captured material waiting to be processed.
CAPTURE_DIRS = ("Clippings", "Inbox")
#: Directory names never descended into when looking for notes.
SKIP_DIR_NAMES = frozenset(
    {"raw", "node_modules", "content", "public", "quartz", "scripts", "Templates", "Flashcards", "_meta"}
)
#: Directory names never descended into when indexing link targets.
BUILD_DIR_NAMES = frozenset({"node_modules", "content", "public", "quartz", "scripts"})

META_DIR = "_meta"
SOURCES_FILE = "_meta/sources.jsonl"
CITATIONS_FILE = "_meta/citations.json"
LOG_FILE = "_Log.md"
CACHE_DIR = ".vault-cache"

# --------------------------------------------------------------------------
# Schema constants (documented in CLAUDE.md; keep the two in step)
# --------------------------------------------------------------------------

#: doc_type describes the SOURCE a note was written from, never the note's role.
DOC_TYPES = ("textbook", "paper", "tutorial", "article", "reference", "concept-note", "synthesis")
#: The note's role lives in type/* tags.
NOTE_TYPE_TAGS = (
    "type/index", "type/overview", "type/concept", "type/theorem", "type/definition",
    "type/example", "type/proof", "type/method", "type/application", "type/reference",
    "type/algorithm", "type/tutorial", "type/synthesis", "type/qa", "type/note", "type/learning-path",
)
#: Maturity ladder plus two exception states. An absent status means DEFAULT_STATUS.
STATUSES = ("ingested", "grounded", "reviewed", "evergreen", "disputed", "superseded")
DEFAULT_STATUS = "ingested"
LEGACY_STATUS = {"complete": "ingested"}
CLIPPING_STATUSES = ("inbox", "processed", "archived")
LOG_KINDS = ("ingest", "repair", "lint", "qa", "review", "synthesis", "migrate", "capture")


def today() -> str:
    """ISO date for stamps. VAULT_TODAY overrides it so tests are deterministic."""
    return os.environ.get("VAULT_TODAY") or _dt.date.today().isoformat()


def vault_root(start: str | os.PathLike | None = None) -> Path:
    """Locate the vault root: VAULT_ROOT, else the nearest ancestor holding _Vault_Index.md."""
    env = os.environ.get("VAULT_ROOT")
    if env:
        return Path(env).resolve()
    for origin in (Path(start) if start else Path.cwd(), Path(__file__).resolve().parent):
        here = origin.resolve()
        for candidate in (here, *here.parents):
            if (candidate / ROOT_MARKER).exists():
                return candidate
    print(f"vault root not found: no {ROOT_MARKER} above {Path.cwd()} (set VAULT_ROOT)", file=sys.stderr)
    raise SystemExit(2)


# --------------------------------------------------------------------------
# Frontmatter
# --------------------------------------------------------------------------

_FM_RE = re.compile(r"\A---[ \t]*\r?\n(?:(.*?)\r?\n)?---[ \t]*(?:\r?\n|\Z)", re.S)


def parse_frontmatter(text: str) -> tuple[dict, str | None, str, str | None]:
    """Return (frontmatter, raw_frontmatter, body, error).

    raw_frontmatter is None when the note has no frontmatter fence. A YAML error
    or a non-mapping document yields an empty dict and a non-None error.
    """
    m = _FM_RE.match(text)
    if not m:
        return {}, None, text, None
    raw = m.group(1) or ""
    body = text[m.end():]
    try:
        data = yaml.safe_load(raw) if raw.strip() else {}
    except yaml.YAMLError as exc:
        return {}, raw, body, f"invalid YAML: {str(exc).splitlines()[0]}"
    if data is None:
        data = {}
    if not isinstance(data, dict):
        return {}, raw, body, "frontmatter is not a mapping"
    return data, raw, body, None


def _plain_ok(s: str) -> bool:
    if not re.fullmatch(r"[A-Za-z_./][A-Za-z0-9 _./-]*", s) or s != s.strip():
        return False
    if s.lower() in {"true", "false", "yes", "no", "on", "off", "null", "y", "n"}:
        return False
    try:
        return yaml.safe_load(s) == s
    except yaml.YAMLError:
        return False


def _scalar(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, (_dt.date, _dt.datetime)):
        return value.isoformat()
    s = str(value)
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):  # keep dates bare, as the vault writes them
        return s
    return s if _plain_ok(s) else json.dumps(s, ensure_ascii=False)


def dump_field(key: str, value: Any) -> list[str]:
    """Render one top-level frontmatter field in the vault's house style."""
    if isinstance(value, (list, tuple)):
        if not value:
            return [f"{key}: []"]
        return [f"{key}:"] + [f"  - {_scalar(v)}" for v in value]
    if isinstance(value, dict):
        dumped = yaml.safe_dump(value, allow_unicode=True, sort_keys=False, default_flow_style=False)
        return [f"{key}:"] + ["  " + line for line in dumped.rstrip("\n").split("\n")]
    rendered = _scalar(value)
    return [f"{key}: {rendered}" if rendered != "" else f"{key}:"]


def _field_span(lines: list[str], key: str) -> tuple[int, int] | None:
    start = next((i for i, l in enumerate(lines) if re.match(rf"{re.escape(key)}:(\s|$)", l)), None)
    if start is None:
        return None

    def is_continuation(line: str) -> bool:
        return line.startswith((" ", "\t", "- ")) or line == "-"

    end = start + 1
    while end < len(lines):
        if is_continuation(lines[end]):
            end += 1
            continue
        if lines[end].strip() == "" or lines[end].startswith("#"):
            nxt = next((l for l in lines[end + 1:] if l.strip() and not l.startswith("#")), None)
            if nxt is not None and is_continuation(nxt):
                end += 1
                continue
        break
    return start, end


def _normalise(value: Any) -> Any:
    if isinstance(value, (_dt.date, _dt.datetime)):
        return value.isoformat()
    if isinstance(value, (list, tuple)):
        return [_normalise(v) for v in value]
    if isinstance(value, dict):
        return {k: _normalise(v) for k, v in value.items()}
    return value


def set_frontmatter_field(text: str, key: str, value: Any) -> str:
    """Set one top-level field, leaving every other frontmatter line byte-identical.

    Adds the field at the end of the frontmatter when absent and creates the
    frontmatter when the note has none. Raises ValueError if the result would
    not parse back to the requested value.
    """
    new_lines = dump_field(key, value)
    m = _FM_RE.match(text)
    if not m:
        out = "---\n" + "\n".join(new_lines) + "\n---\n" + ("\n" if text and not text.startswith("\n") else "") + text
    else:
        raw = m.group(1) or ""
        lines = raw.split("\n") if raw else []
        span = _field_span(lines, key)
        if span:
            lines[span[0]:span[1]] = new_lines
        else:
            while lines and lines[-1].strip() == "":
                lines.pop()
            lines.extend(new_lines)
        out = "---\n" + "\n".join(lines) + "\n---\n" + text[m.end():]
    fm, _, _, err = parse_frontmatter(out)
    if err or _normalise(fm.get(key)) != _normalise(value if not isinstance(value, tuple) else list(value)):
        raise ValueError(f"could not set {key!r} cleanly ({err or 'round-trip mismatch'})")
    return out


def remove_frontmatter_field(text: str, key: str) -> str:
    """Remove one top-level field; a no-op when it is absent."""
    m = _FM_RE.match(text)
    if not m:
        return text
    lines = (m.group(1) or "").split("\n")
    span = _field_span(lines, key)
    if not span:
        return text
    del lines[span[0]:span[1]]
    return "---\n" + "\n".join(lines) + "\n---\n" + text[m.end():]


# --------------------------------------------------------------------------
# Notes
# --------------------------------------------------------------------------

@dataclasses.dataclass
class Note:
    root: Path
    rel: str  # posix path relative to the vault root
    text: str
    fm: dict
    fm_raw: str | None
    body: str
    fm_error: str | None

    @property
    def path(self) -> Path:
        return self.root / self.rel

    @property
    def name(self) -> str:
        return Path(self.rel).stem

    @property
    def folder(self) -> str:
        return Path(self.rel).parent.as_posix()

    @property
    def title(self) -> str:
        return str(self.fm.get("title") or self.name)

    @property
    def tags(self) -> list[str]:
        raw = self.fm.get("tags")
        if raw is None:
            return []
        if isinstance(raw, str):
            raw = re.split(r"[,\s]+", raw.strip())
        return [str(t).lstrip("#") for t in raw if t]

    @property
    def types(self) -> list[str]:
        return [t for t in self.tags if t.startswith("type/")]

    @property
    def aliases(self) -> list[str]:
        raw = self.fm.get("aliases")
        if raw is None:
            return []
        return [str(a) for a in ([raw] if isinstance(raw, str) else raw) if a]

    @property
    def is_index(self) -> bool:
        return self.name in ("_Index", "index") or "type/index" in self.tags

    @property
    def is_generated(self) -> bool:
        return bool(self.fm.get("generated")) or "source/generated" in self.tags

    @property
    def doc_type(self) -> str | None:
        v = self.fm.get("doc_type")
        return str(v) if v else None

    @property
    def status(self) -> str:
        v = str(self.fm.get("status") or DEFAULT_STATUS)
        return LEGACY_STATUS.get(v, v)

    @property
    def top_folder(self) -> str:
        """Topic folder: the second path segment under Research/, else the first segment."""
        parts = Path(self.rel).parts
        if len(parts) > 2 and parts[0] == "Research":
            return parts[1]
        return parts[0] if len(parts) > 1 else ""


def read_note(path: str | os.PathLike, root: Path) -> Note:
    p = Path(path)
    if not p.is_absolute():
        p = root / p
    text = p.read_text(encoding="utf-8", errors="replace")
    fm, raw, body, err = parse_frontmatter(text)
    return Note(root=root, rel=p.resolve().relative_to(root.resolve()).as_posix(), text=text, fm=fm,
                fm_raw=raw, body=body, fm_error=err)


def iter_note_paths(root: Path, dirs: Iterable[str] = KNOWLEDGE_DIRS) -> Iterator[Path]:
    for d in dirs:
        base = root / d
        if not base.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames[:] = sorted(n for n in dirnames if n not in SKIP_DIR_NAMES and not n.startswith("."))
            for fn in sorted(filenames):
                if fn.endswith(".md"):
                    yield Path(dirpath) / fn


def iter_notes(root: Path, dirs: Iterable[str] = KNOWLEDGE_DIRS) -> Iterator[Note]:
    """Yield every markdown note under the given vault folders, in a stable order."""
    for p in iter_note_paths(root, dirs):
        yield read_note(p, root)


def write_if_changed(path: Path, text: str) -> bool:
    """Write text unless the file already holds it. Returns True when it wrote."""
    if path.exists() and path.read_text(encoding="utf-8", errors="replace") == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True


# --------------------------------------------------------------------------
# Wikilinks
# --------------------------------------------------------------------------

_WIKILINK_RE = re.compile(r"(!?)\[\[([^\[\]\n]+?)\]\]")
_FENCE_OPEN_RE = re.compile(r"^((?:\s*>)*\s*)(`{3,}|~{3,})")
_QUOTE_PREFIX_RE = re.compile(r"^((?:\s*>)*)")
_INLINE_CODE_RE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")
#: Public names for scripts that need the same patterns (span-preserving masks, link rewrites).
WIKILINK_RE = _WIKILINK_RE
INLINE_CODE_RE = _INLINE_CODE_RE

@dataclasses.dataclass(frozen=True)
class Link:
    target: str  # note or file part; "" for a same-note link such as [[#Heading]]
    heading: str | None
    block: str | None
    alias: str | None
    embed: bool
    line: int  # 1-based line in the text handed to extract_wikilinks


def strip_code(text: str) -> str:
    """Blank out fenced and inline code, preserving line numbers.

    Fences inside callouts and block quotes ("> ```python") count too; their
    quote prefix is kept so the surrounding callout stays one block.
    """
    out = []
    fence: tuple[str, int] | None = None
    for line in text.split("\n"):
        m = _FENCE_OPEN_RE.match(line)
        if fence is None:
            if m:
                fence = (m.group(2)[0], len(m.group(2)))
                out.append(_QUOTE_PREFIX_RE.match(line).group(1))
            else:
                out.append(_INLINE_CODE_RE.sub("", line))
            continue
        if m and m.group(2)[0] == fence[0] and len(m.group(2)) >= fence[1] and not line[m.end():].strip():
            fence = None
        out.append(_QUOTE_PREFIX_RE.match(line).group(1))
    return "\n".join(out)


def parse_link(inner: str) -> tuple[str, str | None, str | None, str | None]:
    """Split the inside of [[...]] into (target, heading, block, alias)."""
    parts = re.split(r"\\?\|", inner, maxsplit=1)
    alias = parts[1].strip() if len(parts) > 1 else None
    target, _, sub = parts[0].partition("#")
    heading = block = None
    if sub:
        if sub.startswith("^"):
            block = sub[1:].strip()
        else:
            heading = sub.strip()
    return target.strip(), heading, block, alias


def extract_wikilinks(text: str) -> list[Link]:
    """Every [[wikilink]] and ![[embed]] outside code, with its line number."""
    out = []
    for lineno, line in enumerate(strip_code(text).split("\n"), 1):
        for m in _WIKILINK_RE.finditer(line):
            target, heading, block, alias = parse_link(m.group(2))
            out.append(Link(target, heading, block, alias, bool(m.group(1)), lineno))
    return out


def as_link_targets(value: Any) -> list[str]:
    """Normalise a frontmatter link field (str, list or None) to bare link targets."""
    if value is None:
        return []
    items = [value] if isinstance(value, str) else list(value)
    out = []
    for item in items:
        s = str(item).strip()
        if not s:
            continue
        found = [parse_link(m.group(2))[0] for m in _WIKILINK_RE.finditer(s)]
        out.extend(found if found else [s])
    return [t for t in out if t]


def wikilink(target: str, alias: str | None = None) -> str:
    return f"[[{target}|{alias}]]" if alias and alias != target else f"[[{target}]]"


class LinkIndex:
    """Resolve wikilink targets the way Obsidian does (shortest unique path)."""

    def __init__(self, root: Path):
        self.root = root
        self.files: list[str] = []
        self._by_name: dict[str, list[str]] = {}
        self._exact: dict[str, str] = {}
        self.aliases: dict[str, list[str]] = {}
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = sorted(
                n for n in dirnames
                if not n.startswith(".") and not (Path(dirpath) == root and n in BUILD_DIR_NAMES)
            )
            for fn in sorted(filenames):
                if fn.startswith("."):
                    continue
                rel = (Path(dirpath) / fn).relative_to(root).as_posix()
                self.files.append(rel)
                self._exact[rel.lower()] = rel
                self._by_name.setdefault(fn.lower(), []).append(rel)

    def candidates(self, target: str) -> list[str]:
        """All files a target could mean, before disambiguation."""
        t = target.strip().strip("/")
        if not t:
            return []
        for key in ([t] if t.lower().endswith(".md") else [t + ".md", t]):
            low = key.lower()
            hits = [r for r in self._by_name.get(low.rsplit("/", 1)[-1], [])
                    if r.lower() == low or r.lower().endswith("/" + low)]
            if hits:
                return hits
        return []

    def resolve(self, target: str, from_rel: str | None = None) -> str | None:
        """Resolve a target to a vault-relative path, or None when nothing matches."""
        t = target.strip().strip("/")
        if not t:
            return from_rel
        if from_rel and t.startswith(("./", "../")):
            full = posixpath.normpath(posixpath.join(posixpath.dirname(from_rel), t)).lower()
            return self._exact.get(full + ".md") or self._exact.get(full)
        hits = self.candidates(t)
        if len(hits) <= 1:
            return hits[0] if hits else None
        keys = {(t + ".md").lower(), t.lower()}
        exact = [h for h in hits if h.lower() in keys]
        if exact:
            return exact[0]
        if from_rel:
            base = Path(from_rel).parent.as_posix().lower()
            local = [h for h in hits if any(h.lower() == f"{base}/{k}" for k in keys)]
            if local:
                return local[0]
        return sorted(hits, key=lambda h: (h.count("/"), h))[0]

    def is_ambiguous(self, target: str, from_rel: str | None = None) -> bool:
        if target.strip().startswith(("./", "../")):
            return False
        hits = self.candidates(target)
        if len(hits) <= 1:
            return False
        t = target.strip().strip("/")
        keys = {(t + ".md").lower(), t.lower()}
        if any(h.lower() in keys for h in hits):
            return False
        if from_rel:
            base = Path(from_rel).parent.as_posix().lower()
            if any(h.lower() == f"{base}/{k}" for h in hits for k in keys):
                return False
        return True

    def add_aliases(self, notes: Iterable[Note]) -> None:
        """Record aliases (lower-cased) so callers can suggest fixes or expand queries."""
        for n in notes:
            for a in n.aliases:
                self.aliases.setdefault(a.lower(), []).append(n.rel)


# --------------------------------------------------------------------------
# Generated blocks and callouts
# --------------------------------------------------------------------------

def block_markers(name: str) -> tuple[str, str]:
    return f"<!-- vault:{name}:start -->", f"<!-- vault:{name}:end -->"


def get_generated_block(text: str, name: str) -> str | None:
    start, end = block_markers(name)
    m = re.search(re.escape(start) + r"\n?(.*?)\n?" + re.escape(end), text, re.S)
    return m.group(1) if m else None


def upsert_generated_block(text: str, name: str, content: str | None, before_heading: str | None = None) -> str:
    """Insert, replace or (content=None) remove a marker-delimited generated block.

    Text outside the markers is never touched. A new block goes before the
    first line equal to before_heading (for example "## See Also") when that
    heading exists, otherwise at the end of the note.
    """
    start, end = block_markers(name)
    pattern = re.compile(r"\n*" + re.escape(start) + r".*?" + re.escape(end) + r"\n?", re.S)
    if content is None:
        out = pattern.sub("\n", text, count=1) if pattern.search(text) else text
        return out
    block = f"{start}\n{content.strip(chr(10))}\n{end}\n"
    existing = re.search(re.escape(start) + r".*?" + re.escape(end) + r"\n?", text, re.S)
    if existing:
        return text[:existing.start()] + block + text[existing.end():]
    if before_heading:
        m = re.search(rf"^{re.escape(before_heading)}[ \t]*$", text, re.M)
        if m:
            return text[:m.start()].rstrip("\n") + "\n\n" + block + "\n" + text[m.start():]
    return text.rstrip("\n") + "\n\n" + block


@dataclasses.dataclass(frozen=True)
class Callout:
    kind: str  # lower-cased, e.g. "theorem"
    title: str
    body: str  # callout text with the leading "> " removed
    block_id: str | None
    start_line: int  # 1-based, within the text handed to iter_callouts
    end_line: int


_CALLOUT_RE = re.compile(r"^>\s*\[!([A-Za-z][\w-]*)\][+-]?[ \t]*(.*)$")
_BLOCK_ID_RE = re.compile(r"^\^([A-Za-z0-9-]+)\s*$")
_TRAILING_BLOCK_ID_RE = re.compile(r"\s\^([A-Za-z0-9-]+)\s*$")


def iter_callouts(text: str) -> Iterator[Callout]:
    """Yield Obsidian callouts with their block ID.

    The vault's form is a block ID on its own line after the callout. Two older
    forms are recognised too: a last callout line holding only the ID, and an
    ID at the end of the callout's last line of text.
    """
    lines = text.split("\n")
    i = 0
    while i < len(lines):
        m = _CALLOUT_RE.match(lines[i])
        if not m:
            i += 1
            continue
        start = i
        body = []
        i += 1
        while i < len(lines) and lines[i].startswith(">"):
            body.append(re.sub(r"^> ?", "", lines[i]))
            i += 1
        block_id = None
        if body and (inner := _BLOCK_ID_RE.match(body[-1].strip())):
            block_id = inner.group(1)
            body.pop()
        j = i
        while j < len(lines) and j - i < 2 and lines[j].strip() == "":
            j += 1
        if block_id is None and j < len(lines) and (after := _BLOCK_ID_RE.match(lines[j])):
            block_id = after.group(1)
            i = j + 1
        if block_id is None and body and (trailing := _TRAILING_BLOCK_ID_RE.search(body[-1])):
            block_id = trailing.group(1)
            body[-1] = body[-1][:trailing.start()]
        yield Callout(m.group(1).lower(), m.group(2).strip(), "\n".join(body).strip("\n"), block_id, start + 1, i)


# --------------------------------------------------------------------------
# Source registry, log, raw text
# --------------------------------------------------------------------------

def load_sources(root: Path) -> list[dict]:
    """Read _meta/sources.jsonl (one JSON object per line). Missing file means no sources."""
    path = root / SOURCES_FILE
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def save_sources(root: Path, records: Iterable[dict]) -> bool:
    """Write the registry sorted by id, one compact object per line, so diffs stay small."""
    ordered = sorted(records, key=lambda r: r["id"])
    text = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in ordered)
    return write_if_changed(root / SOURCES_FILE, text)


_LOG_HEADER = """---
title: "Vault Log"
tags:
  - type/log
---

# Vault Log

Append-only record of what changed in the vault and when. Newest entries are at the bottom.
Find entries with: grep "^## \\[" _Log.md
"""


def append_log(root: Path, kind: str, title: str, details: Iterable[str] = (), date: str | None = None) -> str:
    """Append one entry to _Log.md and return it. Never rewrites earlier entries."""
    if kind not in LOG_KINDS:
        raise ValueError(f"unknown log kind {kind!r}; expected one of {', '.join(LOG_KINDS)}")
    title = " ".join(str(title).split())
    entry = f"## [{date or today()}] {kind} | {title}\n" + "".join(f"- {d}\n" for d in details)
    path = root / LOG_FILE
    existing = path.read_text(encoding="utf-8") if path.exists() else _LOG_HEADER
    path.write_text(existing.rstrip("\n") + "\n\n" + entry, encoding="utf-8")
    return entry


def extract_text(path: Path, first_page: int | None = None, last_page: int | None = None) -> str:
    """Plain text of a raw source: pdftotext for PDFs, the file itself otherwise."""
    if path.suffix.lower() != ".pdf":
        return path.read_text(encoding="utf-8", errors="replace")
    cmd = ["pdftotext", "-enc", "UTF-8"]
    if first_page:
        cmd += ["-f", str(first_page)]
    if last_page:
        cmd += ["-l", str(last_page)]
    try:
        done = subprocess.run(cmd + [str(path), "-"], capture_output=True, timeout=180)
    except FileNotFoundError as exc:
        raise RuntimeError("pdftotext not found; install poppler to read PDF sources") from exc
    if done.returncode != 0:
        raise RuntimeError(f"pdftotext failed on {path.name}: {done.stderr.decode(errors='replace').strip()[:200]}")
    return done.stdout.decode("utf-8", errors="replace")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def slugify(text: str, max_len: int = 80) -> str:
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")
    return slug[:max_len].rstrip("-") or "untitled"
