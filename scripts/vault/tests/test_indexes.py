import contextlib
import io
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

import common
import indexes
from helpers import make_vault, note


def run(root, *argv):
    """Run the CLI in-process and return (exit code, stdout)."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = indexes.main([*argv, "--root", str(root)])
    return code, out.getvalue()


def index(title, body=""):
    return f'---\ntitle: "Index: {title}"\ntags:\n  - type/index\n---\n\n# {title}\n\n{body}'


def summary(text, rest="Body.\n"):
    return "> [!summary]\n" + "".join(f"> {line}\n" for line in text.split("\n")) + "\n" + rest


def snapshot(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


TOPIC_INDEX = index(
    "Topic",
    "> [!abstract] Routing Summary\n> Covers alpha and beta. Contains 3 notes.\n> - Need alpha? -> [[Alpha]]\n\n"
    "## Notes\n\n- [[Alpha]] — the first note\n\n## See Also\n\n- [[Research/_Index|Research]]\n",
)


def sample_vault():
    return make_vault({
        "Research/_Index.md": index("Research", "- [[Research/Topic/_Index|Topic]]\n"),
        "Research/Topic/_Index.md": TOPIC_INDEX,
        "Research/Topic/Alpha.md": note("Alpha", summary("Alpha is listed by hand.")),
        "Research/Topic/Beta.md": note("Beta", summary(
            "Beta gives $P(A|B) = 0.5$ for e.g. two\ngroups (Smith et al. 2020). A second sentence.")),
        "Research/Topic/Gamma.md": note("Gamma", "No summary callout here.\n"),
        "Research/Topic/raw/source.md": "raw text\n",
        "Research/Topic/Sub/_Index.md": index("Sub", "> [!abstract] Routing Summary\n> Sub-topic notes on delta. More text.\n\n- [[Delta]]\n"),
        "Research/Topic/Sub/Delta.md": note("Delta"),
        "Research/Other/_Index.md": index("Other", "Nothing listed yet.\n"),
        "Research/Other/Solo.md": note("Solo", summary("Solo stands alone.")),
        "Research/NoIndex/Stray.md": note("Stray"),
        "Questions-and-Answers/_Index.md": index("Q&A", "- [[Q - One]]\n"),
        "Questions-and-Answers/Q - One.md": note("Q - One"),
        "Questions-and-Answers/Q - Two.md": note("Q - Two", summary("Two is unlisted!")),
        "Notes/Own.md": note("Own"),
    })


class FirstSentenceTest(unittest.TestCase):
    def test_stops_at_the_first_real_sentence_end(self):
        cases = {
            "One. Two.": "One.",
            "Split over\n  two lines. Next": "Split over two lines.",
            "Uses e.g. priors and i.e. more (Smith et al. 2020). Next.": "Uses e.g. priors and i.e. more (Smith et al. 2020).",
            "The rate is 0.5 per unit. Next.": "The rate is 0.5 per unit.",
            "Here $x = 1. y$ holds. Next.": "Here $x = 1. y$ holds.",
            "See [[Note v1. Draft|the draft]] first. Next.": "See [[Note v1. Draft|the draft]] first.",
            "**Bold claim.** Next.": "**Bold claim.**",
            "Is it so? Yes.": "Is it so?",
            "By S. N. Wood in Nature. Next.": "By S. N. Wood in Nature.",
            "The U.S. economy grew. Next.": "The U.S. economy grew.",
            "Ends with math $a$. $b$ starts the next.": "Ends with math $a$.",
            "No terminator at all": "No terminator at all",
            "": "",
        }
        for text, expected in cases.items():
            self.assertEqual(indexes.first_sentence(text), expected, text)

    def test_summary_sentence_reads_the_summary_callout_then_the_abstract(self):
        root = make_vault({
            "Research/T/A.md": note("A", "> [!note]\n> Not this.\n\n" + summary("First point.\nSecond line. Third.")),
            "Research/T/B.md": note("B", "> [!abstract] Routing Summary\n> Routes things. More.\n> - Need x? -> [[X]]\n"),
            "Research/T/C.md": note("C", "> [!summary]\n> - Bullet one. Tail.\n> - Bullet two.\n"),
            "Research/T/D.md": note("D", "> [!summary]\n> Lead text\n> $$\n> x = 1.\n> $$\n> after. More.\n"),
            "Research/T/E.md": note("E", "Plain body. No callout.\n"),
        })
        self.addCleanup(shutil.rmtree, root)
        got = {n.name: indexes.summary_sentence(n) for n in common.iter_notes(root)}
        self.assertEqual(got, {"A": "First point.", "B": "Routes things.", "C": "Bullet one.", "D": "Lead text", "E": ""})


class CheckTest(unittest.TestCase):
    def setUp(self):
        self.root = sample_vault()
        self.addCleanup(shutil.rmtree, self.root)

    def test_check_reports_unlisted_notes_and_sub_folder_indexes(self):
        before = snapshot(self.root)
        code, out = run(self.root, "check", "--json")
        self.assertEqual(code, 1)
        data = json.loads(out)
        self.assertEqual(data["indexes"], 5)
        self.assertEqual(data["unlisted"], {
            "Questions-and-Answers/_Index.md": {"notes": ["Questions-and-Answers/Q - Two.md"], "indexes": []},
            "Research/Other/_Index.md": {"notes": ["Research/Other/Solo.md"], "indexes": []},
            "Research/Topic/_Index.md": {"notes": ["Research/Topic/Beta.md", "Research/Topic/Gamma.md"],
                                         "indexes": ["Research/Topic/Sub/_Index.md"]},
            "Research/_Index.md": {"notes": [], "indexes": ["Research/Other/_Index.md"]},
        })
        self.assertEqual((data["unlisted_notes"], data["unlisted_indexes"]), (4, 2))
        self.assertEqual(data["folders_without_index"], ["Research/NoIndex"])
        self.assertEqual(snapshot(self.root), before)

    def test_check_human_output_puts_counts_first(self):
        code, out = run(self.root, "check")
        self.assertEqual(code, 1)
        self.assertEqual(out.splitlines()[0], "5 indexes checked: 4 notes and 2 sub-folder indexes unlisted in 4 indexes")
        self.assertIn("Research/Topic/_Index.md: Sub/, Beta, Gamma", out)
        self.assertIn("1 folder holds notes but has no _Index.md", out)

    def test_check_is_clean_when_everything_is_linked(self):
        root = make_vault({
            "Research/_Index.md": index("Research", "- [[Research/T/_Index|T]]\n"),
            "Research/T/_Index.md": index("T", "- [[A]]\n- ![[B]]\n- [[Research/T/C#Heading|see C]]\n"),
            "Research/T/A.md": note("A"), "Research/T/B.md": note("B"), "Research/T/C.md": note("C"),
        })
        self.addCleanup(shutil.rmtree, root)
        code, out = run(root, "check")
        self.assertEqual((code, out), (0, "2 indexes checked: nothing unlisted\n"))

    def test_runs_as_a_script_with_root_before_the_command(self):
        script = Path(indexes.__file__).resolve()
        done = subprocess.run([sys.executable, str(script), "--root", str(self.root), "check", "--json"],
                              capture_output=True, text=True)
        self.assertEqual(done.returncode, 1, done.stderr)
        self.assertEqual(json.loads(done.stdout)["unlisted_notes"], 4)

    def test_usage_and_environment_errors_exit_2(self):
        with self.assertRaises(SystemExit) as raised, contextlib.redirect_stderr(io.StringIO()):
            indexes.main([])
        self.assertEqual(raised.exception.code, 2)
        with contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(indexes.main(["check", "--root", str(self.root / "missing")]), 2)
        self.assertIn("not a directory", err.getvalue())


class FixTest(unittest.TestCase):
    def setUp(self):
        self.root = sample_vault()
        self.addCleanup(shutil.rmtree, self.root)

    def read(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")

    def test_fix_lists_unlisted_entries_in_a_generated_block_before_see_also(self):
        before = snapshot(self.root)
        code, out = run(self.root, "fix")
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines()[0], "4 indexes updated, 6 entries listed")
        block = (
            "<!-- vault:unlisted:start -->\n"
            "## Also in this folder\n\n"
            "- [[Research/Topic/Sub/_Index|Sub]] — Sub-topic notes on delta.\n"
            "- [[Beta]] — Beta gives $P(A|B) = 0.5$ for e.g. two groups (Smith et al. 2020).\n"
            "- [[Gamma]]\n"
            "<!-- vault:unlisted:end -->\n"
        )
        self.assertEqual(
            self.read("Research/Topic/_Index.md"),
            TOPIC_INDEX.replace("## See Also", block + "\n## See Also"),
        )
        # No See Also heading: the block goes at the end of the index.
        self.assertTrue(self.read("Research/Other/_Index.md").endswith(
            "Nothing listed yet.\n\n<!-- vault:unlisted:start -->\n## Also in this folder\n\n"
            "- [[Solo]] — Solo stands alone.\n<!-- vault:unlisted:end -->\n"))
        self.assertIn("- [[Q - Two]] — Two is unlisted!\n", self.read("Questions-and-Answers/_Index.md"))
        self.assertIn("- [[Research/Other/_Index|Other]]\n", self.read("Research/_Index.md"))
        # Only the four indexes changed; notes and the fully listed Sub index are byte-identical.
        after = snapshot(self.root)
        changed = sorted(rel for rel in after if after[rel] != before.get(rel))
        self.assertEqual(changed, ["Questions-and-Answers/_Index.md", "Research/Other/_Index.md",
                                   "Research/Topic/_Index.md", "Research/_Index.md"])
        self.assertEqual(sorted(after), sorted(before))
        code, out = run(self.root, "check")
        self.assertEqual((code, out.splitlines()[0]), (0, "5 indexes checked: nothing unlisted"))

    def test_fix_is_idempotent(self):
        run(self.root, "fix")
        before = snapshot(self.root)
        code, out = run(self.root, "fix")
        self.assertEqual((code, out.splitlines()[0]), (0, "0 indexes updated, 0 entries listed"))
        self.assertEqual(snapshot(self.root), before)

    def test_fix_dry_run_writes_nothing(self):
        before = snapshot(self.root)
        code, out = run(self.root, "fix", "--dry-run", "--json")
        self.assertEqual(code, 0)
        data = json.loads(out)
        self.assertTrue(data["dry_run"])
        self.assertEqual([c["index"] for c in data["changed"]],
                         ["Questions-and-Answers/_Index.md", "Research/Other/_Index.md",
                          "Research/Topic/_Index.md", "Research/_Index.md"])
        self.assertEqual(data["changed"][2]["entries"],
                         ["Research/Topic/Sub/_Index.md", "Research/Topic/Beta.md", "Research/Topic/Gamma.md"])
        self.assertEqual(data["entries"], 6)
        self.assertEqual(snapshot(self.root), before)
        self.assertEqual(run(self.root, "fix", "--dry-run")[1].splitlines()[0],
                         "4 indexes would be updated, 6 entries listed")

    def test_entries_leave_the_block_when_the_hand_written_part_links_them(self):
        run(self.root, "fix")
        path = self.root / "Research/Topic/_Index.md"
        path.write_text(path.read_text(encoding="utf-8").replace(
            "- [[Alpha]] — the first note\n", "- [[Alpha]] — the first note\n- [[Beta]] by hand\n"), encoding="utf-8")
        run(self.root, "fix")
        text = path.read_text(encoding="utf-8")
        self.assertEqual(common.get_generated_block(text, "unlisted"),
                         "## Also in this folder\n\n- [[Research/Topic/Sub/_Index|Sub]] — Sub-topic notes on delta.\n- [[Gamma]]")
        self.assertIn("- [[Beta]] by hand\n", text)
        # Once everything is linked by hand the block disappears and the hand-written text is what remains.
        path.write_text(text.replace("- [[Beta]] by hand\n", "- [[Beta]] by hand\n- [[Gamma]]\n- [[Sub/_Index|Sub]]\n"),
                        encoding="utf-8")
        run(self.root, "fix")
        self.assertEqual(path.read_text(encoding="utf-8"), TOPIC_INDEX.replace(
            "- [[Alpha]] — the first note\n", "- [[Alpha]] — the first note\n- [[Beta]] by hand\n- [[Gamma]]\n- [[Sub/_Index|Sub]]\n"))

    def test_notes_sharing_a_file_name_are_linked_by_full_path(self):
        root = make_vault({
            "Research/A/_Index.md": index("A"), "Research/A/Same.md": note("Same A"),
            "Research/B/_Index.md": index("B"), "Research/B/Same.md": note("Same B"),
        })
        self.addCleanup(shutil.rmtree, root)
        run(root, "fix")
        self.assertIn("- [[Research/A/Same|Same]]\n", (root / "Research/A/_Index.md").read_text(encoding="utf-8"))
        self.assertIn("- [[Research/B/Same|Same]]\n", (root / "Research/B/_Index.md").read_text(encoding="utf-8"))
        self.assertEqual(run(root, "check")[0], 0)


LANDING = """---
title: "Second Brain"
---

