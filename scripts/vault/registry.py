#!/usr/bin/env python3
"""Source registry (_meta/sources.jsonl) and the append-only log (_Log.md).

    registry.py build [--dry-run]         rescan notes and raw files into the registry
    registry.py check <query>             is this file, URL, DOI, arXiv id, registry id or title registered?
    registry.py add --raw PATH --title T --type TYPE [...]   register one source
    registry.py log <kind> <title> [-d DETAIL]...            append an entry to _Log.md
    registry.py stats                     counts by source type, sources with no notes or identifier

Exit status: 0 clean or found, 1 not found or refused, 2 usage or environment error.
"""
from __future__ import annotations

import argparse
import collections
import datetime as _dt
import json
import re
import sys
import tempfile
import unicodedata
import urllib.parse
from pathlib import Path, PurePosixPath
from typing import Any, Callable, Iterable

import common

#: Field order of a registry record (the file itself is written with sorted keys).
FIELDS = ("id", "title", "authors", "year", "source_type", "raw", "sha256", "bytes", "doi", "arxiv",
          "openalex", "url", "date_ingested", "overview", "notes")
IDENTIFIER_FIELDS = ("doi", "arxiv", "openalex", "url")
#: A title query at or above this similarity counts as registered; between the two it is only "possible".
TITLE_MATCH = 0.9
TITLE_POSSIBLE = 0.6
#: Raw files whose first pages are scanned for identifiers; "two pages" of a non-PDF is this many characters.
#: Clipped pages (.md, .html) are left out: a DOI in their text is a citation, their own is in the frontmatter.
TEXT_SUFFIXES = frozenset({".pdf", ".txt", ".tex"})
TEXT_HEAD_CHARS = 6000
#: DOIs that journal templates print before a paper has one.
PLACEHOLDER_DOIS = frozenset({"10.18637/jss.v000.i00"})
DETAIL_LINES = 10


class UsageError(Exception):
    """A bad argument or an unusable environment: reported on stderr with exit status 2."""


# --------------------------------------------------------------------------
# Identifiers and titles
# --------------------------------------------------------------------------

_ARXIV_CORE = r"(?:\d{4}\.\d{4,5}|[A-Za-z][A-Za-z-]*(?:\.[A-Za-z]{2})?/\d{7})"
_ARXIV_ID_RE = re.compile(rf"^(?:arxiv:\s*)?({_ARXIV_CORE})(?:v\d+)?$", re.I)
_ARXIV_URL_RE = re.compile(
    rf"^https?://(?:[a-z]+\.)?arxiv\.org/(?:abs|pdf|html|format)/({_ARXIV_CORE})(?:v\d+)?(?:\.pdf)?/?(?:[?#].*)?$", re.I)
_ARXIV_DOI_RE = re.compile(rf"^10\.48550/arxiv\.({_ARXIV_CORE})(?:v\d+)?$", re.I)
_ARXIV_STEM_RE = re.compile(r"^(\d{4}\.\d{4,5})(?:v\d+)?(?:[-_ ]+(.+))?$")
#: Only the margin stamp ("arXiv:1612.09375v2 [stat.ML]") identifies the paper itself; a bare id is a citation.
_ARXIV_STAMP_RE = re.compile(rf"arXiv:\s*({_ARXIV_CORE})(?:v\d+)?\s*\[[A-Za-z-]+(?:\.[A-Za-z-]+)?\]")
_DOI_RE = re.compile(r"^(?:doi:\s*|https?://(?:dx\.)?doi\.org/)?(10\.\d{4,9}/\S+)$", re.I)
_TEXT_DOI_RE = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Za-z0-9]+")
_DOI_PART_RE = re.compile(r"\.(?:pdf|html?|[gts]\d{3})$")
_OPENALEX_RE = re.compile(r"^(?:https?://(?:api\.)?openalex\.org/(?:works/)?)?(W\d+)$", re.I)
_YEAR = r"(?:1[5-9]|20)\d{2}"
_PARTICLES = frozenset({"van", "von", "der", "den", "de", "del", "della", "di", "da", "la", "le", "ter", "ten"})


def _valid_arxiv(core: str) -> bool:
    return "/" in core or 1 <= int(core[2:4]) <= 12


