"""The Synthesis/ section is a first-class knowledge folder for every tool."""
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

import common
from helpers import make_vault, note

SCRIPTS = Path(__file__).resolve().parent.parent

SYN = """---
title: "Pooling - Synthesis"
tags:
  - source/ingested
  - type/synthesis
  - doc/synthesis
doc_type: synthesis
sources:
  - "[[Paper A - Overview]]"
depends_on: []
used_by: []
aliases: []
---

# Pooling - Synthesis

> [!summary]
> What the sources jointly say about partial pooling.
"""
BARE = "---\ntitle: \"Bare - Synthesis\"\ntags:\n  - type/synthesis\n---\n\nBody about shrinkage.\n"
INDEX = "---\ntitle: \"Index: Synthesis\"\ntags:\n  - type/index\n---\n\n# Synthesis\n\n## See Also\n"


def run(script, root, *args):
    done = subprocess.run([sys.executable, str(SCRIPTS / script), *args], capture_output=True, text=True,
                          env={**os.environ, "VAULT_ROOT": str(root), "VAULT_TODAY": "2026-01-02"})
    return done.returncode, done.stdout + done.stderr


class SynthesisSectionTest(unittest.TestCase):
    def vault(self, extra=None):
        files = {
            "Research/T/_Index.md": "---\ntitle: \"Index: T\"\ntags:\n  - type/index\n---\n\n[[Paper A - Overview]]\n",
            "Research/T/Paper A - Overview.md": note("Paper A - Overview", tags=["source/ingested", "type/overview", "doc/paper"]),
            "Research/T/raw/paper.pdf": b"%PDF-1.4",
            "Synthesis/_Index.md": INDEX,
            "Synthesis/Pooling - Synthesis.md": SYN,
        }
        files.update(extra or {})
        root = make_vault(files)
        self.addCleanup(shutil.rmtree, root)
        return root

    def test_synthesis_notes_are_knowledge_notes(self):
        root = self.vault()
        self.assertIn("Synthesis/Pooling - Synthesis.md", [n.rel for n in common.iter_notes(root)])

    def test_lint_requires_doc_type_and_sources_on_a_synthesis_note(self):
        root = self.vault({"Synthesis/Bare - Synthesis.md": BARE})
        code, out = run("lint.py", root, "--rule", "frontmatter-required", "--json")
        findings = json.loads(out)["findings"]
        self.assertEqual(code, 0)  # a warning, like the other required-field findings
        self.assertEqual([(f["path"], f["severity"], f["message"]) for f in findings],
                         [("Synthesis/Bare - Synthesis.md", "warning", "missing frontmatter: doc_type, sources")])

    def test_lint_checks_the_links_in_sources(self):
        broken = SYN.replace("[[Paper A - Overview]]", "[[No Such Overview]]")
        root = self.vault({"Synthesis/Pooling - Synthesis.md": broken})
        code, out = run("lint.py", root, "--rule", "broken-link", "--json")
        findings = json.loads(out)["findings"]
        self.assertEqual(code, 1)
        self.assertEqual([f["path"] for f in findings], ["Synthesis/Pooling - Synthesis.md"])
        self.assertIn("No Such Overview", findings[0]["message"])

    def test_indexes_fix_lists_a_synthesis_note_in_the_section_index(self):
        root = self.vault()
        self.assertEqual(run("indexes.py", root, "check")[0], 1)
        run("indexes.py", root, "fix")
        index = (root / "Synthesis/_Index.md").read_text()
        self.assertIn("[[Pooling - Synthesis]]", index)
        self.assertEqual(run("indexes.py", root, "check")[0], 0)

    def test_review_queue_and_search_cover_synthesis_notes(self):
        root = self.vault()
        code, out = run("review.py", root, "queue", "-n", "50", "--json")
        self.assertEqual(code, 0)
        self.assertIn("Synthesis/Pooling - Synthesis.md", out)
        code, out = run("search.py", root, "partial pooling", "--json")
        self.assertEqual(code, 0)
        self.assertIn("Synthesis/Pooling - Synthesis.md", out)

    def test_landing_lists_synthesis_notes_before_the_analyses(self):
        landing = ("# Home\n\n## Selected Analyses\n\ntext\n\n## Knowledge Base\n\n"
                   "| Domain | Core Topics |\n|---|---|\n| x | y |\n")
        root = self.vault({"content/index.md": landing})
        self.assertEqual(run("indexes.py", root, "landing")[0], 0)
        text = (root / "content/index.md").read_text()
        self.assertEqual(common.get_generated_block(text, "synthesis"), (
            "## Synthesis\n\nWhat the sources jointly say about one idea: where they agree, where they disagree "
            "and what stays open.\n\n- [[Synthesis/Pooling - Synthesis|Pooling]] — What the sources jointly say "
            "about partial pooling."))
        self.assertLess(text.index("vault:synthesis:start"), text.index("## Selected Analyses"))
        self.assertIn("## Selected Analyses\n\ntext\n", text)
        run("indexes.py", root, "landing")
        self.assertEqual((root / "content/index.md").read_text(), text)
        (root / "Synthesis/Pooling - Synthesis.md").unlink()
        run("indexes.py", root, "landing")
        self.assertNotIn("vault:synthesis", (root / "content/index.md").read_text())


if __name__ == "__main__":
    unittest.main()
