#!/usr/bin/env python3
"""Keep every note listed in its folder index and rebuild the site landing table.

    indexes.py check                 report notes and sub-folder indexes an _Index.md does not link to
    indexes.py fix [--dry-run]       list them in a generated block of that index
    indexes.py landing [--dry-run]   regenerate the Knowledge Base table in content/index.md

Hand-written index text is never changed: fix only owns the "unlisted" generated
block, and landing only owns the table under the "## Knowledge Base" heading.
"""
from __future__ import annotations

import argparse
import json
import posixpath
import re
import sys
from pathlib import Path

import common

INDEX_NAME = "_Index"
#: Folders whose indexes are checked.
INDEX_DIRS = ("Research", "Synthesis", "Questions-and-Answers")
TOPICS_DIR = "Research"
BLOCK_NAME = "unlisted"
BLOCK_HEADING = "## Also in this folder"
SEE_ALSO = "## See Also"
LANDING_FILE = "content/index.md"
LANDING_HEADING = "## Knowledge Base"
SYNTHESIS_DIR = "Synthesis"
SYNTHESIS_BLOCK = "synthesis"
#: The synthesis list goes before the first of these headings the landing page has.
SYNTHESIS_BEFORE = ("## Selected Analyses", LANDING_HEADING)
SYNTHESIS_LEAD = ("What the sources jointly say about one idea: where they agree, where they disagree "
                  "and what stays open.")
LEARNING_PATH_NAME = "Learning Path"
#: Detail lines printed before the human output is cut ("at most a screen").
DETAIL_LINES = 20

# --------------------------------------------------------------------------
# Summary sentences
# --------------------------------------------------------------------------

#: Spans in which a full stop never ends a sentence: inline math, inline code, links.
_PROTECTED_RE = re.compile(
    r"(?<!\\)\$(?:\\.|[^$\\\n])+?\$"
    r"|\x60[^\x60\n]*\x60"
    r"|\[\[[^\]\n]*\]\]"
    r"|\[[^\]\n]*\]\([^)\n]*\)"
)
_SENTENCE_END_RE = re.compile(r"[.!?]+[)\]\"'”’*_]*(?=\s|$)")
_ABBREVIATIONS = frozenset({
    "e.g", "i.e", "al", "vs", "cf", "fig", "figs", "eq", "eqs", "sec", "ch", "no", "pp", "vol",
    "ed", "eds", "dr", "mr", "mrs", "ms", "prof", "st", "approx", "resp", "ca",
})
_LIST_ITEM_RE = re.compile(r"\s*(?:[-*+]|\d+[.)])\s+(.*)")
#: Lines that end the lead paragraph of a callout: display math, quotes, headings, tables, fences.
_BLOCK_START_RE = re.compile(r"\s*(?:\$\$|>|#|\||\x60\x60\x60|~~~)")


def first_sentence(text: str) -> str:
    """The first sentence of text on one line, with inline math, code and links left intact."""
    flat = " ".join(text.split())
    masked = _PROTECTED_RE.sub(lambda m: "X" * len(m.group(0)), flat)
    for m in _SENTENCE_END_RE.finditer(masked):
        if masked[m.start()] == ".":
            word = re.search(r"[A-Za-z.]*$", masked[:m.start()]).group(0).lower()
            if word in _ABBREVIATIONS or (len(word) == 1 and word.isalpha()):
                continue
            if masked[m.end():].lstrip()[:1].islower():
                continue
        return flat[:m.end()]
    return flat


def lead_paragraph(text: str) -> str:
    """The first paragraph of a callout body, or its first list item when it opens with a list."""
    lines: list[str] = []
    for line in text.split("\n"):
        if not line.strip():
            if lines:
                break
            continue
        item = _LIST_ITEM_RE.match(line)
        if item or _BLOCK_START_RE.match(line):
            if not lines and item:
                lines.append(item.group(1))
            break
        lines.append(line)
    return " ".join(lines)


def summary_sentence(note: common.Note) -> str:
    """First sentence of the note's summary callout (the routing abstract for index notes)."""
    callouts = list(common.iter_callouts(note.body))
    for kind in ("summary", "abstract"):
        for callout in callouts:
            if callout.kind == kind:
                return first_sentence(lead_paragraph(callout.body))
    return ""


def note_link(idx: common.LinkIndex, rel: str, alias: str | None = None) -> str:
    """A wikilink to rel that resolves from any note, in Obsidian and on the site.

    The bare note name is used only when no other file shares it; otherwise the
    link carries the full vault path, which both resolvers treat as exact.
    """
    path = Path(rel)
    if path.stem != INDEX_NAME and len(idx.candidates(path.stem)) == 1:
        return common.wikilink(path.stem, alias)
    label = alias or (path.parent.name if path.stem == INDEX_NAME else path.stem)
    return common.wikilink(path.with_suffix("").as_posix(), label)


