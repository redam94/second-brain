#!/usr/bin/env python3
"""Lint the vault's source notes (never the content/ copy).

    python3 scripts/vault/lint.py [PATH...] [--changed] [--fix] [--rule ID]... [--strict] [--json]

Checks every note in the knowledge folders, plus the capture folders for the
clipping rule. Links are always resolved against the whole vault; PATH and
--changed only limit which notes are reported and fixed. --fix applies the safe
repairs (doc-type, doc-tag, status, math, index-link) surgically;
dependency-inverse is repaired only when named with --rule.

Exit 0 when no error-level finding remains (--strict: no finding at all),
1 otherwise, 2 on a usage or environment error.
"""
from __future__ import annotations

import argparse
import dataclasses
import difflib
import json
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from typing import Callable, Iterator

import common

ERROR, WARNING = "error", "warning"

#: Rule id -> what it checks. The order is the order of the summary.
RULES = {
    "frontmatter-parse": "frontmatter YAML does not parse or is not a mapping",
    "frontmatter-required": "a required frontmatter field is missing",
    "doc-type": "doc_type is not a source kind",
    "doc-tag": "the doc/* tag does not mirror doc_type",
    "status": "invalid status, or a dispute/supersession field that is missing or dangling",
    "broken-link": "a wikilink or frontmatter link target does not resolve",
    "ambiguous-link": "a wikilink could mean more than one file",
    "dependency-inverse": "a depends_on target does not list the note in used_by",
    "math": "math that Obsidian renders but the site does not",
    "index-link": "partial-path link to an _Index note",
    "block-id": "block ID on a callout title or heading line, or missing from a theorem/definition",
    "duplicate-title": "two notes share a title",
    "duplicate-alias": "an alias collides with another note's title or alias",
    "orphan": "no other note links to this note",
    "unindexed": "the folder index does not link to this note",
    "clipping-status": "a capture has no status or an unknown one",
}
#: Repairs a bare --fix applies, in this order (each sees the previous one's result).
DEFAULT_FIXES = ("status", "doc-type", "doc-tag", "math", "index-link")
#: Repairs applied only when the rule is named with --rule.
NAMED_FIXES = ("dependency-inverse",)

REQUIRED_RESEARCH = ("title", "tags", "source", "doc_type", "date_ingested", "depends_on", "used_by", "aliases")
REQUIRED_NOTES = ("title", "tags")
REQUIRED_SYNTHESIS = ("title", "tags", "doc_type", "sources")
SOURCELESS_DOC_TYPES = ("concept-note", "synthesis")
LIST_FIELDS = frozenset({"depends_on", "used_by", "aliases"})
LINK_FIELDS = ("depends_on", "used_by", "source", "sources", "parent")
#: field -> the field its counterpart note must carry.
STATUS_LINK_FIELDS = {"disputed_by": "disputed_by", "superseded_by": "supersedes", "supersedes": "superseded_by"}
#: Note roles that have leaked into doc_type; --fix knows how to repair these.
ROLE_NAMES = frozenset(t.split("/", 1)[1] for t in common.NOTE_TYPE_TAGS) - frozenset(common.DOC_TYPES)
FALLBACK_DOC_TYPE = "concept-note"
REMOVE = object()

_QUOTE_PREFIX_RE = re.compile(r"^([ \t]*(?:>[ \t]*)*)(.*)$")
_CONTROL_RE = re.compile(r"\times|[\x07\x08\x0b\x0c]")
_CONTROL_MEANT = {"\x07": "\\a", "\x08": "\\b", "\x0b": "\\v", "\x0c": "\\f", "\times": "\\times"}
_COLON_SUBSCRIPT_RE = re.compile(r"_\{:")
_HEADING_ID_RE = re.compile(r"^#{1,6}\s+.*\s\^[A-Za-z0-9-]+\s*$")
_TITLE_ID_RE = re.compile(r"(?:^|\s)\^[A-Za-z0-9-]+\s*$")
_FM_KEY_RE = re.compile(r"[A-Za-z_][\w-]*:(\s|$)")


class UsageError(Exception):
    """A bad argument or environment; main() turns it into exit code 2."""


@dataclasses.dataclass(frozen=True)
class Finding:
    rule: str
    severity: str
    path: str
    line: int
    message: str
    suggestion: str | None = None
    fixable: bool = False
    col: int = 0  # orders findings on one line; not part of the output

    def as_dict(self) -> dict:
        d = dataclasses.asdict(self)
        d.pop("col")
        return d


@dataclasses.dataclass(frozen=True)
class Fix:
    rule: str
    path: str
    line: int
    message: str


