import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

import common
import review
from helpers import make_vault, note

SCRIPT = Path(review.__file__).resolve()


def run(root, *argv):
    """Run review.main against a throwaway vault; return (exit code, stdout)."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out), mock.patch.dict(os.environ, {"VAULT_TODAY": "2026-03-04"}):
        code = review.main(["--root", str(root), *argv])
    return code, out.getvalue()


def queue_paths(root, *argv):
    code, out = run(root, "queue", "--json", *argv)
    return code, [e["path"] for e in json.loads(out)["queue"]]


def snapshot(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


class QueueTest(unittest.TestCase):
    def vault(self, files):
        root = make_vault(files)
        self.addCleanup(shutil.rmtree, root)
        return root

    def test_queue_offers_only_ingested_and_grounded_notes(self):
        root = self.vault({
            "Research/T/_Index.md": note("T", tags=["type/index"]),
            "Research/T/Learning Path.md": note("T - Learning Path", generated=True),
            "Research/T/A Default.md": note("A Default"),
            "Research/T/B Ingested.md": note("B Ingested", status="ingested"),
            "Research/T/C Grounded.md": note("C Grounded", status="grounded"),
            "Research/T/D Legacy.md": note("D Legacy", status="complete"),
            "Research/T/E Reviewed.md": note("E Reviewed", status="reviewed", last_reviewed="2026-01-01"),
            "Research/T/F Evergreen.md": note("F Evergreen", status="evergreen"),
            "Research/T/G Disputed.md": note("G Disputed", status="disputed", disputed_by=["[[A Default]]"]),
            "Research/T/H Superseded.md": note("H Superseded", status="superseded", superseded_by=["[[A Default]]"]),
            "Notes/Own.md": note("Own", tags=["source/own", "type/note"]),
        })
        code, paths = queue_paths(root)
        self.assertEqual(code, 0)
        self.assertEqual(paths, ["Research/T/A Default.md", "Research/T/B Ingested.md",
                                 "Research/T/C Grounded.md", "Research/T/D Legacy.md"])

    def test_never_reviewed_first_then_oldest_last_reviewed(self):
        root = self.vault({
            "Research/T/A.md": note("A", last_reviewed="2026-02-01"),
            "Research/T/B.md": note("B", last_reviewed="2025-06-30"),
            "Research/T/C.md": note("C"),
            "Research/T/D.md": note("D", status="grounded", last_reviewed="2025-12-31"),
        })
        code, out = run(root, "queue", "--json")
        entries = json.loads(out)["queue"]
        self.assertEqual([e["path"] for e in entries],
                         ["Research/T/C.md", "Research/T/B.md", "Research/T/D.md", "Research/T/A.md"])
        self.assertEqual([e["last_reviewed"] for e in entries], [None, "2025-06-30", "2025-12-31", "2026-02-01"])
        self.assertEqual([e["rank"] for e in entries], [1, 2, 3, 4])
        self.assertEqual(entries[2]["status"], "grounded")
        self.assertEqual(entries[0]["title"], "C")
        self.assertEqual(entries[0]["topic"], "T")

    def test_ties_go_to_the_note_more_notes_depend_on(self):
        root = self.vault({
            "Research/T/A Leaf.md": note("A Leaf"),
            "Research/T/B Hub.md": note("B Hub"),
            "Research/T/C Mid.md": note("C Mid"),
            "Research/U/X.md": note("X", depends_on=["[[B Hub]]"], status="reviewed"),
            "Research/U/Y.md": note("Y", depends_on=["[[B Hub]]", "[[C Mid]]"], status="reviewed"),
        })
        code, out = run(root, "queue", "--json")
        entries = json.loads(out)["queue"]
        self.assertEqual([e["path"] for e in entries],
                         ["Research/T/B Hub.md", "Research/T/C Mid.md", "Research/T/A Leaf.md"])
        self.assertEqual([e["dependents"] for e in entries], [2, 1, 0])

    def test_note_waits_for_its_unreviewed_in_topic_prerequisites(self):
        # "A Late" would win on every other rule: never reviewed and most depended on.
        root = self.vault({
            "Research/T/A Late.md": note("A Late", depends_on=["[[M Base]]"]),
            "Research/T/M Base.md": note("M Base", last_reviewed="2026-01-01", depends_on=["[[Z Root]]"]),
            "Research/T/Z Root.md": note("Z Root", last_reviewed="2026-02-01"),
            "Research/T/P1.md": note("P1", depends_on=["[[A Late]]"], status="reviewed"),
            "Research/T/P2.md": note("P2", depends_on=["[[A Late]]"], status="reviewed"),
        })
        _, paths = queue_paths(root)
        self.assertEqual(paths, ["Research/T/Z Root.md", "Research/T/M Base.md", "Research/T/A Late.md"])

    def test_reviewed_or_out_of_topic_prerequisites_do_not_hold_a_note_back(self):
        root = self.vault({
            "Research/T/A.md": note("A", depends_on=["[[Done]]", "[[Elsewhere]]", "[[Missing Note]]"]),
            "Research/T/Done.md": note("Done", status="reviewed", last_reviewed="2026-01-01"),
            "Research/U/Elsewhere.md": note("Elsewhere", last_reviewed="2026-01-01"),
        })
        _, paths = queue_paths(root)
        self.assertEqual(paths, ["Research/T/A.md", "Research/U/Elsewhere.md"])

    def test_dependency_cycle_is_broken_deterministically(self):
        root = self.vault({
            "Research/T/A.md": note("A", depends_on=["[[B]]"]),
            "Research/T/B.md": note("B", depends_on=["[[A]]"]),
            "Research/T/C.md": note("C", depends_on=["[[A]]"]),
        })
        first = queue_paths(root)
        self.assertEqual(first, (0, ["Research/T/A.md", "Research/T/B.md", "Research/T/C.md"]))
        self.assertEqual(queue_paths(root), first)

    def test_note_behind_a_cycle_still_waits_for_the_notes_in_it(self):
        # "A Hub" outranks the cycle on every other rule, but both cycle notes lead to it.
        root = self.vault({
            "Research/T/A Hub.md": note("A Hub", depends_on=["[[Y]]"]),
            "Research/T/X.md": note("X", depends_on=["[[Y]]"], last_reviewed="2026-01-01"),
            "Research/T/Y.md": note("Y", depends_on=["[[X]]"], last_reviewed="2026-02-01"),
            "Research/T/P1.md": note("P1", depends_on=["[[A Hub]]"], status="reviewed"),
            "Research/T/P2.md": note("P2", depends_on=["[[A Hub]]"], status="reviewed"),
            "Research/T/P3.md": note("P3", depends_on=["[[A Hub]]"], status="reviewed"),
        })
        _, paths = queue_paths(root)
        self.assertEqual(paths, ["Research/T/X.md", "Research/T/Y.md", "Research/T/A Hub.md"])

    def test_limit_and_topic_filter(self):
        root = self.vault({
            **{f"Research/T/N{i:02d}.md": note(f"N{i:02d}") for i in range(12)},
            "Research/U/Other.md": note("Other"),
        })
        code, out = run(root, "queue", "--json")
        data = json.loads(out)
        self.assertEqual((code, len(data["queue"]), data["waiting"]), (0, 10, 13))
        _, paths = queue_paths(root, "-n", "3")
        self.assertEqual(paths, ["Research/T/N00.md", "Research/T/N01.md", "Research/T/N02.md"])
        code, out = run(root, "queue", "--json", "--topic", "U")
        data = json.loads(out)
        self.assertEqual((code, [e["path"] for e in data["queue"]], data["waiting"]), (0, ["Research/U/Other.md"], 1))

    def test_unknown_topic_is_a_usage_error(self):
        root = self.vault({"Research/T/A.md": note("A")})
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code, out = run(root, "queue", "--topic", "Nope")
        self.assertEqual(code, 2)
        self.assertIn("Nope", err.getvalue())
        self.assertIn("T", err.getvalue())

    def test_human_output_puts_the_count_first(self):
        root = self.vault({"Research/T/A.md": note("A"), "Research/T/B.md": note("B", status="reviewed")})
        code, out = run(root, "queue")
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith("1 note waiting for review"), out)
        self.assertIn("Research/T/A.md", out)
        self.assertNotIn("Research/T/B.md", out)

    def test_empty_queue_is_clean(self):
        root = self.vault({"Research/T/A.md": note("A", status="reviewed")})
        code, out = run(root, "queue")
        self.assertEqual(code, 0)
        self.assertTrue(out.startswith("0 notes waiting for review"), out)


class MarkTest(unittest.TestCase):
    def vault(self, files):
        root = make_vault(files)
        self.addCleanup(shutil.rmtree, root)
        return root

    def test_mark_sets_status_and_last_reviewed_and_logs(self):
        original = ('---\ntitle: "A: note"\ntags:\n- type/concept\nstatus: grounded\n'
                    'depends_on:\n  - "[[B]]"\n---\n\n# A\n\nBody $x_{\\,:i}$.\n')
        root = self.vault({"Research/T/A.md": original, "Research/T/B.md": note("B")})
        before_b = (root / "Research/T/B.md").read_bytes()
        code, out = run(root, "mark", "Research/T/A.md")
        self.assertEqual(code, 0)
        self.assertEqual((root / "Research/T/A.md").read_text(encoding="utf-8"),
                         '---\ntitle: "A: note"\ntags:\n- type/concept\nstatus: reviewed\n'
                         'depends_on:\n  - "[[B]]"\nlast_reviewed: 2026-03-04\n---\n\n# A\n\nBody $x_{\\,:i}$.\n')
        self.assertEqual((root / "Research/T/B.md").read_bytes(), before_b)
        log = (root / common.LOG_FILE).read_text(encoding="utf-8")
        self.assertIn("## [2026-03-04] review | ", log)
        self.assertIn("Research/T/A.md", log)
        self.assertIn("reviewed", out)
        self.assertIn("Research/T/A.md", out)

    def test_mark_adds_status_when_absent_and_accepts_names_and_absolute_paths(self):
        root = self.vault({"Research/T/A.md": note("A"), "Research/T/B Note.md": note("B Note")})
        code, out = run(root, "mark", "--json", "B Note", str(root / "Research/T/A.md"))
        self.assertEqual(code, 0)
        for rel in ("Research/T/A.md", "Research/T/B Note.md"):
            fm = common.read_note(rel, root).fm
            self.assertEqual((fm["status"], str(fm["last_reviewed"])), ("reviewed", "2026-03-04"))
        data = json.loads(out)
        self.assertEqual(sorted(m["path"] for m in data["marked"]), ["Research/T/A.md", "Research/T/B Note.md"])
        self.assertEqual({m["from"] for m in data["marked"]}, {"ingested"})
        self.assertEqual({m["to"] for m in data["marked"]}, {"reviewed"})
        log = (root / common.LOG_FILE).read_text(encoding="utf-8")
        self.assertEqual(log.count("## [2026-03-04] review | "), 1)
        self.assertIn("- Research/T/A.md", log)
        self.assertIn("- Research/T/B Note.md", log)

    def test_mark_status_evergreen(self):
        root = self.vault({"Research/T/A.md": note("A", status="reviewed", last_reviewed="2026-01-01")})
        code, _ = run(root, "mark", "Research/T/A.md", "--status", "evergreen")
        fm = common.read_note("Research/T/A.md", root).fm
        self.assertEqual((code, fm["status"], str(fm["last_reviewed"])), (0, "evergreen", "2026-03-04"))

    def test_mark_never_lowers_an_evergreen_note(self):
        root = self.vault({"Research/T/A.md": note("A", status="evergreen", last_reviewed="2026-01-01")})
        code, _ = run(root, "mark", "Research/T/A.md")
        fm = common.read_note("Research/T/A.md", root).fm
        self.assertEqual((code, fm["status"], str(fm["last_reviewed"])), (0, "evergreen", "2026-03-04"))

    def test_mark_refuses_disputed_and_superseded_and_writes_nothing(self):
        root = self.vault({
            "Research/T/Good.md": note("Good"),
            "Research/T/Disputed.md": note("Disputed", status="disputed", disputed_by=["[[Good]]"]),
            "Research/T/Old.md": note("Old", status="superseded", superseded_by=["[[Good]]"]),
        })
        before = snapshot(root)
        for target in ("Research/T/Disputed.md", "Research/T/Old.md"):
            code, out = run(root, "mark", "Research/T/Good.md", target)
            self.assertEqual(code, 1, target)
            self.assertIn(target, out)
            self.assertIn("refused", out)
            self.assertEqual(snapshot(root), before, target)

    def test_mark_unknown_note_exits_1_and_writes_nothing(self):
        root = self.vault({"Research/T/Good.md": note("Good")})
        before = snapshot(root)
        code, out = run(root, "mark", "Research/T/Good.md", "Research/T/Missing.md")
        self.assertEqual(code, 1)
        self.assertIn("Research/T/Missing.md", out)
        self.assertEqual(snapshot(root), before)

    def test_mark_rejects_an_unknown_status(self):
        root = self.vault({"Research/T/A.md": note("A")})
        before = snapshot(root)
        with self.assertRaises(SystemExit) as ctx, contextlib.redirect_stderr(io.StringIO()):
            run(root, "mark", "Research/T/A.md", "--status", "grounded")
        self.assertEqual(ctx.exception.code, 2)
        self.assertEqual(snapshot(root), before)

    def test_mark_twice_on_the_same_day_changes_nothing_more(self):
        root = self.vault({"Research/T/A.md": note("A")})
        self.assertEqual(run(root, "mark", "Research/T/A.md")[0], 0)
        after_first = snapshot(root)
        code, out = run(root, "mark", "Research/T/A.md")
        self.assertEqual(code, 0)
        self.assertEqual(snapshot(root), after_first)
        self.assertIn("already", out)

    def test_mark_dry_run_writes_nothing(self):
        root = self.vault({"Research/T/A.md": note("A")})
        before = snapshot(root)
        code, out = run(root, "mark", "--dry-run", "Research/T/A.md")
        self.assertEqual(code, 0)
        self.assertEqual(snapshot(root), before)
        self.assertIn("Research/T/A.md", out)
        self.assertIn("dry run", out)

    def test_marked_note_leaves_the_queue(self):
        root = self.vault({"Research/T/A.md": note("A"), "Research/T/B.md": note("B")})
        run(root, "mark", "Research/T/A.md")
        self.assertEqual(queue_paths(root)[1], ["Research/T/B.md"])


class StatsTest(unittest.TestCase):
    def vault(self):
        root = make_vault({
            "Research/T/_Index.md": note("T", tags=["type/index"]),
            "Research/T/A.md": note("A"),
            "Research/T/B.md": note("B", status="grounded"),
            "Research/T/C.md": note("C", status="reviewed", last_reviewed="2026-01-01"),
            "Research/U/D.md": note("D", status="disputed", disputed_by=["[[E]]", "[[A|the A note]]"]),
            "Research/U/E.md": note("E", status="disputed", disputed_by="[[D]]"),
            "Research/U/F.md": note("F", status="superseded", superseded_by=["[[A]]"]),
            "Research/U/G.md": note("G", status="evergreen"),
            "Questions-and-Answers/Q - One.md": note("Q: One", tags=["type/qa"]),
        })
        self.addCleanup(shutil.rmtree, root)
        return root

    def test_stats_json_counts_by_status_per_topic_and_lists_disputes(self):
        code, out = run(self.vault(), "stats", "--json")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertEqual(data["topics"]["T"], {"ingested": 1, "grounded": 1, "reviewed": 1, "evergreen": 0,
                                               "disputed": 0, "superseded": 0})
        self.assertEqual(data["topics"]["U"], {"ingested": 0, "grounded": 0, "reviewed": 0, "evergreen": 1,
                                               "disputed": 2, "superseded": 1})
        self.assertEqual(data["topics"]["Questions-and-Answers"]["ingested"], 1)
        self.assertEqual(data["total"], {"ingested": 2, "grounded": 1, "reviewed": 1, "evergreen": 1,
                                         "disputed": 2, "superseded": 1})
        self.assertEqual(data["notes"], 8)
        self.assertEqual(data["disputes"], [
            {"path": "Research/U/D.md", "title": "D", "disputed_by": ["E", "A"]},
            {"path": "Research/U/E.md", "title": "E", "disputed_by": ["D"]},
        ])

    def test_stats_human_output(self):
        code, out = run(self.vault(), "stats")
        self.assertEqual(code, 0)
        lines = out.splitlines()
        self.assertTrue(lines[0].startswith("8 notes: "), lines[0])
        self.assertIn("ingested 2", lines[0])
        self.assertIn("disputed 2", lines[0])
        self.assertIn("Open disputes: 2", out)
        self.assertIn("Research/U/D.md", out)
        self.assertIn("E, A", out)

    def test_stats_without_disputes(self):
        root = make_vault({"Research/T/A.md": note("A")})
        self.addCleanup(shutil.rmtree, root)
        code, out = run(root, "stats")
        self.assertEqual(code, 0)
        self.assertIn("Open disputes: none", out)


class ScriptTest(unittest.TestCase):
    def test_runs_as_a_file(self):
        root = make_vault({"Research/T/A.md": note("A")})
        self.addCleanup(shutil.rmtree, root)
        done = subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), "queue", "--json"],
                              capture_output=True, text=True, cwd=str(root))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(json.loads(done.stdout)["queue"][0]["path"], "Research/T/A.md")


if __name__ == "__main__":
    unittest.main()