def normalise_arxiv(value: Any) -> str | None:
    """Bare arXiv id without version, from an id, an "arXiv:" label or an arxiv.org URL."""
    s = str(value or "").strip()
    m = _ARXIV_ID_RE.match(s) or _ARXIV_URL_RE.match(s)
    return m.group(1) if m and _valid_arxiv(m.group(1)) else None


def _clean_doi(doi: str) -> str:
    """Drop the punctuation a sentence or a bracket leaves after a DOI; lower-case it."""
    while True:
        shorter = doi.rstrip(".,;:'\"]")
        if shorter.endswith(")") and shorter.count("(") < shorter.count(")"):
            shorter = shorter[:-1]
        if shorter == doi:
            return doi.lower()
        doi = shorter


def normalise_doi(value: Any) -> str | None:
    """Lower-cased DOI without resolver prefix, or None when the value is not a DOI."""
    m = _DOI_RE.match(urllib.parse.unquote(str(value or "").strip()))
    return _clean_doi(m.group(1)) if m else None


def arxiv_from_doi(doi: str | None) -> str | None:
    m = _ARXIV_DOI_RE.match(doi or "")
    return m.group(1) if m else None


def normalise_openalex(value: Any) -> str | None:
    m = _OPENALEX_RE.match(str(value or "").strip())
    return m.group(1).upper() if m else None


def url_key(value: Any) -> str | None:
    """Comparison key of a URL: scheme, "www.", fragment and trailing slash do not matter."""
    s = str(value or "").strip()
    if not re.match(r"https?://", s, re.I):
        return None
    parts = urllib.parse.urlsplit(s)
    host = parts.netloc.lower().removeprefix("www.")
    return host + parts.path.rstrip("/") + ("?" + parts.query if parts.query else "")


def title_tokens(text: Any) -> list[str]:
    folded = unicodedata.normalize("NFKD", str(text or "")).encode("ascii", "ignore").decode()
    return re.findall(r"[a-z0-9]+", folded.lower())


def title_similarity(a: Any, b: Any) -> float:
    """Dice coefficient of the two titles' token multisets: 1.0 means the same words."""
    ta, tb = collections.Counter(title_tokens(a)), collections.Counter(title_tokens(b))
    total = sum(ta.values()) + sum(tb.values())
    if not ta or not tb:
        return 0.0
    return round(2 * sum((ta & tb).values()) / total, 4)


def identifiers_from_text(text: str) -> tuple[str | None, str | None]:
    """Best-effort (doi, arxiv) of a source from the text of its first pages."""
    stamp = _ARXIV_STAMP_RE.search(text)
    arxiv = stamp.group(1) if stamp and _valid_arxiv(stamp.group(1)) else None
    found = [(m.group(0), _clean_doi(m.group(0))) for m in _TEXT_DOI_RE.finditer(text)]
    cleaned = [c for _, c in found]
    counts: collections.Counter[str] = collections.Counter()
    for raw, doi in found:
        cut_at_line_end = raw.endswith((".", "-", "/")) and any(o != doi and o.startswith(doi) for o in cleaned)
        whole = re.search(r"\d", doi.split("/", 1)[1]) and doi not in PLACEHOLDER_DOIS  # a real suffix has a digit
        if whole and not cut_at_line_end and not _DOI_PART_RE.search(doi):
            counts[doi] += 1
    doi = max(counts, key=lambda d: (counts[d], -cleaned.index(d))) if counts else None
    return doi, arxiv or arxiv_from_doi(doi)


# --------------------------------------------------------------------------
# Best-effort metadata
# --------------------------------------------------------------------------

def split_authors(text: str) -> list[str]:
    """Surnames from a file-name author part such as "Vernade Cappe Perchet" or "Strobl et al"."""
    text = re.sub(r"\bet\.?\s+al\b\.?", " ", text, flags=re.I)
    names, prefix = [], []
    tokens = [t for t in re.split(r"[,&;\s]+", text) if t and t.lower() != "and"]
    for i, token in enumerate(tokens):
        if token.lower() in _PARTICLES and i < len(tokens) - 1:
            prefix.append(token)
            continue
        names.append(" ".join(prefix + [token]))
        prefix = []
    return names