class View:
    """One note plus the line-level views the rules share."""

    def __init__(self, note: common.Note):
        self.note = note
        self.rel = note.rel
        self.lines = note.text.split("\n")
        #: The same lines with fenced and inline code blanked (line numbers preserved).
        self.clean = common.strip_code(note.text).split("\n")
        #: Body line i (1-based) is file line offset + i.
        self.offset = note.text[: len(note.text) - len(note.body)].count("\n")
        self.links = [l for l in common.extract_wikilinks(note.text) if l.target]
        self.body_links = [l for l in self.links if l.line > self.offset]

    def fm_line(self, key: str, needle: str | None = None) -> int:
        """File line of a frontmatter field, or of the entry inside it holding needle."""
        if self.note.fm_raw is None:
            return 1
        lines = self.note.fm_raw.split("\n")
        start = next((i for i, l in enumerate(lines) if re.match(rf"{re.escape(key)}:(\s|$)", l)), None)
        if start is None:
            return 1
        if needle:
            for i in range(start, len(lines)):
                if i > start and _FM_KEY_RE.match(lines[i]):
                    break
                if needle in lines[i]:
                    return i + 2
        return start + 2

    def field_targets(self, field: str) -> list[str]:
        """Link targets of a frontmatter field. A prose source ("no raw source") is not a link."""
        value = self.note.fm.get(field)
        if value is None:
            return []
        items = [value] if isinstance(value, str) else list(value) if isinstance(value, (list, tuple)) else [value]
        if field == "source":
            items = [i for i in items if "[[" in str(i)]
        return common.as_link_targets([str(i) for i in items if i is not None])


class Vault:
    """The vault as the linter sees it: texts held in memory so --fix can be simulated."""

    def __init__(self, root: Path):
        self.root = root
        self.index = common.LinkIndex(root)
        self.notes = {n.rel: n for n in common.iter_notes(root)}
        self.captures = {n.rel: n for n in common.iter_notes(root, common.CAPTURE_DIRS) if n.name != "_Index"}
        self.dirty: dict[str, str] = {}
        self._views: dict[str, View] = {}
        self._resolved: dict[tuple[str, str], str | None] = {}
        self._pool: dict[str, tuple[str, str | None]] | None = None
        self._source_types: tuple[dict[str, str], dict[str, str]] | None = None

    def view(self, rel: str) -> View:
        if rel not in self._views:
            self._views[rel] = View(self.notes.get(rel) or self.captures[rel])
        return self._views[rel]

    def views(self) -> Iterator[View]:
        for rel in sorted(self.notes):
            yield self.view(rel)

    def set_text(self, rel: str, text: str) -> None:
        """Replace a note's text in memory; nothing reaches the disk until write()."""
        note = self.notes[rel]
        fm, raw, body, err = common.parse_frontmatter(text)
        self.notes[rel] = dataclasses.replace(note, text=text, fm=fm, fm_raw=raw, body=body, fm_error=err)
        self._views.pop(rel, None)
        self._pool = None
        self.dirty[rel] = text

    def write(self) -> list[str]:
        return [rel for rel, text in sorted(self.dirty.items()) if common.write_if_changed(self.root / rel, text)]

    def resolve(self, target: str, from_rel: str) -> str | None:
        key = (target, posixpath.dirname(from_rel))
        if key not in self._resolved:
            self._resolved[key] = self.index.resolve(target, from_rel)
        return self._resolved[key]

    def resolved_targets(self, rel: str, field: str) -> set[str]:
        return {r for t in self.view(rel).field_targets(field) if (r := self.resolve(t, rel))}

    def link_text(self, rel: str, from_rel: str) -> str:
        """Shortest link target that resolves to rel from from_rel."""
        stem = posixpath.basename(rel)[:-3] if rel.endswith(".md") else posixpath.basename(rel)
        return stem if self.resolve(stem, from_rel) == rel else (rel[:-3] if rel.endswith(".md") else rel)

    def registry_source_type(self, view: View) -> str | None:
        """source_type of the note's source in _meta/sources.jsonl, when the registry knows it."""
        if self._source_types is None:
            by_raw, by_note = {}, {}
            for record in common.load_sources(self.root):
                kind = record.get("source_type")
                if not kind:
                    continue
                if record.get("raw"):
                    by_raw[str(record["raw"])] = kind
                for rel in record.get("notes") or []:
                    by_note.setdefault(str(rel), kind)
            self._source_types = (by_raw, by_note)
        by_raw, by_note = self._source_types
        for target in view.field_targets("source"):
            resolved = self.resolve(target, view.rel)
            if resolved in by_raw:
                return by_raw[resolved]
        return by_note.get(view.rel)

    def suggest(self, target: str, from_rel: str) -> str | None:
        """Closest existing title, alias or file name, as a link that resolves."""
        name = target.strip().strip("/").rsplit("/", 1)[-1].lower()
        if not name or name in ("_index", "index"):
            return None
        if self._pool is None:
            pool: dict[str, tuple[str, str | None]] = {}
            notes = [n for n in self.notes.values() if not n.is_index]
            for n in notes:
                pool.setdefault(n.name.lower(), (n.rel, None))
            for n in notes:
                pool.setdefault(n.title.lower(), (n.rel, n.title))
            for n in notes:
                for alias in n.aliases:
                    pool.setdefault(alias.lower(), (n.rel, alias))
            for rel in self.index.files:
                if not rel.endswith(".md"):
                    pool.setdefault(posixpath.basename(rel).lower(), (rel, None))
            self._pool = pool
        match = difflib.get_close_matches(name, self._pool, n=1, cutoff=0.8)
        if not match:
            return None
        rel, display = self._pool[match[0]]
        if not rel.endswith(".md"):
            parts = rel.split("/")
            return common.wikilink("/".join(parts[-2:]) if len(parts) > 1 and parts[-2] == "raw" else parts[-1])
        text = self.link_text(rel, from_rel)
        return common.wikilink(text, display if display and display.lower() != text.lower() else None)


