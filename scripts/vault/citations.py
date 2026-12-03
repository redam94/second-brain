#!/usr/bin/env python3
"""Citation links between the vault's sources, from OpenAlex.

    citations.py fetch [--limit N] [--retry] [--dry-run]   find each source's OpenAlex work and reference list
    citations.py apply [--dry-run]                         write "Citation Links" into the overview notes
    citations.py stats                                     sources resolved, unresolved, edges inside the vault

fetch stores the OpenAlex id in the registry and the reference lists in _meta/citations.json, and asks
only for what that file does not hold yet. apply owns the generated block "citations" in each overview note.

Exit status: 0 done, 2 usage or network error (progress made before the error is kept).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.parse
from pathlib import Path
from typing import Callable

import common
import registry
import resolve

BLOCK = "citations"
HEADING = "## Citation Links"
BEFORE = "## See Also"
SELECT = "id,doi,title,publication_year,referenced_works"
#: A title search result is accepted only at this similarity and with the year within YEAR_SLACK.
TITLE_MATCH = 0.9
YEAR_SLACK = 1
SEARCH_RESULTS = 5
DETAIL_LINES = 10


# --------------------------------------------------------------------------
# Cache file
# --------------------------------------------------------------------------

def load_cache(root: Path) -> dict:
    """_meta/citations.json: {"version": 1, "works": {source id: {openalex, matched_by, references, fetched, key}}}."""
    path = root / common.CITATIONS_FILE
    if not path.exists():
        return {"version": 1, "works": {}}
    data = json.loads(path.read_text(encoding="utf-8"))
    data.setdefault("works", {})
    return data


def save_cache(root: Path, cache: dict) -> bool:
    text = json.dumps(cache, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    return common.write_if_changed(root / common.CITATIONS_FILE, text)


def lookup_key(rec: dict) -> list:
    """What a lookup depends on: when it changes, a source that was not found is asked for again."""
    return [rec.get("doi"), rec.get("arxiv"), rec.get("title"), rec.get("year")]


def is_cached(rec: dict, entry: dict | None, retry: bool) -> bool:
    if entry is None:
        return False
    if entry.get("openalex"):
        return not rec.get("openalex") or rec["openalex"] == entry["openalex"]
    return entry.get("key") == lookup_key(rec) and not rec.get("openalex") and not retry


# --------------------------------------------------------------------------
# fetch
# --------------------------------------------------------------------------

def find_work(rec: dict, fetch: resolve.Fetch | None, sleep: Callable[[float], None]) -> tuple[dict | None, str | None]:
    """The source's OpenAlex work: by stored id, DOI or arXiv id, else by a strict title search."""
    work, kind = resolve.openalex_work(fetch, sleep, openalex=rec.get("openalex"), doi=rec.get("doi"),
                                       arxiv=rec.get("arxiv"), select=SELECT)
    if work:
        return work, kind
    title, year = rec.get("title"), rec.get("year")
    if not title or not isinstance(year, int):
        return None, None  # a title alone cannot be checked against the year
    query = urllib.parse.quote(" ".join(registry.title_tokens(title)))
    found = resolve.get_json(f"{resolve.OPENALEX_API}?search={query}&per-page={SEARCH_RESULTS}&select={SELECT}", fetch, sleep)
    for candidate in (found or {}).get("results") or []:
        their_year = candidate.get("publication_year")
        if (registry.title_similarity(title, candidate.get("title")) >= TITLE_MATCH
                and isinstance(their_year, int) and abs(their_year - year) <= YEAR_SLACK):
            return candidate, "title"
    return None, None


