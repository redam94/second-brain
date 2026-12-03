#!/usr/bin/env python3
"""Generate an ordered learning path per topic from the notes' depends_on links.

    learning_paths.py build [--dry-run] [--topic NAME]

Writes Research/<Topic>/Learning Path.md: the topic's notes in numbered stages,
where a note's stage is one more than the deepest of its in-topic prerequisites,
so every note comes after what it depends on. The note is generated: rerun this
script instead of editing it.
"""
from __future__ import annotations

import argparse
import collections
import dataclasses
import json
import posixpath
import sys
from pathlib import Path

import common
import indexes

PATH_NAME = indexes.LEARNING_PATH_NAME
PATH_TAG = "type/learning-path"
GENERATED_TAG = "source/generated"


@dataclasses.dataclass
class TopicPath:
    topic: str
    rel: str                      # vault-relative path of the learning path note
    notes: int
    stages: int
    cycles: list[list[str]]       # each loop as note paths, first note repeated at the end
    outside: int                  # prerequisites that live outside the topic
    unresolved: int               # depends_on targets that match no file
    changed: bool
    text: str


def is_listable(note: common.Note) -> bool:
    """Index, generated and learning-path notes never appear in a path."""
    return not (note.is_index or note.is_generated or PATH_TAG in note.tags)


def break_cycles(order: list[str], prerequisites: dict[str, list[str]]) -> tuple[dict[str, list[str]], list[list[str]], list[str]]:
    """Drop the links that close a loop.

    A depth-first walk visits notes in the given order and each note's
    prerequisites in their given order; a link back to a note still on the walk
    closes a loop and is dropped. Returns (kept links, loops, notes in an order
    where prerequisites come first). The same input always drops the same links.
    """
    visiting, done = 1, 2
    state: dict[str, int] = {}
    kept: dict[str, list[str]] = {n: [] for n in order}
    cycles: list[list[str]] = []
    finished: list[str] = []
    for start in order:
        if start in state:
            continue
        state[start] = visiting
        path = [start]
        stack = [iter(prerequisites[start])]
        while stack:
            node = path[-1]
            for nxt in stack[-1]:
                if state.get(nxt) == visiting:
                    cycles.append(path[path.index(nxt):] + [nxt])
                    continue
                kept[node].append(nxt)
                if nxt not in state:
                    state[nxt] = visiting
                    path.append(nxt)
                    stack.append(iter(prerequisites[nxt]))
                    break
            else:
                state[node] = done
                finished.append(node)
                path.pop()
                stack.pop()
    return kept, cycles, finished


def _group_title(topic: str, folder: str) -> str:
    sub = posixpath.relpath(folder, f"{indexes.TOPICS_DIR}/{topic}")
    return topic if sub == "." else sub.replace("/", " / ")


def plan_topic(idx: common.LinkIndex, topic: str, notes: dict[str, common.Note]) -> TopicPath | None:
    """Work out one topic's learning path; None when the topic has no notes to list."""
    prefix = f"{indexes.TOPICS_DIR}/{topic}/"
    members = {rel: n for rel, n in notes.items() if rel.startswith(prefix) and is_listable(n)}
    if not members:
        return None

    prerequisites: dict[str, list[str]] = {}
    outside: dict[str, set[str]] = {}
    unresolved = 0
    for rel, note in members.items():
        inside = set()
        for target in common.as_link_targets(note.fm.get("depends_on")):
            resolved = idx.resolve(target, rel)
            if resolved is None:
                unresolved += 1
            elif resolved in members:
                inside.add(resolved)
            elif resolved in notes and is_listable(notes[resolved]):
                outside.setdefault(resolved, set()).add(rel)
        prerequisites[rel] = sorted(inside)

    kept, cycles, finished = break_cycles(sorted(members), prerequisites)
    stage: dict[str, int] = {}
    for rel in finished:
        stage[rel] = 1 + max((stage[p] for p in kept[rel]), default=0)
    stage_count = max(stage.values())

    def link(rel: str) -> str:
        return indexes.note_link(idx, rel)

    index_rel = f"{prefix}{indexes.INDEX_NAME}.md"
    topic_ref = indexes.note_link(idx, index_rel, topic) if index_rel in notes else topic
    body = [
        f"# {topic} - Learning Path", "",
        "> [!summary]",
        f"> A reading order for the {indexes.plural(len(members), 'note')} of {topic_ref}, in "
        f"{indexes.plural(stage_count, 'stage')}. Each note comes after the notes it depends on, "
        "so finish a stage before starting the next.",
    ]
    if outside:
        body += ["", "## Before you start", "",
                 "Notes outside this topic that notes here depend on, most needed first.", ""]
        for rel in sorted(outside, key=lambda r: (-len(outside[r]), notes[r].name.casefold(), r)):
            body.append(f"- {link(rel)} ({notes[rel].top_folder}) — needed by {indexes.plural(len(outside[rel]), 'note')}")
    for number in range(1, stage_count + 1):
        body += ["", f"## Stage {number}"]
        groups: dict[str, list[common.Note]] = {}
        for rel, n in members.items():
            if stage[rel] == number:
                groups.setdefault(n.folder, []).append(n)
        root_folder = prefix.rstrip("/")
        for folder in sorted(groups, key=lambda f: (f != root_folder, f.casefold(), f)):
            body += ["", f"### {_group_title(topic, folder)}", ""]
            for n in sorted(groups[folder], key=lambda n: (n.name.casefold(), n.rel)):
                sentence = indexes.summary_sentence(n)
                body.append(f"- {link(n.rel)} — {sentence}" if sentence else f"- {link(n.rel)}")
    if cycles:
        body += ["", "## Cycles", "",
                 'Each line is a loop of prerequisites, read as "depends on" from left to right. '
                 "The last link of each loop was ignored when ordering.", ""]
        body += ["- " + " → ".join(link(rel) for rel in loop) for loop in cycles]

    tags = [PATH_TAG, GENERATED_TAG]
    topic_tags = collections.Counter(t for n in members.values() for t in n.tags if t.startswith("topic/"))
    if topic_tags:
        tags.append(min(topic_tags.items(), key=lambda kv: (-kv[1], kv[0]))[0])

    def render(date: str) -> str:
        front = [*common.dump_field("title", f"{topic} - Learning Path"), *common.dump_field("tags", tags),
                 *common.dump_field("generated", True), *common.dump_field("date_updated", date)]
        return "---\n" + "\n".join(front) + "\n---\n\n" + "\n".join(body) + "\n"

    rel = f"{prefix}{PATH_NAME}.md"
    existing = notes.get(rel)
    # date_updated moves only when something else in the note does.
    if existing is not None and render(str(existing.fm.get("date_updated") or "")) == existing.text:
        text, changed = existing.text, False
    else:
        text, changed = render(common.today()), True
    return TopicPath(topic=topic, rel=rel, notes=len(members), stages=stage_count, cycles=cycles,
                     outside=len(outside), unresolved=unresolved, changed=changed, text=text)