# --------------------------------------------------------------------------
# Rules. Each yields findings for the whole vault; main() narrows them.
# --------------------------------------------------------------------------

def check_frontmatter_parse(v: Vault) -> Iterator[Finding]:
    for view in v.views():
        if view.note.fm_error:
            yield Finding("frontmatter-parse", ERROR, view.rel, 1, f"frontmatter: {view.note.fm_error}")


def check_frontmatter_required(v: Vault) -> Iterator[Finding]:
    for view in v.views():
        n = view.note
        if n.fm_error:
            continue
        top = n.rel.split("/", 1)[0]
        if top == "Research":
            if n.is_index or n.is_generated:
                continue
            required = [f for f in REQUIRED_RESEARCH if not (f == "source" and n.doc_type in SOURCELESS_DOC_TYPES)]
        elif top == "Synthesis":
            if n.is_index or n.is_generated:
                continue
            required = list(REQUIRED_SYNTHESIS)
        elif top == "Notes":
            required = list(REQUIRED_NOTES)
        else:
            continue
        missing = [f for f in required
                   if f not in n.fm or (f not in LIST_FIELDS and n.fm[f] in (None, "", [], ()))]
        if missing:
            yield Finding("frontmatter-required", WARNING, n.rel, 1, "missing frontmatter: " + ", ".join(missing))


def doc_type_repair(v: Vault, view: View):
    """What --fix does with a doc_type that should not be there: REMOVE, a new value, or None (no safe repair).

    An index note carries no doc_type, so whatever it holds is removed and none is ever assigned.
    """
    n = view.note
    value = str(n.fm.get("doc_type"))
    if n.is_index:
        return REMOVE
    if value not in ROLE_NAMES:
        return None
    from_tag = next((t[4:] for t in n.tags if t.startswith("doc/") and t[4:] in common.DOC_TYPES), None)
    if from_tag:
        return from_tag
    from_registry = v.registry_source_type(view)
    return from_registry if from_registry in common.DOC_TYPES else FALLBACK_DOC_TYPE


def has_wrong_doc_type(note: common.Note) -> bool:
    """A doc_type outside the source kinds, or any doc_type at all on an index note."""
    value = note.fm.get("doc_type")
    return not note.fm_error and value is not None and (note.is_index or str(value) not in common.DOC_TYPES)


def check_doc_type(v: Vault) -> Iterator[Finding]:
    for view in v.views():
        n = view.note
        if not has_wrong_doc_type(n):
            continue
        repair = doc_type_repair(v, view)
        suggestion = ("remove doc_type (index notes carry none)" if repair is REMOVE
                      else f"doc_type: {repair}" if repair else None)
        value = str(n.fm["doc_type"])
        message = (f"index notes carry no doc_type (found {value!r})" if n.is_index
                   else f"doc_type {value!r} is not a source kind ({', '.join(common.DOC_TYPES)})")
        yield Finding("doc-type", ERROR, n.rel, view.fm_line("doc_type"), message, suggestion, repair is not None)


def doc_tags(note: common.Note) -> list[str]:
    return [t for t in note.tags if t.startswith("doc/")]


def check_doc_tag(v: Vault) -> Iterator[Finding]:
    for view in v.views():
        n = view.note
        if n.fm_error or n.is_index or n.doc_type not in common.DOC_TYPES:
            continue  # a doc_type that should not be there is the doc-type rule's finding
        want, have = f"doc/{n.doc_type}", doc_tags(n)
        if have != [want]:
            what = f"tags {', '.join(have)} do" if have else "no doc/* tag, which does"
            yield Finding("doc-tag", WARNING, n.rel, view.fm_line("tags", have[0] if have else None),
                          f"{what} not mirror doc_type {n.doc_type}", want, True)


def check_status(v: Vault) -> Iterator[Finding]:
    for view in v.views():
        n = view.note
        if n.fm_error:
            continue
        raw = n.fm.get("status")
        status = str(raw) if raw is not None else None
        if status is not None and status not in common.STATUSES:
            legacy = common.LEGACY_STATUS.get(status)
            yield Finding("status", ERROR, n.rel, view.fm_line("status"),
                          f"status {status!r} is not one of {', '.join(common.STATUSES)}",
                          f"status: {legacy}" if legacy else None, legacy is not None)
        for state, field in (("disputed", "disputed_by"), ("superseded", "superseded_by")):
            if status == state and not view.field_targets(field):
                yield Finding("status", ERROR, n.rel, view.fm_line("status"), f"status {state} needs {field}")
        for field, reciprocal in STATUS_LINK_FIELDS.items():
            for target in view.field_targets(field):
                line = view.fm_line(field, target)
                resolved = v.resolve(target, n.rel)
                if resolved is None:
                    yield Finding("status", ERROR, n.rel, line, f"{field}: [[{target}]] does not resolve")
                elif resolved in v.notes and resolved != n.rel and n.rel not in v.resolved_targets(resolved, reciprocal):
                    yield Finding("status", WARNING, n.rel, line,
                                  f"{field} [[{target}]], but {v.notes[resolved].name} has no {reciprocal} entry for this note")


