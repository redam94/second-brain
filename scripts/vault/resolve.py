#!/usr/bin/env python3
"""Resolve a paper from its identifier: metadata from the arXiv API, Crossref and OpenAlex.

    resolve.py IDENTIFIER [--download DIR] [--dry-run] [--json]

IDENTIFIER is an arXiv id or URL, or a DOI or doi.org URL. --download saves the open PDF as
"<FirstAuthor> <Year> - <Title>.pdf" and refuses when the registry already knows the paper.

Requests carry a generic client name and nothing else: no e-mail address, no account, no key.

Exit status: 0 found (and saved when asked), 1 not found or download refused, 2 usage or network error.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, Callable, NamedTuple

import common
import registry

USER_AGENT = "vault-tools/1.0"
ARXIV_API = "https://export.arxiv.org/api/query?id_list="
CROSSREF_API = "https://api.crossref.org/works/"
OPENALEX_API = "https://api.openalex.org/works"
OPENALEX_SELECT = ("id,doi,title,publication_year,authorships,primary_location,best_oa_location,ids,"
                   "abstract_inverted_index,referenced_works")
#: The fields a resolved paper always carries, in output order.
FIELDS = ("title", "authors", "year", "venue", "abstract", "doi", "arxiv", "openalex", "pdf_url")
MAX_RETRIES = 4  # waits of 1, 2, 4 and 8 seconds on HTTP 429 unless the server names a delay
MAX_WAIT = 60.0
_ATOM = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}


class Response(NamedTuple):
    status: int
    body: bytes
    headers: dict


class FetchError(RuntimeError):
    """The network or a service failed."""


class RateLimited(FetchError):
    """A service kept answering HTTP 429."""


class Refused(Exception):
    """A download that must not happen; the message says why."""


Fetch = Callable[[str], Response]
#: System CA bundles tried when Python has none of its own (python.org builds for macOS ship without one).
CA_BUNDLES = ("/etc/ssl/cert.pem", "/etc/ssl/certs/ca-certificates.crt", "/etc/pki/tls/certs/ca-bundle.crt")


def ssl_context() -> ssl.SSLContext:
    """A verifying TLS context. Verification is never switched off; only the CA bundle may come from the system."""
    context = ssl.create_default_context()
    paths = ssl.get_default_verify_paths()
    if not paths.cafile and not paths.capath:
        bundle = next((b for b in CA_BUNDLES if os.path.exists(b)), None)
        if bundle:
            context.load_verify_locations(cafile=bundle)
    return context


def http_get(url: str, timeout: float = 30.0) -> Response:
    """The real fetch function. Tests pass their own in its place."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
    try:
        with urllib.request.urlopen(request, timeout=timeout, context=ssl_context()) as reply:
            return Response(reply.status, reply.read(), dict(reply.headers.items()))
    except urllib.error.HTTPError as exc:
        return Response(exc.code, exc.read(), dict(exc.headers.items()) if exc.headers else {})
    except (urllib.error.URLError, OSError) as exc:
        raise FetchError(f"{urllib.parse.urlsplit(url).netloc}: {getattr(exc, 'reason', exc)}") from exc


def get(url: str, fetch: Fetch | None = None, sleep: Callable[[float], None] = time.sleep) -> Response:
    """GET with exponential back-off on HTTP 429, honouring Retry-After."""
    fetch = fetch or http_get
    for attempt in range(MAX_RETRIES + 1):
        reply = fetch(url)
        if reply.status != 429:
            return reply
        if attempt < MAX_RETRIES:
            named = next((v for k, v in reply.headers.items() if k.lower() == "retry-after"), "")
            wait = float(named) if re.fullmatch(r"\d+(\.\d+)?", str(named).strip()) else float(2 ** attempt)
            sleep(min(wait, MAX_WAIT))
    raise RateLimited(f"rate limited by {urllib.parse.urlsplit(url).netloc} after {MAX_RETRIES} retries")


def get_json(url: str, fetch: Fetch | None = None, sleep: Callable[[float], None] = time.sleep) -> Any:
    """Parsed JSON of a 200 answer, None for 404 or 410; anything else is a FetchError."""
    reply = get(url, fetch, sleep)
    host = urllib.parse.urlsplit(url).netloc
    if reply.status in (404, 410):
        return None
    if reply.status != 200:
        raise FetchError(f"{host}: HTTP {reply.status}")
    try:
        return json.loads(reply.body.decode("utf-8"))
    except ValueError as exc:
        raise FetchError(f"{host}: unreadable answer") from exc


