#!/usr/bin/env python3
"""Review queue, review marks and maturity statistics for the vault.

    review.py queue [-n N] [--topic NAME] [--json]
    review.py mark NOTE... [--status reviewed|evergreen] [--dry-run] [--json]
    review.py stats [--json]

The queue lists the notes the owner should read next: notes whose status is
"ingested" or "grounded", never-reviewed notes first, then the oldest
"last_reviewed". A note is held back until its unreviewed prerequisites in the
same topic have been offered, and ties go to the note more notes depend on.

"mark" records a review: it sets "status" and "last_reviewed" (today) and
appends one "review" entry to the log. It refuses disputed and superseded
notes, and when it refuses or cannot find any note it changes nothing.

Exit codes: 0 on success (an empty queue is clean), 1 when "mark" refuses or
cannot find a note, 2 on a usage error. "stats" always exits 0: it reports.
"""
from __future__ import annotations

import argparse
import heapq
import json
import sys
from pathlib import Path

import common

#: Folders whose notes are reviewed. Notes/ is the owner's own writing.
REVIEW_DIRS = ("Research", "Synthesis", "Questions-and-Answers")
#: Statuses still waiting for the owner's review.
QUEUE_STATUSES = ("ingested", "grounded")
#: Statuses "mark" can set.
MARK_STATUSES = ("reviewed", "evergreen")
#: Statuses "mark" refuses: the dispute or replacement has to be settled first.
REFUSED_STATUSES = ("disputed", "superseded")


def review_notes(root: Path) -> list[common.Note]:
    """Every note that takes part in review: no index notes, no generated notes."""
    return [n for n in common.iter_notes(root, REVIEW_DIRS) if not n.is_index and not n.is_generated]


def last_reviewed(note: common.Note) -> str | None:
    value = note.fm.get("last_reviewed")
    return str(value) if value else None


def dependency_graph(notes: list[common.Note], index: common.LinkIndex) -> tuple[dict, dict]:
    """Return (prerequisites, dependents), each mapping a note path to a set of note paths.

    Both come from depends_on, the field the schema defines as "read these first".
    """
    known = {n.rel for n in notes}
    prerequisites: dict[str, set[str]] = {rel: set() for rel in known}
    dependents: dict[str, set[str]] = {rel: set() for rel in known}
    for n in notes:
        for target in common.as_link_targets(n.fm.get("depends_on")):
            rel = index.resolve(target, n.rel)
            if rel in known and rel != n.rel:
                prerequisites[n.rel].add(rel)
                dependents[rel].add(n.rel)
    return prerequisites, dependents


def cycle_groups(graph: dict[str, set[str]]) -> dict[str, int]:
    """Map each node to its strongly connected component (Kosaraju, without recursion).

    Notes that depend on each other in a circle share a component, so the queue
    can ignore the circle and still respect every other prerequisite.
    """
    finished: list[str] = []
    visited: set[str] = set()
    for start in sorted(graph):
        if start in visited:
            continue
        visited.add(start)
        stack = [(start, iter(sorted(graph[start])))]
        while stack:
            node, successors = stack[-1]
            nxt = next((s for s in successors if s not in visited), None)
            if nxt is None:
                finished.append(node)
                stack.pop()
            else:
                visited.add(nxt)
                stack.append((nxt, iter(sorted(graph[nxt]))))
    reverse: dict[str, set[str]] = {node: set() for node in graph}
    for node, successors in graph.items():
        for s in successors:
            reverse[s].add(node)
    group: dict[str, int] = {}
    for start in reversed(finished):
        if start in group:
            continue
        group[start] = len(group)
        todo = [start]
        while todo:
            for s in reverse[todo.pop()]:
                if s not in group:
                    group[s] = group[start]
                    todo.append(s)
    return group