def note_links(view: View) -> Iterator[tuple[str | None, str, int]]:
    """(field or None for the body, target, file line) for every link the link rules check."""
    if not view.note.fm_error:
        for field in LINK_FIELDS:
            for target in view.field_targets(field):
                yield field, target, view.fm_line(field, target)
    for link in view.body_links:
        yield None, link.target, link.line


def check_broken_link(v: Vault) -> Iterator[Finding]:
    for view in v.views():
        for field, target, line in note_links(view):
            if v.resolve(target, view.rel) is None:
                where = f"{field}: " if field else ""
                yield Finding("broken-link", ERROR, view.rel, line, f"{where}[[{target}]] does not resolve",
                              v.suggest(target, view.rel))


def check_ambiguous_link(v: Vault) -> Iterator[Finding]:
    for view in v.views():
        for field, target, line in note_links(view):
            if v.index.is_ambiguous(target, view.rel):
                where = f"{field}: " if field else ""
                yield Finding("ambiguous-link", WARNING, view.rel, line,
                              f"{where}[[{target}]] could mean: {', '.join(sorted(v.index.candidates(target)))}",
                              "link with the full path")


def missing_used_by(v: Vault) -> Iterator[tuple[View, str, str]]:
    """(view, depends_on target, prerequisite rel) wherever the prerequisite does not list the note in used_by.

    depends_on is authoritative. The reverse is not checked: used_by may also list looser
    downstream uses that do not depend on the note.
    """
    for view in v.views():
        if view.note.fm_error:
            continue
        for target in view.field_targets("depends_on"):
            other = v.resolve(target, view.rel)
            if (other and other != view.rel and other in v.notes and not v.notes[other].is_generated
                    and not v.notes[other].fm_error and view.rel not in v.resolved_targets(other, "used_by")):
                yield view, target, other


def check_dependency_inverse(v: Vault) -> Iterator[Finding]:
    for view, target, other in missing_used_by(v):
        name = v.notes[other].name
        yield Finding("dependency-inverse", WARNING, view.rel, view.fm_line("depends_on", target),
                      f"depends_on [[{target}]], but {name} does not list this note in used_by",
                      f"add this note to used_by of {other}", True)


def fence_repair(line: str) -> list[str] | None:
    """Lines that replace a line whose $$ fence is not alone on it (port of fix-blockquote-math.py).

    Handles a one-line block ($$x$$), a glued opener ($$\\begin{...}) and a glued
    closer (...\\end{...}$$), keeping the blockquote or indent prefix. Returns None
    when the line has no safe repair, such as display math in the middle of a sentence.
    """
    prefix, content = _QUOTE_PREFIX_RE.match(line).groups()
    content = content.rstrip()
    count = content.count("$$")
    if count == 2 and content.startswith("$$") and content.endswith("$$") and content[2:-2].strip():
        return [f"{prefix}$$", f"{prefix}{content[2:-2].strip()}", f"{prefix}$$"]
    if count == 1 and content.startswith("$$") and content[2:].strip():
        return [f"{prefix}$$", f"{prefix}{content[2:].strip()}"]
    if count == 1 and content.endswith("$$") and content[:-2].strip():
        return [f"{prefix}{content[:-2].rstrip()}", f"{prefix}$$"]
    return None


def escaped_dollars_in_inline_math(line: str) -> list[int]:
    r"""Columns of inline math spans ($...$) that contain \$, which closes the math early on the site."""
    hits, i = [], 0
    while i < len(line):
        ch = line[i]
        if ch == "\\":
            i += 2
        elif ch != "$":
            i += 1
        elif line.startswith("$$", i):
            i += 2
        elif i + 1 >= len(line) or line[i + 1].isspace():
            i += 1  # a lone dollar sign, not an opener
        else:
            j, escaped, closed = i + 1, False, False
            while j < len(line):
                if line[j] == "\\":
                    escaped = escaped or line.startswith("$", j + 1)
                    j += 2
                elif line[j] == "$" and not line[j - 1].isspace() and not line[j + 1:j + 2].isdigit():
                    closed = True
                    break
                else:
                    j += 1
            if closed and escaped:
                hits.append(i)
            i = j + 1 if closed else i + 1
    return hits


def check_math(v: Vault) -> Iterator[Finding]:
    for view in v.views():
        rel = view.rel
        for idx, line in enumerate(view.lines):
            for m in _CONTROL_RE.finditer(line):
                meant = _CONTROL_MEANT[m.group(0)]
                what = "a tab followed by 'imes'" if m.group(0) == "\times" else f"control character U+{ord(m.group(0)):04X}"
                yield Finding("math", ERROR, rel, idx + 1, f"{what}: corrupted LaTeX, {meant} was meant", meant, col=m.start())
        in_display = False
        for idx in range(view.offset, len(view.lines)):
            clean = view.clean[idx]
            content = _QUOTE_PREFIX_RE.match(clean).group(2)
            fences = content.count("$$")
            if fences and content.strip() != "$$":
                fixable = view.lines[idx] == clean and fence_repair(clean) is not None
                yield Finding("math", ERROR, rel, idx + 1,
                              "display math: $$ must be alone on its line (the site parses a mid-line $$...$$ as inline math)",
                              "put the opening and closing $$ on their own lines", fixable, col=clean.index("$$"))
            if fences % 2:
                in_display = not in_display
            if not fences and not in_display:
                for col in escaped_dollars_in_inline_math(clean):
                    yield Finding("math", ERROR, rel, idx + 1,
                                  "\\$ inside inline math closes the math early on the site",
                                  "keep currency outside the math: $\\beta=$\\$50", col=col)
            for m in _COLON_SUBSCRIPT_RE.finditer(clean):
                yield Finding("math", ERROR, rel, idx + 1, "subscript starting with a colon (_{:) breaks on the site",
                              "_{\\,:", col=m.start())