# --------------------------------------------------------------------------
# Services
# --------------------------------------------------------------------------

def _text(value: Any) -> str | None:
    """Plain one-line text: markup removed, whitespace collapsed."""
    cleaned = " ".join(re.sub(r"<[^>]+>", "", str(value or "")).split())
    return cleaned or None


def parse_identifier(text: str) -> tuple[str, str] | None:
    """("arxiv", id) or ("doi", doi) for an accepted identifier, else None."""
    arxiv = registry.normalise_arxiv(text)
    doi = registry.normalise_doi(text)
    if not arxiv and doi:
        arxiv = registry.arxiv_from_doi(doi)  # an arXiv DOI names an arXiv paper
    if arxiv:
        return "arxiv", arxiv
    return ("doi", doi) if doi else None


def arxiv_pdf_url(arxiv_id: str) -> str:
    return f"https://arxiv.org/pdf/{arxiv_id}"


def from_arxiv(arxiv_id: str, fetch: Fetch | None = None, sleep: Callable[[float], None] = time.sleep) -> dict | None:
    reply = get(ARXIV_API + urllib.parse.quote(arxiv_id, safe="/."), fetch, sleep)
    if reply.status != 200:
        raise FetchError(f"export.arxiv.org: HTTP {reply.status}")
    try:
        feed = ET.fromstring(reply.body)
    except ET.ParseError as exc:
        raise FetchError("export.arxiv.org: unreadable answer") from exc
    entry = feed.find("a:entry", _ATOM)
    if entry is None or "/abs/" not in (entry.findtext("a:id", "", _ATOM) or ""):
        return None  # an unknown id comes back as an empty feed or an error entry
    published = entry.findtext("a:published", "", _ATOM)
    return {
        "title": _text(entry.findtext("a:title", "", _ATOM)),
        "authors": [n for n in (_text(a.findtext("a:name", "", _ATOM)) for a in entry.findall("a:author", _ATOM)) if n],
        "year": int(published[:4]) if published[:4].isdigit() else None,
        "venue": _text(entry.findtext("x:journal_ref", "", _ATOM)),
        "abstract": _text(entry.findtext("a:summary", "", _ATOM)),
        "doi": registry.normalise_doi(entry.findtext("x:doi", "", _ATOM)),
        "arxiv": arxiv_id,
        "pdf_url": arxiv_pdf_url(arxiv_id),
    }


def from_crossref(doi: str, fetch: Fetch | None = None, sleep: Callable[[float], None] = time.sleep) -> dict | None:
    data = get_json(CROSSREF_API + urllib.parse.quote(doi, safe="/():;.-_"), fetch, sleep)
    work = (data or {}).get("message")
    if not isinstance(work, dict):
        return None
    authors = [_text(f"{a.get('given', '')} {a.get('family', '')}") or _text(a.get("name")) for a in work.get("author") or []]
    year = next((parts[0][0] for key in ("issued", "published-print", "published-online", "published")
                 if (parts := (work.get(key) or {}).get("date-parts")) and parts[0] and parts[0][0]), None)
    return {
        "title": _text(next(iter(work.get("title") or []), None)),
        "authors": [a for a in authors if a],
        "year": year,
        "venue": _text(next(iter(work.get("container-title") or []), None)),
        "abstract": _text(work.get("abstract")),
        "doi": registry.normalise_doi(work.get("DOI")) or doi,
    }


def openalex_url(key: str, select: str = OPENALEX_SELECT) -> str:
    """URL of one work; key is an OpenAlex id or "doi:<doi>"."""
    return f"{OPENALEX_API}/{urllib.parse.quote(key, safe='/():;.-_')}?select={select}"


def openalex_work(fetch: Fetch | None = None, sleep: Callable[[float], None] = time.sleep, *, openalex: str | None = None,
                  doi: str | None = None, arxiv: str | None = None,
                  select: str = OPENALEX_SELECT) -> tuple[dict, str] | tuple[None, None]:
    """The OpenAlex work for the first identifier that finds one, with the identifier kind that did."""
    keys = [("openalex", openalex), ("doi", f"doi:{doi.lower()}" if doi else None),
            ("arxiv", f"doi:10.48550/arxiv.{arxiv.lower()}" if arxiv else None)]
    asked = set()
    for kind, key in keys:
        if not key or key in asked:
            continue
        asked.add(key)
        work = get_json(openalex_url(key, select), fetch, sleep)
        if isinstance(work, dict) and work.get("id"):
            return work, kind
    return None, None