def cmd_build(root: Path, as_json: bool, dry_run: bool, only: str | None) -> int:
    topics = indexes.topic_folders(root)
    if only is not None:
        if only not in topics:
            print(f"learning_paths.py: no topic folder named {only!r} under {indexes.TOPICS_DIR}/", file=sys.stderr)
            return 1
        topics = [only]
    idx = common.LinkIndex(root)
    notes = {n.rel: n for n in common.iter_notes(root)}
    plans: list[TopicPath] = []
    refused: list[str] = []
    for topic in topics:
        plan = plan_topic(idx, topic, notes)
        if plan is None:
            continue
        existing = notes.get(plan.rel)
        if existing is not None and not (existing.fm.get("generated") is True and PATH_TAG in existing.tags):
            print(f"learning_paths.py: {plan.rel} is not a generated note; left untouched", file=sys.stderr)
            refused.append(plan.rel)
            continue
        plans.append(plan)
        if plan.changed and not dry_run:
            common.write_if_changed(root / plan.rel, plan.text)

    written = sum(p.changed for p in plans)
    if as_json:
        print(json.dumps({
            "dry_run": dry_run,
            "topics": [{"topic": p.topic, "path": p.rel, "notes": p.notes, "stages": p.stages, "cycles": p.cycles,
                        "outside": p.outside, "unresolved": p.unresolved, "changed": p.changed} for p in plans],
            "refused": refused,
        }, ensure_ascii=False, indent=2))
    else:
        verb = "would be written" if dry_run else "written"
        print(f"{indexes.plural(len(plans), 'topic')}: {written} {verb}, {len(plans) - written} unchanged")
        for p in plans:
            print(f"{p.topic}: {indexes.plural(p.notes, 'note')}, {indexes.plural(p.stages, 'stage')}, "
                  f"{indexes.plural(len(p.cycles), 'cycle')}, {indexes.plural(p.outside, 'outside prerequisite')} "
                  f"({verb if p.changed else 'unchanged'})")
    return 1 if refused else 0


def build_parser() -> argparse.ArgumentParser:
    shared = argparse.ArgumentParser(add_help=False)
    shared.add_argument("--root", type=Path, default=argparse.SUPPRESS,
                        help="vault root (default: the vault this script lives in)")
    shared.add_argument("--json", action="store_true", default=argparse.SUPPRESS, help="machine-readable output")
    parser = argparse.ArgumentParser(
        description="Generate an ordered learning path per topic from the notes' depends_on links.",
        parents=[shared])
    sub = parser.add_subparsers(dest="command", required=True, metavar="{build}")
    build = sub.add_parser("build", parents=[shared],
                           help=f"write {indexes.TOPICS_DIR}/<Topic>/{PATH_NAME}.md for each topic folder")
    build.add_argument("--dry-run", action="store_true", help="report what would be written without writing")
    build.add_argument("--topic", metavar="NAME", help="build only this topic folder")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = indexes.resolve_root(args, "learning_paths.py")
    if root is None:
        return 2
    return cmd_build(root, getattr(args, "json", False), args.dry_run, args.topic)


if __name__ == "__main__":
    sys.exit(main())
