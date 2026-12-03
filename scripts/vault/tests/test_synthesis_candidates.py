import contextlib
import io
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

import common
import synthesis_candidates
from helpers import make_vault, note

SCRIPT = Path(synthesis_candidates.__file__).resolve()


def run(root, *argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = synthesis_candidates.main(["--root", str(root), *argv])
    return code, out.getvalue()


def candidates(root, *argv):
    code, out = run(root, "--json", *argv)
    return code, json.loads(out)


def sourced(title, source, body="Body.\n", **fields):
    return note(title, body, source=f"[[raw/{source}.pdf]]", **fields)


def raws(*names):
    return {f"Research/T/raw/{name}.pdf": b"%PDF" for name in names}


class LinkMatchTest(unittest.TestCase):
    def vault(self, files):
        root = make_vault(files)
        self.addCleanup(shutil.rmtree, root)
        return root

    def base(self):
        return {
            **raws("alpha", "beta", "gamma", "delta"),
            "Research/T/Partial Pooling.md": note("Partial Pooling", source=..., doc_type="concept-note"),
            "Research/T/A1.md": sourced("A1", "alpha", "Uses [[Partial Pooling]].\n"),
            "Research/T/A2.md": sourced("A2", "alpha", depends_on=["[[Partial Pooling]]"]),
            "Research/T/B1.md": sourced("B1", "beta", "See [[Partial Pooling|pooling]].\n"),
            "Research/T/C1.md": sourced("C1", "gamma", used_by=["[[Partial Pooling]]"]),
            "Research/T/Shrinkage.md": sourced("Shrinkage", "delta"),
            "Research/T/D1.md": sourced("D1", "alpha", "About [[Shrinkage]].\n"),
            "Research/T/D2.md": sourced("D2", "beta", "About [[Shrinkage]].\n"),
        }

    def test_concept_linked_from_three_sources_is_a_candidate(self):
        root = self.vault(self.base())
        code, data = candidates(root)
        self.assertEqual(code, 0)
        self.assertEqual(data["min_sources"], 3)
        self.assertEqual(data["total"], 2)
        self.assertEqual([c["concept"] for c in data["candidates"]], ["Partial Pooling", "Shrinkage"])
        first = data["candidates"][0]
        self.assertEqual(first["concept_notes"], ["Research/T/Partial Pooling.md"])
        self.assertEqual((first["source_count"], first["note_count"]), (3, 4))
        self.assertEqual(first["sources"], [
            {"source": "Research/T/raw/alpha.pdf", "id": None, "title": "alpha",
             "notes": ["Research/T/A1.md", "Research/T/A2.md"]},
            {"source": "Research/T/raw/beta.pdf", "id": None, "title": "beta", "notes": ["Research/T/B1.md"]},
            {"source": "Research/T/raw/gamma.pdf", "id": None, "title": "gamma", "notes": ["Research/T/C1.md"]},
        ])
        # The concept note's own source counts: Shrinkage is covered by delta, alpha and beta.
        second = data["candidates"][1]
        self.assertEqual([s["source"] for s in second["sources"]],
                         ["Research/T/raw/alpha.pdf", "Research/T/raw/beta.pdf", "Research/T/raw/delta.pdf"])
        self.assertEqual(second["sources"][2]["notes"], ["Research/T/Shrinkage.md"])

    def test_min_sources_threshold(self):
        files = self.base()
        del files["Research/T/C1.md"], files["Research/T/D2.md"]
        root = self.vault(files)
        self.assertEqual(candidates(root)[1]["candidates"], [])
        _, data = candidates(root, "--min-sources", "2")
        self.assertEqual([(c["concept"], c["source_count"]) for c in data["candidates"]],
                         [("Partial Pooling", 2), ("Shrinkage", 2)])
        self.assertEqual(data["min_sources"], 2)

    def test_concept_covered_by_a_synthesis_note_is_left_out(self):
        files = self.base()
        files["Research/T/Partial Pooling - Synthesis.md"] = note(
            "Partial Pooling - Synthesis", "Brings together [[A1]], [[B1]] and [[C1]].\n",
            tags=["source/own", "topic/test", "type/synthesis"], source=..., doc_type="synthesis")
        root = self.vault(files)
        code, data = candidates(root)
        self.assertEqual(code, 0)
        self.assertEqual([c["concept"] for c in data["candidates"]], ["Shrinkage"])
        self.assertEqual((data["total"], data["covered"]), (1, 1))
        self.assertEqual(data["covered_concepts"], [{
            "concept": "Partial Pooling", "concept_notes": ["Research/T/Partial Pooling.md"],
            "covered_by": ["Research/T/Partial Pooling - Synthesis.md"]}])

    def test_synthesis_note_that_only_links_to_a_concept_does_not_cover_it(self):
        files = self.base()
        files["Research/T/Forecast Validation - Synthesis.md"] = note(
            "Forecast Validation - Synthesis", "Mentions [[Partial Pooling]] and [[Shrinkage]] in passing.\n",
            tags=["source/own", "topic/test", "type/synthesis"], source=..., doc_type="synthesis",
            depends_on=["[[Partial Pooling]]"])
        root = self.vault(files)
        _, data = candidates(root)
        self.assertEqual([c["concept"] for c in data["candidates"]], ["Partial Pooling", "Shrinkage"])
        self.assertEqual((data["covered"], data["candidates"][0]["source_count"]), (0, 3))

    def test_a_synthesis_note_is_not_itself_a_candidate(self):
        files = self.base()
        files["Research/T/Partial Pooling.md"] = note(
            "Partial Pooling", tags=["source/ingested", "type/synthesis"], source=..., doc_type="synthesis")
        root = self.vault(files)
        self.assertEqual([c["concept"] for c in candidates(root)[1]["candidates"]], ["Shrinkage"])

    def test_overviews_indexes_and_answers_are_not_concepts_and_generated_notes_do_not_count(self):
        root = self.vault({
            **raws("alpha", "beta", "gamma", "delta"),
            "Research/T/_Index.md": note("T", "[[P Overview]] [[Real Concept]]\n", tags=["type/index"], source=...),
            "Research/T/P Overview.md": sourced("P Overview", "delta", tags=["type/overview"]),
            "Research/T/Learning Path.md": sourced("T - Learning Path", "delta", "[[Real Concept]]\n", generated=True),
            "Questions-and-Answers/Q - One.md": note("Q: One", tags=["type/qa"], source=...),
            "Research/T/Real Concept.md": note("Real Concept", source=...),
            "Research/T/A.md": sourced("A", "alpha", "[[P Overview]] [[Q - One]] [[_Index]] [[Real Concept]]\n"),
            "Research/T/B.md": sourced("B", "beta", "[[P Overview]] [[Q - One]] [[_Index]] [[Real Concept]]\n"),
            "Research/T/C.md": sourced("C", "gamma", "[[P Overview]] [[Q - One]] [[_Index]]\n"),
        })
        _, data = candidates(root)
        self.assertEqual(data["candidates"], [])
        _, data = candidates(root, "--min-sources", "2")
        self.assertEqual([(c["concept"], c["source_count"]) for c in data["candidates"]], [("Real Concept", 2)])

    def test_one_note_written_from_many_sources_is_not_a_candidate_on_its_own(self):
        root = self.vault({
            **raws("alpha", "beta", "gamma"),
            "Research/T/Concept.md": note("Concept", source=...),
            "Research/T/Survey.md": note("Survey", "[[Concept]]\n",
                                         source=["[[raw/alpha.pdf]]", "[[raw/beta.pdf]]", "[[raw/gamma.pdf]]"]),
        })
        self.assertEqual(candidates(root)[1]["candidates"], [])

    def test_ranked_by_number_of_sources_and_limited_by_n(self):
        files = {**raws("s1", "s2", "s3", "s4", "s5")}
        for concept, count in (("Small", 3), ("Large", 5), ("Medium", 4)):
            files[f"Research/T/{concept}.md"] = note(concept, source=...)
            for i in range(1, count + 1):
                files[f"Research/T/{concept} from s{i}.md"] = sourced(f"{concept} from s{i}", f"s{i}",
                                                                     f"[[{concept}]]\n")
        root = self.vault(files)
        _, data = candidates(root)
        self.assertEqual([(c["concept"], c["source_count"]) for c in data["candidates"]],
                         [("Large", 5), ("Medium", 4), ("Small", 3)])
        _, data = candidates(root, "-n", "2")
        self.assertEqual([c["concept"] for c in data["candidates"]], ["Large", "Medium"])
        self.assertEqual(data["total"], 3)

    def test_human_output_puts_the_count_first(self):
        root = self.vault(self.base())
        code, out = run(root, "-n", "1")
        self.assertEqual(code, 0)
        lines = out.splitlines()
        self.assertTrue(lines[0].startswith("2 concepts are covered by 3 or more sources"), lines[0])
        self.assertIn("showing 1", lines[0])
        self.assertIn("Partial Pooling", lines[1])
        self.assertIn("3 sources", lines[1])
        self.assertIn("alpha", out)
        self.assertNotIn("Shrinkage", out)

    def test_registry_titles_and_ids_label_the_sources(self):
        root = self.vault(self.base())
        common.save_sources(root, [
            {"id": "alpha-2020", "title": "Alpha et al. 2020", "raw": "Research/T/raw/alpha.pdf"},
            {"id": "unrelated", "title": "Unrelated", "raw": "Research/T/raw/zeta.pdf"},
        ])
        _, data = candidates(root)
        sources = data["candidates"][0]["sources"]
        self.assertEqual((sources[0]["id"], sources[0]["title"]), ("alpha-2020", "Alpha et al. 2020"))
        self.assertEqual((sources[1]["id"], sources[1]["title"]), (None, "beta"))

    def test_nothing_is_written(self):
        root = self.vault(self.base())
        before = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
        run(root)
        self.assertEqual({p: p.read_bytes() for p in root.rglob("*") if p.is_file()}, before)


class NameMatchTest(unittest.TestCase):
    def test_notes_sharing_a_title_or_alias_after_normalisation_form_one_concept(self):
        root = make_vault({
            **raws("alpha", "beta", "gamma", "delta"),
            "Research/T/A/Synthetic Control.md": sourced("Synthetic Control", "alpha"),
            "Research/T/B/Abadie Method.md": sourced("Abadie Method", "beta", aliases=["synthetic controls"]),
            "Research/T/C/SCM.md": sourced("SCM", "gamma", aliases=["Synthetic-Control"]),
            "Research/T/D/Other.md": sourced("Other", "delta", aliases=["Synthetic Control Variants"]),
        })
        self.addCleanup(shutil.rmtree, root)
        code, data = candidates(root)
        self.assertEqual(code, 0)
        self.assertEqual(len(data["candidates"]), 1)
        only = data["candidates"][0]
        self.assertEqual(only["concept"], "Synthetic Control")
        self.assertEqual(only["concept_notes"], ["Research/T/A/Synthetic Control.md", "Research/T/B/Abadie Method.md",
                                                 "Research/T/C/SCM.md"])
        self.assertEqual([s["source"] for s in only["sources"]],
                         ["Research/T/raw/alpha.pdf", "Research/T/raw/beta.pdf", "Research/T/raw/gamma.pdf"])

    def test_names_and_links_are_combined(self):
        root = make_vault({
            **raws("alpha", "beta", "gamma"),
            "Research/T/A/Lasso.md": sourced("Lasso", "alpha"),
            "Research/T/B/L1 Penalty.md": sourced("L1 Penalty", "beta", aliases=["LASSO"]),
            "Research/T/C/Sparse Regression.md": sourced("Sparse Regression", "gamma", "Builds on [[L1 Penalty]].\n"),
        })
        self.addCleanup(shutil.rmtree, root)
        _, data = candidates(root)
        self.assertEqual([(c["concept"], c["source_count"], c["note_count"]) for c in data["candidates"]],
                         [("Lasso", 3, 3)])

    def test_synthesis_note_with_the_same_name_covers_the_concept(self):
        root = make_vault({
            **raws("alpha", "beta", "gamma"),
            "Research/T/A/Lasso.md": sourced("Lasso", "alpha"),
            "Research/T/B/L1.md": sourced("L1", "beta", aliases=["lasso"]),
            "Research/T/C/Sparse.md": sourced("Sparse", "gamma", aliases=["The Lasso"]),
            "Research/T/C/More.md": sourced("More", "gamma", aliases=["Lasso."]),
            "Notes/Lasso Synthesis.md": note("Lasso Synthesis", tags=["source/own", "type/synthesis"], source=...,
                                             aliases=["LASSO"]),
        })
        self.addCleanup(shutil.rmtree, root)
        _, data = candidates(root)
        self.assertEqual((data["candidates"], data["covered"]), ([], 1))


class ScriptTest(unittest.TestCase):
    def test_runs_as_a_file(self):
        root = make_vault({**raws("alpha"), "Research/T/A.md": sourced("A", "alpha")})
        self.addCleanup(shutil.rmtree, root)
        done = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), "--json"],
                              capture_output=True, text=True, cwd=str(root))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(json.loads(done.stdout)["candidates"], [])


if __name__ == "__main__":
    unittest.main()
