import contextlib
import hashlib
import io
import json
import os
import shutil
import unittest
from unittest import mock

import common
import registry
from helpers import make_vault, note

RAW = "Research/Topic/raw/Smith Jones 2020 - A Great Paper.pdf"
RAW_BYTES = b"%PDF-1.4 not a real pdf"


def run(*argv):
    """Run the registry CLI; return (exit code, stdout, stderr)."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = registry.main([str(a) for a in argv])
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue(), err.getvalue()


def overview(title="Smith 2020 - A Great Paper - Overview", source="[[raw/Smith Jones 2020 - A Great Paper.pdf]]", **fields):
    fields.setdefault("tags", ["source/ingested", "topic/test", "type/overview", "doc/paper"])
    return note(title, source=source, **fields)


class RegistryCase(unittest.TestCase):
    def vault(self, files):
        root = make_vault(files)
        self.addCleanup(shutil.rmtree, root)
        return root

    def setUp(self):
        patcher = mock.patch.dict(os.environ, {"VAULT_TODAY": "2026-03-04"})
        patcher.start()
        self.addCleanup(patcher.stop)
        os.environ.pop("VAULT_ROOT", None)

    def paper_vault(self, extra=None):
        files = {
            RAW: RAW_BYTES,
            "Research/Topic/Paper/Smith 2020 - A Great Paper - Overview.md": overview(date_ingested="2026-02-10"),
            "Research/Topic/Paper/Smith 2020 - Methods.md": note("Smith 2020 - Methods", date_ingested="2026-02-01",
                                                                 source="[[raw/Smith Jones 2020 - A Great Paper.pdf]]"),
        }
        files.update(extra or {})
        return self.vault(files)

    def sources(self, root):
        return {r["id"]: r for r in common.load_sources(root)}


class BuildTest(RegistryCase):
    def test_build_writes_one_record_per_raw_file_with_every_field(self):
        root = self.paper_vault()
        code, out, _ = run("build", "--root", root)
        self.assertEqual(code, 0)
        self.assertIn("sources: 1", out)
        records = common.load_sources(root)
        self.assertEqual(records, [{
            "id": "smith-jones-2020-a-great-paper",
            "title": "A Great Paper",
            "authors": ["Smith", "Jones"],
            "year": 2020,
            "source_type": "paper",
            "raw": RAW,
            "sha256": hashlib.sha256(RAW_BYTES).hexdigest(),
            "bytes": len(RAW_BYTES),
            "doi": None,
            "arxiv": None,
            "openalex": None,
            "url": None,
            "date_ingested": "2026-02-01",
            "overview": "Research/Topic/Paper/Smith 2020 - A Great Paper - Overview.md",
            "notes": ["Research/Topic/Paper/Smith 2020 - A Great Paper - Overview.md",
                      "Research/Topic/Paper/Smith 2020 - Methods.md"],
        }])

    def test_build_resolves_list_sources_from_the_note_location(self):
        root = self.vault({
            "Research/Topic/raw/a.pdf": b"a",
            "Research/Topic/raw/b.pdf": b"b",
            "Research/Topic/Deep/Folder/Both.md": note("Both", source=["[[raw/a.pdf]]", "[[raw/b.pdf]]"]),
            "Research/Topic/Only A.md": note("Only A", source="[[Research/Topic/raw/a.pdf]]"),
        })
        self.assertEqual(run("build", "--root", root)[0], 0)
        recs = self.sources(root)
        self.assertEqual(recs["a"]["notes"], ["Research/Topic/Deep/Folder/Both.md", "Research/Topic/Only A.md"])
        self.assertEqual(recs["b"]["notes"], ["Research/Topic/Deep/Folder/Both.md"])

    def test_build_records_unreferenced_raw_files_with_no_notes(self):
        root = self.paper_vault({"Research/Topic/raw/Lonely 1999 - Nobody Read This.pdf": b"lonely"})
        code, out, _ = run("build", "--root", root, "--json")
        self.assertEqual(code, 0)
        report = json.loads(out)
        self.assertEqual(report["unreferenced"], ["Research/Topic/raw/Lonely 1999 - Nobody Read This.pdf"])
        rec = self.sources(root)["lonely-1999-nobody-read-this"]
        self.assertEqual((rec["notes"], rec["overview"], rec["source_type"], rec["date_ingested"]), ([], None, None, None))
        self.assertEqual((rec["title"], rec["authors"], rec["year"]), ("Nobody Read This", ["Lonely"], 1999))

    def test_build_reads_arxiv_id_from_file_name(self):
        root = self.vault({
            "Research/T/raw/1612.09375v2.pdf": b"x",
            "Research/T/raw/1803.09015-Some Method.pdf": b"y",
            "Research/T/raw/2019.12345 not an arxiv id.pdf": b"z",
        })
        run("build", "--root", root)
        by_raw = {r["raw"].rsplit("/", 1)[-1]: r for r in common.load_sources(root)}
        self.assertEqual(by_raw["1612.09375v2.pdf"]["arxiv"], "1612.09375")
        self.assertEqual(by_raw["1803.09015-Some Method.pdf"]["arxiv"], "1803.09015")
        self.assertEqual(by_raw["1803.09015-Some Method.pdf"]["title"], "Some Method")
        self.assertIsNone(by_raw["2019.12345 not an arxiv id.pdf"]["arxiv"])

    def test_build_reads_doi_and_arxiv_from_the_source_text(self):
        root = self.vault({
            "Research/T/raw/stamped.txt": "A Title\narXiv:2101.00001v3 [stat.ML] 4 Jan 2021\nBody text\n",
            "Research/T/raw/published.txt": "Journal of Things\nhttps://doi.org/10.1000/ABC.123.\nSee also 10.1000/abc.123\n",
            "Research/T/raw/cites-only.txt": "As shown in arXiv:1701.00002, the result holds.\n",
            "Research/T/raw/broken.txt": "https://doi.org/10.1162/coli a 00548\nJSS template doi: 10.18637/jss.v000.i00\n",
            "Research/T/raw/wrapped.txt": "doi 10.1371/journal.\npcbi.1008409 and https://doi.org/10.1371/journal.pcbi.1008409\n"
                                          "figure https://doi.org/10.1371/journal.pcbi.1008409.g001\n",
        })
        code, out, _ = run("build", "--root", root)
        self.assertEqual(code, 0)
        recs = self.sources(root)
        self.assertEqual((recs["stamped"]["arxiv"], recs["stamped"]["doi"]), ("2101.00001", None))
        self.assertEqual((recs["published"]["doi"], recs["published"]["arxiv"]), ("10.1000/abc.123", None))
        # An arXiv id cited in running text is another paper's; only the margin stamp counts.
        self.assertIsNone(recs["cites-only"]["arxiv"])
        # A DOI cut by a line break or left as a template placeholder is no identifier.
        self.assertIsNone(recs["broken"]["doi"])
        self.assertEqual(recs["wrapped"]["doi"], "10.1371/journal.pcbi.1008409")
        self.assertIn("with arXiv id: 1", out)
        self.assertIn("with DOI: 2", out)

    def test_build_takes_url_and_metadata_from_a_clipped_markdown_source(self):
        clip = ('---\ntitle: "A Clipped Post"\nsource: "https://example.org/blog/post/"\nauthor:\n  - "[[Ada Writer]]"\n'
                "published: 2021-05-06\n---\n\nText citing https://doi.org/10.9999/someone.else.2019 here.\n")
        root = self.vault({"Research/T/raw/A Clipped Post.md": clip})
        run("build", "--root", root)
        rec = common.load_sources(root)[0]
        self.assertEqual((rec["url"], rec["title"], rec["authors"], rec["year"]),
                         ("https://example.org/blog/post/", "A Clipped Post", ["Ada Writer"], 2021))
        # A DOI in the body of a clipped page is a citation, not the page's own identifier.
        self.assertIsNone(rec["doi"])

    def test_build_takes_doi_from_a_clipped_page_that_was_clipped_from_its_doi(self):
        root = self.vault({"Research/T/raw/Clip.md": '---\nsource: "https://doi.org/10.1093/biomet/70.1.41"\n---\nText\n'})
        run("build", "--root", root)
        self.assertEqual(common.load_sources(root)[0]["doi"], "10.1093/biomet/70.1.41")

    def test_build_uses_overview_title_when_the_file_name_has_no_pattern(self):
        root = self.vault({
            "Research/T/raw/scan_0001.pdf": b"s",
            "Research/T/Doe 2011 - Measuring Things - Overview.md": overview("Doe 2011 - Measuring Things - Overview",
                                                                           source="[[raw/scan_0001.pdf]]"),
        })
        run("build", "--root", root)
        rec = common.load_sources(root)[0]
        self.assertEqual((rec["id"], rec["title"], rec["authors"], rec["year"]),
                         ("scan-0001", "Measuring Things", ["Doe"], 2011))

    def test_build_keeps_a_descriptive_file_name_over_a_chapter_or_topic_overview(self):
        root = self.vault({
            "Research/T/raw/Riehl - Category Theory in Context.pdf": b"r",
            "Research/T/Monads - Overview.md": overview("Monads - Overview", source="[[raw/Riehl - Category Theory in Context.pdf]]"),
            "Research/T/raw/tdb136.pdf": b"t",
            "Research/T/raw/wp_11.pdf": b"w",
            "Research/T/Estimation - Overview.md": overview("Estimation - Overview",
                                                           source=["[[raw/tdb136.pdf]]", "[[raw/wp_11.pdf]]"]),
            "Research/T/raw/1612.09375v2.pdf": b"a",
            "Research/T/Basic Category Theory - Overview.md": overview("Basic Category Theory - Overview",
                                                                      source="[[raw/1612.09375v2.pdf]]"),
        })
        run("build", "--root", root)
        by_raw = {r["raw"].rsplit("/", 1)[-1]: r for r in common.load_sources(root)}
        self.assertEqual(by_raw["Riehl - Category Theory in Context.pdf"]["title"], "Riehl - Category Theory in Context")
        # An overview shared by several sources names a topic, not either source.
        self.assertEqual((by_raw["tdb136.pdf"]["title"], by_raw["wp_11.pdf"]["title"]), ("tdb136", "wp_11"))
        self.assertEqual(by_raw["tdb136.pdf"]["overview"], "Research/T/Estimation - Overview.md")
        self.assertEqual(by_raw["1612.09375v2.pdf"]["title"], "Basic Category Theory")

    def test_build_source_type_is_the_majority_doc_type_of_its_notes(self):
        root = self.vault({
            "Research/T/raw/book.pdf": b"b",
            "Research/T/One.md": note("One", source="[[raw/book.pdf]]", doc_type="textbook"),
            "Research/T/Two.md": note("Two", source="[[raw/book.pdf]]", doc_type="textbook"),
            "Research/T/Three.md": note("Three", source="[[raw/book.pdf]]", doc_type="paper"),
            "Research/T/Four.md": note("Four", source="[[raw/book.pdf]]", doc_type="concept"),
        })
        run("build", "--root", root)
        self.assertEqual(common.load_sources(root)[0]["source_type"], "textbook")

    def test_build_makes_ids_unique(self):
        root = self.vault({"Research/A/raw/paper.pdf": b"1", "Research/B/raw/paper.pdf": b"2", "Research/C/raw/Paper.pdf": b"3"})
        run("build", "--root", root)
        self.assertEqual({r["raw"]: r["id"] for r in common.load_sources(root)}, {
            "Research/A/raw/paper.pdf": "paper", "Research/B/raw/paper.pdf": "paper-2", "Research/C/raw/Paper.pdf": "paper-3"})

    def test_rebuild_keeps_ids_and_stored_identifiers_and_refreshes_notes(self):
        root = self.paper_vault()
        run("build", "--root", root)
        rec = common.load_sources(root)[0]
        rec.update(id="smith2020", doi="10.5555/kept", openalex="W42", title="A Great Paper, Corrected")
        common.save_sources(root, [rec])
        (root / "Research/Topic/Paper/Smith 2020 - Results.md").write_text(
            note("Smith 2020 - Results", source="[[raw/Smith Jones 2020 - A Great Paper.pdf]]"), encoding="utf-8")
        (root / "Research/Topic/Paper/Smith 2020 - Methods.md").unlink()

        code, out, _ = run("build", "--root", root)
        self.assertEqual(code, 0)
        self.assertIn("new 0, kept 1", out)
        after = common.load_sources(root)
        self.assertEqual(len(after), 1)
        self.assertEqual((after[0]["id"], after[0]["doi"], after[0]["openalex"], after[0]["title"]),
                         ("smith2020", "10.5555/kept", "W42", "A Great Paper, Corrected"))
        self.assertEqual(after[0]["notes"], ["Research/Topic/Paper/Smith 2020 - A Great Paper - Overview.md",
                                             "Research/Topic/Paper/Smith 2020 - Results.md"])

    def test_rebuild_follows_a_renamed_raw_file_and_keeps_a_record_whose_file_is_gone(self):
        root = self.paper_vault({"Research/Topic/raw/old name.pdf": b"renamed later", "Research/Topic/raw/gone.pdf": b"gone later"})
        run("build", "--root", root)
        recs = self.sources(root)
        recs["old-name"]["doi"] = "10.1000/renamed"
        common.save_sources(root, recs.values())
        (root / "Research/Topic/raw/old name.pdf").rename(root / "Research/Topic/raw/New 2020 - Name.pdf")
        (root / "Research/Topic/raw/gone.pdf").unlink()
        code, out, _ = run("build", "--root", root, "--json")
        self.assertEqual(code, 0)
        report = json.loads(out)
        self.assertEqual((report["sources"], report["new"], report["missing_raw"]), (3, 0, ["Research/Topic/raw/gone.pdf"]))
        after = self.sources(root)
        self.assertEqual((after["old-name"]["raw"], after["old-name"]["doi"]),
                         ("Research/Topic/raw/New 2020 - Name.pdf", "10.1000/renamed"))
        self.assertEqual(after["gone"], recs["gone"])

    def test_rebuild_is_idempotent(self):
        root = self.paper_vault({"Research/Topic/raw/extra.txt": "doi:10.1000/xyz\n"})
        run("build", "--root", root)
        first = (root / common.SOURCES_FILE).read_bytes()
        code, out, _ = run("build", "--root", root)
        self.assertEqual(code, 0)
        self.assertEqual((root / common.SOURCES_FILE).read_bytes(), first)
        self.assertIn("unchanged", out)

    def test_build_dry_run_writes_nothing(self):
        root = self.paper_vault()
        code, out, _ = run("build", "--dry-run", "--root", root)
        self.assertEqual(code, 0)
        self.assertIn("sources: 1", out)
        self.assertIn("dry run", out)
        self.assertFalse((root / common.META_DIR).exists())

    def test_build_reports_sources_that_do_not_resolve(self):
        root = self.paper_vault({
            "Research/Topic/Broken.md": note("Broken", source="[[raw/Missing 2001 - Gone.pdf]]"),
            "Research/Topic/Prose.md": note("Prose", source="concept note, no raw source"),
            "Research/Topic/Points At Note.md": note("Points At Note", source="[[Smith 2020 - Methods]]"),
            "Research/Topic/_Index.md": note("Topic", source=..., tags=["type/index"]),
        })
        code, out, _ = run("build", "--root", root, "--json")
        self.assertEqual(code, 0)
        report = json.loads(out)
        self.assertEqual(report["unresolved"], [{"note": "Research/Topic/Broken.md", "target": "raw/Missing 2001 - Gone.pdf"}])
        self.assertEqual(report["plain_text"], [{"note": "Research/Topic/Prose.md", "value": "concept note, no raw source"}])
        self.assertEqual(report["not_raw"], [{"note": "Research/Topic/Points At Note.md",
                                              "target": "Research/Topic/Paper/Smith 2020 - Methods.md"}])
        self.assertEqual(report["sources"], 1)
        self.assertEqual(len(common.load_sources(root)), 1)

    def test_build_leaves_notes_and_raw_files_untouched(self):
        root = self.paper_vault()
        before = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
        run("build", "--root", root)
        for path, data in before.items():
            self.assertEqual(path.read_bytes(), data, path)


class CheckTest(RegistryCase):
    def registered(self):
        root = self.paper_vault({"Research/Topic/raw/1612.09375v2.pdf": b"arxiv paper",
                                 "Research/Topic/raw/A Clipped Post.md": '---\nsource: "https://Example.org/blog/post/"\n---\nText\n'})
        run("build", "--root", root)
        recs = common.load_sources(root)
        for r in recs:
            if r["id"] == "smith-jones-2020-a-great-paper":
                r["doi"] = "10.1000/great.paper"
                r["title"] = "A Great Paper on Bayesian Media Mix Models"
        common.save_sources(root, recs)
        return root

    def test_check_file_matches_by_sha256(self):
        root = self.registered()
        copy = root / "elsewhere.pdf"
        copy.write_bytes(RAW_BYTES)
        code, out, _ = run("check", copy, "--root", root)
        self.assertEqual(code, 0)
        self.assertIn("smith-jones-2020-a-great-paper", out)
        self.assertIn("sha256", out)
        other = root / "new.pdf"
        other.write_bytes(b"never seen")
        code, out, _ = run("check", other, "--root", root)
        self.assertEqual(code, 1)
        self.assertIn("not registered", out)

    def test_check_identifiers_in_every_accepted_spelling(self):
        root = self.registered()
        for query, expected_id in [
            ("10.1000/great.paper", "smith-jones-2020-a-great-paper"),
            ("https://doi.org/10.1000/GREAT.paper", "smith-jones-2020-a-great-paper"),
            ("doi:10.1000/great.paper", "smith-jones-2020-a-great-paper"),
            ("1612.09375", "1612-09375v2"),
            ("arXiv:1612.09375v5", "1612-09375v2"),
            ("https://arxiv.org/abs/1612.09375v1", "1612-09375v2"),
            ("https://arxiv.org/pdf/1612.09375", "1612-09375v2"),
            ("10.48550/arXiv.1612.09375", "1612-09375v2"),
            ("http://www.example.org/blog/post#section", "a-clipped-post"),
            ("smith-jones-2020-a-great-paper", "smith-jones-2020-a-great-paper"),
        ]:
            with self.subTest(query=query):
                code, out, _ = run("check", query, "--root", root, "--json")
                self.assertEqual(code, 0, out)
                result = json.loads(out)
                self.assertTrue(result["registered"])
                self.assertEqual([m["record"]["id"] for m in result["matches"]], [expected_id])

    def test_check_unknown_identifiers_exit_1(self):
        root = self.registered()
        for query in ["10.9999/unknown", "2301.00001", "https://example.org/other", "no-such-id"]:
            with self.subTest(query=query):
                code, out, _ = run("check", query, "--root", root, "--json")
                self.assertEqual(code, 1)
                self.assertEqual((json.loads(out)["registered"], json.loads(out)["matches"]), (False, []))

    def test_check_title_match_possible_and_miss(self):
        root = self.registered()
        code, out, _ = run("check", "a great paper on Bayesian media-mix models", "--root", root, "--json")
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertEqual((result["kind"], result["matches"][0]["matched_by"]), ("title", "title"))
        self.assertGreaterEqual(result["matches"][0]["score"], 0.9)

        code, out, _ = run("check", "Great Paper on Bayesian Models", "--root", root)
        self.assertEqual(code, 1)
        self.assertIn("possible", out)
        self.assertIn("smith-jones-2020-a-great-paper", out)

        code, out, _ = run("check", "Quantum Field Theory for Economists", "--root", root, "--json")
        self.assertEqual(code, 1)
        self.assertEqual((json.loads(out)["matches"], json.loads(out)["possible"]), ([], []))

    def test_check_without_a_registry_reports_not_registered(self):
        root = self.vault({})
        code, out, _ = run("check", "10.1000/x", "--root", root)
        self.assertEqual(code, 1)
        self.assertIn("not registered", out)


class AddTest(RegistryCase):
    def test_add_registers_a_source_with_its_notes(self):
        root = self.paper_vault()
        code, out, _ = run("add", "--raw", root / RAW, "--title", "A Great Paper", "--type", "paper",
                           "--authors", "Ann Smith", "Bo Jones", "--year", "2020", "--doi", "https://doi.org/10.1000/GP",
                           "--arxiv", "arXiv:2001.00001v2", "--url", "https://example.org/gp", "--root", root)
        self.assertEqual(code, 0, out)
        self.assertIn("smith-jones-2020-a-great-paper", out)
        self.assertEqual(common.load_sources(root), [{
            "id": "smith-jones-2020-a-great-paper", "title": "A Great Paper", "authors": ["Ann Smith", "Bo Jones"],
            "year": 2020, "source_type": "paper", "raw": RAW, "sha256": hashlib.sha256(RAW_BYTES).hexdigest(),
            "bytes": len(RAW_BYTES), "doi": "10.1000/gp", "arxiv": "2001.00001", "openalex": None,
            "url": "https://example.org/gp", "date_ingested": "2026-02-01",
            "overview": "Research/Topic/Paper/Smith 2020 - A Great Paper - Overview.md",
            "notes": ["Research/Topic/Paper/Smith 2020 - A Great Paper - Overview.md",
                      "Research/Topic/Paper/Smith 2020 - Methods.md"],
        }])

    def test_add_without_notes_stamps_today(self):
        root = self.vault({"Research/T/raw/new.pdf": b"new"})
        code, _, _ = run("add", "--raw", "Research/T/raw/new.pdf", "--title", "New", "--type", "article", "--root", root)
        self.assertEqual(code, 0)
        rec = common.load_sources(root)[0]
        self.assertEqual((rec["date_ingested"], rec["notes"], rec["overview"], rec["source_type"]),
                         ("2026-03-04", [], None, "article"))

    def test_add_refuses_each_kind_of_duplicate(self):
        root = self.vault({"Research/T/raw/one.pdf": b"one", "Research/T/raw/copy.pdf": b"one",
                           "Research/T/raw/two.pdf": b"two", "Research/T/raw/three.pdf": b"three",
                           "Research/T/raw/four.pdf": b"four"})
        self.assertEqual(run("add", "--raw", "Research/T/raw/one.pdf", "--title", "One", "--type", "paper",
                             "--doi", "10.1000/one", "--arxiv", "2001.00001", "--url", "https://example.org/one",
                             "--root", root)[0], 0)
        before = (root / common.SOURCES_FILE).read_bytes()
        attempts = {
            "sha256": ["--raw", "Research/T/raw/copy.pdf"],
            "doi": ["--raw", "Research/T/raw/two.pdf", "--doi", "10.1000/ONE"],
            "arxiv": ["--raw", "Research/T/raw/three.pdf", "--arxiv", "2001.00001v4"],
            "url": ["--raw", "Research/T/raw/four.pdf", "--url", "http://example.org/one/"],
        }
        for field, args in attempts.items():
            with self.subTest(field=field):
                code, out, _ = run("add", *args, "--title", "Other", "--type", "paper", "--root", root)
                self.assertEqual(code, 1)
                self.assertIn("already registered", out)
                self.assertIn(field, out)
                self.assertIn("one", out)
                self.assertEqual((root / common.SOURCES_FILE).read_bytes(), before)

    def test_add_update_changes_the_existing_record(self):
        root = self.vault({"Research/T/raw/one.pdf": b"one"})
        run("add", "--raw", "Research/T/raw/one.pdf", "--title", "One", "--type", "paper", "--doi", "10.1000/one",
            "--year", "2019", "--root", root)
        code, out, _ = run("add", "--raw", "Research/T/raw/one.pdf", "--title", "One, Revised", "--type", "article",
                           "--arxiv", "2001.00001", "--update", "--root", root)
        self.assertEqual(code, 0, out)
        recs = common.load_sources(root)
        self.assertEqual(len(recs), 1)
        self.assertEqual((recs[0]["id"], recs[0]["title"], recs[0]["source_type"], recs[0]["doi"], recs[0]["arxiv"], recs[0]["year"]),
                         ("one", "One, Revised", "article", "10.1000/one", "2001.00001", 2019))

    def test_add_dry_run_writes_nothing(self):
        root = self.vault({"Research/T/raw/one.pdf": b"one"})
        code, out, _ = run("add", "--raw", "Research/T/raw/one.pdf", "--title", "One", "--type", "paper", "--dry-run", "--root", root)
        self.assertEqual(code, 0)
        self.assertIn("dry run", out)
        self.assertFalse((root / common.SOURCES_FILE).exists())

    def test_add_usage_errors_exit_2(self):
        root = self.vault({"Research/T/raw/one.pdf": b"one"})
        outside = self.vault({"elsewhere.pdf": b"x"})
        cases = [
            ["add", "--raw", "Research/T/raw/missing.pdf", "--title", "X", "--type", "paper"],
            ["add", "--raw", outside / "elsewhere.pdf", "--title", "X", "--type", "paper"],
            ["add", "--raw", "Research/T/raw/one.pdf", "--title", "X", "--type", "novel"],
            ["add", "--raw", "Research/T/raw/one.pdf", "--title", "X", "--type", "paper", "--doi", "not-a-doi"],
            ["add", "--raw", "Research/T/raw/one.pdf", "--type", "paper"],
        ]
        for argv in cases:
            with self.subTest(argv=argv[1:]):
                self.assertEqual(run(*argv, "--root", root)[0], 2)
        self.assertFalse((root / common.SOURCES_FILE).exists())


class LogAndStatsTest(RegistryCase):
    def test_log_appends_through_the_shared_log_format(self):
        root = self.vault({})
        code, out, _ = run("log", "ingest", "Smith 2020", "-d", "12 notes", "-d", "raw: Research/T/raw/s.pdf", "--root", root)
        self.assertEqual(code, 0)
        entry = "## [2026-03-04] ingest | Smith 2020\n- 12 notes\n- raw: Research/T/raw/s.pdf\n"
        self.assertEqual(out, entry)
        first = (root / common.LOG_FILE).read_text(encoding="utf-8")
        self.assertTrue(first.endswith("\n\n" + entry))
        self.assertEqual(run("log", "review", "Second", "--root", root)[0], 0)
        second = (root / common.LOG_FILE).read_text(encoding="utf-8")
        self.assertTrue(second.startswith(first))
        self.assertTrue(second.endswith("\n\n## [2026-03-04] review | Second\n"))

    def test_log_rejects_unknown_kind_and_supports_dry_run(self):
        root = self.vault({})
        self.assertEqual(run("log", "gossip", "Title", "--root", root)[0], 2)
        code, out, _ = run("log", "ingest", "Title", "-d", "detail", "--dry-run", "--root", root)
        self.assertEqual(code, 0)
        self.assertIn("## [2026-03-04] ingest | Title\n- detail\n", out)
        self.assertFalse((root / common.LOG_FILE).exists())

    def test_stats_counts_types_and_gaps(self):
        root = self.paper_vault({"Research/Topic/raw/1612.09375v2.pdf": b"a", "Research/Topic/raw/orphan.pdf": b"o"})
        run("build", "--root", root)
        code, out, _ = run("stats", "--root", root, "--json")
        self.assertEqual(code, 0)
        stats = json.loads(out)
        self.assertEqual(stats["sources"], 3)
        self.assertEqual(stats["by_type"], {"paper": 1, "unknown": 2})
        self.assertEqual(stats["no_notes"], ["1612-09375v2", "orphan"])
        self.assertEqual(stats["no_identifier"], ["orphan", "smith-jones-2020-a-great-paper"])
        code, out, _ = run("stats", "--root", root)
        self.assertEqual(code, 0)
        self.assertIn("sources: 3", out)
        self.assertIn("no notes: 2", out)
        self.assertIn("no identifier: 2", out)

    def test_missing_root_is_an_environment_error(self):
        self.assertEqual(run("stats", "--root", "/nonexistent/vault/root")[0], 2)


class HelperTest(unittest.TestCase):
    def test_title_similarity_ignores_case_and_punctuation(self):
        self.assertEqual(registry.title_similarity("Variational Inference: A Review for Statisticians",
                                                   "variational inference a review for statisticians"), 1.0)
        self.assertLess(registry.title_similarity("Ghost Ads", "Ghost Ads: Improving the Economics of Measuring Ad Effectiveness"), 0.9)
        self.assertEqual(registry.title_similarity("", "anything"), 0.0)

    def test_split_authors_from_file_name_parts(self):
        self.assertEqual(registry.split_authors("Vernade Cappe Perchet"), ["Vernade", "Cappe", "Perchet"])
        self.assertEqual(registry.split_authors("Strobl et al."), ["Strobl"])
        self.assertEqual(registry.split_authors("Manheim and Garrabrant"), ["Manheim", "Garrabrant"])
        self.assertEqual(registry.split_authors("Vickers Van Calster Steyerberg"), ["Vickers", "Van Calster", "Steyerberg"])
        self.assertEqual(registry.parse_stem("Künzel et al. - 2017 - Metalearners"),
                         {"authors": ["Künzel"], "year": 2017, "title": "Metalearners"})
        self.assertEqual(registry.parse_stem("Oh-Patton-2012-Factor-Copulas"),
                         {"authors": ["Oh", "Patton"], "year": 2012, "title": "Factor Copulas"})

    def test_identifier_normalisers(self):
        self.assertEqual(registry.normalise_doi("https://dx.doi.org/10.1214/09-AOAS285."), "10.1214/09-aoas285")
        self.assertIsNone(registry.normalise_doi("1612.09375"))
        self.assertEqual(registry.normalise_arxiv("https://arxiv.org/pdf/1612.09375v2.pdf"), "1612.09375")
        self.assertEqual(registry.normalise_arxiv("math.ST/0406456v1"), "math.ST/0406456")
        self.assertIsNone(registry.normalise_arxiv("10.1214/09-AOAS285"))
        self.assertIsNone(registry.normalise_arxiv("2019.12345"))


if __name__ == "__main__":
    unittest.main()