def build_queue(notes: list[common.Note], index: common.LinkIndex, topic: str | None = None) -> list[dict]:
    """The full review order for the given notes (optionally one topic)."""
    prerequisites, dependents = dependency_graph(notes, index)
    waiting = {n.rel: n for n in notes
               if n.status in QUEUE_STATUSES and (topic is None or n.top_folder == topic)}

    def priority(rel: str) -> tuple:
        reviewed = last_reviewed(waiting[rel])
        return (1 if reviewed else 0, reviewed or "", -len(dependents[rel]), rel)

    # A note waits for its prerequisites that are themselves waiting, in the same topic.
    blockers = {rel: {p for p in prerequisites[rel]
                      if p in waiting and waiting[p].top_folder == waiting[rel].top_folder}
                for rel in waiting}
    # Notes in a dependency circle cannot wait for each other: drop the links inside a circle.
    group = cycle_groups(blockers)
    blockers = {rel: {p for p in wanted if group[p] != group[rel]} for rel, wanted in blockers.items()}
    unlocks: dict[str, list[str]] = {rel: [] for rel in waiting}
    for rel, wanted in blockers.items():
        for p in wanted:
            unlocks[p].append(rel)
    pending = {rel: len(wanted) for rel, wanted in blockers.items()}
    heap = [priority(rel) for rel, count in pending.items() if count == 0]
    heapq.heapify(heap)
    order: list[str] = []
    while heap:
        rel = heapq.heappop(heap)[-1]
        order.append(rel)
        for child in unlocks[rel]:
            pending[child] -= 1
            if pending[child] == 0:
                heapq.heappush(heap, priority(child))
    return [{
        "rank": rank,
        "path": rel,
        "title": waiting[rel].title,
        "topic": waiting[rel].top_folder,
        "status": waiting[rel].status,
        "last_reviewed": last_reviewed(waiting[rel]),
        "dependents": len(dependents[rel]),
    } for rank, rel in enumerate(order, 1)]


def plural(count: int, noun: str = "note") -> str:
    return f"{count} {noun}" if count == 1 else f"{count} {noun}s"


def cmd_queue(args: argparse.Namespace, root: Path) -> int:
    notes = review_notes(root)
    topics = sorted({n.top_folder for n in notes})
    if args.topic is not None and args.topic not in topics:
        print(f"review.py: unknown topic {args.topic!r}; topics: {', '.join(topics) or 'none'}", file=sys.stderr)
        return 2
    queue = build_queue(notes, common.LinkIndex(root), args.topic)
    shown = queue[:max(args.limit, 0)]
    if args.json:
        print(json.dumps({"waiting": len(queue), "queue": shown}, ensure_ascii=False, indent=2))
        return 0
    scope = f" in {args.topic}" if args.topic else ""
    print(f"{plural(len(queue))} waiting for review{scope}; showing {len(shown)}")
    for entry in shown:
        seen = f"last reviewed {entry['last_reviewed']}" if entry["last_reviewed"] else "never reviewed"
        print(f"{entry['rank']:>3}. {entry['title']}  [{entry['status']}, {seen}, "
              f"prerequisite of {plural(entry['dependents'])}]")
        print(f"     {entry['path']}")
    return 0


def resolve_note(arg: str, root: Path, index: common.LinkIndex) -> str | None:
    """Accept a file path (absolute, relative to the cwd or to the vault) or a note name."""
    for candidate in (Path(arg), root / arg):
        if candidate.is_file() and candidate.suffix == ".md":
            try:
                return candidate.resolve().relative_to(root.resolve()).as_posix()
            except ValueError:
                continue
    rel = index.resolve(arg)
    return rel if rel and rel.endswith(".md") else None


def cmd_mark(args: argparse.Namespace, root: Path) -> int:
    index = common.LinkIndex(root)
    today = common.today()
    plans: list[dict] = []
    refused: list[dict] = []
    seen: set[str] = set()
    for arg in args.notes:
        rel = resolve_note(arg, root, index)
        if rel is None:
            refused.append({"path": arg, "reason": "note not found"})
            continue
        if rel in seen:
            continue
        seen.add(rel)
        note = common.read_note(rel, root)
        if note.fm_error:
            refused.append({"path": rel, "reason": f"frontmatter cannot be edited ({note.fm_error})"})
            continue
        if note.status in REFUSED_STATUSES:
            refused.append({"path": rel, "reason": f"status is {note.status}; settle that first"})
            continue
        # Never lower a note: an evergreen note stays evergreen and only gets the new date.
        target = "evergreen" if note.status == "evergreen" else args.status
        text = note.text
        try:
            if note.fm.get("status") != target:
                text = common.set_frontmatter_field(text, "status", target)
            if last_reviewed(note) != today:
                text = common.set_frontmatter_field(text, "last_reviewed", today)
        except ValueError as exc:
            refused.append({"path": rel, "reason": str(exc)})
            continue
        plans.append({"path": rel, "title": note.title, "from": note.status, "to": target,
                      "last_reviewed": today, "changed": text != note.text, "text": text})

    changed = [p for p in plans if p["changed"]]
    if not refused and not args.dry_run and changed:
        for plan in changed:
            (root / plan["path"]).write_text(plan["text"], encoding="utf-8")
        title = (f"Marked {args.status}: {changed[0]['title']}" if len(changed) == 1
                 else f"Marked {args.status}: {len(changed)} notes")
        common.append_log(root, "review", title,
                          [f"{p['path']} ({p['from']} -> {p['to']})" for p in changed])

    for plan in plans:
        del plan["text"]
    if args.json:
        print(json.dumps({"marked": [] if refused else plans, "refused": refused, "dry_run": args.dry_run},
                         ensure_ascii=False, indent=2))
        return 1 if refused else 0
    if refused:
        print(f"refused: {plural(len(refused))} cannot be marked; nothing was changed")
        for item in refused:
            print(f"  {item['path']}: {item['reason']}")
        return 1
    prefix = "dry run: would mark" if args.dry_run else "marked"
    print(f"{prefix} {plural(len(changed))} {args.status} (last_reviewed {today})"
          + (f"; {plural(len(plans) - len(changed))} already marked today" if len(changed) < len(plans) else ""))
    for plan in plans:
        state = f"{plan['from']} -> {plan['to']}" if plan["changed"] else "already marked today"
        print(f"  {plan['path']} ({state})")
    return 0


