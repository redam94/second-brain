import contextlib
import io
import json
import shutil
import ssl
import unittest
from unittest import mock

import common
import resolve
from helpers import make_vault

ARXIV_ATOM = """<?xml version='1.0' encoding='UTF-8'?>
<feed xmlns:arxiv="http://arxiv.org/schemas/atom" xmlns="http://www.w3.org/2005/Atom">
  <entry>
    <id>http://arxiv.org/abs/1806.07366v6</id>
    <title>Neural Ordinary
  Differential Equations</title>
    <summary>We introduce a new family
of deep neural network models.</summary>
    <published>2018-06-19T17:50:12Z</published>
    <link href="https://arxiv.org/abs/1806.07366v6" rel="alternate" type="text/html"/>
    <link href="https://arxiv.org/pdf/1806.07366v6" rel="related" type="application/pdf" title="pdf"/>
    <author><name>Ricky T. Q. Chen</name></author>
    <author><name>Yulia Rubanova</name></author>
    %s
  </entry>
</feed>
"""
ARXIV_EMPTY = "<?xml version='1.0'?><feed xmlns=\"http://www.w3.org/2005/Atom\"></feed>"

OPENALEX_NODE = {
    "id": "https://openalex.org/W2808746463",
    "doi": "https://doi.org/10.48550/arxiv.1806.07366",
    "title": "Neural Ordinary Differential Equations",
    "publication_year": 2018,
    "authorships": [{"author": {"display_name": "Ricky T. Q. Chen"}}],
    "primary_location": {"source": {"display_name": "arXiv (Cornell University)"}, "pdf_url": None},
    "best_oa_location": {"pdf_url": "https://arxiv.org/pdf/1806.07366"},
    "ids": {"arxiv": "https://arxiv.org/abs/1806.07366"},
    "abstract_inverted_index": {"OpenAlex": [0], "abstract": [1]},
    "referenced_works": [],
}
CROSSREF_BART = {"status": "ok", "message": {
    "DOI": "10.1214/09-aoas285",
    "title": ["BART: Bayesian additive <i>regression</i> trees"],
    "author": [{"given": "Hugh A.", "family": "Chipman"}, {"given": "Edward I.", "family": "George"},
               {"name": "The BART Group"}],
    "issued": {"date-parts": [[2010, 3, 1]]},
    "container-title": ["The Annals of Applied Statistics"],
    "abstract": "<jats:p>We develop a Bayesian “sum-of-trees” model.</jats:p>",
}}
OPENALEX_BART = {
    "id": "https://openalex.org/W2126292488",
    "doi": "https://doi.org/10.1214/09-aoas285",
    "title": "BART: Bayesian additive regression trees",
    "publication_year": 2010,
    "authorships": [{"author": {"display_name": "Hugh A. Chipman"}}],
    "primary_location": {"source": {"display_name": "The Annals of Applied Statistics"},
                         "pdf_url": "https://projecteuclid.org/bart.pdf"},
    "best_oa_location": {"pdf_url": "https://projecteuclid.org/bart.pdf"},
    "ids": {"arxiv": "https://arxiv.org/abs/0806.3286"},
    "abstract_inverted_index": {"From": [0], "OpenAlex.": [1]},
}
PDF_BYTES = b"%PDF-1.5\nfake body\n"


def ok(body):
    if not isinstance(body, (bytes, str)):
        body = json.dumps(body)
    return resolve.Response(200, body.encode() if isinstance(body, str) else body, {})


class FakeFetch:
    """Stands in for the network: the first route whose key is in the URL answers; anything else is a 404."""

    def __init__(self, routes):
        self.routes = {k: (list(v) if isinstance(v, list) else v) for k, v in routes.items()}
        self.urls = []

    def __call__(self, url):
        self.urls.append(url)
        for key, answer in self.routes.items():
            if key in url:
                if isinstance(answer, list):
                    answer = answer.pop(0) if len(answer) > 1 else answer[0]
                if isinstance(answer, Exception):
                    raise answer
                return answer
        return resolve.Response(404, b"not found", {})


def run(*argv, fetch, sleep=None):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = resolve.main([str(a) for a in argv], fetch=fetch, sleep=sleep or (lambda s: None))
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue(), err.getvalue()


def arxiv_routes(extra=""):
    return {"export.arxiv.org/api/query?id_list=1806.07366": ok(ARXIV_ATOM % extra),
            "api.openalex.org/works/doi:10.48550/arxiv.1806.07366": ok(OPENALEX_NODE),
            "arxiv.org/pdf/1806.07366": ok(PDF_BYTES)}


