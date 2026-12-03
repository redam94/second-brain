#!/usr/bin/env python3
"""Build spaced-repetition decks from the vault's theorem and definition callouts.

    cards.py build [--dry-run] [--topic NAME] [--anki FILE] [--json]

One deck per topic folder, written to Flashcards/<Topic>.md in the format of the
Obsidian Spaced Repetition community plugin (st3v3nmw/obsidian-spaced-repetition),
checked against its documentation and parser at v1.15:

- A deck is a note tagged "#flashcards/<deck>"; the tag sits in the frontmatter.
- A card is a multi-line basic card: the front, a line holding only "?", the back.
  A blank line ends the card, so the back is written as a block quote: blank lines
  of the callout become ">" lines and the card stays in one piece.
- The plugin stores its schedule in an "<!--SR:...-->" comment after the card: on
  the next line, on the card's last line, or in a "> [!sr|card-metadata]" callout,
  depending on its settings. A rebuild carries that over verbatim, keyed by the
  note and block ID the card links to, and drops cards whose callout is gone.
- Any line holding "::" outside inline code is read by the plugin as a single-line
  card, which would cut the card in two. Callouts with such a line are skipped and
  counted, never rewritten.

The decks assume the plugin's default separators ("::", ":::", "?", "??") and no
end-of-card marker. Decks are generated files: change the callout and rebuild.

Exit codes: 0 on success, 2 on a usage error.
"""
from __future__ import annotations

import argparse
import dataclasses
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

import common

#: Callout kinds that become cards, and how the front asks for each.
PROMPTS = {"theorem": "State the theorem", "definition": "Give the definition"}
DECK_DIR = "Flashcards"
#: The plugin's default flashcard tag; a deck is "#flashcards/<topic-slug>".
DECK_TAG = "flashcards"
#: Start of the comment in which the plugin stores a card's schedule.
SR_COMMENT = "<!--SR:"
#: The plugin's default single-line separators, longest first as it checks them.
INLINE_SEPARATORS = (":::", "::")
SKIP_REASONS = ("no_block_id", "no_title", "unsafe", "empty")


@dataclasses.dataclass(frozen=True)
class Card:
    topic: str
    note_rel: str
    note_name: str
    kind: str
    title: str
    body: tuple[str, ...]
    block_id: str
    link: str  # wikilink target that resolves to the note from the deck

    @property
    def key(self) -> tuple[str, str]:
        return (self.note_rel, self.block_id)

    @property
    def front(self) -> str:
        # "Give the definition: Definition: X" reads badly: drop a bare leading kind word.
        title = re.sub(rf"^{self.kind}\s*[:–—-]\s+", "", self.title, flags=re.I) or self.title
        return f"{PROMPTS[self.kind]}: {title} (from {common.wikilink(self.link, self.note_name)})"

    @property
    def block_link(self) -> str:
        return f"[[{self.link}#^{self.block_id}]]"

    def lines(self) -> list[str]:
        quoted = [f"> {line}" if line else ">" for line in self.body]
        return [self.front, "?", *quoted, ">", f"> {self.block_link}"]


@dataclasses.dataclass(frozen=True)
class Schedule:
    """Scheduling text the plugin wrote on a card, kept exactly as found."""
    inline: str  # comment on the card's last line, "" when it sits on its own lines
    after: tuple[str, ...]  # lines following the card's last line


def topic_folders(root: Path) -> list[str]:
    base = root / "Research"
    if not base.is_dir():
        return []
    return sorted(p.name for p in base.iterdir()
                  if p.is_dir() and p.name not in common.SKIP_DIR_NAMES and not p.name.startswith("."))


def deck_rel(topic: str) -> str:
    return f"{DECK_DIR}/{topic}.md"


def has_inline_marker(line: str, marker: str) -> bool:
    """The plugin's own test: the first marker counts unless backticks enclose it."""
    at = line.find(marker)
    if at == -1:
        return False
    before = line[:at].count("`")
    after = line[at + len(marker):].count("`")
    return not (before % 2 == 1 and after % 2 == 1)


def is_unsafe(lines: list[str]) -> bool:
    """True when the plugin would split the card or misread part of it as a schedule."""
    return any(SR_COMMENT in line or any(has_inline_marker(line, m) for m in INLINE_SEPARATORS)
               for line in lines)