def collect_stats(notes: list[common.Note]) -> dict:
    extra = sorted({n.status for n in notes} - set(common.STATUSES))
    columns = [*common.STATUSES, *extra]
    topics: dict[str, dict[str, int]] = {}
    for n in notes:
        row = topics.setdefault(n.top_folder, dict.fromkeys(columns, 0))
        row[n.status] += 1
    disputes = [{"path": n.rel, "title": n.title, "disputed_by": common.as_link_targets(n.fm.get("disputed_by"))}
                for n in notes if n.status == "disputed"]
    return {
        "notes": len(notes),
        "total": {c: sum(row[c] for row in topics.values()) for c in columns},
        "topics": dict(sorted(topics.items())),
        "disputes": sorted(disputes, key=lambda d: d["path"]),
    }


def cmd_stats(args: argparse.Namespace, root: Path) -> int:
    data = collect_stats(review_notes(root))
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0
    columns = list(data["total"])
    print(f"{plural(data['notes'])}: " + ", ".join(f"{c} {data['total'][c]}" for c in columns))
    width = max([len(t) for t in data["topics"]] + [5])
    print(f"{'Topic':<{width}}  " + "  ".join(f"{c:>{max(len(c), 5)}}" for c in columns))
    for topic, row in data["topics"].items():
        print(f"{topic:<{width}}  " + "  ".join(f"{row[c]:>{max(len(c), 5)}}" for c in columns))
    if not data["disputes"]:
        print("Open disputes: none")
        return 0
    print(f"Open disputes: {len(data['disputes'])}")
    for item in data["disputes"]:
        print(f"  {item['path']} - disputed by: {', '.join(item['disputed_by']) or 'not recorded'}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    shared = argparse.ArgumentParser(add_help=False)
    shared.add_argument("--root", type=Path, default=argparse.SUPPRESS,
                        help="vault root (default: found from the cwd)")
    parser = argparse.ArgumentParser(parents=[shared],
                                     description="Pick what the owner should review next and record reviews.")
    sub = parser.add_subparsers(dest="command", required=True)

    queue = sub.add_parser("queue", parents=[shared], help="list the notes to review next")
    queue.add_argument("-n", dest="limit", type=int, default=10, metavar="N", help="how many notes to list (default 10)")
    queue.add_argument("--topic", metavar="NAME", help="only notes of this topic folder")
    queue.add_argument("--json", action="store_true", help="machine-readable output")
    queue.set_defaults(run=cmd_queue)

    mark = sub.add_parser("mark", parents=[shared], help="record that the owner reviewed notes")
    mark.add_argument("notes", nargs="+", metavar="NOTE", help="note path or note name")
    mark.add_argument("--status", choices=MARK_STATUSES, default="reviewed", help="status to set (default reviewed)")
    mark.add_argument("--dry-run", action="store_true", help="show what would change without writing")
    mark.add_argument("--json", action="store_true", help="machine-readable output")
    mark.set_defaults(run=cmd_mark)

    stats = sub.add_parser("stats", parents=[shared], help="count notes by status per topic and list open disputes")
    stats.add_argument("--json", action="store_true", help="machine-readable output")
    stats.set_defaults(run=cmd_stats)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = getattr(args, "root", None)
    return args.run(args, root.resolve() if root else common.vault_root())


if __name__ == "__main__":
    sys.exit(main())