def doi_routes():
    return {"api.crossref.org/works/10.1214/09-aoas285": ok(CROSSREF_BART),
            "api.openalex.org/works/doi:10.1214/09-aoas285": ok(OPENALEX_BART),
            "projecteuclid.org/bart.pdf": ok(PDF_BYTES)}


class ResolveTest(unittest.TestCase):
    def test_arxiv_identifier_in_every_spelling_returns_all_fields(self):
        for spelling in ["1806.07366", "arXiv:1806.07366v6", "https://arxiv.org/abs/1806.07366v2",
                         "https://arxiv.org/pdf/1806.07366.pdf", "10.48550/arXiv.1806.07366"]:
            with self.subTest(spelling=spelling):
                fetch = FakeFetch(arxiv_routes())
                code, out, _ = run(spelling, "--json", fetch=fetch)
                self.assertEqual(code, 0, out)
                meta = json.loads(out)
                self.assertEqual({k: meta[k] for k in resolve.FIELDS}, {
                    "title": "Neural Ordinary Differential Equations",
                    "authors": ["Ricky T. Q. Chen", "Yulia Rubanova"],
                    "year": 2018,
                    "venue": "arXiv (Cornell University)",
                    "abstract": "We introduce a new family of deep neural network models.",
                    "doi": "10.48550/arxiv.1806.07366",
                    "arxiv": "1806.07366",
                    "openalex": "W2808746463",
                    "pdf_url": "https://arxiv.org/pdf/1806.07366",
                })

    def test_doi_identifier_merges_crossref_and_openalex(self):
        for spelling in ["10.1214/09-AOAS285", "https://doi.org/10.1214/09-AOAS285", "doi:10.1214/09-aoas285"]:
            with self.subTest(spelling=spelling):
                code, out, _ = run(spelling, "--json", fetch=FakeFetch(doi_routes()))
                self.assertEqual(code, 0, out)
                meta = json.loads(out)
                self.assertEqual({k: meta[k] for k in resolve.FIELDS}, {
                    "title": "BART: Bayesian additive regression trees",
                    "authors": ["Hugh A. Chipman", "Edward I. George", "The BART Group"],
                    "year": 2010,
                    "venue": "The Annals of Applied Statistics",
                    "abstract": "We develop a Bayesian “sum-of-trees” model.",
                    "doi": "10.1214/09-aoas285",
                    "arxiv": "0806.3286",
                    "openalex": "W2126292488",
                    "pdf_url": "https://projecteuclid.org/bart.pdf",
                })

    def test_published_arxiv_paper_takes_year_and_venue_from_the_journal(self):
        routes = arxiv_routes("<arxiv:doi>10.1214/09-AOAS285</arxiv:doi><arxiv:journal_ref>Ann. Appl. Stat. 4 (2010)</arxiv:journal_ref>")
        routes.update(doi_routes())
        code, out, _ = run("1806.07366", "--json", fetch=FakeFetch(routes))
        self.assertEqual(code, 0)
        meta = json.loads(out)
        self.assertEqual((meta["title"], meta["year"], meta["venue"], meta["doi"], meta["arxiv"], meta["pdf_url"]),
                         ("Neural Ordinary Differential Equations", 2010, "The Annals of Applied Statistics",
                          "10.1214/09-aoas285", "1806.07366", "https://arxiv.org/pdf/1806.07366"))

    def test_human_output_is_short(self):
        code, out, _ = run("1806.07366", fetch=FakeFetch(arxiv_routes()))
        self.assertEqual(code, 0)
        self.assertIn("Neural Ordinary Differential Equations (2018)", out)
        self.assertIn("arxiv: 1806.07366", out)
        self.assertLess(len(out.splitlines()), 12)

    def test_unknown_identifier_exits_1(self):
        fetch = FakeFetch({"export.arxiv.org": ok(ARXIV_EMPTY)})
        code, out, _ = run("2301.99999", fetch=fetch)
        self.assertEqual(code, 1)
        self.assertIn("not found", out)
        self.assertEqual(run("10.9999/nothing.here", fetch=FakeFetch({}))[0], 1)

    def test_bad_identifier_is_a_usage_error_and_makes_no_request(self):
        fetch = FakeFetch({})
        code, _, err = run("Some Paper Title", fetch=fetch)
        self.assertEqual(code, 2)
        self.assertIn("arXiv id or a DOI", err)
        self.assertEqual(fetch.urls, [])

    def test_network_failure_is_an_environment_error(self):
        fetch = FakeFetch({"arxiv.org": resolve.FetchError("connection refused"),
                           "openalex.org": resolve.FetchError("connection refused")})
        code, _, err = run("1806.07366", fetch=fetch)
        self.assertEqual(code, 2)
        self.assertIn("connection refused", err)

    def test_one_service_failing_still_returns_the_others(self):
        routes = doi_routes()
        routes["api.crossref.org"] = resolve.Response(500, b"oops", {})
        fetch = FakeFetch({"api.crossref.org": routes["api.crossref.org"], **routes})
        code, out, _ = run("10.1214/09-AOAS285", "--json", fetch=fetch)
        self.assertEqual(code, 0)
        meta = json.loads(out)
        self.assertEqual((meta["title"], meta["authors"], meta["abstract"]),
                         ("BART: Bayesian additive regression trees", ["Hugh A. Chipman"], "From OpenAlex."))
        self.assertEqual(len(meta["warnings"]), 1)

    def test_requests_carry_no_personal_data(self):
        fetch = FakeFetch({**arxiv_routes("<arxiv:doi>10.1214/09-AOAS285</arxiv:doi>"), **doi_routes()})
        run("1806.07366", fetch=fetch)
        self.assertGreaterEqual(len(fetch.urls), 3)
        for url in fetch.urls:
            self.assertNotIn("mailto", url)
            self.assertNotIn("@", url)
            self.assertNotIn("api_key", url)
        seen = {}

        class Reply:
            status, headers = 200, {}

            def read(self):
                return b"{}"

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        def fake_urlopen(request, timeout=None, context=None):
            seen.update(request.header_items())
            seen["context"] = context
            return Reply()

        with mock.patch("urllib.request.urlopen", fake_urlopen):
            self.assertEqual(resolve.http_get("https://api.openalex.org/works/W1").status, 200)
        context = seen.pop("context")
        self.assertEqual(seen.get("User-agent"), resolve.USER_AGENT)
        self.assertNotIn("@", " ".join(seen.values()))
        self.assertNotIn("From", seen)
        # Certificates are always verified, also when the CA bundle had to be found by hand.
        self.assertEqual((context.verify_mode, context.check_hostname), (ssl.CERT_REQUIRED, True))
        self.assertEqual((resolve.ssl_context().verify_mode, resolve.ssl_context().check_hostname), (ssl.CERT_REQUIRED, True))

    def test_backs_off_on_429_then_succeeds(self):
        routes = arxiv_routes()
        limited = resolve.Response(429, b"slow down", {"Retry-After": "7"})
        routes["api.openalex.org"] = [limited, resolve.Response(429, b"", {}), ok(OPENALEX_NODE)]
        fetch = FakeFetch({"api.openalex.org": routes["api.openalex.org"], **routes})
        waits = []
        code, out, _ = run("1806.07366", "--json", fetch=fetch, sleep=waits.append)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["openalex"], "W2808746463")
        self.assertEqual(waits, [7.0, 2.0])

    def test_gives_up_after_repeated_429(self):
        fetch = FakeFetch({"arxiv.org": resolve.Response(429, b"", {}), "openalex.org": resolve.Response(429, b"", {})})
        waits = []
        code, _, err = run("1806.07366", fetch=fetch, sleep=waits.append)
        self.assertEqual(code, 2)
        self.assertIn("rate limited", err)
        self.assertEqual(waits[:resolve.MAX_RETRIES], [1.0, 2.0, 4.0, 8.0])


