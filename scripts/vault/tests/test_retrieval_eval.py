import contextlib
import hashlib
import io
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

import common
from helpers import make_vault, note

SCRIPT = Path(__file__).resolve().parent.parent / "retrieval_eval.py"
ADSTOCK = "Research/T/Adstock Carryover.md"
SATURATION = "Research/T/Saturation Curve.md"
GEO = "Research/T/Geo Experiments.md"


def run(root, *args):
    """Call the CLI entry point in-process; return (exit code, stdout, stderr)."""
    import retrieval_eval

    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = retrieval_eval.main([*args, "--root", str(root)])
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue(), err.getvalue()


def snapshot(root):
    out = {}
    for p in sorted(Path(root).rglob("*")):
        rel = p.relative_to(root).as_posix()
        if p.is_file() and not rel.startswith(common.CACHE_DIR + "/"):
            out[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


QUESTIONS = [
    {"q": "adstock carryover", "gold": [ADSTOCK], "kind": "keyword"},
    {"q": "media outlay keeps lifting sales in later weeks", "gold": [ADSTOCK], "kind": "paraphrase"},
    {"q": "randomise regions to measure lift", "gold": ["Research/T/Missing Twin.md", GEO], "kind": "paraphrase"},
    {"q": "diminishing returns at high spend", "gold": [ADSTOCK], "kind": "paraphrase"},
]


def jsonl(rows):
    return "".join(json.dumps(r) + "\n" for r in rows)


class EvalCase(unittest.TestCase):
    def vault(self, questions=QUESTIONS, extra=None):
        files = {
            ADSTOCK: note("Adstock Carryover", "Media outlay keeps lifting sales in later weeks. Spend decays.\n"),
            SATURATION: note("Saturation Curve", "Diminishing returns appear at high spend levels.\n"),
            GEO: note("Geo Experiments", "Randomise regions to measure lift.\n"),
            "Research/T/Missing Twin.md": note("Missing Twin", "Unrelated filler.\n"),
            "Research/T/_Index.md": "---\ntitle: T\ntags:\n  - type/index\n---\n\n# T\n",
        }
        if questions is not None:
            files["_meta/retrieval-eval/questions.jsonl"] = questions if isinstance(questions, str) else jsonl(questions)
        files.update(extra or {})
        root = make_vault(files)
        self.addCleanup(shutil.rmtree, root)
        return root


class ScoreTest(EvalCase):
    def test_reports_recall_and_mrr_overall_and_by_kind_for_search_and_title_baseline(self):
        root = self.vault()
        before = snapshot(root)
        code, out, err = run(root, "--json")
        self.assertEqual((code, err), (0, ""))
        data = json.loads(out)
        self.assertEqual((data["questions"], data["notes"], data["k"]), (4, 4, 10))
        self.assertEqual(sorted(data["systems"]), ["search", "title-only"])

        def row(system, kind):
            got = data["systems"][system][kind]
            return got["n"], [round(got[key], 4) for key in ("recall@1", "recall@5", "recall@10", "mrr")]

        self.assertEqual(row("search", "overall"), (4, [0.75, 1.0, 1.0, 0.875]))
        self.assertEqual(row("search", "paraphrase"), (3, [0.6667, 1.0, 1.0, 0.8333]))
        self.assertEqual(row("search", "keyword"), (1, [1.0, 1.0, 1.0, 1.0]))
        self.assertEqual(row("title-only", "overall"), (4, [0.25, 0.25, 0.25, 0.25]))
        self.assertEqual(row("title-only", "paraphrase"), (3, [0.0, 0.0, 0.0, 0.0]))
        self.assertEqual(row("title-only", "keyword"), (1, [1.0, 1.0, 1.0, 1.0]))
        self.assertEqual(snapshot(root), before)

    def test_json_lists_the_rank_of_the_first_gold_note_per_question(self):
        root = self.vault()
        data = json.loads(run(root, "--json")[1])
        self.assertEqual([(d["q"], d["kind"], d["rank"], d["title_rank"]) for d in data["details"]], [
            ("adstock carryover", "keyword", 1, 1),
            ("media outlay keeps lifting sales in later weeks", "paraphrase", 1, None),
            ("randomise regions to measure lift", "paraphrase", 1, None),
            ("diminishing returns at high spend", "paraphrase", 2, None),
        ])
        self.assertEqual(data["details"][3]["top"], SATURATION)

    def test_k_adds_a_cutoff_and_deepens_the_ranking(self):
        root = self.vault()
        data = json.loads(run(root, "-k", "2", "--json")[1])
        self.assertEqual(data["k"], 2)
        overall = data["systems"]["search"]["overall"]
        self.assertEqual(sorted(overall), ["mrr", "n", "recall@1", "recall@10", "recall@2", "recall@5"])
        self.assertEqual(overall["recall@2"], 1.0)
        self.assertEqual(run(root, "-k", "0")[0], 2)

    def test_human_table_shows_both_systems_the_gain_and_the_misses(self):
        questions = QUESTIONS + [{"q": "numbat burrows", "gold": [GEO], "kind": "paraphrase"}]
        root = self.vault(questions)
        code, out, err = run(root)
        self.assertEqual((code, err), (0, ""))
        lines = out.splitlines()
        self.assertEqual(lines[0], "5 questions (4 paraphrase, 1 keyword) against 4 notes")
        table = [line.split() for line in lines if line.startswith(("system", "search", "title-only", "gain"))]
        self.assertEqual(table[0], ["system", "kind", "n", "R@1", "R@5", "R@10", "MRR"])
        self.assertEqual(table[1], ["search", "overall", "5", "0.600", "0.800", "0.800", "0.700"])
        self.assertEqual(table[2], ["search", "paraphrase", "4", "0.500", "0.750", "0.750", "0.625"])
        self.assertEqual(table[3], ["search", "keyword", "1", "1.000", "1.000", "1.000", "1.000"])
        self.assertEqual(table[4], ["title-only", "overall", "5", "0.200", "0.200", "0.200", "0.200"])
        self.assertEqual(table[7], ["gain", "overall", "5", "+0.400", "+0.600", "+0.600", "+0.500"])
        self.assertEqual(table[8], ["gain", "paraphrase", "4", "+0.500", "+0.750", "+0.750", "+0.625"])
        self.assertIn("Not in the top 10 of search: 1", out)
        self.assertIn("[paraphrase] numbat burrows", out)
        self.assertIn(GEO, out)

    def test_questions_option_and_running_as_a_file(self):
        root = self.vault(questions=None, extra={"elsewhere/q.jsonl": jsonl(QUESTIONS[:1])})
        code, out, err = run(root)
        self.assertEqual((code, out), (2, ""))
        self.assertIn("questions.jsonl", err)
        done = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), "--questions",
                               str(root / "elsewhere/q.jsonl"), "--json"], capture_output=True, text=True)
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(json.loads(done.stdout)["systems"]["search"]["overall"]["n"], 1)