def partial_index_links(v: Vault, view: View) -> Iterator[tuple[int, str, str]]:
    """(file line, target, full path) for links that reach an _Index note by a partial path.

    Port of fix-index-links.py: only a short form that names exactly one _Index
    file is rewritten; a bare or ambiguous one is left alone.
    """
    for link in view.links:
        target = link.target.strip("/")
        if "/" not in target or target.rsplit("/", 1)[-1] != "_Index" or target.startswith(("./", "../")):
            continue
        hits = v.index.candidates(target)
        if len(hits) == 1 and hits[0].lower() != (target + ".md").lower():
            yield link.line, target, hits[0][:-3]


def check_index_link(v: Vault) -> Iterator[Finding]:
    for view in v.views():
        for line, target, full in dict.fromkeys(partial_index_links(v, view)):
            yield Finding("index-link", WARNING, view.rel, line,
                          f"[[{target}]] reaches an index by a partial path, which the site resolves to the wrong page",
                          f"[[{full}]]", True, col=max(view.clean[line - 1].find(target), 0))


def check_block_id(v: Vault) -> Iterator[Finding]:
    for view in v.views():
        body = "\n".join(view.clean[view.offset:])
        for callout in common.iter_callouts(body):
            line = view.offset + callout.start_line
            if _TITLE_ID_RE.search(callout.title):
                yield Finding("block-id", ERROR, view.rel, line,
                              "block ID on a callout title line renders as text on the site",
                              "move the ^id to its own line after the callout, with a blank line between")
            elif callout.kind in ("theorem", "definition") and not callout.block_id:
                yield Finding("block-id", WARNING, view.rel, line, f"{callout.kind} callout has no block ID",
                              "add a ^id line after the callout, with a blank line between")
        for idx in range(view.offset, len(view.clean)):
            if _HEADING_ID_RE.match(view.clean[idx]):
                yield Finding("block-id", ERROR, view.rel, idx + 1,
                              "block ID on a heading line renders as text on the site",
                              "move the ^id to its own line after the heading")


def _name_owners(v: Vault) -> tuple[dict[str, list[str]], dict[str, list[str]]]:
    titles: dict[str, list[str]] = {}
    aliases: dict[str, list[str]] = {}
    for view in v.views():
        n = view.note
        if n.is_index:
            continue
        titles.setdefault(n.title.lower(), []).append(n.rel)
        for alias in dict.fromkeys(a.lower() for a in n.aliases):
            aliases.setdefault(alias, []).append(n.rel)
    return titles, aliases


def check_duplicate_title(v: Vault) -> Iterator[Finding]:
    titles, _ = _name_owners(v)
    for rels in titles.values():
        for rel in rels if len(rels) > 1 else ():
            view = v.view(rel)
            others = ", ".join(r for r in rels if r != rel)
            yield Finding("duplicate-title", WARNING, rel, view.fm_line("title"),
                          f'title "{view.note.title}" is also the title of {others}')


def check_duplicate_alias(v: Vault) -> Iterator[Finding]:
    titles, aliases = _name_owners(v)
    for view in v.views():
        n = view.note
        if n.is_index:
            continue
        for alias in dict.fromkeys(n.aliases):
            clashes = [f"the title of {r}" for r in titles.get(alias.lower(), []) if r != n.rel]
            clashes += [f"an alias of {r}" for r in aliases.get(alias.lower(), []) if r != n.rel]
            if clashes:
                yield Finding("duplicate-alias", WARNING, n.rel, view.fm_line("aliases", alias),
                              f'alias "{alias}" is also {", ".join(clashes)}')


def _outbound(v: Vault, view: View, links) -> set[str]:
    return {r for l in links if (r := v.resolve(l.target, view.rel)) and r != view.rel}


def check_orphan(v: Vault) -> Iterator[Finding]:
    linked: set[str] = set()
    for view in v.views():
        linked |= _outbound(v, view, view.links)
    for view in v.views():
        if not view.note.is_index and view.rel not in linked:
            yield Finding("orphan", WARNING, view.rel, 1, "no other note links to this note")


def check_unindexed(v: Vault) -> Iterator[Finding]:
    listed: dict[str, set[str]] = {}
    for view in v.views():
        folder = posixpath.dirname(view.rel)
        if view.note.name == "_Index":
            folder = posixpath.dirname(folder)
        index_rel = f"{folder}/_Index.md"
        if index_rel == view.rel or index_rel not in v.notes:
            continue
        if index_rel not in listed:
            index_view = v.view(index_rel)
            listed[index_rel] = _outbound(v, index_view, index_view.body_links)
        if view.rel not in listed[index_rel]:
            yield Finding("unindexed", WARNING, view.rel, 1, f"{index_rel} does not link to this note")