def parse_stem(stem: str) -> dict:
    """Metadata a file name (or an overview title) carries: "Author Year - Title" and its variants."""
    m = _ARXIV_STEM_RE.match(stem)
    if m and _valid_arxiv(m.group(1)):
        label = (m.group(2) or "").strip()
        return {"arxiv": m.group(1), "label": label if " " in label else label.replace("-", " ")}
    m = (re.match(rf"^(.+?)\s+-\s+({_YEAR})[a-z]?\s+-\s+(.+)$", stem)  # Author - Year - Title
         or re.match(rf"^(.+?)\s+({_YEAR})[a-z]?\s+-\s+(.+)$", stem))  # Author Year - Title
    if m:
        return {"authors": split_authors(m.group(1)), "year": int(m.group(2)), "title": m.group(3).strip()}
    m = re.match(rf"^((?:[A-Z][\w']*-)+)({_YEAR})-(.+)$", stem)  # Author-Author-Year-Title-Words
    if m:
        return {"authors": m.group(1).strip("-").split("-"), "year": int(m.group(2)),
                "title": m.group(3).replace("-", " ").strip()}
    m = re.match(rf"^(.+?)\s+({_YEAR})[a-z]?$", stem)  # Author Year
    if m:
        return {"authors": split_authors(m.group(1)), "year": int(m.group(2))}
    return {}


def _as_list(value: Any) -> list[str]:
    if value is None:
        return []
    items = [value] if isinstance(value, (str, int)) else list(value)
    return [s for s in (re.sub(r"^\[\[|\]\]$", "", str(i).strip()) for i in items) if s]


def _year_of(value: Any) -> int | None:
    m = re.search(rf"\b({_YEAR})\b", str(value)) if value else None
    return int(m.group(1)) if m else None


def _iso_date(value: Any) -> str | None:
    if isinstance(value, (_dt.date, _dt.datetime)):
        return value.isoformat()[:10]
    m = re.match(r"\d{4}-\d{2}-\d{2}", str(value or ""))
    return m.group(0) if m else None


def guess_metadata(root: Path, raw: str, overview: common.Note | None, need_ids: bool,
                   extract: Callable[..., str]) -> tuple[dict, bool]:
    """Best-effort fields for a raw file. Returns (fields, readable): readable is False when its text could not be read.

    overview is the overview note written for this source alone, or None.
    """
    path = root / raw
    suffix = path.suffix.lower()
    from_name = parse_stem(path.stem)
    from_clip: dict = {}
    if suffix in (".md", ".markdown"):  # clipped pages carry their own frontmatter
        fm = common.parse_frontmatter(path.read_text(encoding="utf-8", errors="replace"))[0]
        link = str(fm.get("source") or fm.get("url") or "").strip()
        from_clip = {"title": str(fm["title"]).strip() if fm.get("title") else None,
                     "authors": _as_list(fm.get("author") or fm.get("authors")),
                     "year": _year_of(fm.get("published") or fm.get("date")),
                     "doi": normalise_doi(link), "arxiv": normalise_arxiv(link),
                     "url": link if url_key(link) else None}
    from_overview: dict = {}
    if overview is not None:
        bare = re.sub(r"\s*[-–—:]?\s*Overview\s*$", "", overview.title, flags=re.I).strip()
        from_overview = parse_stem(bare)
        from_overview.setdefault("title", bare or None)
    stated = {"authors": _as_list(overview.fm.get("authors")), "year": _year_of(overview.fm.get("year"))} if overview else {}

    def first(key: str) -> Any:
        return next((d[key] for d in (stated, from_name, from_clip, from_overview) if d.get(key)), None)

    if from_name.get("arxiv"):  # the rest of such a file name is a label, not a title
        title = from_overview.get("title") or from_name.get("label")
    else:  # a file name of a few words describes the source better than a chapter overview does
        wordy = path.stem if len(path.stem.split()) >= 3 else None
        title = from_name.get("title") or from_clip.get("title") or wordy or from_overview.get("title")
    out = {"title": title or path.stem, "authors": first("authors") or [], "year": first("year"),
           "doi": first("doi"), "arxiv": first("arxiv"), "url": first("url")}
    readable = True
    if need_ids and suffix in TEXT_SUFFIXES and not (out["doi"] and out["arxiv"]):
        try:
            text = extract(path, 1, 2)
        except (RuntimeError, OSError):
            text, readable = "", False
        doi, arxiv = identifiers_from_text(text if suffix == ".pdf" else text[:TEXT_HEAD_CHARS])  # extract() pages PDFs only
        out["doi"] = out["doi"] or doi
        out["arxiv"] = out["arxiv"] or arxiv
    if not out["arxiv"]:
        out["arxiv"] = arxiv_from_doi(out["doi"])
    return out, readable