# Second Brain

## Selected Analyses

| Not | This |
|-----|------|
| table | stays |

## Knowledge Base

Intro line.

| Domain | Core Topics |
|--------|-------------|
| [[Research/Topic/_Index\\|Topic]] | Old text |

Browse the full collection via the **search bar**.

## Footer

Last words.
"""


class LandingTest(unittest.TestCase):
    def setUp(self):
        self.root = make_vault({
            "content/index.md": LANDING,
            "Research/_Index.md": index("Research"),
            "Research/Topic/_Index.md": TOPIC_INDEX,
            "Research/Topic/Alpha.md": note("Alpha"),
            "Research/Topic/Sub/_Index.md": index("Sub"),
            "Research/Topic/Sub/Delta.md": note("Delta"),
            "Research/Topic/Learning Path.md": note("Topic - Learning Path", generated=True),
            "Research/Topic/raw/source.md": "raw\n",
            "Research/Beta, Gamma and Delta/_Index.md": index(
                "Beta", "> [!abstract] Routing Summary\n> Covers $P(A|B)$ | pipes and [[Sub/_Index|sub-topics]]\n> across lines. More.\n"),
            "Research/Beta, Gamma and Delta/One.md": note("One"),
            "Research/Beta, Gamma and Delta/Two.md": note("Two"),
            "Research/Empty/Three.md": note("Three"),
            "Research/raw/loose.md": "raw\n",
        })
        self.addCleanup(shutil.rmtree, self.root)

    TABLE = (
        "| Domain | Notes | Core Topics | Learning Path |\n"
        "|--------|------:|-------------|---------------|\n"
        "| [[Research/Beta, Gamma and Delta/_Index\\|Beta, Gamma and Delta]] | 2 | Covers $P(A\\|B)$ \\| pipes and sub-topics across lines. | |\n"
        "| Empty | 1 | | |\n"
        "| [[Research/Topic/_Index\\|Topic]] | 2 | Covers alpha and beta. | [[Research/Topic/Learning Path\\|Learning path]] |\n"
    )
    OLD_TABLE = "| Domain | Core Topics |\n|--------|-------------|\n| [[Research/Topic/_Index\\|Topic]] | Old text |\n"

    def test_landing_regenerates_only_the_knowledge_base_table(self):
        before = snapshot(self.root)
        code, out = run(self.root, "landing")
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines()[0], "Knowledge Base table: 3 topics, content/index.md updated")
        self.assertEqual((self.root / "content/index.md").read_text(encoding="utf-8"),
                         LANDING.replace(self.OLD_TABLE, self.TABLE))
        after = snapshot(self.root)
        self.assertEqual([rel for rel in after if after[rel] != before[rel]], ["content/index.md"])
        code, out = run(self.root, "landing")
        self.assertEqual((code, out.splitlines()[0]), (0, "Knowledge Base table: 3 topics, content/index.md unchanged"))
        self.assertEqual(snapshot(self.root), after)

    def test_landing_dry_run_prints_the_table_and_writes_nothing(self):
        before = snapshot(self.root)
        code, out = run(self.root, "landing", "--dry-run")
        self.assertEqual(code, 0)
        self.assertEqual(out, "Knowledge Base table: 3 topics, content/index.md would be updated\n" + self.TABLE)
        self.assertEqual(snapshot(self.root), before)
        data = json.loads(run(self.root, "landing", "--dry-run", "--json")[1])
        self.assertEqual((data["dry_run"], data["changed"], data["table"]), (True, True, self.TABLE))
        self.assertEqual(data["topics"][2], {
            "topic": "Topic", "index": "Research/Topic/_Index.md", "notes": 2,
            "description": "Covers alpha and beta.", "learning_path": "Research/Topic/Learning Path.md"})
        self.assertEqual(data["topics"][1]["index"], None)

    def test_landing_adds_a_table_when_the_section_has_none(self):
        path = self.root / "content/index.md"
        path.write_text(LANDING.replace(self.OLD_TABLE, ""), encoding="utf-8")
        self.assertEqual(run(self.root, "landing")[0], 0)
        self.assertEqual(path.read_text(encoding="utf-8"),
                         LANDING.replace(self.OLD_TABLE, "").replace("## Knowledge Base\n", "## Knowledge Base\n\n" + self.TABLE))

    def test_landing_needs_the_file_and_the_heading(self):
        path = self.root / "content/index.md"
        path.write_text(LANDING.replace("## Knowledge Base", "## Something Else"), encoding="utf-8")
        before = snapshot(self.root)
        with contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(run(self.root, "landing")[0], 2)
        self.assertIn("## Knowledge Base", err.getvalue())
        self.assertEqual(snapshot(self.root), before)
        path.unlink()
        with contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(run(self.root, "landing")[0], 2)
        self.assertIn("content/index.md", err.getvalue())


if __name__ == "__main__":
    unittest.main()