def check_clipping_status(v: Vault) -> Iterator[Finding]:
    allowed = ", ".join(common.CLIPPING_STATUSES)
    for rel in sorted(v.captures):
        view = v.view(rel)
        status = view.note.fm.get("status")
        if status is None:
            yield Finding("clipping-status", WARNING, rel, 1, f"capture has no status ({allowed})", "status: inbox")
        elif str(status) not in common.CLIPPING_STATUSES:
            yield Finding("clipping-status", ERROR, rel, view.fm_line("status"),
                          f"status {str(status)!r} is not one of {allowed}")


CHECKS: dict[str, Callable[[Vault], Iterator[Finding]]] = {
    "frontmatter-parse": check_frontmatter_parse,
    "frontmatter-required": check_frontmatter_required,
    "doc-type": check_doc_type,
    "doc-tag": check_doc_tag,
    "status": check_status,
    "broken-link": check_broken_link,
    "ambiguous-link": check_ambiguous_link,
    "dependency-inverse": check_dependency_inverse,
    "math": check_math,
    "index-link": check_index_link,
    "block-id": check_block_id,
    "duplicate-title": check_duplicate_title,
    "duplicate-alias": check_duplicate_alias,
    "orphan": check_orphan,
    "unindexed": check_unindexed,
    "clipping-status": check_clipping_status,
}


def run_checks(v: Vault, rules: set[str], selected: set[str] | None) -> list[Finding]:
    findings = []
    for rule in RULES:
        if rule in rules:
            findings.extend(f for f in CHECKS[rule](v) if selected is None or f.path in selected)
    order = {rule: i for i, rule in enumerate(RULES)}
    return sorted(dict.fromkeys(findings), key=lambda f: (f.path, f.line, f.col, order[f.rule], f.message))


# --------------------------------------------------------------------------
# Fixes. Each returns the new text and what it changed; nothing is written here.
# --------------------------------------------------------------------------

def fix_status(v: Vault, view: View) -> tuple[str, list[Fix]]:
    n = view.note
    raw = n.fm.get("status")
    legacy = common.LEGACY_STATUS.get(str(raw)) if raw is not None else None
    if n.fm_error or not legacy:
        return n.text, []
    return (common.set_frontmatter_field(n.text, "status", legacy),
            [Fix("status", n.rel, view.fm_line("status"), f"status: {raw} -> {legacy}")])


def fix_doc_type(v: Vault, view: View) -> tuple[str, list[Fix]]:
    n = view.note
    value = n.fm.get("doc_type")
    if not has_wrong_doc_type(n):
        return n.text, []
    repair = doc_type_repair(v, view)
    line = view.fm_line("doc_type")
    if repair is REMOVE:
        return common.remove_frontmatter_field(n.text, "doc_type"), [Fix("doc-type", n.rel, line, f"removed doc_type: {value}")]
    if repair is None:
        return n.text, []
    return (common.set_frontmatter_field(n.text, "doc_type", repair),
            [Fix("doc-type", n.rel, line, f"doc_type: {value} -> {repair}")])


def fix_doc_tag(v: Vault, view: View) -> tuple[str, list[Fix]]:
    n = view.note
    if n.fm_error or n.is_index or n.doc_type not in common.DOC_TYPES:
        return n.text, []
    want, have = f"doc/{n.doc_type}", doc_tags(n)
    if have == [want]:
        return n.text, []
    tags, placed = [], False
    for tag in n.tags:
        if not tag.startswith("doc/"):
            tags.append(tag)
        elif not placed:
            tags.append(want)
            placed = True
    if not placed:
        tags.append(want)
    message = f"tags: {', '.join(have)} -> {want}" if have else f"tags: added {want}"
    return common.set_frontmatter_field(n.text, "tags", tags), [Fix("doc-tag", n.rel, view.fm_line("tags"), message)]


def fix_math(v: Vault, view: View) -> tuple[str, list[Fix]]:
    out, fixes = view.lines[: view.offset], []
    for idx in range(view.offset, len(view.lines)):
        line = view.lines[idx]
        repair = fence_repair(line) if "$$" in line and line == view.clean[idx] else None
        if repair is None:
            out.append(line)
        else:
            out.extend(repair)
            fixes.append(Fix("math", view.rel, idx + 1, "moved $$ onto its own line"))
    return "\n".join(out), fixes


def outside_inline_code(line: str, clean: str, rewrite: Callable[[str], str]) -> str:
    """Apply rewrite to the parts of a line that are not code. A line inside a fence is returned as is."""
    if line == clean:
        return rewrite(line)
    spans = list(common.INLINE_CODE_RE.finditer(line))
    if common.INLINE_CODE_RE.sub("", line) != clean:
        return line  # blanked by a code fence, not by inline code
    pieces, pos = [], 0
    for m in spans:
        pieces += [rewrite(line[pos:m.start()]), m.group(0)]
        pos = m.end()
    return "".join(pieces) + rewrite(line[pos:])