# --------------------------------------------------------------------------
# Scanning notes and building the registry
# --------------------------------------------------------------------------

def is_raw(rel: str) -> bool:
    return "raw" in PurePosixPath(rel).parts[:-1]


def scan_notes(root: Path, index: common.LinkIndex | None = None) -> dict:
    """Group notes by the raw file their "source" resolves to, and list the values that resolve to none."""
    index = index or common.LinkIndex(root)
    scan: dict = {"index": index, "by_raw": {}, "unresolved": [], "plain_text": [], "not_raw": [], "no_source": 0}
    for n in common.iter_notes(root):
        value = n.fm.get("source")
        targets = common.as_link_targets(value)
        if not targets:
            scan["no_source"] += 1
            continue
        raws = []
        for target in targets:
            resolved = index.resolve(target, n.rel)
            if resolved is None:
                is_link = any("[[" in str(v) for v in ([value] if isinstance(value, str) else value))
                key, field = ("unresolved", "target") if is_link else ("plain_text", "value")
                scan[key].append({"note": n.rel, field: target})
            elif is_raw(resolved):
                raws.append(resolved)
            else:
                scan["not_raw"].append({"note": n.rel, "target": resolved})
        for raw in dict.fromkeys(raws):
            scan["by_raw"].setdefault(raw, []).append((n, len(set(raws))))
    return scan


def _note_facts(linked: list[tuple[common.Note, int]]) -> dict:
    """Registry fields derived from the notes written from one source."""
    notes = [n for n, _ in linked]
    types = collections.Counter(n.doc_type for n in notes if n.doc_type in common.DOC_TYPES)
    dates = sorted(d for d in (_iso_date(n.fm.get("date_ingested")) for n in notes) if d)
    # Prefer an overview written for this source alone over one shared by several sources.
    overviews = sorted(((count > 1, len(n.rel), n.rel), n) for n, count in linked if "type/overview" in n.tags)
    return {
        "notes": sorted(n.rel for n in notes),
        "overview_note": overviews[0][1] if overviews else None,
        "own_overview": overviews[0][1] if overviews and not overviews[0][0][0] else None,
        "source_type": max(types, key=lambda t: (types[t], -common.DOC_TYPES.index(t))) if types else None,
        "date_ingested": dates[0] if dates else None,
    }


def unique_id(base: str, taken: set[str]) -> str:
    candidate, n = base, 1
    while candidate in taken:
        n += 1
        candidate = f"{base}-{n}"
    taken.add(candidate)
    return candidate


def blank_record() -> dict:
    return {**dict.fromkeys(FIELDS), "authors": [], "notes": []}