def fetch_citations(root: Path, limit: int | None = None, retry: bool = False, dry_run: bool = False,
                    fetch: resolve.Fetch | None = None, sleep: Callable[[float], None] = time.sleep) -> dict:
    """Fill the cache and the registry's OpenAlex ids. The report's "error" is set when the network stopped the run."""
    records = sorted(common.load_sources(root), key=lambda r: r["id"])
    cache = load_cache(root)
    works = cache["works"]
    todo = [r for r in records if not is_cached(r, works.get(r["id"]), retry)]
    batch = todo if limit is None else todo[:max(limit, 0)]
    if not dry_run:
        for rec in records:  # the cache is the record of what was found: give a lost id back to the registry
            rec["openalex"] = rec.get("openalex") or (works.get(rec["id"]) or {}).get("openalex")
    report = {"sources": len(records), "cached": len(records) - len(todo), "fetched": 0, "resolved": 0,
              "unresolved": [], "remaining": len(todo) - len(batch), "dry_run": dry_run, "error": None}
    if dry_run:
        report["would_fetch"] = [r["id"] for r in batch]
        return report
    try:
        for rec in batch:
            work, matched_by = find_work(rec, fetch, sleep)
            key = lookup_key(rec)
            openalex = registry.normalise_openalex(work.get("id")) if work else None
            references = sorted({w for w in map(registry.normalise_openalex, (work or {}).get("referenced_works") or []) if w})
            works[rec["id"]] = {"openalex": openalex, "matched_by": matched_by, "references": references,
                                "fetched": common.today(), "key": key}
            report["fetched"] += 1
            if openalex:
                rec["openalex"] = openalex
                report["resolved"] += 1
            else:
                report["unresolved"].append(rec["id"])
    except resolve.FetchError as exc:  # keep what was fetched; the next run continues from here
        report["error"] = str(exc)
        report["remaining"] = len(todo) - report["fetched"]
    finally:
        save_cache(root, cache)
        common.save_sources(root, records)
    return report


# --------------------------------------------------------------------------
# edges and apply
# --------------------------------------------------------------------------

def citation_edges(records: list[dict], cache: dict) -> list[tuple[str, str]]:
    """(citing source id, cited source id) for every pair of registered sources where one cites the other."""
    works = cache.get("works", {})
    work_of = {r["id"]: (works.get(r["id"]) or {}).get("openalex") or r.get("openalex") for r in records}
    sources_of: dict[str, list[str]] = {}
    for sid, wid in work_of.items():
        if wid:
            sources_of.setdefault(wid, []).append(sid)
    edges = set()
    for sid, wid in work_of.items():
        for ref in (works.get(sid) or {}).get("references") or []:
            if ref != wid:
                edges.update((sid, cited) for cited in sources_of.get(ref, []) if cited != sid)
    return sorted(edges)


def plan_blocks(root: Path, records: list[dict], cache: dict) -> tuple[dict[str, str | None], list[tuple[str, str]], list[str]]:
    """The "citations" block each overview note should hold (None: no block), the edges, and the sources skipped."""
    overview = {r["id"]: r["overview"] for r in records if r.get("overview") and (root / r["overview"]).is_file()}
    edges = citation_edges(records, cache)
    skipped = sorted({sid for edge in edges for sid in edge if sid not in overview})
    cites: dict[str, set[str]] = {}
    cited_by: dict[str, set[str]] = {}
    for citing, cited in edges:
        a, b = overview.get(citing), overview.get(cited)
        if a and b and a != b:
            cites.setdefault(a, set()).add(b)
            cited_by.setdefault(b, set()).add(a)
    index = common.LinkIndex(root)
    titles: dict[str, str] = {}

    def link(target: str, host: str) -> str:
        name = Path(target).stem
        if index.resolve(name, host) == target and not index.is_ambiguous(name, host):
            return common.wikilink(name)
        if target not in titles:
            titles[target] = common.read_note(target, root).title
        return common.wikilink(target[:-len(".md")] if target.endswith(".md") else target, titles[target])

    def line(label: str, targets: set[str], host: str) -> list[str]:
        ordered = sorted(targets, key=lambda t: (Path(t).stem.lower(), t))
        return [f"{label}: " + ", ".join(link(t, host) for t in ordered)] if targets else []

    blocks: dict[str, str | None] = {}
    for host in sorted(set(overview.values())):
        lines = line("Cites", cites.get(host, set()), host) + line("Cited by", cited_by.get(host, set()), host)
        blocks[host] = HEADING + "\n\n" + "\n\n".join(lines) if lines else None
    return blocks, edges, skipped


def apply_citations(root: Path, dry_run: bool = False) -> dict:
    records = common.load_sources(root)
    blocks, edges, skipped = plan_blocks(root, records, load_cache(root))
    changed = []
    for rel, content in blocks.items():
        path = root / rel
        text = path.read_text(encoding="utf-8")
        updated = common.upsert_generated_block(text, BLOCK, content, before_heading=BEFORE)
        if updated != text:
            changed.append(rel)
            if not dry_run:
                common.write_if_changed(path, updated)
    return {"edges": len(edges), "sources_with_edges": len({s for e in edges for s in e}),
            "changed": changed, "skipped_no_overview": skipped, "dry_run": dry_run}