def fix_index_link(v: Vault, view: View) -> tuple[str, list[Fix]]:
    lines, fixes = list(view.lines), []
    by_line: dict[int, dict[str, str]] = {}
    for line_no, target, full in partial_index_links(v, view):
        by_line.setdefault(line_no, {})[target] = full
    for line_no, full_paths in sorted(by_line.items()):
        targets = "|".join(re.escape(t) for t in sorted(full_paths, key=len, reverse=True))
        pattern = re.compile(r"\[\[\s*(" + targets + r")\s*(?=\\?\||#|\]\])")
        done: list[str] = []

        def rewrite(segment: str) -> str:
            def to_full(m: re.Match) -> str:
                done.append(m.group(1))
                return "[[" + full_paths[m.group(1)]
            return pattern.sub(to_full, segment)

        lines[line_no - 1] = outside_inline_code(lines[line_no - 1], view.clean[line_no - 1], rewrite)
        fixes += [Fix("index-link", view.rel, line_no, f"[[{t}]] -> [[{full_paths[t]}]]") for t in done]
    return "\n".join(lines), fixes


NOTE_FIXES = {"status": fix_status, "doc-type": fix_doc_type, "doc-tag": fix_doc_tag,
              "math": fix_math, "index-link": fix_index_link}


def fix_dependency_inverse(v: Vault, selected: set[str] | None) -> list[Fix]:
    """Add every selected note to the used_by of the notes it depends on. depends_on is never edited."""
    field = "used_by"
    additions: dict[str, list[str]] = {}
    for view, _target, other in missing_used_by(v):
        if selected is None or view.rel in selected:
            additions.setdefault(other, []).append(view.rel)
    fixes = []
    for other, sources in sorted(additions.items()):
        view = v.view(other)
        value = view.note.fm.get(field)
        entries = [str(i) for i in ([value] if isinstance(value, str) else value or [])]
        added = []
        for rel in sorted(dict.fromkeys(sources)):
            link = common.wikilink(v.link_text(rel, other))
            if link not in entries:
                entries.append(link)
                added.append(link)
        if not added:
            continue
        try:
            v.set_text(other, common.set_frontmatter_field(view.note.text, field, entries))
        except ValueError:
            continue
        line = v.view(other).fm_line(field)
        fixes += [Fix("dependency-inverse", other, line, f"{field}: added {link}") for link in added]
    return fixes


def apply_fixes(v: Vault, rules: set[str], named: set[str], selected: set[str] | None) -> list[Fix]:
    fixes: list[Fix] = []
    for rel in sorted(v.notes):
        if selected is not None and rel not in selected:
            continue
        for rule in DEFAULT_FIXES:
            if rule not in rules:
                continue
            try:
                text, done = NOTE_FIXES[rule](v, v.view(rel))
            except ValueError:
                continue  # the field could not be rewritten cleanly; the finding stays
            if done and text != v.notes[rel].text:
                v.set_text(rel, text)
                fixes += done
    if "dependency-inverse" in named:
        fixes += fix_dependency_inverse(v, selected)
    return fixes


# --------------------------------------------------------------------------
# Selection and CLI
# --------------------------------------------------------------------------

def changed_files(root: Path) -> set[str]:
    """Vault-relative paths that differ from HEAD: staged, unstaged and untracked."""
    def git(*args: str) -> bytes:
        try:
            done = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
        except FileNotFoundError as exc:
            raise UsageError("--changed needs git") from exc
        if done.returncode != 0:
            raise UsageError(f"--changed needs a git repository: {done.stderr.decode(errors='replace').strip()[:200]}")
        return done.stdout

    top = Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve()
    entries = git("status", "--porcelain", "-z", "--untracked-files=all").decode("utf-8", errors="replace").split("\0")
    changed, skip = set(), False
    for entry in entries:
        if skip or len(entry) < 4:
            skip = False
            continue
        skip = entry[0] in "RC" or entry[1] in "RC"  # the next field is the path it was renamed from
        try:
            changed.add((top / entry[3:]).relative_to(root).as_posix())
        except ValueError:
            pass
    return changed


def select(v: Vault, paths: list[str], changed: bool) -> set[str] | None:
    """The notes to report and fix, or None for all of them."""
    every = set(v.notes) | set(v.captures)
    selected: set[str] | None = None
    if paths:
        selected = set()
        for p in paths:
            candidates = [Path(p)] if Path(p).is_absolute() else [Path.cwd() / p, v.root / p]
            hit = next((c for c in candidates if c.exists()), None)
            if hit is None:
                raise UsageError(f"no such path: {p}")
            try:
                rel = hit.resolve().relative_to(v.root).as_posix()
            except ValueError as exc:
                raise UsageError(f"path is outside the vault: {p}") from exc
            selected |= every if rel == "." else {r for r in every if r == rel or r.startswith(rel + "/")}
    if changed:
        selected = (every if selected is None else selected) & changed_files(v.root)
    return selected


