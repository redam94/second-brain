import contextlib
import io
import json
import os
import shutil
import unittest
from unittest import mock

import citations
import common
import resolve
from helpers import make_vault, note

START, END = common.block_markers("citations")
OV = {"a": "Research/T/Alpha/Alpha 2020 - Overview.md", "b": "Research/T/Beta/Beta 2019 - Overview.md",
      "c": "Research/T/Gamma/Gamma 2021 - Overview.md"}


def ok(body):
    return resolve.Response(200, json.dumps(body).encode(), {})


def work(wid, title, year, refs=()):
    return {"id": f"https://openalex.org/{wid}", "doi": None, "title": title, "publication_year": year,
            "referenced_works": [f"https://openalex.org/{r}" for r in refs]}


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
                return answer
        return resolve.Response(404, b"not found", {})


def routes():
    return {
        "works/doi:10.1000/a?": ok(work("W1", "Alpha", 2020, ["W3", "W99", "W2"])),
        "works/doi:10.48550/arxiv.2001.00001?": ok(work("W2", "Beta", 2019)),
        "works?search=gamma": ok({"results": [work("W8", "Gamma Rays", 2021), work("W3", "Gamma rays in marketing.", 2022, ["W2"])]}),
        "works/doi:10.1000/d?": ok(work("W4", "Delta", 2018, ["W1"])),
    }


def record(sid, **fields):
    base = {"id": sid, "title": sid.title(), "authors": [], "year": 2020, "source_type": "paper",
            "raw": f"Research/T/raw/{sid}.pdf", "sha256": sid * 8, "bytes": 1, "doi": None, "arxiv": None,
            "openalex": None, "url": None, "date_ingested": "2026-01-01", "overview": OV.get(sid),
            "notes": [OV[sid]] if sid in OV else []}
    return {**base, **fields}


def overview(title, tail="## See Also\n\n- [[Somewhere]]\n"):
    return note(title, body="> [!summary]\n> Summary.\n\n## Overview\n\nText.\n\n" + tail,
                tags=["source/ingested", "topic/test", "type/overview", "doc/paper"])


def run(*argv, fetch=None, sleep=None):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = citations.main([str(a) for a in argv], fetch=fetch or FakeFetch({}), sleep=sleep or (lambda s: None))
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue(), err.getvalue()