def build(root: Path, extract: Callable[..., str] = common.extract_text) -> tuple[list[dict], dict]:
    """Compute the refreshed registry and a report, without writing anything."""
    existing = common.load_sources(root)
    scan = scan_notes(root)
    raws = sorted(f for f in scan["index"].files if is_raw(f))
    by_raw = {r.get("raw"): r for r in existing}
    moved = {r.get("sha256"): r for r in existing if r.get("raw") not in raws}  # a renamed raw keeps its record
    taken = {r["id"] for r in existing}
    records, used, unreadable, new = [], set(), [], 0
    for raw in raws:
        sha = common.sha256_file(root / raw)
        prev = by_raw.get(raw) or moved.get(sha)
        if prev is not None and prev["id"] in used:
            prev = None
        facts = _note_facts(scan["by_raw"].get(raw, []))
        need_ids = not (prev and prev.get("doi") and prev.get("arxiv"))
        guess, readable = guess_metadata(root, raw, facts["own_overview"], need_ids, extract)
        if not readable:
            unreadable.append(raw)
        rec = blank_record()
        rec.update({k: v for k, v in (prev or {}).items() if k in FIELDS})
        if prev is None:
            new += 1
            rec["id"] = unique_id(common.slugify(Path(raw).stem), taken)
        used.add(rec["id"])
        for key in ("title", "authors", "year", "doi", "arxiv", "url"):  # stored values win over guesses
            rec[key] = rec.get(key) or guess[key]
        rec.update(raw=raw, sha256=sha, bytes=(root / raw).stat().st_size, notes=facts["notes"],
                   overview=facts["overview_note"].rel if facts["overview_note"] else None,
                   source_type=facts["source_type"] or rec.get("source_type"),
                   date_ingested=facts["date_ingested"] or rec.get("date_ingested"))
        records.append(rec)
    missing = [r for r in existing if r["id"] not in used]  # raw file gone: keep the record, never drop history
    records.extend(missing)
    by_sha = collections.defaultdict(list)
    for r in records:
        by_sha[r.get("sha256")].append(r["raw"])
    report = {
        "sources": len(records), "new": new, "kept": len(records) - new,
        "with_arxiv": sum(1 for r in records if r.get("arxiv")),
        "with_doi": sum(1 for r in records if r.get("doi")),
        "with_url": sum(1 for r in records if r.get("url")),
        "with_overview": sum(1 for r in records if r.get("overview")),
        "by_type": _count_types(records),
        "unreferenced": [r["raw"] for r in records if not r["notes"] and r["id"] in used],
        "unresolved": scan["unresolved"], "plain_text": scan["plain_text"], "not_raw": scan["not_raw"],
        "notes_without_source": scan["no_source"],
        "missing_raw": sorted(r["raw"] for r in missing),
        "duplicate_content": sorted(sorted(paths) for sha, paths in by_sha.items() if sha and len(paths) > 1),
        "unreadable": unreadable,
    }
    return records, report


def _count_types(records: Iterable[dict]) -> dict:
    counts = collections.Counter(r.get("source_type") or "unknown" for r in records)
    return dict(sorted(counts.items()))


# --------------------------------------------------------------------------
# Lookup
# --------------------------------------------------------------------------

def find(records: Iterable[dict], *, sha256: str | None = None, doi: str | None = None, arxiv: str | None = None,
         openalex: str | None = None, url: str | None = None, raw: str | None = None) -> list[tuple[str, dict]]:
    """Records holding any of the given identifiers, as (matching field, record), one entry per record."""
    doi = normalise_doi(doi) if doi else None
    arxiv = (normalise_arxiv(arxiv) or arxiv_from_doi(doi) or "").lower() or None
    openalex = normalise_openalex(openalex) if openalex else None
    key = url_key(url) if url else None
    hits = []
    for r in records:
        r_doi = normalise_doi(r.get("doi"))
        r_arxiv = (normalise_arxiv(r.get("arxiv")) or arxiv_from_doi(r_doi) or "").lower()
        if sha256 and r.get("sha256") == sha256:
            hits.append(("sha256", r))
        elif raw and r.get("raw") == raw:
            hits.append(("raw", r))
        elif doi and r_doi == doi:
            hits.append(("doi", r))
        elif arxiv and r_arxiv == arxiv:
            hits.append(("arxiv", r))
        elif openalex and normalise_openalex(r.get("openalex")) == openalex:
            hits.append(("openalex", r))
        elif key and url_key(r.get("url")) == key:
            hits.append(("url", r))
    return hits


def _existing_file(query: str, root: Path) -> Path | None:
    try:
        for candidate in (Path(query).expanduser(), root / query):
            if candidate.is_file():
                return candidate
    except OSError:  # a long title is not a path
        pass
    return None


def _title_matches(title: str, records: Iterable[dict]) -> tuple[list[dict], list[dict]]:
    query = set(title_tokens(title))
    exact, possible = [], []
    for r in records:
        score = title_similarity(title, r.get("title"))
        theirs = set(title_tokens(r.get("title")))
        contained = min(len(query), len(theirs)) >= 2 and (query <= theirs or theirs <= query)
        if score >= TITLE_MATCH:
            exact.append({"matched_by": "title", "score": score, "record": r})
        elif score >= TITLE_POSSIBLE or contained:
            possible.append({"matched_by": "title", "score": score, "record": r})
    order = lambda m: (-m["score"], m["record"]["id"])
    return sorted(exact, key=order), sorted(possible, key=order)[:5]