def _name_key(note: common.Note) -> tuple[str, str]:
    return (note.name.casefold(), note.rel)


# --------------------------------------------------------------------------
# check / fix
# --------------------------------------------------------------------------

class FolderIndex:
    """One _Index.md with the notes and sub-folder indexes it should link to."""

    def __init__(self, note: common.Note, members: list[common.Note], sub_indexes: list[common.Note]):
        self.note = note
        self.members = sorted(members, key=_name_key)
        self.sub_indexes = sorted(sub_indexes, key=lambda n: (Path(n.folder).name.casefold(), n.rel))

    def _linked(self, idx: common.LinkIndex, text: str) -> set[str]:
        body = common.parse_frontmatter(text)[2]
        return {r for link in common.extract_wikilinks(body)
                if link.target and (r := idx.resolve(link.target, self.note.rel))}

    def unlisted(self, idx: common.LinkIndex, hand_written_only: bool = False) -> tuple[list[common.Note], list[common.Note]]:
        """(sub-folder indexes, notes) the index does not link to.

        With hand_written_only the generated block is ignored, which is how fix
        decides what the block must hold.
        """
        text = self.note.text
        if hand_written_only:
            text = common.upsert_generated_block(text, BLOCK_NAME, None)
        linked = self._linked(idx, text)
        return ([n for n in self.sub_indexes if n.rel not in linked],
                [n for n in self.members if n.rel not in linked])


def scan(root: Path) -> tuple[common.LinkIndex, list[FolderIndex], list[str]]:
    """Every folder index under INDEX_DIRS, plus the folders that hold notes but no index."""
    idx = common.LinkIndex(root)
    by_folder: dict[str, list[common.Note]] = {}
    for note in common.iter_notes(root, INDEX_DIRS):
        by_folder.setdefault(note.folder, []).append(note)
    index_of = {folder: n for folder, notes in by_folder.items() for n in notes if n.name == INDEX_NAME}
    children: dict[str, list[common.Note]] = {}
    for folder, index in index_of.items():
        children.setdefault(posixpath.dirname(folder), []).append(index)
    folders = [
        FolderIndex(index_of[folder], [n for n in by_folder[folder] if n.name != INDEX_NAME], children.get(folder, []))
        for folder in sorted(index_of, key=lambda f: index_of[f].rel)
    ]
    return idx, folders, sorted(f for f in by_folder if f not in index_of)


def render_block(idx: common.LinkIndex, entries: list[common.Note]) -> str:
    lines = [BLOCK_HEADING, ""]
    for note in entries:
        sentence = summary_sentence(note)
        link = note_link(idx, note.rel)
        lines.append(f"- {link} — {sentence}" if sentence else f"- {link}")
    return "\n".join(lines)


_PLURALS = {"index": "indexes", "entry": "entries"}


def plural(count: int, noun: str) -> str:
    """'1 note', '2 notes', '0 sub-folder indexes'."""
    if count == 1:
        return f"1 {noun}"
    head, _, last = noun.rpartition(" ")
    return f"{count} {head + ' ' if head else ''}{_PLURALS.get(last, last + 's')}"


def _detail(lines: list[str]) -> list[str]:
    if len(lines) <= DETAIL_LINES:
        return lines
    return lines[:DETAIL_LINES] + [f"... and {len(lines) - DETAIL_LINES} more (use --json for all)"]


def cmd_check(root: Path, as_json: bool) -> int:
    idx, folders, no_index = scan(root)
    unlisted: dict[str, dict[str, list[str]]] = {}
    detail = []
    for folder in folders:
        subs, notes = folder.unlisted(idx)
        if not subs and not notes:
            continue
        unlisted[folder.note.rel] = {"notes": [n.rel for n in notes], "indexes": [n.rel for n in subs]}
        names = [Path(n.folder).name + "/" for n in subs] + [n.name for n in notes]
        detail.append(f"{folder.note.rel}: {', '.join(names)}")
    note_count = sum(len(v["notes"]) for v in unlisted.values())
    index_count = sum(len(v["indexes"]) for v in unlisted.values())
    if as_json:
        print(json.dumps({
            "indexes": len(folders), "unlisted_notes": note_count, "unlisted_indexes": index_count,
            "unlisted": unlisted, "folders_without_index": no_index,
        }, ensure_ascii=False, indent=2))
    else:
        if unlisted:
            print(f"{plural(len(folders), 'index')} checked: {plural(note_count, 'note')} and "
                  f"{plural(index_count, 'sub-folder index')} unlisted in {plural(len(unlisted), 'index')}")
        else:
            print(f"{plural(len(folders), 'index')} checked: nothing unlisted")
        for line in _detail(detail):
            print(line)
        if no_index:
            verb = "holds notes but has" if len(no_index) == 1 else "hold notes but have"
            print(f"{plural(len(no_index), 'folder')} {verb} no _Index.md: " + ", ".join(no_index[:5])
                  + (" ..." if len(no_index) > 5 else ""))
    return 1 if unlisted else 0