class CitationsCase(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.dict(os.environ, {"VAULT_TODAY": "2026-03-04"})
        patcher.start()
        self.addCleanup(patcher.stop)
        os.environ.pop("VAULT_ROOT", None)

    def vault(self, records=None, files=None):
        base = {OV["a"]: overview("Alpha 2020 - Overview"), OV["b"]: overview("Beta 2019 - Overview"),
                OV["c"]: overview("Gamma 2021 - Overview", tail="")}
        root = make_vault(base if files is None else files)
        self.addCleanup(shutil.rmtree, root)
        common.save_sources(root, records if records is not None else [
            record("a", doi="10.1000/a"), record("b", arxiv="2001.00001", year=2019),
            record("c", title="Gamma Rays in Marketing", year=2021), record("d", doi="10.1000/d", year=2018)])
        return root

    def cache(self, root):
        return json.loads((root / common.CITATIONS_FILE).read_text(encoding="utf-8"))

    def openalex_ids(self, root):
        return {r["id"]: r["openalex"] for r in common.load_sources(root)}


class FetchTest(CitationsCase):
    def test_fetch_resolves_by_doi_arxiv_and_title_and_stores_ids_and_references(self):
        root = self.vault()
        before = {r["id"]: r for r in common.load_sources(root)}
        fetch = FakeFetch(routes())
        code, out, _ = run("fetch", "--root", root, fetch=fetch)
        self.assertEqual(code, 0, out)
        self.assertIn("resolved: 4", out)
        self.assertEqual(self.openalex_ids(root), {"a": "W1", "b": "W2", "c": "W3", "d": "W4"})
        for rec in common.load_sources(root):  # nothing but the OpenAlex id changes in the registry
            self.assertEqual({**rec, "openalex": None}, before[rec["id"]])
        works = self.cache(root)["works"]
        self.assertEqual(works["a"], {"openalex": "W1", "matched_by": "doi", "references": ["W2", "W3", "W99"],
                                      "fetched": "2026-03-04", "key": ["10.1000/a", None, "A", 2020]})
        self.assertEqual((works["b"]["matched_by"], works["b"]["references"]), ("arxiv", []))
        self.assertEqual((works["c"]["openalex"], works["c"]["matched_by"], works["c"]["references"]), ("W3", "title", ["W2"]))
        self.assertEqual(works["d"]["references"], ["W1"])

    def test_title_search_needs_similarity_of_090_and_year_within_one(self):
        cases = {
            "similar title, same year": (record("c", title="Gamma Rays in Marketing", year=2021),
                                         [work("W3", "Gamma Rays in Marketing Research Today", 2021)]),
            "same title, year two off": (record("c", title="Gamma Rays in Marketing", year=2021),
                                         [work("W3", "Gamma Rays in Marketing", 2023)]),
            "same title, registry has no year": (record("c", title="Gamma Rays in Marketing", year=None),
                                                 [work("W3", "Gamma Rays in Marketing", 2021)]),
            "same title, work has no year": (record("c", title="Gamma Rays in Marketing", year=2021),
                                             [work("W3", "Gamma Rays in Marketing", None)]),
        }
        for name, (rec, results) in cases.items():
            with self.subTest(name):
                root = self.vault([rec])
                code, out, _ = run("fetch", "--root", root, fetch=FakeFetch({"works?search=": ok({"results": results})}))
                self.assertEqual(code, 0)
                self.assertIn("unresolved: 1", out)
                self.assertEqual(self.openalex_ids(root), {"c": None})
                self.assertEqual((self.cache(root)["works"]["c"]["openalex"], self.cache(root)["works"]["c"]["references"]), (None, []))

    def test_rerun_fetches_only_what_is_missing(self):
        root = self.vault()
        run("fetch", "--root", root, fetch=FakeFetch(routes()))
        snapshot = {p: (root / p).read_bytes() for p in (common.CITATIONS_FILE, common.SOURCES_FILE)}
        again = FakeFetch(routes())
        code, out, _ = run("fetch", "--root", root, fetch=again)
        self.assertEqual((code, again.urls), (0, []))
        self.assertIn("cached: 4", out)
        self.assertEqual({p: (root / p).read_bytes() for p in snapshot}, snapshot)

        # An id lost from the registry comes back from the cache without asking anyone.
        common.save_sources(root, [dict(r, openalex=None) if r["id"] == "b" else r for r in common.load_sources(root)])
        offline = FakeFetch({})
        self.assertEqual(run("fetch", "--root", root, fetch=offline)[0], 0)
        self.assertEqual((offline.urls, self.openalex_ids(root)["b"]), ([], "W2"))

        common.save_sources(root, common.load_sources(root) + [record("e", doi="10.1000/e")])
        new = FakeFetch({"works/doi:10.1000/e?": ok(work("W5", "Echo", 2020, ["W1"]))})
        code, out, _ = run("fetch", "--root", root, fetch=new)
        self.assertEqual(code, 0)
        self.assertEqual(len(new.urls), 1)
        self.assertEqual(self.openalex_ids(root)["e"], "W5")

    def test_unresolved_sources_are_cached_until_retry_or_new_identifiers(self):
        root = self.vault([record("x", title="Unknown Thing", year=2020)])
        run("fetch", "--root", root, fetch=FakeFetch({}))
        quiet = FakeFetch({})
        self.assertEqual(run("fetch", "--root", root, fetch=quiet)[0], 0)
        self.assertEqual(quiet.urls, [])
        retry = FakeFetch({})
        run("fetch", "--retry", "--root", root, fetch=retry)
        self.assertEqual(len(retry.urls), 1)
        common.save_sources(root, [record("x", title="Unknown Thing", year=2020, doi="10.1000/x")])
        found = FakeFetch({"works/doi:10.1000/x?": ok(work("W7", "Unknown Thing", 2020))})
        run("fetch", "--root", root, fetch=found)
        self.assertEqual(self.openalex_ids(root), {"x": "W7"})

    def test_limit_bounds_the_sources_fetched_in_one_run(self):
        root = self.vault()
        first = FakeFetch(routes())
        code, out, _ = run("fetch", "--limit", "2", "--root", root, fetch=first)
        self.assertEqual(code, 0)
        self.assertIn("remaining: 2", out)
        self.assertEqual(self.openalex_ids(root), {"a": "W1", "b": "W2", "c": None, "d": None})
        code, out, _ = run("fetch", "--limit", "5", "--root", root, fetch=FakeFetch(routes()))
        self.assertIn("remaining: 0", out)
        self.assertEqual(self.openalex_ids(root), {"a": "W1", "b": "W2", "c": "W3", "d": "W4"})

    def test_backs_off_on_429(self):
        root = self.vault([record("a", doi="10.1000/a")])
        answers = [resolve.Response(429, b"", {"Retry-After": "3"}), resolve.Response(429, b"", {}), routes()["works/doi:10.1000/a?"]]
        waits = []
        code, _, _ = run("fetch", "--root", root, fetch=FakeFetch({"works/doi:10.1000/a?": answers}), sleep=waits.append)
        self.assertEqual(code, 0)
        self.assertEqual(waits, [3.0, 2.0])
        self.assertEqual(self.openalex_ids(root), {"a": "W1"})

    def test_persistent_429_stops_the_run_and_keeps_progress(self):
        root = self.vault()
        table = routes()
        table["works/doi:10.48550/arxiv.2001.00001?"] = resolve.Response(429, b"", {})
        waits = []
        code, _, err = run("fetch", "--root", root, fetch=FakeFetch(table), sleep=waits.append)
        self.assertEqual(code, 2)
        self.assertIn("rate limited", err)
        self.assertEqual(waits, [1.0, 2.0, 4.0, 8.0])
        self.assertEqual(self.openalex_ids(root), {"a": "W1", "b": None, "c": None, "d": None})
        self.assertEqual(sorted(self.cache(root)["works"]), ["a"])

    def test_fetch_dry_run_asks_nobody_and_writes_nothing(self):
        root = self.vault()
        registry_before = (root / common.SOURCES_FILE).read_bytes()
        fetch = FakeFetch(routes())
        code, out, _ = run("fetch", "--dry-run", "--root", root, fetch=fetch)
        self.assertEqual(code, 0)
        self.assertIn("would fetch: 4", out)
        self.assertEqual(fetch.urls, [])
        self.assertFalse((root / common.CITATIONS_FILE).exists())
        self.assertEqual((root / common.SOURCES_FILE).read_bytes(), registry_before)

    def test_requests_carry_no_personal_data_and_notes_stay_untouched(self):
        root = self.vault()
        notes_before = {p: (root / p).read_bytes() for p in OV.values()}
        fetch = FakeFetch(routes())
        run("fetch", "--root", root, fetch=fetch)
        self.assertEqual(len(fetch.urls), 4)
        for url in fetch.urls:
            self.assertTrue(url.startswith("https://api.openalex.org/works"), url)
            for forbidden in ("mailto", "@", "api_key"):
                self.assertNotIn(forbidden, url)
        self.assertEqual({p: (root / p).read_bytes() for p in OV.values()}, notes_before)


class ApplyTest(CitationsCase):
    def fetched(self, **kwargs):
        root = self.vault(**kwargs)
        run("fetch", "--root", root, fetch=FakeFetch(routes()))
        return root

    def block(self, *lines):
        return START + "\n## Citation Links\n\n" + "\n\n".join(lines) + "\n" + END + "\n"

    def test_apply_writes_citation_links_into_each_overview(self):
        root = self.fetched()
        before = {k: (root / p).read_text(encoding="utf-8") for k, p in OV.items()}
        code, out, _ = run("apply", "--root", root, "--json")
        self.assertEqual(code, 0, out)
        report = json.loads(out)
        self.assertEqual((report["edges"], report["changed"], report["skipped_no_overview"]),
                         (4, sorted(OV.values()), ["d"]))
        head, see_also = before["a"].split("## See Also")
        # D cites A but has no overview note, so A gets no "Cited by" line.
        self.assertEqual((root / OV["a"]).read_text(encoding="utf-8"),
                         head + self.block("Cites: [[Beta 2019 - Overview]], [[Gamma 2021 - Overview]]") + "\n## See Also" + see_also)
        head, see_also = before["b"].split("## See Also")
        self.assertEqual((root / OV["b"]).read_text(encoding="utf-8"),
                         head + self.block("Cited by: [[Alpha 2020 - Overview]], [[Gamma 2021 - Overview]]") + "\n## See Also" + see_also)
        # No "## See Also" in this note: the block goes at the end.
        self.assertEqual((root / OV["c"]).read_text(encoding="utf-8"),
                         before["c"].rstrip("\n") + "\n\n" + self.block("Cites: [[Beta 2019 - Overview]]",
                                                                         "Cited by: [[Alpha 2020 - Overview]]"))

    def test_apply_is_idempotent(self):
        root = self.fetched()
        run("apply", "--root", root)
        first = {p: (root / p).read_bytes() for p in OV.values()}
        code, out, _ = run("apply", "--root", root, "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["changed"], [])
        self.assertEqual({p: (root / p).read_bytes() for p in OV.values()}, first)

    def test_apply_dry_run_reports_without_writing(self):
        root = self.fetched()
        before = {p: (root / p).read_bytes() for p in OV.values()}
        code, out, _ = run("apply", "--dry-run", "--root", root)
        self.assertEqual(code, 0)
        self.assertIn("would change 3", out)
        self.assertIn("skipped (no overview note): 1", out)
        self.assertEqual({p: (root / p).read_bytes() for p in OV.values()}, before)

    def test_apply_updates_and_removes_blocks_when_edges_change(self):
        root = self.fetched()
        original_b = (root / OV["b"]).read_text(encoding="utf-8")
        run("apply", "--root", root)
        cache = self.cache(root)
        cache["works"]["a"]["references"] = ["W3"]
        cache["works"]["c"]["references"] = []
        (root / common.CITATIONS_FILE).write_text(json.dumps(cache), encoding="utf-8")
        code, out, _ = run("apply", "--root", root, "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["changed"], sorted(OV.values()))
        self.assertIn(self.block("Cites: [[Gamma 2021 - Overview]]"), (root / OV["a"]).read_text(encoding="utf-8"))
        self.assertEqual((root / OV["b"]).read_text(encoding="utf-8"), original_b)
        self.assertIn(self.block("Cited by: [[Alpha 2020 - Overview]]"), (root / OV["c"]).read_text(encoding="utf-8"))

    def test_apply_links_by_path_when_the_note_name_is_ambiguous(self):
        files = {"Research/T/Alpha/Overview.md": overview("Alpha Overview"), "Research/T/Beta/Overview.md": overview("Beta Overview")}
        root = self.vault(files=files, records=[
            record("a", doi="10.1000/a", overview="Research/T/Alpha/Overview.md"),
            record("b", arxiv="2001.00001", overview="Research/T/Beta/Overview.md")])
        run("fetch", "--root", root, fetch=FakeFetch(routes()))
        run("apply", "--root", root)
        self.assertIn("Cites: [[Research/T/Beta/Overview|Beta Overview]]\n",
                      (root / "Research/T/Alpha/Overview.md").read_text(encoding="utf-8"))
        self.assertIn("Cited by: [[Research/T/Alpha/Overview|Alpha Overview]]\n",
                      (root / "Research/T/Beta/Overview.md").read_text(encoding="utf-8"))

    def test_apply_merges_sources_that_share_an_overview_and_never_links_a_note_to_itself(self):
        root = self.vault(records=[
            record("a", doi="10.1000/a"), record("b", arxiv="2001.00001", overview=OV["a"]),
            record("c", title="Gamma Rays in Marketing", year=2021)])
        run("fetch", "--root", root, fetch=FakeFetch(routes()))
        code, out, _ = run("apply", "--root", root, "--json")
        self.assertEqual(json.loads(out)["changed"], [OV["a"], OV["c"]])
        self.assertIn(self.block("Cites: [[Gamma 2021 - Overview]]", "Cited by: [[Gamma 2021 - Overview]]"),
                      (root / OV["a"]).read_text(encoding="utf-8"))
        self.assertNotIn(START, (root / OV["b"]).read_text(encoding="utf-8"))

    def test_apply_before_any_fetch_changes_nothing(self):
        root = self.vault()
        code, out, _ = run("apply", "--root", root, "--json")
        self.assertEqual(code, 0)
        self.assertEqual((json.loads(out)["edges"], json.loads(out)["changed"]), (0, []))


class StatsTest(CitationsCase):
    def test_stats_counts_resolved_unresolved_and_edges(self):
        root = self.vault()
        code, out, _ = run("stats", "--root", root, "--json")
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out), {"sources": 4, "resolved": 0, "unresolved": 0, "not_fetched": 4, "edges": 0})
        table = routes()
        del table["works?search=gamma"]
        run("fetch", "--root", root, fetch=FakeFetch(table))
        code, out, _ = run("stats", "--root", root, "--json")
        self.assertEqual(json.loads(out), {"sources": 4, "resolved": 3, "unresolved": 1, "not_fetched": 0, "edges": 2})
        code, out, _ = run("stats", "--root", root)
        self.assertEqual(code, 0)
        for line in ("resolved: 3", "unresolved: 1", "edges inside the vault: 2"):
            self.assertIn(line, out)


if __name__ == "__main__":
    unittest.main()