def check(root: Path, query: str, records: list[dict] | None = None) -> dict:
    """Decide whether a source is registered. "possible" lists near title matches, which do not count."""
    records = common.load_sources(root) if records is None else records
    q = query.strip()
    matches: list[dict] = []
    possible: list[dict] = []
    path = _existing_file(q, root)
    if path is not None:
        kind, value = "file", common.sha256_file(path)
        hits = find(records, sha256=value)
        name = parse_stem(path.stem)  # the same paper under other bytes: worth a look, not a match
        named = find(records, arxiv=name["arxiv"]) if name.get("arxiv") else []
        possible = [{"matched_by": f, "score": 1.0, "record": r} for f, r in named]
        possible += _title_matches(name.get("title") or path.stem, records)[0]
    elif normalise_arxiv(q):
        kind, value = "arxiv", normalise_arxiv(q)
        hits = find(records, arxiv=value)
    elif normalise_doi(q):
        kind, value = "doi", normalise_doi(q)
        hits = find(records, doi=value)
    elif normalise_openalex(q):
        kind, value = "openalex", normalise_openalex(q)
        hits = find(records, openalex=value)
    elif url_key(q):
        kind, value = "url", q
        hits = find(records, url=q)
    elif any(r["id"] == q for r in records):
        kind, value = "id", q
        hits = [("id", r) for r in records if r["id"] == q]
    else:
        kind, value, hits = "title", q, []
        matches, possible = _title_matches(q, records)
    matches += [{"matched_by": field, "score": 1.0, "record": r} for field, r in hits]
    seen = {m["record"]["id"] for m in matches}
    possible = [p for p in possible if p["record"]["id"] not in seen]
    return {"query": query, "kind": kind, "value": value, "registered": bool(matches),
            "matches": matches, "possible": possible}


def _describe(rec: dict) -> list[str]:
    who = ", ".join(rec.get("authors") or [])
    when = f" ({rec['year']})" if rec.get("year") else ""
    ids = "  ".join(f"{k}: {rec[k]}" for k in IDENTIFIER_FIELDS if rec.get(k))
    lines = [f"    title: {rec.get('title')}{when}" + (f"  {who}" if who else ""), f"    raw: {rec.get('raw')}"]
    if ids:
        lines.append(f"    {ids}")
    lines.append(f"    overview: {rec.get('overview') or '-'}  notes: {len(rec.get('notes') or [])}")
    return lines


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------

