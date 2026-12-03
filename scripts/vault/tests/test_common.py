import os
import shutil
import unittest

import common
from helpers import make_vault, note


class FrontmatterTest(unittest.TestCase):
    def test_parse_reports_yaml_errors_without_raising(self):
        fm, raw, body, err = common.parse_frontmatter("---\ntitle: [unclosed\n---\nBody\n")
        self.assertEqual(fm, {})
        self.assertIn("invalid YAML", err)
        self.assertEqual(body, "Body\n")

    def test_parse_note_without_frontmatter(self):
        fm, raw, body, err = common.parse_frontmatter("# Title\n")
        self.assertEqual((fm, raw, body, err), ({}, None, "# Title\n", None))

    def test_set_field_replaces_block_list_and_keeps_other_lines(self):
        text = '---\ntitle: "A: B"\ndepends_on:\n  - "[[X]]"\n  - "[[Y]]"\nused_by: []\n---\n\nBody\n'
        out = common.set_frontmatter_field(text, "depends_on", ["[[Z|zed]]"])
        self.assertEqual(out, '---\ntitle: "A: B"\ndepends_on:\n  - "[[Z|zed]]"\nused_by: []\n---\n\nBody\n')

    def test_set_field_handles_column_zero_list_items(self):
        text = "---\ntags:\n- a\n- b\ntitle: T\n---\nBody\n"
        out = common.set_frontmatter_field(text, "tags", ["c"])
        self.assertEqual(out, "---\ntags:\n  - c\ntitle: T\n---\nBody\n")

    def test_set_field_appends_and_creates(self):
        self.assertEqual(common.set_frontmatter_field("---\ntitle: T\n---\nB\n", "status", "reviewed"),
                         "---\ntitle: T\nstatus: reviewed\n---\nB\n")
        created = common.set_frontmatter_field("# T\n", "last_reviewed", "2026-01-02")
        self.assertEqual(created, "---\nlast_reviewed: 2026-01-02\n---\n\n# T\n")
        self.assertEqual(str(common.parse_frontmatter(created)[0]["last_reviewed"]), "2026-01-02")

    def test_set_field_quotes_strings_yaml_would_misread(self):
        out = common.set_frontmatter_field("---\ntitle: T\n---\n", "note", "yes: \\alpha #1")
        self.assertEqual(common.parse_frontmatter(out)[0]["note"], "yes: \\alpha #1")

    def test_remove_field(self):
        text = "---\ntitle: T\nstatus: complete\naliases:\n  - a\n---\nB\n"
        self.assertEqual(common.remove_frontmatter_field(text, "status"), "---\ntitle: T\naliases:\n  - a\n---\nB\n")
        self.assertEqual(common.remove_frontmatter_field(text, "missing"), text)


class LinkTest(unittest.TestCase):
    def test_extract_skips_code_and_parses_parts(self):
        text = "See [[A]] and [[Dir/B#Heading|bee]] and ![[C#^blk]].\n```\n[[NotALink]]\n```\n| [[T\\|alias]] |\n`[[inline]]`\n"
        links = common.extract_wikilinks(text)
        self.assertEqual([(l.target, l.heading, l.block, l.alias, l.embed) for l in links], [
            ("A", None, None, None, False), ("Dir/B", "Heading", None, "bee", False),
            ("C", None, "blk", None, True), ("T", None, None, "alias", False)])
        self.assertEqual(links[-1].line, 5)

    def test_code_fenced_inside_a_callout_is_not_prose(self):
        text = "> [!example] Code\n> ```python\n> df[[\"a\", \"b\"]]\n> ```\n> See [[Real]].\n\nUse ``x[[y]]`` here.\n"
        self.assertEqual([(l.target, l.line) for l in common.extract_wikilinks(text)], [("Real", 5)])
        self.assertEqual(common.strip_code(text).split("\n")[1:4], [">", ">", ">"])
        self.assertEqual([c.kind for c in common.iter_callouts(common.strip_code(text))], ["example"])

    def test_as_link_targets(self):
        self.assertEqual(common.as_link_targets(['[[A|x]]', "[[B#h]]", "Plain", None or ""]), ["A", "B", "Plain"])
        self.assertEqual(common.as_link_targets(None), [])
        self.assertEqual(common.as_link_targets("[[Solo]]"), ["Solo"])

    def test_resolution_prefers_exact_then_local_then_shortest(self):
        root = make_vault({
            "Research/A/_Index.md": "x", "Research/A/Sub/_Index.md": "x", "Research/B/Sub/_Index.md": "x",
            "Research/A/Note v1.2.md": "x", "Research/A/raw/paper.pdf": b"%PDF", "Research/B/Only.md": "x",
        })
        self.addCleanup(shutil.rmtree, root)
        idx = common.LinkIndex(root)
        self.assertEqual(idx.resolve("Only"), "Research/B/Only.md")
        self.assertEqual(idx.resolve("only"), "Research/B/Only.md")
        self.assertEqual(idx.resolve("Note v1.2"), "Research/A/Note v1.2.md")
        self.assertEqual(idx.resolve("raw/paper.pdf"), "Research/A/raw/paper.pdf")
        self.assertEqual(idx.resolve("Research/A/_Index"), "Research/A/_Index.md")
        self.assertEqual(idx.resolve("Sub/_Index", "Research/B/_Index.md"), "Research/B/Sub/_Index.md")
        self.assertFalse(idx.is_ambiguous("Sub/_Index", "Research/B/_Index.md"))
        self.assertTrue(idx.is_ambiguous("Sub/_Index", "Questions-and-Answers/Q.md"))
        self.assertIsNone(idx.resolve("Missing"))
        self.assertEqual(idx.resolve("../_Index", "Research/A/Sub/_Index.md"), "Research/A/_Index.md")
        self.assertEqual(idx.resolve("../B/Only", "Research/A/_Index.md"), "Research/B/Only.md")
        self.assertIsNone(idx.resolve("../Nope", "Research/A/_Index.md"))