class ValidationTest(EvalCase):
    def assert_refused(self, questions, *needles):
        root = self.vault(questions)
        code, out, err = run(root, "--json")
        self.assertEqual((code, out), (2, ""), err)
        for needle in needles:
            self.assertIn(needle, err)

    def test_missing_gold_path_is_exit_2(self):
        self.assert_refused([{"q": "x", "gold": [ADSTOCK, "Research/T/Gone.md"], "kind": "keyword"}],
                            "Research/T/Gone.md", "line 1")

    def test_gold_path_outside_the_searched_notes_is_exit_2(self):
        self.assert_refused(QUESTIONS[:1] + [{"q": "x", "gold": ["Research/T/_Index.md"], "kind": "keyword"}],
                            "Research/T/_Index.md", "line 2")

    def test_malformed_lines_are_exit_2(self):
        self.assert_refused("{not json\n", "line 1")
        self.assert_refused([{"q": "x", "gold": [ADSTOCK], "kind": "guess"}], "kind", "line 1")
        self.assert_refused([{"q": "x", "gold": [], "kind": "keyword"}], "gold", "line 1")
        self.assert_refused([{"q": " ", "gold": [ADSTOCK], "kind": "keyword"}], "q", "line 1")
        self.assert_refused("\n", "no questions")


if __name__ == "__main__":
    unittest.main()
