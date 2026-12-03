import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

import learning_paths
from helpers import make_vault, note


def run(root, *argv):
    """Run the CLI in-process and return (exit code, stdout)."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = learning_paths.main([*argv, "--root", str(root)])
    return code, out.getvalue()


def index(title):
    return f'---\ntitle: "Index: {title}"\ntags:\n  - type/index\n---\n\n# {title}\n'


def summary(text):
    return "> [!summary]\n" + "".join(f"> {line}\n" for line in text.split("\n")) + "\nBody.\n"


def snapshot(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


MAIN_TAGS = ["source/ingested", "topic/t-main", "type/concept"]

EXPECTED_T = """---
title: T - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/test
generated: true
date_updated: 2026-03-01
---

# T - Learning Path

> [!summary]
> A reading order for the 5 notes of [[Research/T/_Index|T]], in 3 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Outside]] (U) — needed by 1 note
- [[Q - Asked]] (Questions-and-Answers) — needed by 1 note

## Stage 1

### T

- [[Basics]] — Basics come first.

## Stage 2

### T

- [[Loop B]]

### Sub

- [[Middle]] — Middle uses $x. y$ in two lines.

## Stage 3

### T

- [[Loop A]]

### Sub / Deep

- [[Top]]

## Cycles

Each line is a loop of prerequisites, read as "depends on" from left to right. The last link of each loop was ignored when ordering.

- [[Loop A]] → [[Loop B]] → [[Loop A]]
"""

EXPECTED_U = """---
title: U - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/test
generated: true
date_updated: 2026-03-01
---

# U - Learning Path

> [!summary]
> A reading order for the 1 note of [[Research/U/_Index|U]], in 1 stage. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Stage 1

### U