def cmd_fix(root: Path, as_json: bool, dry_run: bool) -> int:
    idx, folders, _ = scan(root)
    changed = []
    for folder in folders:
        subs, notes = folder.unlisted(idx, hand_written_only=True)
        entries = subs + notes
        new_text = common.upsert_generated_block(
            folder.note.text, BLOCK_NAME, render_block(idx, entries) if entries else None, before_heading=SEE_ALSO)
        if new_text == folder.note.text:
            continue
        changed.append({"index": folder.note.rel, "entries": [n.rel for n in entries]})
        if not dry_run:
            common.write_if_changed(folder.note.path, new_text)
    total = sum(len(c["entries"]) for c in changed)
    if as_json:
        print(json.dumps({"dry_run": dry_run, "indexes": len(folders), "changed": changed, "entries": total},
                         ensure_ascii=False, indent=2))
    else:
        verb = "would be updated" if dry_run else "updated"
        print(f"{plural(len(changed), 'index')} {verb}, {plural(total, 'entry')} listed")
        for line in _detail([f"{c['index']}: {len(c['entries'])}" for c in changed]):
            print(line)
    return 0


# --------------------------------------------------------------------------
# landing
# --------------------------------------------------------------------------

def topic_folders(root: Path) -> list[str]:
    """Names of the topic folders directly under Research/, in a stable order."""
    base = root / TOPICS_DIR
    if not base.is_dir():
        return []
    names = [p.name for p in base.iterdir()
             if p.is_dir() and p.name not in common.SKIP_DIR_NAMES and not p.name.startswith(".")]
    return sorted(names, key=lambda name: (name.casefold(), name))


def _plain_links(text: str) -> str:
    """Replace wikilinks by their display text: a link copied out of its note may not resolve."""
    def display(match: re.Match) -> str:
        target, heading, _, alias = common.parse_link(match.group(1))
        return alias or heading or target.rstrip("/").rsplit("/", 1)[-1]

    return re.sub(r"!?\[\[([^\[\]\n]+?)\]\]", display, text)


def _cell(text: str) -> str:
    return re.sub(r"(?<!\\)\|", r"\\|", " ".join(text.split()))


def landing_topics(root: Path) -> list[dict]:
    counts: dict[str, int] = {}
    index_notes: dict[str, common.Note] = {}
    for note in common.iter_notes(root, (TOPICS_DIR,)):
        topic = note.top_folder
        if note.rel == f"{TOPICS_DIR}/{topic}/{INDEX_NAME}.md":
            index_notes[topic] = note
        elif not note.is_index and not note.is_generated:
            counts[topic] = counts.get(topic, 0) + 1
    topics = []
    for topic in topic_folders(root):
        index = index_notes.get(topic)
        path_rel = f"{TOPICS_DIR}/{topic}/{LEARNING_PATH_NAME}.md"
        topics.append({
            "topic": topic,
            "index": index.rel if index else None,
            "notes": counts.get(topic, 0),
            "description": _plain_links(summary_sentence(index)) if index else "",
            "learning_path": path_rel if (root / path_rel).is_file() else None,
        })
    return topics


def render_landing_table(topics: list[dict]) -> str:
    def row(cells: list[str]) -> str:
        return "|" + "".join(f" {c} |" if c else " |" for c in cells) + "\n"

    out = "| Domain | Notes | Core Topics | Learning Path |\n|--------|------:|-------------|---------------|\n"
    for t in topics:
        name = _cell(t["topic"])
        domain = f"[[{t['index'][:-3]}\\|{name}]]" if t["index"] else name
        path = f"[[{t['learning_path'][:-3]}\\|Learning path]]" if t["learning_path"] else ""
        out += row([domain, str(t["notes"]), _cell(t["description"]), path])
    return out


def replace_landing_table(text: str, table: str) -> str | None:
    """Swap the table under LANDING_HEADING; None when the heading is missing.

    Only the first table between the heading and the next heading is replaced.
    A section without a table gets one right after the heading.
    """
    lines = text.split("\n")
    start = next((i for i, line in enumerate(lines) if line.rstrip() == LANDING_HEADING), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if re.match(r"#{1,6}\s", lines[i])), len(lines))
    table_lines = table.rstrip("\n").split("\n")
    first = next((i for i in range(start + 1, end) if lines[i].startswith("|")), None)
    if first is None:
        tail = lines[start + 1:]
        spacer = [""] if tail and tail[0].strip() else []
        return "\n".join(lines[:start + 1] + [""] + table_lines + spacer + tail)
    last = first
    while last + 1 < end and lines[last + 1].startswith("|"):
        last += 1
    return "\n".join(lines[:first] + table_lines + lines[last + 1:])