class NoteTest(unittest.TestCase):
    def test_iter_notes_skips_raw_and_reads_properties(self):
        root = make_vault({
            "Research/Topic/Sub/N.md": note("N", status="complete", aliases=["en"]),
            "Research/Topic/_Index.md": "---\ntitle: I\ntags: [type/index]\n---\n",
            "Research/Topic/raw/source.md": "raw text",
            "Flashcards/Topic.md": "cards",
        })
        self.addCleanup(shutil.rmtree, root)
        notes = {n.rel: n for n in common.iter_notes(root)}
        self.assertEqual(sorted(notes), ["Research/Topic/Sub/N.md", "Research/Topic/_Index.md"])
        n = notes["Research/Topic/Sub/N.md"]
        self.assertEqual((n.status, n.doc_type, n.top_folder, n.types, n.aliases, n.is_index),
                         ("ingested", "paper", "Topic", ["type/concept"], ["en"], False))
        self.assertTrue(notes["Research/Topic/_Index.md"].is_index)


class BlockTest(unittest.TestCase):
    def test_generated_block_roundtrip_is_idempotent(self):
        text = "# T\n\nBody\n\n## See Also\n- [[X]]\n"
        once = common.upsert_generated_block(text, "citations", "## Citation Links\n- a", before_heading="## See Also")
        self.assertEqual(once, "# T\n\nBody\n\n<!-- vault:citations:start -->\n## Citation Links\n- a\n"
                               "<!-- vault:citations:end -->\n\n## See Also\n- [[X]]\n")
        self.assertEqual(common.upsert_generated_block(once, "citations", "## Citation Links\n- a", "## See Also"), once)
        changed = common.upsert_generated_block(once, "citations", "new")
        self.assertEqual(common.get_generated_block(changed, "citations"), "new")
        self.assertIn("## See Also\n- [[X]]\n", changed)
        self.assertEqual(common.upsert_generated_block(changed, "citations", None).count("vault:citations"), 0)

    def test_callouts_pick_up_block_id_after_blank_line(self):
        text = ("> [!theorem] Bayes\n> $P(A|B)$\n> more\n\n^thm-bayes\n\nprose\n\n"
                "> [!definition]- Prior\n> text\n> ^def-prior\n\n> [!note]\n> untitled\n")
        got = [(c.kind, c.title, c.body, c.block_id) for c in common.iter_callouts(text)]
        inline = list(common.iter_callouts("> [!definition] Stock\n> $z_t^k=z_t$ at the end. ^def-stock\n\nNext paragraph.\n"))
        self.assertEqual([(c.body, c.block_id, c.end_line) for c in inline], [("$z_t^k=z_t$ at the end.", "def-stock", 2)])
        self.assertEqual(got, [("theorem", "Bayes", "$P(A|B)$\nmore", "thm-bayes"),
                               ("definition", "Prior", "text", "def-prior"), ("note", "", "untitled", None)])


class RegistryLogTest(unittest.TestCase):
    def test_sources_roundtrip_sorted(self):
        root = make_vault({})
        self.addCleanup(shutil.rmtree, root)
        self.assertEqual(common.load_sources(root), [])
        common.save_sources(root, [{"id": "b", "title": "B"}, {"id": "a", "title": "Ä"}])
        self.assertEqual([r["id"] for r in common.load_sources(root)], ["a", "b"])
        self.assertFalse(common.save_sources(root, common.load_sources(root)))

    def test_append_log_is_append_only(self):
        root = make_vault({})
        self.addCleanup(shutil.rmtree, root)
        common.append_log(root, "ingest", "Paper  One", ["3 notes"], date="2026-01-01")
        first = (root / "_Log.md").read_text()
        common.append_log(root, "lint", "Run", date="2026-01-02")
        second = (root / "_Log.md").read_text()
        self.assertTrue(second.startswith(first))
        self.assertIn("## [2026-01-01] ingest | Paper One\n- 3 notes\n", second)
        self.assertTrue(second.endswith("## [2026-01-02] lint | Run\n"))
        with self.assertRaises(ValueError):
            common.append_log(root, "bogus", "x")

    def test_today_override_and_slug(self):
        os.environ["VAULT_TODAY"] = "2030-05-06"
        self.addCleanup(os.environ.pop, "VAULT_TODAY")
        self.assertEqual(common.today(), "2030-05-06")
        self.assertEqual(common.slugify("Arora et al. 2012 — Topic Modeling!"), "arora-et-al-2012-topic-modeling")


if __name__ == "__main__":
    unittest.main()