def _plural(n: int, word: str) -> str:
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def summarise(findings: list[Finding]) -> dict:
    by_rule: dict[str, dict[str, int]] = {}
    for f in findings:
        by_rule.setdefault(f.rule, {}).setdefault(f.severity, 0)
        by_rule[f.rule][f.severity] += 1
    return {
        "errors": sum(f.severity == ERROR for f in findings),
        "warnings": sum(f.severity == WARNING for f in findings),
        "fixable": sum(f.fixable and f.rule in DEFAULT_FIXES for f in findings),
        "fixable_when_named": sum(f.fixable and f.rule in NAMED_FIXES for f in findings),
        "by_rule": {rule: by_rule[rule] for rule in RULES if rule in by_rule},
    }


def print_report(checked: int, findings: list[Finding], fixes: list[Fix], args, limit: int = 15) -> None:
    """Counts first, then at most a screen of detail; --json has everything."""
    summary = summarise(findings)
    if args.fix:
        files = len({f.path for f in fixes})
        verb = "Would fix" if args.dry_run else "Fixed"
        tail = " (dry run: nothing written)" if args.dry_run else ""
        print(f"{verb} {_plural(len(fixes), 'issue')} in {_plural(files, 'file')}{tail}")
        counts: dict[str, int] = {}
        for fix in fixes:
            counts[fix.rule] = counts.get(fix.rule, 0) + 1
        for rule in RULES:
            if rule in counts:
                print(f"  {counts[rule]:>6}  {rule}")
        for fix in fixes[:limit]:
            print(f"  {fix.path}:{fix.line}: {fix.rule}: {fix.message}")
        if len(fixes) > limit:
            print(f"  ... and {len(fixes) - limit} more (--json lists all)")
        print()
    hints = []
    if summary["fixable"] and not args.fix:
        hints.append(f"{summary['fixable']} fixable with --fix")
    if summary["fixable_when_named"]:
        hints.append(f"{summary['fixable_when_named']} with --rule {NAMED_FIXES[0]} --fix")
    left = " left" if args.fix else ""
    print(f"Checked {_plural(checked, 'note')}: {_plural(summary['errors'], 'error')}, "
          f"{_plural(summary['warnings'], 'warning')}{left}{' (' + '; '.join(hints) + ')' if hints else ''}")
    for rule, counts in summary["by_rule"].items():
        for severity in (ERROR, WARNING):
            if severity in counts:
                print(f"  {counts[severity]:>6}  {severity:<7}  {rule}")
    if not findings:
        return
    shown = sorted(findings, key=lambda f: f.severity != ERROR)[:limit]
    print()
    for f in shown:
        print(f"{f.path}:{f.line}: {f.severity}: {f.rule}: {f.message}")
        if f.suggestion:
            print(f"    suggestion: {f.suggestion}")
    if len(findings) > limit:
        print(f"... and {len(findings) - limit} more (narrow with PATH or --rule, or list all with --json)")


def build_parser() -> argparse.ArgumentParser:
    rules = "\n".join(f"  {rule:<22}{text}" for rule, text in RULES.items())
    parser = argparse.ArgumentParser(
        prog="lint.py", formatter_class=argparse.RawDescriptionHelpFormatter,
        description="Lint the vault's source notes: links, frontmatter, math, status and index rules.",
        epilog=f"rules:\n{rules}\n\n--fix repairs: {', '.join(DEFAULT_FIXES)}; and {', '.join(NAMED_FIXES)} "
               "only when named with --rule.\nexit: 0 clean, 1 findings (errors; with --strict also warnings), 2 usage error.")
    parser.add_argument("paths", nargs="*", metavar="PATH", help="notes or folders to report on (default: the whole vault)")
    parser.add_argument("--root", help="vault root (default: found from the current directory)")
    parser.add_argument("--changed", action="store_true", help="only files that differ from HEAD (staged, unstaged, untracked)")
    parser.add_argument("--fix", action="store_true", help="apply the safe repairs and print what changed")
    parser.add_argument("--dry-run", action="store_true", help="with --fix: report what would change, write nothing")
    parser.add_argument("--rule", action="append", choices=list(RULES), metavar="ID",
                        help="check only this rule (repeatable)")
    parser.add_argument("--strict", action="store_true", help="exit 1 on warnings too")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = Path(args.root).resolve() if args.root else common.vault_root()  # exits 2 itself when there is no vault
    try:
        if not root.is_dir():
            raise UsageError(f"vault root is not a directory: {root}")
        vault = Vault(root)
        selected = select(vault, args.paths, args.changed)
    except UsageError as exc:
        print(f"lint.py: {exc}", file=sys.stderr)
        return 2
    rules = set(args.rule or RULES)
    fixes: list[Fix] = []
    if args.fix:
        fixes = apply_fixes(vault, rules, set(args.rule or ()), selected)
        if not args.dry_run:
            vault.write()
    findings = run_checks(vault, rules, selected)
    checked = len(selected) if selected is not None else len(vault.notes) + len(vault.captures)
    if args.json:
        print(json.dumps({
            "root": str(root), "checked": checked, "dry_run": bool(args.fix and args.dry_run),
            "summary": summarise(findings),
            "findings": [f.as_dict() for f in findings],
            "fixes": [dataclasses.asdict(f) for f in fixes],
        }, ensure_ascii=False, indent=2))
    else:
        print_report(checked, findings, fixes, args)
    failed = any(f.severity == ERROR for f in findings) or (args.strict and bool(findings))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