def from_openalex(work: dict | None) -> dict | None:
    if not work:
        return None
    doi = registry.normalise_doi(work.get("doi"))
    primary, best = work.get("primary_location") or {}, work.get("best_oa_location") or {}
    arxiv = registry.normalise_arxiv((work.get("ids") or {}).get("arxiv")) or registry.arxiv_from_doi(doi)
    words = sorted((pos, word) for word, places in (work.get("abstract_inverted_index") or {}).items() for pos in places)
    return {
        "title": _text(work.get("title") or work.get("display_name")),
        "authors": [n for n in (_text(((a or {}).get("author") or {}).get("display_name"))
                                for a in work.get("authorships") or []) if n],
        "year": work.get("publication_year"),
        "venue": _text((primary.get("source") or {}).get("display_name")),
        "abstract": _text(" ".join(word for _, word in words)),
        "doi": doi,
        "arxiv": arxiv,
        "openalex": registry.normalise_openalex(work.get("id")),
        "pdf_url": best.get("pdf_url") or primary.get("pdf_url") or (arxiv_pdf_url(arxiv) if arxiv else None),
    }


def resolve(identifier: str, fetch: Fetch | None = None, sleep: Callable[[float], None] = time.sleep) -> dict | None:
    """Merged metadata for an identifier, or None when no service knows it.

    Raises ValueError for something that is neither an arXiv id nor a DOI, and
    FetchError when the services could not be reached.
    """
    parsed = parse_identifier(identifier)
    if parsed is None:
        raise ValueError(f"not an arXiv id or a DOI: {identifier}")
    kind, value = parsed
    found: dict[str, dict] = {}
    warnings: list[str] = []

    def ask(name: str, call: Callable[[], dict | None]) -> dict:
        try:
            data = call()
        except RateLimited:
            raise
        except FetchError as exc:
            warnings.append(str(exc))
            data = None
        if data:
            found[name] = data
        return data or {}

    if kind == "arxiv":
        doi = ask("arxiv", lambda: from_arxiv(value, fetch, sleep)).get("doi")
        if doi:
            ask("crossref", lambda: from_crossref(doi, fetch, sleep))
        ask("openalex", lambda: from_openalex(openalex_work(fetch, sleep, doi=doi, arxiv=value)[0]))
        order = {"year": ("crossref", "arxiv", "openalex"), "venue": ("crossref", "openalex", "arxiv")}
        default = ("arxiv", "crossref", "openalex")
    else:
        ask("crossref", lambda: from_crossref(value, fetch, sleep))
        ask("openalex", lambda: from_openalex(openalex_work(fetch, sleep, doi=value)[0]))
        order, default = {}, ("crossref", "openalex")
    if not found:
        if warnings:
            raise FetchError("; ".join(warnings))
        return None
    meta: dict = {f: next((found[s][f] for s in order.get(f, default) if s in found and found[s].get(f)), None)
                  for f in FIELDS}
    meta["authors"] = meta["authors"] or []
    if kind == "arxiv":
        meta["arxiv"] = value
        meta["pdf_url"] = meta["pdf_url"] or arxiv_pdf_url(value)
    meta["sources"] = [s for s in ("arxiv", "crossref", "openalex") if s in found]
    meta["warnings"] = warnings
    return meta


# --------------------------------------------------------------------------
# Download
# --------------------------------------------------------------------------

def pdf_filename(meta: dict) -> str:
    """ "<FirstAuthor> <Year> - <Title>.pdf", without characters that break paths or wikilinks."""
    def clean(text: Any) -> str:
        return " ".join(re.sub(r'[:*?"<>|\[\]#^]', "", re.sub(r"[/\\]", " ", str(text))).split()).strip(". ")

    authors = meta.get("authors") or []
    first = clean(authors[0]).split()[-1] if authors and clean(authors[0]) else "Unknown"
    title = clean(meta.get("title") or "Untitled")[:150].rstrip(". ")
    return f"{first} {meta.get('year') or 'n.d.'} - {title}.pdf"


def known_source(records: list[dict], meta: dict) -> str | None:
    """Why the registry already has this paper, or None."""
    hits = registry.find(records, doi=meta.get("doi"), arxiv=meta.get("arxiv"), openalex=meta.get("openalex"),
                         sha256=meta.get("sha256"))
    return "; ".join(f"{r['id']} (same {field}): {r.get('raw')}" for field, r in hits) or None