def link_target(note: common.Note, index: common.LinkIndex, from_rel: str) -> str:
    """Shortest link to the note that resolves to it and nothing else."""
    if index.resolve(note.name, from_rel) == note.rel and not index.is_ambiguous(note.name, from_rel):
        return note.name
    return note.rel[:-len(".md")]


def collect(root: Path, index: common.LinkIndex, topics: list[str]) -> tuple[dict[str, list[Card]], dict[str, int]]:
    """Cards per topic, in note and line order, and the callouts left out by reason."""
    cards: dict[str, list[Card]] = {t: [] for t in topics}
    skipped = Counter({"callouts": 0, **dict.fromkeys(SKIP_REASONS, 0)})
    for note in common.iter_notes(root, ("Research",)):
        topic = note.top_folder
        if topic not in cards or Path(note.rel).parts[1] != topic:
            continue
        link = None
        seen: set[str] = set()
        for callout in common.iter_callouts(note.body):
            if callout.kind not in PROMPTS:
                continue
            reasons = []
            if not callout.block_id:
                reasons.append("no_block_id")
            if not callout.title:
                reasons.append("no_title")
            body = [line.rstrip() for line in callout.body.split("\n")]
            while body and not body[-1]:
                body.pop()
            while body and not body[0]:
                body.pop(0)
            if not reasons and not body:
                reasons.append("empty")
            if not reasons:
                link = link or link_target(note, index, deck_rel(topic))
                card = Card(topic, note.rel, note.name, callout.kind, callout.title, tuple(body),
                            callout.block_id, link)
                # A repeated block ID cannot be told apart by its link, so only the first is kept.
                if is_unsafe(card.lines()) or card.block_id in seen:
                    reasons.append("unsafe")
            if reasons:
                skipped["callouts"] += 1
                skipped.update(reasons)
                continue
            seen.add(card.block_id)
            cards[topic].append(card)
    return cards, dict(skipped)


def read_existing(text: str, index: common.LinkIndex, from_rel: str) -> dict[tuple[str, str], Schedule | None]:
    """Cards already in a deck, keyed by (note path, block ID), with any schedule the plugin wrote."""
    body = common.parse_frontmatter(text)[2]
    found: dict[tuple[str, str], Schedule | None] = {}
    segment: list[str] = []
    for line in [*body.split("\n"), ""]:
        if line.strip():
            segment.append(line)
            continue
        if "?" in (l.strip() for l in segment):
            links = [l for l in common.extract_wikilinks("\n".join(segment)) if l.block]
            if links:
                last = links[-1]
                key = (index.resolve(last.target, from_rel) or last.target, last.block)
                link_line = segment[last.line - 1]
                at = link_line.find(SR_COMMENT)
                inline = link_line[at:].rstrip() if at >= 0 else ""
                after = tuple(segment[last.line:])
                if not any(SR_COMMENT in l for l in after):
                    after = ()
                found[key] = Schedule(inline, after) if inline or after else None
        segment = []
    return found


def render_deck(topic: str, cards: list[Card], schedules: dict[tuple[str, str], Schedule | None]) -> str:
    front = [
        *common.dump_field("title", f"Flashcards - {topic}"),
        *common.dump_field("tags", [f"{DECK_TAG}/{common.slugify(topic)}", "source/generated"]),
        *common.dump_field("generated", True),
    ]
    blocks = [
        f"# {topic} flashcards",
        f"Generated by `scripts/vault/cards.py build` from the theorem and definition callouts under "
        f"`Research/{topic}/`. Do not edit a card here: change the callout in its note and rebuild. "
        "Review the deck with the Spaced Repetition plugin, which keeps its schedule in a comment under each card.",
    ]
    for card in cards:
        lines = card.lines()
        schedule = schedules.get(card.key)
        if schedule:
            if schedule.inline:
                lines[-1] += " " + schedule.inline
            lines.extend(schedule.after)
        blocks.append("\n".join(lines))
    return "---\n" + "\n".join(front) + "\n---\n\n" + "\n\n".join(blocks) + "\n"


def anki_field(text: str) -> str:
    """Markdown with LaTeX to one HTML line with MathJax delimiters, as Anki expects."""
    out = html.escape(text.replace("\t", " "), quote=False).replace("\n", "<br>")
    out = re.sub(r"\$\$(.+?)\$\$", lambda m: "\\[" + m.group(1) + "\\]", out)
    return re.sub(r"(?<![\\$])\$([^$]+?)(?<!\\)\$", lambda m: "\\(" + m.group(1) + "\\)", out)