def landing_syntheses(root: Path) -> list[dict]:
    """The synthesis notes, by concept name, for the landing page's list."""
    items = []
    for note in common.iter_notes(root, (SYNTHESIS_DIR,)):
        if note.is_index or note.is_generated:
            continue
        items.append({"path": note.rel, "label": re.sub(r"\s+-\s+Synthesis$", "", note.title),
                      "summary": summary_sentence(note)})
    return sorted(items, key=lambda item: item["label"].lower())


def render_landing_syntheses(items: list[dict]) -> str | None:
    """The generated Synthesis section, or None when there is nothing to list."""
    if not items:
        return None
    lines = ["## Synthesis", "", SYNTHESIS_LEAD, ""]
    for item in items:
        link = common.wikilink(item["path"][:-3], item["label"])
        lines.append(f"- {link}" + (f" — {item['summary']}" if item["summary"] else ""))
    return "\n".join(lines)


def cmd_landing(root: Path, as_json: bool, dry_run: bool) -> int:
    path = root / LANDING_FILE
    if not path.is_file():
        print(f"indexes.py: {LANDING_FILE} not found under {root}", file=sys.stderr)
        return 2
    text = path.read_text(encoding="utf-8")
    topics = landing_topics(root)
    table = render_landing_table(topics)
    new_text = replace_landing_table(text, table)
    if new_text is None:
        print(f"indexes.py: no '{LANDING_HEADING}' heading in {LANDING_FILE}", file=sys.stderr)
        return 2
    syntheses = landing_syntheses(root)
    before = next((h for h in SYNTHESIS_BEFORE if re.search(rf"^{re.escape(h)}[ \t]*$", new_text, re.M)), None)
    new_text = common.upsert_generated_block(new_text, SYNTHESIS_BLOCK, render_landing_syntheses(syntheses), before)
    changed = new_text != text
    if changed and not dry_run:
        common.write_if_changed(path, new_text)
    if as_json:
        print(json.dumps({"dry_run": dry_run, "changed": changed, "topics": topics, "table": table,
                          "syntheses": syntheses},
                         ensure_ascii=False, indent=2))
    else:
        state = "unchanged" if not changed else ("would be updated" if dry_run else "updated")
        print(f"Knowledge Base table: {plural(len(topics), 'topic')}, {LANDING_FILE} {state}")
        if syntheses:
            print(f"Synthesis list: {plural(len(syntheses), 'note')}")
        if dry_run:
            print(table, end="")
    return 0


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    shared = argparse.ArgumentParser(add_help=False)
    shared.add_argument("--root", type=Path, default=argparse.SUPPRESS,
                        help="vault root (default: the vault this script lives in)")
    shared.add_argument("--json", action="store_true", default=argparse.SUPPRESS, help="machine-readable output")
    parser = argparse.ArgumentParser(
        description="Keep every note listed in its folder index and rebuild the site landing table.",
        parents=[shared])
    sub = parser.add_subparsers(dest="command", required=True, metavar="{check,fix,landing}")
    sub.add_parser("check", parents=[shared],
                   help="report notes and sub-folder indexes an _Index.md does not link to (exit 1 when any)")
    fix = sub.add_parser("fix", parents=[shared],
                         help="list unlisted notes in the generated 'Also in this folder' block of each index")
    fix.add_argument("--dry-run", action="store_true", help="report what would change without writing")
    landing = sub.add_parser("landing", parents=[shared],
                             help=f"regenerate the Knowledge Base table in {LANDING_FILE}")
    landing.add_argument("--dry-run", action="store_true", help="print the table without writing")
    return parser


def resolve_root(args: argparse.Namespace, prog: str) -> Path | None:
    """The vault root from --root or the surrounding vault; None (after a message) when unusable."""
    root = Path(args.root).resolve() if getattr(args, "root", None) else common.vault_root()
    if not root.is_dir():
        print(f"{prog}: {root} is not a directory", file=sys.stderr)
        return None
    return root


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = resolve_root(args, "indexes.py")
    if root is None:
        return 2
    as_json = getattr(args, "json", False)
    if args.command == "check":
        return cmd_check(root, as_json)
    if args.command == "fix":
        return cmd_fix(root, as_json, args.dry_run)
    return cmd_landing(root, as_json, args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