- [[Outside]]
"""


def sample_vault():
    return make_vault({
        "Research/T/_Index.md": index("T"),
        "Research/T/Basics.md": note("Basics", summary("Basics come first. More."), tags=MAIN_TAGS),
        "Research/T/Sub/Middle.md": note("Middle", summary("Middle uses $x. y$ in\ntwo lines. Next."),
                                         tags=MAIN_TAGS + ["topic/other"], depends_on=["[[Basics]]", "[[Outside]]"]),
        "Research/T/Sub/Deep/Top.md": note("Top", depends_on=[
            "[[Middle|mid]]", "[[raw/paper.pdf]]", "[[Missing Note]]", "[[Research/T/_Index]]", "[[Q - Asked]]"]),
        "Research/T/Loop A.md": note("Loop A", depends_on=["[[Loop B]]"]),
        "Research/T/Loop B.md": note("Loop B", depends_on=["[[Loop A]]", "[[Basics]]"]),
        "Research/T/Old Path.md": note("Old Path", generated=True, depends_on=["[[Top]]"]),
        "Research/T/raw/paper.pdf": b"%PDF",
        "Research/U/_Index.md": index("U"),
        "Research/U/Outside.md": note("Outside"),
        "Research/raw/loose.md": "raw\n",
        "Questions-and-Answers/Q - Asked.md": note("Q - Asked"),
    })


class BuildTest(unittest.TestCase):
    def setUp(self):
        self.root = sample_vault()
        self.addCleanup(shutil.rmtree, self.root)
        os.environ["VAULT_TODAY"] = "2026-03-01"
        self.addCleanup(os.environ.pop, "VAULT_TODAY", None)

    def read(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")

    def test_build_writes_an_ordered_path_per_topic(self):
        before = snapshot(self.root)
        code, out = run(self.root, "build")
        self.assertEqual(code, 0)
        self.assertEqual(out, "2 topics: 2 written, 0 unchanged\n"
                              "T: 5 notes, 3 stages, 1 cycle, 2 outside prerequisites (written)\n"
                              "U: 1 note, 1 stage, 0 cycles, 0 outside prerequisites (written)\n")
        self.assertEqual(self.read("Research/T/Learning Path.md"), EXPECTED_T)
        self.assertEqual(self.read("Research/U/Learning Path.md"), EXPECTED_U)
        after = snapshot(self.root)
        self.assertEqual(sorted(set(after) - set(before)), ["Research/T/Learning Path.md", "Research/U/Learning Path.md"])
        self.assertEqual({rel: after[rel] for rel in before}, before)

    def test_date_updated_changes_only_when_the_content_changes(self):
        run(self.root, "build")
        os.environ["VAULT_TODAY"] = "2026-04-15"
        before = snapshot(self.root)
        code, out = run(self.root, "build")
        self.assertEqual((code, out.splitlines()[0]), (0, "2 topics: 0 written, 2 unchanged"))
        self.assertEqual(snapshot(self.root), before)
        # A new dependency moves Basics behind Outside's topic: T changes, U does not.
        path = self.root / "Research/T/Basics.md"
        path.write_text(path.read_text(encoding="utf-8").replace("depends_on: []", "depends_on:\n- '[[Outside]]'"),
                        encoding="utf-8")
        code, out = run(self.root, "build")
        self.assertEqual(out.splitlines()[0], "2 topics: 1 written, 1 unchanged")
        text = self.read("Research/T/Learning Path.md")
        self.assertIn("date_updated: 2026-04-15\n", text)
        self.assertIn("- [[Outside]] (U) — needed by 2 notes\n", text)
        self.assertEqual(self.read("Research/U/Learning Path.md"), EXPECTED_U)

    def test_dry_run_writes_nothing_and_reports_as_json(self):
        before = snapshot(self.root)
        code, out = run(self.root, "build", "--dry-run", "--json")
        self.assertEqual(code, 0)
        self.assertEqual(snapshot(self.root), before)
        data = json.loads(out)
        self.assertTrue(data["dry_run"])
        self.assertEqual(data["topics"][0], {
            "topic": "T", "path": "Research/T/Learning Path.md", "notes": 5, "stages": 3,
            "cycles": [["Research/T/Loop A.md", "Research/T/Loop B.md", "Research/T/Loop A.md"]],
            "outside": 2, "unresolved": 1, "changed": True})
        self.assertEqual(run(self.root, "build", "--dry-run")[1].splitlines()[:2],
                         ["2 topics: 2 would be written, 0 unchanged",
                          "T: 5 notes, 3 stages, 1 cycle, 2 outside prerequisites (would be written)"])
        self.assertEqual(snapshot(self.root), before)

    def test_topic_option_limits_the_build(self):
        code, out = run(self.root, "build", "--topic", "U")
        self.assertEqual((code, out.splitlines()[0]), (0, "1 topic: 1 written, 0 unchanged"))
        self.assertFalse((self.root / "Research/T/Learning Path.md").exists())
        self.assertEqual(self.read("Research/U/Learning Path.md"), EXPECTED_U)
        before = snapshot(self.root)
        with contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(run(self.root, "build", "--topic", "Nope")[0], 1)
        self.assertIn("no topic folder named 'Nope'", err.getvalue())
        self.assertEqual(snapshot(self.root), before)

    def test_index_generated_and_learning_path_notes_are_not_listed(self):
        run(self.root, "build")
        run(self.root, "build")
        text = self.read("Research/T/Learning Path.md")
        self.assertEqual(text, EXPECTED_T)
        for name in ("Old Path", "Learning Path]]", "_Index]]\n", "raw/"):
            self.assertNotIn(f"- [[{name}", text)

    def test_a_hand_written_learning_path_is_never_overwritten(self):
        path = self.root / "Research/U/Learning Path.md"
        path.write_text(note("My own path", "Mine.\n"), encoding="utf-8")
        before = path.read_bytes()
        with contextlib.redirect_stderr(io.StringIO()) as err:
            code, out = run(self.root, "build")
        self.assertEqual(code, 1)
        self.assertIn("Research/U/Learning Path.md is not a generated note; left untouched", err.getvalue())
        self.assertEqual(path.read_bytes(), before)
        self.assertEqual(self.read("Research/T/Learning Path.md"), EXPECTED_T)

    def test_runs_as_a_script(self):
        script = Path(learning_paths.__file__).resolve()
        done = subprocess.run([sys.executable, str(script), "--root", str(self.root), "build", "--dry-run", "--json"],
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual([t["topic"] for t in json.loads(done.stdout)["topics"]], ["T", "U"])

    def test_usage_errors_exit_2(self):
        with self.assertRaises(SystemExit) as raised, contextlib.redirect_stderr(io.StringIO()):
            learning_paths.main([])
        self.assertEqual(raised.exception.code, 2)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(learning_paths.main(["build", "--root", str(self.root / "missing")]), 2)


class OrderingTest(unittest.TestCase):
    def build(self, files):
        root = make_vault(files)
        self.addCleanup(shutil.rmtree, root)
        os.environ["VAULT_TODAY"] = "2026-03-01"
        self.addCleanup(os.environ.pop, "VAULT_TODAY", None)
        self.assertEqual(run(root, "build")[0], 0)
        return (root / "Research/T/Learning Path.md").read_text(encoding="utf-8")

    def stages(self, text):
        """{note name: stage number} read back from the generated note."""
        placed, stage = {}, None
        for line in text.split("## Cycles")[0].splitlines():
            if line.startswith("## Stage "):
                stage = int(line.split()[-1])
            elif line.startswith("- [[") and stage:
                placed[line[4:].split("]]")[0]] = stage
        return placed

    def test_a_stage_is_one_more_than_the_deepest_prerequisite(self):
        text = self.build({
            "Research/T/A.md": note("A"),
            "Research/T/B.md": note("B", depends_on=["[[A]]"]),
            "Research/T/C.md": note("C", depends_on=["[[B]]"]),
            "Research/T/D.md": note("D", depends_on=["[[A]]", "[[C]]"]),
            "Research/T/E.md": note("E", depends_on="[[A]]"),
        })
        self.assertEqual(self.stages(text), {"A": 1, "B": 2, "E": 2, "C": 3, "D": 4})
        self.assertNotIn("## Cycles", text)
        self.assertNotIn("## Before you start", text)
        self.assertIn("> A reading order for the 5 notes of T, in 4 stages.", text)

    def test_cycles_are_broken_the_same_way_every_time(self):
        files = {
            "Research/T/A.md": note("A", depends_on=["[[C]]"]),
            "Research/T/B.md": note("B", depends_on=["[[A]]"]),
            "Research/T/C.md": note("C", depends_on=["[[B]]"]),
            "Research/T/D.md": note("D", depends_on=["[[D]]", "[[C]]"]),
        }
        text = self.build(files)
        self.assertEqual(self.stages(text), {"B": 1, "C": 2, "A": 3, "D": 3})
        self.assertTrue(text.endswith(
            "- [[A]] → [[C]] → [[B]] → [[A]]\n- [[D]] → [[D]]\n"))
        self.assertEqual(self.build(dict(reversed(list(files.items())))), text)

    def test_the_most_used_topic_tag_wins_and_ties_go_alphabetically(self):
        text = self.build({
            "Research/T/A.md": note("A", tags=["topic/zeta", "topic/alpha", "type/concept"]),
            "Research/T/B.md": note("B", tags=["topic/zeta", "topic/alpha"]),
            "Research/T/C.md": note("C", tags=["type/concept"]),
        })
        self.assertIn("tags:\n  - type/learning-path\n  - source/generated\n  - topic/alpha\ngenerated: true\n", text)


if __name__ == "__main__":
    unittest.main()
