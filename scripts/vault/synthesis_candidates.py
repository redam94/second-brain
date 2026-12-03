#!/usr/bin/env python3
"""List concepts that several sources cover and no synthesis note brings together.

    synthesis_candidates.py [--min-sources N] [-n N] [--json]

A concept is a note, or a group of notes that share a title or alias after
normalisation (case, punctuation, a leading article and plural endings are
ignored). A source covers the concept when one of its notes is in that group
or links to it, in the body or through depends_on / used_by. A note's sources
are the files its "source" field resolves to.

A concept is a candidate when notes from at least N distinct sources (default
3), and at least N distinct notes, cover it and no "type/synthesis" note covers
it. A synthesis note covers a concept when its title or one of its aliases
contains the concept's title ("Hierarchical Models - Synthesis" covers
"Hierarchical Models") or equals one of the concept's aliases. A link alone
does not count: a synthesis on another subject that mentions the concept
would otherwise hide it from this list.

Left out as concepts: index, generated, question-and-answer and synthesis
notes. Overview notes are not link targets either, because a link to a
source's overview cites that source and does not share a concept.

Candidates are ranked by number of sources, then number of notes, then name.
The script only reads. Exit codes: 0 on success, 2 on a usage error.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

import common

SYNTHESIS_TAG = "type/synthesis"
#: Roles that never name a concept.
NOT_A_CONCEPT = frozenset({"type/qa", "type/learning-path", SYNTHESIS_TAG})
#: Roles that are link hubs for one source, so linking to them is citing, not sharing a concept.
NOT_A_LINK_TARGET = frozenset({"type/overview"})
_ARTICLES = frozenset({"the", "a", "an"})


def normalise_name(name: str) -> str:
    """Key under which two titles or aliases count as the same name."""
    ascii_text = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    tokens = re.findall(r"[a-z0-9]+", ascii_text)
    if len(tokens) > 1 and tokens[0] in _ARTICLES:
        tokens = tokens[1:]
    return " ".join(t[:-1] if len(t) > 3 and t.endswith("s") and not t.endswith(("ss", "us", "is")) else t
                    for t in tokens)


def name_keys(note: common.Note) -> dict[str, str]:
    """Normalised name -> the name as written, the title first."""
    keys: dict[str, str] = {}
    for raw in [note.title, *note.aliases]:
        key = normalise_name(raw)
        if key:
            keys.setdefault(key, raw)
    return keys


def linked_notes(note: common.Note, index: common.LinkIndex, known: dict[str, common.Note]) -> set[str]:
    """Notes this note links to, in the body or through depends_on / used_by."""
    targets = [link.target for link in common.extract_wikilinks(note.body) if link.target]
    for field in ("depends_on", "used_by"):
        targets.extend(common.as_link_targets(note.fm.get(field)))
    resolved = {index.resolve(target, note.rel) for target in targets}
    return {rel for rel in resolved if rel in known and rel != note.rel}


def find_candidates(root: Path, min_sources: int = 3) -> tuple[list[dict], list[dict]]:
    """Return (candidates in rank order, concepts a synthesis note already covers)."""
    index = common.LinkIndex(root)
    notes = {n.rel: n for n in common.iter_notes(root)}
    registry = {rec.get("raw"): rec for rec in common.load_sources(root)}

    syntheses = [n for n in notes.values() if SYNTHESIS_TAG in n.tags]
    usable = {rel: n for rel, n in notes.items()
              if not n.is_index and not n.is_generated and SYNTHESIS_TAG not in n.tags}
    concepts = {rel: n for rel, n in usable.items() if not NOT_A_CONCEPT.intersection(n.tags)}
    sources = {rel: sorted({s for s in (index.resolve(t, rel) for t in common.as_link_targets(n.fm.get("source")))
                            if s}) for rel, n in usable.items()}
    inbound: dict[str, set[str]] = {}
    for rel, n in usable.items():
        for target in linked_notes(n, index, notes):
            inbound.setdefault(target, set()).add(rel)

    # Group concept notes that share a normalised title or alias.
    parent = {rel: rel for rel in concepts}

    def find(rel: str) -> str:
        while parent[rel] != rel:
            parent[rel] = parent[parent[rel]]
            rel = parent[rel]
        return rel

    keys = {rel: name_keys(n) for rel, n in concepts.items()}
    first_with: dict[str, str] = {}
    for rel in sorted(concepts):
        for key in keys[rel]:
            if key in first_with:
                parent[find(rel)] = find(first_with[key])
            else:
                first_with[key] = rel
    groups: dict[str, list[str]] = {}
    for rel in sorted(concepts):
        groups.setdefault(find(rel), []).append(rel)

    synthesis_names = {key: s.rel for s in sorted(syntheses, key=lambda s: s.rel, reverse=True)
                       for key in name_keys(s)}

    candidates: list[dict] = []
    covered: list[dict] = []
    for group in groups.values():
        members = set(group)
        for rel in group:
            if not NOT_A_LINK_TARGET.intersection(concepts[rel].tags):
                members |= inbound.get(rel, set())
        by_source: dict[str, list[str]] = {}
        for rel in sorted(members):
            for source in sources[rel]:
                by_source.setdefault(source, []).append(rel)
        note_count = sum(1 for rel in members if sources[rel])
        if len(by_source) < min_sources or note_count < min_sources:
            continue
        name = concept_name(group, concepts, keys)
        aliases = {key for rel in group for key in keys[rel]}
        titles = {normalise_name(name), *(normalise_name(concepts[rel].title) for rel in group)} - {""}
        by = sorted({rel for key, rel in synthesis_names.items()
                     if key in aliases or any(contains_name(key, title) for title in titles)})
        if by:
            covered.append({"concept": name, "concept_notes": group, "covered_by": by})
            continue
        candidates.append({
            "concept": name,
            "concept_notes": group,
            "source_count": len(by_source),
            "note_count": note_count,
            "sources": [{
                "source": source,
                "id": registry.get(source, {}).get("id"),
                "title": registry.get(source, {}).get("title") or Path(source).stem,
                "notes": by_source[source],
            } for source in sorted(by_source)],
        })
    candidates.sort(key=lambda c: (-c["source_count"], -c["note_count"], c["concept"].lower(), c["concept_notes"]))
    covered.sort(key=lambda c: (c["concept"].lower(), c["concept_notes"]))
    return candidates, covered


def contains_name(name: str, wanted: str) -> bool:
    """True when the normalised name holds the wanted name as a run of whole words."""
    return f" {wanted} " in f" {name} "


def concept_name(group: list[str], concepts: dict[str, common.Note], keys: dict[str, dict[str, str]]) -> str:
    """The title for a single note; for a group, the name most of its notes share."""
    if len(group) == 1:
        return concepts[group[0]].title
    shared = Counter(key for rel in group for key in keys[rel])
    best = min(shared, key=lambda key: (-shared[key], len(key), key))
    titles = sorted(concepts[rel].title for rel in group if normalise_name(concepts[rel].title) == best)
    return titles[0] if titles else sorted(keys[rel][best] for rel in group if best in keys[rel])[0]


def plural(count: int, noun: str) -> str:
    return f"{count} {noun}" if count == 1 else f"{count} {noun}s"


def print_report(candidates: list[dict], shown: list[dict], covered: int, min_sources: int) -> None:
    """Counts first, then three lines per candidate; --json has every source and note."""
    verb = "is" if len(candidates) == 1 else "are"
    also = f" ({covered} more already covered by a synthesis note)" if covered else ""
    print(f"{plural(len(candidates), 'concept')} {verb} covered by {min_sources} or more sources "
          f"with no synthesis note{also}; showing {len(shown)}")
    for rank, item in enumerate(shown, 1):
        print(f"{rank:>3}. {item['concept']} - {plural(item['source_count'], 'source')}, "
              f"{plural(item['note_count'], 'note')}")
        print(f"     {'; '.join(item['concept_notes'][:2])}" + (" ..." if len(item["concept_notes"]) > 2 else ""))
        top = sorted(item["sources"], key=lambda s: (-len(s["notes"]), s["title"]))[:4]
        more = len(item["sources"]) - len(top)
        print("     sources: " + ", ".join(f"{s['title'][:48]} ({len(s['notes'])})" for s in top)
              + (f", and {more} more" if more > 0 else ""))


def positive(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return number


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="List concepts covered by several sources that no synthesis note brings together.")
    parser.add_argument("--root", type=Path, default=None, help="vault root (default: found from the cwd)")
    parser.add_argument("--min-sources", type=positive, default=3, metavar="N",
                        help="distinct sources a concept needs (default 3)")
    parser.add_argument("-n", dest="limit", type=positive, default=20, metavar="N",
                        help="how many candidates to list (default 20)")
    parser.add_argument("--json", action="store_true", help="machine-readable output with every source and note")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = args.root.resolve() if args.root else common.vault_root()
    candidates, covered = find_candidates(root, args.min_sources)
    shown = candidates[:args.limit]
    if args.json:
        print(json.dumps({"min_sources": args.min_sources, "total": len(candidates), "covered": len(covered),
                          "covered_concepts": covered, "candidates": shown}, ensure_ascii=False, indent=2))
    else:
        print_report(candidates, shown, len(covered), args.min_sources)
    return 0


if __name__ == "__main__":
    sys.exit(main())