class DownloadTest(unittest.TestCase):
    def vault(self, records=()):
        root = make_vault({})
        self.addCleanup(shutil.rmtree, root)
        if records:
            common.save_sources(root, records)
        return root

    def record(self, **fields):
        base = {"id": "known", "title": "Known", "authors": [], "year": None, "source_type": "paper",
                "raw": "Research/T/raw/known.pdf", "sha256": "0" * 64, "bytes": 1, "doi": None, "arxiv": None,
                "openalex": None, "url": None, "date_ingested": "2026-01-01", "overview": None, "notes": []}
        return {**base, **fields}

    def test_download_saves_the_pdf_under_the_vault_file_name(self):
        root = self.vault()
        target = root / "Inbox"
        code, out, _ = run("1806.07366", "--download", target, "--root", root, fetch=FakeFetch(arxiv_routes()))
        self.assertEqual(code, 0, out)
        saved = target / "Chen 2018 - Neural Ordinary Differential Equations.pdf"
        self.assertEqual(saved.read_bytes(), PDF_BYTES)
        self.assertIn(str(saved), out)
        self.assertEqual([p.name for p in target.iterdir()], [saved.name])

    def test_file_name_drops_characters_that_break_paths_and_wikilinks(self):
        meta = {"title": 'BART: Bayesian/additive "regression" trees [v2] #1?', "year": 2010,
                "authors": ["Hugh A. Chipman", "Edward I. George"]}
        self.assertEqual(resolve.pdf_filename(meta), "Chipman 2010 - BART Bayesian additive regression trees v2 1.pdf")
        self.assertEqual(resolve.pdf_filename({"title": "T", "year": None, "authors": []}), "Unknown n.d. - T.pdf")

    def test_download_refuses_a_registered_identifier_before_any_request(self):
        root = self.vault([self.record(arxiv="1806.07366")])
        fetch = FakeFetch(arxiv_routes())
        code, out, _ = run("https://arxiv.org/abs/1806.07366v3", "--download", root / "Inbox", "--root", root, fetch=fetch)
        self.assertEqual(code, 1)
        self.assertIn("already registered", out)
        self.assertIn("known", out)
        self.assertEqual(fetch.urls, [])
        self.assertFalse((root / "Inbox").exists())

    def test_download_refuses_when_the_resolved_paper_is_registered_under_another_identifier(self):
        root = self.vault([self.record(doi="10.1214/09-aoas285")])
        routes = {**arxiv_routes("<arxiv:doi>10.1214/09-AOAS285</arxiv:doi>"), **doi_routes()}
        fetch = FakeFetch(routes)
        code, out, _ = run("1806.07366", "--download", root / "Inbox", "--root", root, fetch=fetch)
        self.assertEqual(code, 1)
        self.assertIn("already registered", out)
        self.assertFalse(any("arxiv.org/pdf" in u for u in fetch.urls))
        self.assertFalse((root / "Inbox").exists())

    def test_download_refuses_content_that_is_registered_or_not_a_pdf_or_already_there(self):
        import hashlib
        root = self.vault([self.record(sha256=hashlib.sha256(PDF_BYTES).hexdigest())])
        code, out, _ = run("1806.07366", "--download", root / "Inbox", "--root", root, fetch=FakeFetch(arxiv_routes()))
        self.assertEqual(code, 1)
        self.assertIn("already registered", out)
        self.assertFalse((root / "Inbox").exists())

        root = self.vault()
        routes = arxiv_routes()
        routes["arxiv.org/pdf/1806.07366"] = ok("<html>Access denied</html>")
        code, out, _ = run("1806.07366", "--download", root / "Inbox", "--root", root, fetch=FakeFetch(routes))
        self.assertEqual(code, 1)
        self.assertIn("not a PDF", out)
        self.assertFalse((root / "Inbox").exists())

        existing = root / "Inbox" / "Chen 2018 - Neural Ordinary Differential Equations.pdf"
        existing.parent.mkdir()
        existing.write_bytes(b"mine")
        code, out, _ = run("1806.07366", "--download", root / "Inbox", "--root", root, fetch=FakeFetch(arxiv_routes()))
        self.assertEqual(code, 1)
        self.assertIn("exists", out)
        self.assertEqual(existing.read_bytes(), b"mine")

    def test_download_without_an_open_pdf_exits_1(self):
        root = self.vault()
        routes = doi_routes()
        closed = dict(OPENALEX_BART, best_oa_location=None, ids={}, primary_location={"source": {"display_name": "AoAS"}})
        routes["api.openalex.org/works/doi:10.1214/09-aoas285"] = ok(closed)
        code, out, _ = run("10.1214/09-AOAS285", "--download", root / "Inbox", "--root", root, fetch=FakeFetch(routes))
        self.assertEqual(code, 1)
        self.assertIn("no open PDF", out)

    def test_download_dry_run_writes_nothing(self):
        root = self.vault()
        fetch = FakeFetch(arxiv_routes())
        code, out, _ = run("1806.07366", "--download", root / "Inbox", "--dry-run", "--root", root, "--json", fetch=fetch)
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(out)["download"]["dry_run"])
        self.assertTrue(json.loads(out)["download"]["path"].endswith("Chen 2018 - Neural Ordinary Differential Equations.pdf"))
        self.assertFalse((root / "Inbox").exists())
        self.assertFalse(any("arxiv.org/pdf" in u for u in fetch.urls))


if __name__ == "__main__":
    unittest.main()