def render_anki(cards: list[Card]) -> str:
    fronts = [f"{PROMPTS[c.kind]}: {c.title} (from {c.note_name})" for c in cards]
    repeated = {f for f, n in Counter(fronts).items() if n > 1}
    rows = ["#separator:tab", "#html:true", "#columns:Front\tBack\tDeck", "#deck column:3"]
    for card, front in zip(cards, fronts):
        # Anki tells notes apart by their first field, so a repeated front gets its block ID.
        if front in repeated:
            front += f" [^{card.block_id}]"
        back = "\n".join(card.body) + f"\n\nSource: {card.note_name} ^{card.block_id}"
        rows.append("\t".join([anki_field(front), anki_field(back), anki_field(card.topic)]))
    return "\n".join(rows) + "\n"


def plural(count: int, noun: str) -> str:
    return f"{count} {noun}" if count == 1 else f"{count} {noun}s"


def cmd_build(args: argparse.Namespace, root: Path) -> int:
    topics = topic_folders(root)
    if args.topic is not None:
        if args.topic not in topics:
            print(f"cards.py: unknown topic {args.topic!r}; topics: {', '.join(topics) or 'none'}", file=sys.stderr)
            return 2
        topics = [args.topic]
    index = common.LinkIndex(root)
    cards, skipped = collect(root, index, topics)
    decks = []
    for topic in topics:
        rel = deck_rel(topic)
        path = root / rel
        existing = read_existing(path.read_text(encoding="utf-8"), index, rel) if path.exists() else {}
        if not cards[topic] and not path.exists():
            continue
        keys = {c.key for c in cards[topic]}
        text = render_deck(topic, cards[topic], existing)
        changed = not path.exists() or path.read_text(encoding="utf-8") != text
        if changed and not args.dry_run:
            common.write_if_changed(path, text)
        gone = [k for k in existing if k not in keys]
        decks.append({
            "topic": topic,
            "path": rel,
            "cards": len(keys),
            "new": sum(1 for k in keys if k not in existing),
            "kept_schedules": sum(1 for k in keys if existing.get(k)),
            "dropped": len(gone),
            "dropped_scheduled": sum(1 for k in gone if existing[k]),
            "changed": changed,
        })
    built = [c for topic in topics for c in cards[topic]]
    if args.anki and not args.dry_run:
        common.write_if_changed(Path(args.anki), render_anki(built))

    if args.json:
        print(json.dumps({"cards": len(built), "decks": decks, "skipped": skipped, "dry_run": args.dry_run,
                          "anki": args.anki if args.anki and not args.dry_run else None},
                         ensure_ascii=False, indent=2))
        return 0
    note = " (dry run: nothing written)" if args.dry_run else ""
    print(f"{plural(len(built), 'card')} in {plural(len(decks), 'deck')}{note}; "
          f"{plural(skipped['callouts'], 'callout')} skipped (no block ID {skipped['no_block_id']}, "
          f"no title {skipped['no_title']}, unsafe content {skipped['unsafe']}, empty body {skipped['empty']})")
    for deck in decks:
        state = "unchanged" if not deck["changed"] else ("would write" if args.dry_run else "written")
        print(f"{deck['cards']:>6}  {deck['path']}  [{state}: {deck['new']} new, "
              f"{plural(deck['kept_schedules'], 'schedule')} kept, "
              f"{deck['dropped']} dropped ({deck['dropped_scheduled']} with a schedule)]")
    if args.anki and not args.dry_run:
        print(f"Anki import file: {args.anki}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    shared = argparse.ArgumentParser(add_help=False)
    shared.add_argument("--root", type=Path, default=argparse.SUPPRESS,
                        help="vault root (default: found from the cwd)")
    parser = argparse.ArgumentParser(parents=[shared],
                                     description="Build flashcard decks from theorem and definition callouts.")
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build", parents=[shared], help="write Flashcards/<Topic>.md for every topic folder")
    build.add_argument("--dry-run", action="store_true", help="report what would be written without writing")
    build.add_argument("--topic", metavar="NAME", help="only the deck of this topic folder")
    build.add_argument("--anki", metavar="FILE", help="also write a tab-separated file Anki can import")
    build.add_argument("--json", action="store_true", help="machine-readable output")
    build.set_defaults(run=cmd_build)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = getattr(args, "root", None)
    return args.run(args, root.resolve() if root else common.vault_root())


if __name__ == "__main__":
    sys.exit(main())