def stats(root: Path) -> dict:
    records = common.load_sources(root)
    cache = load_cache(root)
    entries = [cache["works"].get(r["id"]) for r in records]
    return {"sources": len(records),
            "resolved": sum(1 for e in entries if e and e.get("openalex")),
            "unresolved": sum(1 for e in entries if e and not e.get("openalex")),
            "not_fetched": sum(1 for e in entries if e is None),
            "edges": len(citation_edges(records, cache))}


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _emit(args: argparse.Namespace, payload: dict, lines: list[str]) -> None:
    print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) if getattr(args, "json", False) else "\n".join(lines))


def _detail(title: str, items: list[str]) -> list[str]:
    if not items:
        return []
    more = [f"  ... and {len(items) - DETAIL_LINES} more"] if len(items) > DETAIL_LINES else []
    return [title] + ["  " + i for i in items[:DETAIL_LINES]] + more


def cmd_fetch(args: argparse.Namespace, root: Path, fetch: resolve.Fetch | None, sleep: Callable[[float], None]) -> int:
    report = fetch_citations(root, args.limit, args.retry, args.dry_run, fetch, sleep)
    lines = [f"sources: {report['sources']}  cached: {report['cached']}  "
             + (f"would fetch: {len(report['would_fetch'])}" if args.dry_run else f"fetched: {report['fetched']}")
             + f"  remaining: {report['remaining']}"]
    if args.dry_run:
        lines.append("dry run: nothing asked, nothing written")
    else:
        lines.append(f"resolved: {report['resolved']}  unresolved: {len(report['unresolved'])}")
        lines += _detail("no OpenAlex work found for:", report["unresolved"])
    _emit(args, report, lines)
    if report["error"]:
        raise registry.UsageError(f"stopped: {report['error']} (progress kept; run fetch again to continue)")
    return 0


def cmd_apply(args: argparse.Namespace, root: Path, fetch: resolve.Fetch | None, sleep: Callable[[float], None]) -> int:
    report = apply_citations(root, args.dry_run)
    verb = "would change" if args.dry_run else "changed"
    lines = [f"edges inside the vault: {report['edges']} among {report['sources_with_edges']} sources",
             f"{verb} {len(report['changed'])} overview notes  skipped (no overview note): {len(report['skipped_no_overview'])}"]
    lines += _detail(f"{verb}:", report["changed"]) + _detail("sources with citation links but no overview note:", report["skipped_no_overview"])
    _emit(args, report, lines)
    return 0


def cmd_stats(args: argparse.Namespace, root: Path, fetch: resolve.Fetch | None, sleep: Callable[[float], None]) -> int:
    report = stats(root)
    _emit(args, report, [f"sources: {report['sources']}", f"resolved: {report['resolved']}",
                         f"unresolved: {report['unresolved']}", f"not fetched yet: {report['not_fetched']}",
                         f"edges inside the vault: {report['edges']}"])
    return 0


def make_parser() -> argparse.ArgumentParser:
    parent = registry.cli_parent()
    parser = argparse.ArgumentParser(description="Citation links between sources, from OpenAlex.", parents=[parent])
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("fetch", parents=[parent], help="find each source's OpenAlex work and reference list")
    p.add_argument("--limit", type=int, metavar="N", help="ask for at most N sources in this run")
    p.add_argument("--retry", action="store_true", help="ask again for sources that were not found before")
    p.add_argument("--dry-run", action="store_true", help="count what would be fetched; no request, no write")
    p.set_defaults(func=cmd_fetch)

    p = sub.add_parser("apply", parents=[parent], help='write "Citation Links" into the overview notes')
    p.add_argument("--dry-run", action="store_true", help="report without writing")
    p.set_defaults(func=cmd_apply)

    p = sub.add_parser("stats", parents=[parent], help="sources resolved, unresolved, edges inside the vault")
    p.set_defaults(func=cmd_stats)
    return parser


def main(argv: list[str] | None = None, fetch: resolve.Fetch | None = None,
         sleep: Callable[[float], None] = time.sleep) -> int:
    args = make_parser().parse_args(argv)
    return registry.run_cli(lambda: args.func(args, registry.open_root(args), fetch, sleep))


if __name__ == "__main__":
    sys.exit(main())
