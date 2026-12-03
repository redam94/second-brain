import contextlib
import io
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

import common
import ground
from helpers import make_vault, note

GROUND_PY = Path(ground.__file__).resolve()

SOURCE = """Simulation-based calibration

We ran 1,000 simula-
tions of the model. The interval covered the truth in 94.6% of runs,
with a mean bias of −0.031 and a root mean squared error of 0.27.
The budget was $2.5 million over 18 months, and the eﬃcient sampler was 3.5 times faster.

As the authors put it, the method “works well whenever the prior and the
likeli-
hood are both cheap to simulate from” — a strong claim.
Posterior draws: 4000. Effective sample size 1250.
"""


def run(root, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = ground.main(["--root", str(root), "--json", *args])
    return code, json.loads(out.getvalue())


class GroundCase(unittest.TestCase):
    def vault(self, body, raw=SOURCE, extra=None, **fields):
        """One note A whose source field (override with source=...) links raw/paper.md holding the raw text."""
        fields.setdefault("source", "[[raw/paper.md]]")
        files = {"Research/T/A.md": note("A", body, **fields), "Research/T/raw/paper.md": raw}
        files.update(extra or {})
        root = make_vault(files)
        self.addCleanup(shutil.rmtree, root)
        return root

    def facts(self, body):
        root = self.vault(body)
        return [(f.kind, f.text) for f in ground.note_facts(common.read_note("Research/T/A.md", root))]


class LookupTest(GroundCase):
    def test_numbers_and_quotations_found_after_normalisation(self):
        root = self.vault(
            "The study ran 1000 simulations and covered the truth in 94.6% of runs.\n"
            "Bias was -0.031 with RMSE 0.27 on a budget of $2.5 million; the sampler was 3.5x faster.\n\n"
            'The paper says it "works well whenever the prior and the likelihood are both cheap to simulate from".\n\n'
            "It used 4,000 draws.\n"
        )
        code, payload = run(root, "Research/T/A.md")
        self.assertEqual(code, 0)
        result = payload["notes"][0]
        self.assertEqual((result["path"], result["state"], result["sources"]),
                         ("Research/T/A.md", "ok", ["Research/T/raw/paper.md"]))
        self.assertEqual((result["checked"], result["found"], result["missing"]), (8, 8, []))
        self.assertEqual(payload["summary"], {"notes": 1, "checked": 8, "found": 8, "missing": 0,
                                              "skipped": 0, "unreadable": 0, "marked": 0,
                                              "skipped_example_facts": 0})

    def test_missing_number_and_quotation_are_reported_with_their_lines(self):
        root = self.vault(
            "Coverage was 94.6% in the paper.\n\n"
            "Coverage was 96.4% according to this note.\n\n"
            'A quote the source never made: "the sampler never fails on any posterior at all".\n\n'
            "> The method works badly whenever the prior is expensive to simulate from.\n"
        )
        code, payload = run(root, "Research/T/A.md")
        self.assertEqual(code, 1)
        result = payload["notes"][0]
        text = (root / "Research/T/A.md").read_text().split("\n")
        line_of = lambda needle: next(i for i, l in enumerate(text, 1) if needle in l)
        self.assertEqual((result["state"], result["checked"], result["found"]), ("missing", 4, 1))
        self.assertEqual(result["missing"], [
            {"line": line_of("96.4%"), "kind": "number", "text": "96.4%"},
            {"line": line_of("never fails"), "kind": "quote", "text": "the sampler never fails on any posterior at all"},
            {"line": line_of("works badly"), "kind": "quote",
             "text": "The method works badly whenever the prior is expensive to simulate from."},
        ])

    def test_human_output_gives_counts_first_then_the_missing_facts(self):
        root = self.vault("Coverage was 96.4% and bias 0.27.\n")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = ground.main(["--root", str(root), "Research/T/A.md"])
        lines = out.getvalue().splitlines()
        self.assertEqual(code, 1)
        self.assertRegex(lines[0], r"1 note: 2 facts checked, 1 found, 1 missing")
        self.assertIn("Research/T/A.md", lines[1])
        self.assertRegex(lines[2], r"line \d+: number 96.4%")

    def test_percentage_matches_a_bare_number_or_fraction_and_a_fraction_matches_a_percentage(self):
        root = self.vault("Power was 80% and the level 0.05; shrinkage was 25%.\n",
                          raw="Power (%): 80. Tests at the 5% level. Shrinkage factor 0.25.\n")
        self.assertEqual(run(root, "Research/T/A.md")[1]["notes"][0]["missing"], [])

    def test_a_number_inside_a_longer_number_is_not_a_match(self):
        root = self.vault("The estimate was 0.5 with n = 120.\n", raw="We found 10.52 and 0.57 with 1200 and 3120 units.\n")
        self.assertEqual([m["text"] for m in run(root, "Research/T/A.md")[1]["notes"][0]["missing"]], ["0.5", "120"])

    def test_several_sources_are_searched_together(self):
        root = self.vault("First 0.27 and second 0.99.\n", source=["[[raw/paper.md]]", "[[raw/other.md]]"],
                          extra={"Research/T/raw/other.md": "Other paper reports 0.99.\n"})
        code, payload = run(root, "Research/T/A.md")
        self.assertEqual((code, payload["notes"][0]["found"]), (0, 2))
        self.assertEqual(payload["notes"][0]["sources"], ["Research/T/raw/paper.md", "Research/T/raw/other.md"])


class ExtractionTest(GroundCase):
    def test_what_counts_as_a_numeric_fact(self):
        self.assertEqual(self.facts(
            "Decimal 0.27, percentage 12%, three digits 250, separator 1,250, money $40, unit 15 ms, "
            "magnitude 3 million, multiple 2x.\n"
            "Not facts: 7 chains, 42 items, version 2.\n"
        ), [("number", "0.27"), ("number", "12%"), ("number", "250"), ("number", "1,250"), ("number", "$40"),
            ("number", "15 ms"), ("number", "3 million"), ("number", "2x")])

    def test_frontmatter_code_math_and_wikilinks_are_not_checked(self):
        self.assertEqual(self.facts(
            "Real fact 0.27.\n\n"
            "Inline math $\\alpha = 0.99$ and display:\n\n$$\nx = 123.45\n$$\n\n$$y = 777$$\n\n"
            "> [!theorem] Bound\n> $$\n> z \\le 555\n> $$\n\n"
            "Code `rate = 0.123` and\n\n```python\nn = 5000\n```\n\n"
            "Link [[Paper 2019 - 0.5 Results|the 0.75 note]] and ![[fig-300.png]].\n"
            "See [the site](https://example.org/v/1234.5) and <https://example.org/999>.\n"
            "Currency stays: it cost $40 and then $60.\n",
        ), [("number", "0.27"), ("number", "$40"), ("number", "$60")])

    def test_numbering_headings_and_references_are_not_facts(self):
        self.assertEqual(self.facts(
            "## 3.2 Results for 500 runs\n\n"
            "1. First item with 0.27\n"
            "250. A list number\n"
            "- See Section 4.1 and Sec. 5.2, pp. 120-135, p. 301, Chapter 12.5.\n"
            "- Theorem 19.15, Eq. (3.14), Figure 2.1, Table 100, Appendix A.2 and Lemma 2.3.\n"
            "- Gelman et al. (2013) and Blei 2017 are citations; block reference ^thm-250\n"
            "- Ingested 2026-01-31 from arXiv 1612.09375.\n"
            "- A real one: 640 participants.\n"
        ), [("number", "0.27"), ("number", "640")])

    def test_quotations_need_five_words_and_callouts_are_not_quotations(self):
        self.assertEqual(self.facts(
            'He called it "a strong claim" but also "works well whenever the prior is cheap".\n'
            "Curly: “the interval covered the truth in most runs”.\n\n"
            "> [!summary]\n> This summary callout has many words but is not a quotation.\n\n"
            "> A plain block quote with\n> more than five words in total.\n> — The Authors\n\n"
            "> Too short here.\n\n"
            '"Split by $x$ math means only the long enough piece of it counts" and "one two [...] three four".\n'
        ), [("quote", "works well whenever the prior is cheap"),
            ("quote", "the interval covered the truth in most runs"),
            ("quote", "A plain block quote with more than five words in total."),
            ("quote", "Split by \u2026 math means only the long enough piece of it counts")])

    def test_quote_with_an_ellipsis_is_checked_piece_by_piece(self):
        root = self.vault('It "works well whenever the prior ... are both cheap to simulate from".\n')
        self.assertEqual(run(root, "Research/T/A.md")[1]["notes"][0]["missing"], [])
        root = self.vault('It "works well whenever the prior ... are both expensive to simulate from".\n')
        self.assertEqual(len(run(root, "Research/T/A.md")[1]["notes"][0]["missing"]), 1)


class WorkedExampleTest(GroundCase):
    """A note computes the numbers of its worked examples itself, so the source cannot contain them."""

    BODY = (
        "Main text reports 94.6% coverage.\n\n"
        "> [!example] Worked example\n> My own run gave 0.777 and \"a result that the source never ever printed\".\n\n"
        "## Examples\n\nA toy run gives 0.888.\n\n### Variation\n\nAnother gives 0.999.\n\n"
        "## Connections\n\nBias was 0.27.\n"
    )

    def test_facts_in_example_callouts_and_examples_sections_are_skipped_and_counted(self):
        root = self.vault(self.BODY)
        code, payload = run(root, "Research/T/A.md")
        result = payload["notes"][0]
        self.assertEqual(code, 0)
        self.assertEqual((result["state"], result["checked"], result["found"], result["missing"]), ("ok", 2, 2, []))
        self.assertEqual((result["skipped_example_facts"], payload["summary"]["skipped_example_facts"]), (4, 4))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            ground.main(["--root", str(root), "Research/T/A.md"])
        self.assertEqual(out.getvalue().splitlines(), [
            "1 note: 2 facts checked, 2 found, 0 missing; 4 worked-example facts skipped",
            "Research/T/A.md: 4 worked-example facts skipped"])

    def test_a_miss_outside_the_examples_is_still_reported_next_to_the_skipped_count(self):
        root = self.vault(self.BODY.replace("Bias was 0.27", "Bias was 0.72"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = ground.main(["--root", str(root), "Research/T/A.md"])
        lines = out.getvalue().splitlines()
        self.assertEqual(code, 1)
        self.assertEqual(lines[0], "1 note: 2 facts checked, 1 found, 1 missing; 4 worked-example facts skipped")
        self.assertEqual(lines[1], "Research/T/A.md: 1 of 2 not found in Research/T/raw/paper.md; "
                                   "4 worked-example facts skipped")

    def test_examples_section_ends_at_the_next_heading_of_the_same_or_a_higher_level(self):
        root = self.vault(
            "### Examples\n\nValue 0.111.\n\n#### Deeper\n\nValue 0.222.\n\n### Next\n\nValue 0.333.\n\n"
            "## Examples\n\nValue 0.444.\n\n# Top\n\nValue 0.555.\n\n## Examples of Use\n\nValue 0.666.\n\n"
            "> [!note] Not an example\n> Value 0.777.\n"
        )
        facts = ground.note_facts(common.read_note("Research/T/A.md", root))
        self.assertEqual([(f.text, f.example) for f in facts], [
            ("0.111", True), ("0.222", True), ("0.333", False), ("0.444", True), ("0.555", False),
            ("0.666", False), ("0.777", False)])

    def test_mark_needs_a_fact_that_was_actually_checked(self):
        root = self.vault(self.BODY, extra={
            "Research/T/Only.md": note("Only", "> [!example] Toy\n> Result 0.777.\n", source="[[raw/paper.md]]"),
        })
        code, payload = run(root, "Research/T", "--mark")
        self.assertEqual(code, 0)
        got = {n["path"]: (n["checked"], n["skipped_example_facts"], n["marked"]) for n in payload["notes"]}
        self.assertEqual(got, {"Research/T/A.md": (2, 4, True), "Research/T/Only.md": (0, 1, False)})
        self.assertEqual(common.read_note("Research/T/A.md", root).status, "grounded")
        self.assertEqual(common.read_note("Research/T/Only.md", root).status, "ingested")


class CalibrationTest(GroundCase):
    """Rules tuned on the real vault so that a reported miss is a real discrepancy."""

    def test_a_rounding_of_a_source_figure_is_grounded_but_a_different_figure_is_not(self):
        raw = "Estimate 0.2314 (SE 0.0367); accuracy 0.7312; effect -24.83004; share 12.46%.\n"
        root = self.vault("Estimate 0.23 with SE 0.04, accuracy 73%, effect -24.83, share 0.125.\n", raw=raw)
        self.assertEqual(run(root, "Research/T/A.md")[1]["notes"][0]["missing"], [])
        root = self.vault("Estimate 0.24 with SE 0.03, accuracy 74%, effect -24.84.\n", raw=raw)
        self.assertEqual([m["text"] for m in run(root, "Research/T/A.md")[1]["notes"][0]["missing"]],
                         ["0.24", "0.03", "74%", "24.84"])

    def test_quotation_broken_by_a_page_header_or_a_second_column_is_still_found(self):
        raw = ("Roughly speaking, causal search methods are nothing but statistical estimation of parameters describing a "
               "graphical\nFrontiers in Genetics | www.example.org 3 June 2019 | Volume 10 | Article 524\nGlymour et al.\n"
               "causal structure, and nothing more.\n")
        quote = '"nothing but statistical estimation of parameters describing a graphical causal structure"'
        root = self.vault(f"They say it is {quote}.\n", raw=raw)
        self.assertEqual(run(root, "Research/T/A.md")[1]["notes"][0]["missing"], [])
        changed = quote.replace("graphical causal structure", "graphical causal model")
        root = self.vault(f"They say it is {changed}.\n", raw=raw)
        self.assertEqual(len(run(root, "Research/T/A.md")[1]["notes"][0]["missing"]), 1)
        root = self.vault(f"They say it is {quote}.\n", raw=raw.replace("Glymour et al.", "filler words " * 200))
        self.assertEqual(len(run(root, "Research/T/A.md")[1]["notes"][0]["missing"]), 1)

    def test_code_fenced_inside_a_callout_is_not_checked(self):
        self.assertEqual(self.facts(
            "> [!info]- Simulation\n> Setup with 0.27.\n> ```python\n> rng = np.random.default_rng(2026)\n"
            "> T, D = 156, 30  # 'a comment of more than five words'\n> print(\"a string of more than five words\")\n"
            "> ```\n> Result 0.31.\n\nAfter 640.\n"
        ), [("number", "0.27"), ("number", "0.31"), ("number", "640")])

    def test_years_and_raw_line_references_are_not_facts(self):
        self.assertEqual(self.facts(
            "Superseded by the 2026 textbook; seed 2026; founded in 1971.\\n"
            "| 1973 | QCD |\\n"
            "Quoted from raw lines 144-150 and (raw line 155).\\n"
            "But n = 2000 draws, 2,000 replications and 3500 units are facts.\\n"
        ), [("number", "2000"), ("number", "2,000"), ("number", "3500")])

    def test_quotation_words_are_words_not_numbers_or_halves_of_a_compound(self):
        self.assertEqual(self.facts(
            'Prices "\\\\$3.00 at \\\\$1.00" and "appeared in the pre-period" are too short; '
            '"it appeared in the pre-period" is long enough.\\n'
        ), [("quote", "it appeared in the pre-period"), ("number", "$3.00"), ("number", "$1.00")])

    def test_a_source_that_links_another_note_is_not_a_raw_file(self):
        root = self.vault("Claims 0.99.\\n", source="[[Overview]]",
                          extra={"Research/T/Overview.md": note("Overview", "Says 0.5.\\n")})
        code, payload = run(root, "Research/T/A.md")
        self.assertEqual((code, payload["notes"][0]["state"], payload["notes"][0]["checked"]), (0, "skipped", 0))


class SourceTest(GroundCase):
    def test_note_without_a_raw_source_is_skipped(self):
        root = self.vault("Claims 0.99.\n", source="concept note, no raw source", doc_type="concept-note")
        code, payload = run(root, "Research/T/A.md")
        self.assertEqual(code, 0)
        self.assertEqual((payload["notes"][0]["state"], payload["summary"]["skipped"]), ("skipped", 1))

    def test_unresolved_or_unreadable_source_fails(self):
        root = self.vault("Claims 0.99.\n", source="[[raw/gone.pdf]]")
        code, payload = run(root, "Research/T/A.md")
        self.assertEqual((code, payload["notes"][0]["state"], payload["summary"]["unreadable"]), (1, "unreadable", 1))
        self.assertIn("raw/gone.pdf", payload["notes"][0]["error"])
        root = self.vault("Claims 0.99.\n", source="[[raw/broken.pdf]]", extra={"Research/T/raw/broken.pdf": b"not a pdf"})
        code, payload = run(root, "Research/T/A.md")
        self.assertEqual((code, payload["notes"][0]["state"]), (1, "unreadable"))

    def test_pdf_sources_go_through_common_extract_text(self):
        root = self.vault("Claims 0.99 and 0.27.\n", source="[[raw/paper.pdf]]", extra={"Research/T/raw/paper.pdf": b"%PDF-fake"})
        seen = []
        original = common.extract_text
        common.extract_text = lambda path, *a, **k: seen.append(path.name) or "A table: 0.27 only."
        self.addCleanup(setattr, common, "extract_text", original)
        code, payload = run(root, "Research/T/A.md", "Research/T/A.md")
        self.assertEqual(seen, ["paper.pdf"])  # read once, though the note was named twice
        self.assertEqual([m["text"] for m in payload["notes"][0]["missing"]], ["0.99"])
        self.assertEqual(len(payload["notes"]), 1)

    def test_directories_expand_to_their_notes_and_bad_paths_are_usage_errors(self):
        root = self.vault("Claims 0.27.\n", extra={"Research/T/B.md": note("B", "Claims 0.27.\n", source="[[raw/paper.md]]")})
        code, payload = run(root, "Research/T")
        self.assertEqual((code, [n["path"] for n in payload["notes"]]), (0, ["Research/T/A.md", "Research/T/B.md"]))
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(ground.main(["--root", str(root), "Research/T/Nope.md"]), 2)
            with self.assertRaises(SystemExit) as ctx:
                ground.main(["--root", str(root)])
            self.assertEqual(ctx.exception.code, 2)

    def test_entry_point_runs_as_a_file(self):
        root = self.vault("Claims 0.99.\n")
        done = subprocess.run([sys.executable, str(GROUND_PY), "--root", str(root), "--json", "Research/T/A.md"],
                              capture_output=True, text=True, cwd=str(root))
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertEqual(json.loads(done.stdout)["summary"]["missing"], 1)


class MarkTest(GroundCase):
    def mark_vault(self):
        ok = "Coverage was 94.6%.\n"
        return self.vault(ok, extra={
            "Research/T/Legacy.md": note("Legacy", ok, source="[[raw/paper.md]]", status="ingested"),
            "Research/T/Wrong.md": note("Wrong", "Coverage was 96.4%.\n", source="[[raw/paper.md]]"),
            "Research/T/Empty.md": note("Empty", "No checkable facts here.\n", source="[[raw/paper.md]]"),
            "Research/T/Reviewed.md": note("Reviewed", ok, source="[[raw/paper.md]]", status="reviewed"),
            "Research/T/Evergreen.md": note("Evergreen", ok, source="[[raw/paper.md]]", status="evergreen"),
            "Research/T/Disputed.md": note("Disputed", ok, source="[[raw/paper.md]]", status="disputed"),
            "Research/T/Superseded.md": note("Superseded", ok, source="[[raw/paper.md]]", status="superseded"),
        })

    def test_mark_sets_grounded_only_on_clean_ingested_notes(self):
        root = self.mark_vault()
        before = {p.name: p.read_text() for p in (root / "Research/T").glob("*.md")}
        code, payload = run(root, "Research/T", "--mark")
        self.assertEqual(code, 1)  # Wrong.md still has a missing fact
        after = {p.name: p.read_text() for p in (root / "Research/T").glob("*.md")}
        self.assertEqual(after["A.md"], before["A.md"].replace("aliases: []\n---", "aliases: []\nstatus: grounded\n---"))
        self.assertEqual(after["Legacy.md"], before["Legacy.md"].replace("status: ingested", "status: grounded"))
        for name in ("Wrong.md", "Empty.md", "Reviewed.md", "Evergreen.md", "Disputed.md", "Superseded.md"):
            self.assertEqual(after[name], before[name], name)
        self.assertEqual(sorted(n["path"] for n in payload["notes"] if n["marked"]), ["Research/T/A.md", "Research/T/Legacy.md"])
        self.assertEqual(payload["summary"]["marked"], 2)
        # Idempotent: grounded notes are left alone on a second run.
        _, again = run(root, "Research/T", "--mark")
        self.assertEqual(again["summary"]["marked"], 0)
        self.assertEqual({p.name: p.read_text() for p in (root / "Research/T").glob("*.md")}, after)

    def test_without_mark_nothing_is_written_and_dry_run_only_reports(self):
        root = self.mark_vault()
        before = {p.name: p.read_bytes() for p in (root / "Research/T").glob("*.md")}
        _, plain = run(root, "Research/T")
        self.assertEqual(plain["summary"]["marked"], 0)
        _, dry = run(root, "Research/T", "--mark", "--dry-run")
        self.assertEqual((dry["dry_run"], dry["summary"]["marked"]), (True, 2))
        self.assertEqual({p.name: p.read_bytes() for p in (root / "Research/T").glob("*.md")}, before)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            ground.main(["--root", str(root), "Research/T", "--mark", "--dry-run"])
        self.assertIn("Would mark 2 notes as grounded (dry run: nothing written)", out.getvalue())


if __name__ == "__main__":
    unittest.main()