def download(meta: dict, directory: Path, records: list[dict], fetch: Fetch | None = None,
             sleep: Callable[[float], None] = time.sleep, dry_run: bool = False) -> dict:
    """Save the paper's PDF into directory. Raises Refused when it must not or cannot be saved."""
    if (known := known_source(records, meta)):
        raise Refused(f"already registered: {known}")
    if not meta.get("pdf_url"):
        raise Refused("no open PDF is known for this paper")
    target = directory / pdf_filename(meta)
    if target.exists():
        raise Refused(f"file exists: {target}")
    if dry_run:
        return {"path": str(target), "url": meta["pdf_url"], "dry_run": True}
    reply = get(meta["pdf_url"], fetch, sleep)
    if reply.status != 200 or not reply.body.lstrip()[:5].startswith(b"%PDF"):
        raise Refused(f"not a PDF: {meta['pdf_url']} answered HTTP {reply.status}")
    if (known := known_source(records, {"sha256": hashlib.sha256(reply.body).hexdigest()})):
        raise Refused(f"already registered: {known}")
    directory.mkdir(parents=True, exist_ok=True)
    target.write_bytes(reply.body)
    return {"path": str(target), "url": meta["pdf_url"], "bytes": len(reply.body), "dry_run": False}


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _summary(meta: dict) -> list[str]:
    authors = meta["authors"]
    who = ", ".join(authors[:6]) + (f" and {len(authors) - 6} more" if len(authors) > 6 else "")
    abstract = meta.get("abstract") or ""
    lines = [f"{meta.get('title')}" + (f" ({meta['year']})" if meta.get("year") else ""),
             f"authors: {who or '-'}", f"venue: {meta.get('venue') or '-'}",
             "  ".join(f"{k}: {meta.get(k) or '-'}" for k in ("doi", "arxiv", "openalex")),
             f"pdf: {meta.get('pdf_url') or '-'}"]
    if abstract:
        lines.append("abstract: " + (abstract[:300].rstrip() + "..." if len(abstract) > 300 else abstract))
    return lines + [f"warning: {w}" for w in meta.get("warnings") or []]


def make_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Resolve a paper from an arXiv id or DOI.", parents=[registry.cli_parent()])
    parser.add_argument("identifier", help="arXiv id or URL, DOI or doi.org URL")
    parser.add_argument("--download", metavar="DIR", help='save the PDF there as "<FirstAuthor> <Year> - <Title>.pdf"')
    parser.add_argument("--dry-run", action="store_true", help="with --download: name the file without fetching or writing it")
    return parser


def _run(args: argparse.Namespace, fetch: Fetch | None, sleep: Callable[[float], None]) -> int:
    as_json = getattr(args, "json", False)
    parsed = parse_identifier(args.identifier)
    if parsed is None:
        raise registry.UsageError(f"not an arXiv id or a DOI: {args.identifier}")
    records = common.load_sources(registry.open_root(args)) if args.download else []

    def refuse(reason: str, meta: dict | None = None) -> int:
        payload = {**(meta or {}), "download": {"refused": reason}}
        print(json.dumps(payload, ensure_ascii=False, indent=2) if as_json else f"refused: {reason}")
        return 1

    if args.download and (known := known_source(records, {parsed[0]: parsed[1]})):
        return refuse(f"already registered: {known}")  # known before asking anyone
    try:
        meta = resolve(args.identifier, fetch, sleep)
        if meta is None:
            print(json.dumps({"found": False, "identifier": args.identifier}) if as_json
                  else f"not found: {parsed[0]} {parsed[1]}")
            return 1
        saved = download(meta, Path(args.download).expanduser(), records, fetch, sleep, args.dry_run) if args.download else None
    except Refused as exc:
        return refuse(str(exc), meta)
    except FetchError as exc:
        raise registry.UsageError(str(exc)) from None
    if saved:
        meta["download"] = saved
    if as_json:
        print(json.dumps(meta, ensure_ascii=False, indent=2))
    else:
        note = [("would save: " if saved["dry_run"] else "saved: ") + saved["path"]] if saved else []
        print("\n".join(_summary(meta) + note))
    return 0


def main(argv: list[str] | None = None, fetch: Fetch | None = None, sleep: Callable[[float], None] = time.sleep) -> int:
    args = make_parser().parse_args(argv)
    return registry.run_cli(lambda: _run(args, fetch, sleep))


if __name__ == "__main__":
    sys.exit(main())