def _emit(args: argparse.Namespace, payload: Any, lines: Iterable[str]) -> None:
    if getattr(args, "json", False):
        print(json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print("\n".join(lines))


def _detail(title: str, items: list, render: Callable[[Any], str]) -> list[str]:
    if not items:
        return []
    more = [f"  ... and {len(items) - DETAIL_LINES} more"] if len(items) > DETAIL_LINES else []
    return [title] + ["  " + render(i) for i in items[:DETAIL_LINES]] + more


def cmd_build(args: argparse.Namespace, root: Path) -> int:
    records, report = build(root)
    wrote = False if args.dry_run else common.save_sources(root, records)
    report.update(dry_run=args.dry_run, written=wrote)
    outcome = ("dry run: nothing written" if args.dry_run
               else f"wrote {common.SOURCES_FILE}" if wrote else f"{common.SOURCES_FILE} unchanged")
    lines = [
        f"sources: {report['sources']} (new {report['new']}, kept {report['kept']})",
        f"with arXiv id: {report['with_arxiv']}  with DOI: {report['with_doi']}  with URL: {report['with_url']}  "
        f"with overview note: {report['with_overview']}",
        f"raw files no note references: {len(report['unreferenced'])}",
        f"source links that did not resolve: {len(report['unresolved'])}  plain-text sources: {len(report['plain_text'])}  "
        f"sources that are notes: {len(report['not_raw'])}  notes without source: {report['notes_without_source']}",
    ]
    if report["missing_raw"] or report["duplicate_content"] or report["unreadable"]:
        lines.append(f"registered raw files missing: {len(report['missing_raw'])}  identical raw files: "
                     f"{len(report['duplicate_content'])} groups  unreadable text: {len(report['unreadable'])}")
    lines += _detail("unreferenced raw files:", report["unreferenced"], str)
    lines += _detail("unresolved source links:", report["unresolved"], lambda u: f"{u['note']} -> {u['target']}")
    lines.append(outcome)
    _emit(args, report, lines)
    return 0


def cmd_check(args: argparse.Namespace, root: Path) -> int:
    result = check(root, args.query)
    shown = result["value"] if result["kind"] != "file" else f"sha256 {result['value'][:12]}"
    lines = []
    if result["registered"]:
        lines.append(f"registered: {len(result['matches'])} match(es) for {result['kind']} {shown}")
        for m in result["matches"]:
            lines.append(f"  {m['record']['id']}  (matched by {m['matched_by']}, score {m['score']:.2f})")
            lines += _describe(m["record"])
    else:
        lines.append(f"not registered: {result['kind']} {shown}")
    for p in result["possible"]:
        lines.append(f"  possible: {p['record']['id']}  ({p['matched_by']}, score {p['score']:.2f})  {p['record'].get('title')}")
    _emit(args, result, lines)
    return 0 if result["registered"] else 1


def _vault_relative(path: str, root: Path) -> str:
    given = Path(path).expanduser()
    full = next((c.resolve() for c in (given, root / given) if c.is_file()), None)
    if full is None:
        raise UsageError(f"raw file not found: {path}")
    try:
        return full.relative_to(root.resolve()).as_posix()
    except ValueError:
        raise UsageError(f"raw file is outside the vault: {full}") from None


def cmd_add(args: argparse.Namespace, root: Path) -> int:
    raw = _vault_relative(args.raw, root)
    given = {"doi": args.doi, "arxiv": args.arxiv, "url": args.url}
    clean = {"doi": normalise_doi(args.doi) if args.doi else None,
             "arxiv": normalise_arxiv(args.arxiv) if args.arxiv else None,
             "url": args.url.strip() if args.url and url_key(args.url) else None}
    for key, value in given.items():
        if value and not clean[key]:
            raise UsageError(f"not a valid {key}: {value}")
    records = common.load_sources(root)
    sha = common.sha256_file(root / raw)
    hits = find(records, sha256=sha, raw=raw)
    for key in ("doi", "arxiv", "url"):
        if clean[key]:
            hits += find(records, **{key: clean[key]})
    known = {r["id"]: (field, r) for field, r in reversed(hits)}
    if known and (not args.update or len(known) > 1):
        why = "; ".join(f"{rid} (same {field})" for rid, (field, _) in sorted(known.items()))
        lines = [f"already registered: {why}"]
        lines.append("these are different records: resolve them by hand" if args.update and len(known) > 1
                     else "pass --update to change the existing record")
        _emit(args, {"added": False, "already_registered": [{"id": rid, "matched_by": f} for rid, (f, _) in sorted(known.items())]}, lines)
        return 1
    if known:
        rec = next(iter(known.values()))[1]
    else:
        rec = blank_record()
        rec["id"] = unique_id(common.slugify(Path(raw).stem), {r["id"] for r in records})
        records.append(rec)
    facts = _note_facts(scan_notes(root)["by_raw"].get(raw, []))
    rec.update(title=" ".join(args.title.split()), source_type=args.type, raw=raw, sha256=sha,
               bytes=(root / raw).stat().st_size, notes=facts["notes"],
               overview=facts["overview_note"].rel if facts["overview_note"] else None,
               date_ingested=facts["date_ingested"] or rec.get("date_ingested") or common.today())
    if args.authors:
        rec["authors"] = list(args.authors)
    if args.year is not None:
        rec["year"] = args.year
    for key in ("doi", "arxiv", "url"):
        if clean[key]:
            rec[key] = clean[key]
    if not args.dry_run:
        common.save_sources(root, records)
    verb = "updated" if known else "registered"
    lines = [f"{verb}: {rec['id']}" + ("  (dry run: nothing written)" if args.dry_run else "")] + _describe(rec)
    _emit(args, {"added": not known, "updated": bool(known), "dry_run": args.dry_run, "record": rec}, lines)
    return 0


def cmd_log(args: argparse.Namespace, root: Path) -> int:
    if args.dry_run:
        with tempfile.TemporaryDirectory() as scratch:  # render with the shared format, write nowhere
            entry = common.append_log(Path(scratch), args.kind, args.title, args.detail)
    else:
        entry = common.append_log(root, args.kind, args.title, args.detail)
    if getattr(args, "json", False):
        print(json.dumps({"entry": entry, "dry_run": args.dry_run, "file": common.LOG_FILE}, ensure_ascii=False))
    else:
        print(entry + ("dry run: nothing written\n" if args.dry_run else ""), end="")
    return 0


def stats(records: list[dict]) -> dict:
    return {
        "sources": len(records),
        "by_type": _count_types(records),
        "no_notes": sorted(r["id"] for r in records if not r.get("notes")),
        "no_identifier": sorted(r["id"] for r in records if not any(r.get(k) for k in IDENTIFIER_FIELDS)),
    }


def cmd_stats(args: argparse.Namespace, root: Path) -> int:
    report = stats(common.load_sources(root))
    lines = [f"sources: {report['sources']}",
             "by type: " + (", ".join(f"{k} {v}" for k, v in report["by_type"].items()) or "-"),
             f"no notes: {len(report['no_notes'])}", f"no identifier: {len(report['no_identifier'])}"]
    lines += _detail("sources with no notes:", report["no_notes"], str)
    lines += _detail("sources with no identifier:", report["no_identifier"], str)
    _emit(args, report, lines)
    return 0


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def cli_parent() -> argparse.ArgumentParser:
    """Options every vault command takes, usable before or after the sub-command."""
    parent = argparse.ArgumentParser(add_help=False)
    parent.add_argument("--root", default=argparse.SUPPRESS, metavar="PATH", help="vault root (default: located automatically)")
    parent.add_argument("--json", action="store_true", default=argparse.SUPPRESS, help="machine-readable output")
    return parent


def open_root(args: argparse.Namespace) -> Path:
    """The vault root named by --root, else the one common.vault_root() locates."""
    given = getattr(args, "root", None)
    if given:
        root = Path(given).expanduser().resolve()
        if not root.is_dir():
            raise UsageError(f"vault root is not a directory: {given}")
        return root
    try:
        return common.vault_root()
    except SystemExit as exc:
        raise UsageError(str(exc.code)) from None


def run_cli(handler: Callable[[], int]) -> int:
    """Run a command, turning usage and environment errors into exit status 2."""
    try:
        return handler()
    except UsageError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


def make_parser() -> argparse.ArgumentParser:
    parent = cli_parent()
    parser = argparse.ArgumentParser(description="Source registry and append-only log.", parents=[parent])
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("build", parents=[parent], help="rescan notes and raw files into the registry")
    p.add_argument("--dry-run", action="store_true", help="report without writing")
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("check", parents=[parent], help="exit 0 when the source is registered, 1 when it is not")
    p.add_argument("query", help="file path, URL, DOI, arXiv id, registry id or title")
    p.set_defaults(func=cmd_check)

    p = sub.add_parser("add", parents=[parent], help="register one source")
    p.add_argument("--raw", required=True, metavar="PATH", help="the raw file, inside the vault")
    p.add_argument("--title", required=True)
    p.add_argument("--type", required=True, choices=common.DOC_TYPES)
    p.add_argument("--authors", nargs="+", metavar="NAME")
    p.add_argument("--year", type=int)
    p.add_argument("--doi")
    p.add_argument("--arxiv")
    p.add_argument("--url")
    p.add_argument("--update", action="store_true", help="change the record when the source is already registered")
    p.add_argument("--dry-run", action="store_true", help="report without writing")
    p.set_defaults(func=cmd_add)

    p = sub.add_parser("log", parents=[parent], help=f"append an entry to {common.LOG_FILE}")
    p.add_argument("kind", choices=common.LOG_KINDS)
    p.add_argument("title")
    p.add_argument("-d", "--detail", action="append", default=[], help="one detail line; repeatable")
    p.add_argument("--dry-run", action="store_true", help="print the entry without writing")
    p.set_defaults(func=cmd_log)

    p = sub.add_parser("stats", parents=[parent], help="counts by source type, sources with no notes or identifier")
    p.set_defaults(func=cmd_stats)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = make_parser().parse_args(argv)
    return run_cli(lambda: args.func(args, open_root(args)))


if __name__ == "__main__":
    sys.exit(main())
