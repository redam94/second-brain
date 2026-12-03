import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

import lint
from helpers import make_vault, note

LINT_PY = Path(lint.__file__).resolve()


def run(root, *args):
    """Run the CLI in-process with --json; return (exit code, payload)."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = lint.main(["--root", str(root), "--json", *args])
    return code, json.loads(out.getvalue())


def run_text(root, *args):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = lint.main(["--root", str(root), *args])
    return code, out.getvalue()


def found(payload, rule, path=None):
    return [f for f in payload["findings"] if f["rule"] == rule and (path is None or f["path"] == path)]


INDEX = "---\ntitle: T Index\ntags:\n  - type/index\n---\n\n# T\n\n- [[A]]\n- [[B]]\n"


class VaultCase(unittest.TestCase):
    def vault(self, files):
        root = make_vault(files)
        self.addCleanup(shutil.rmtree, root)
        return root

    def pair(self, a_body="See [[B]].\n", b_body="See [[A]].\n", extra=None, **a_fields):
        """Two notes that link each other and are indexed: clean unless a test breaks something."""
        files = {
            "Research/T/_Index.md": INDEX,
            "Research/T/A.md": note("A", a_body, **a_fields),
            "Research/T/B.md": note("B", b_body),
            "Research/T/raw/paper.pdf": b"%PDF",
        }
        files.update(extra or {})
        return self.vault(files)


class CleanVaultTest(VaultCase):
    def test_clean_vault_exits_zero_with_no_findings(self):
        root = self.pair()
        code, payload = run(root)
        self.assertEqual((code, payload["findings"]), (0, []))
        self.assertEqual(payload["checked"], 3)
        self.assertEqual(payload["summary"]["errors"], 0)
        self.assertEqual(payload["summary"]["warnings"], 0)

    def test_entry_point_runs_as_a_file(self):
        root = self.pair(a_body="See [[B]] and [[Missing]].\n")
        done = subprocess.run([sys.executable, str(LINT_PY), "--root", str(root), "--json"],
                              capture_output=True, text=True, cwd=str(root))
        self.assertEqual(done.returncode, 1, done.stderr)
        finding = found(json.loads(done.stdout), "broken-link")[0]
        self.assertEqual(sorted(finding), ["fixable", "line", "message", "path", "rule", "severity", "suggestion"])

    def test_human_output_gives_counts_first(self):
        root = self.pair(a_body="See [[B]] and [[Missing]].\n")
        code, text = run_text(root)
        self.assertEqual(code, 1)
        self.assertEqual(text.splitlines()[0], "Checked 3 notes: 1 error, 0 warnings")
        self.assertIn("broken-link", text)
        self.assertIn("Research/T/A.md:", text)

    def test_usage_errors_exit_two(self):
        root = self.pair()
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(lint.main(["--root", str(root), "Research/T/Nope.md"]), 2)
            self.assertEqual(lint.main(["--root", str(root / "missing-dir")]), 2)
            with self.assertRaises(SystemExit) as ctx:
                lint.main(["--root", str(root), "--rule", "no-such-rule"])
            self.assertEqual(ctx.exception.code, 2)


class FrontmatterRulesTest(VaultCase):
    def test_parse_error_and_non_mapping_are_errors(self):
        root = self.pair(extra={
            "Research/T/Bad.md": "---\ntitle: [unclosed\n---\n\nSee [[A]].\n",
            "Research/T/List.md": "---\n- a\n- b\n---\n\nBody\n",
        })
        code, payload = run(root, "--rule", "frontmatter-parse")
        self.assertEqual(code, 1)
        self.assertEqual([(f["path"], f["severity"], f["line"]) for f in payload["findings"]],
                         [("Research/T/Bad.md", "error", 1), ("Research/T/List.md", "error", 1)])
        self.assertIn("invalid YAML", payload["findings"][0]["message"])
        self.assertIn("not a mapping", payload["findings"][1]["message"])

    def test_required_fields_for_research_notes(self):
        root = self.pair(extra={
            "Research/T/Thin.md": "---\ntitle: Thin\ntags:\n  - type/concept\n---\n\nBody\n",
            "Research/T/Own.md": note("Own", doc_type="concept-note", source=..., tags=["type/concept", "doc/concept-note"]),
            "Research/T/Syn.md": note("Syn", doc_type="synthesis", source=..., tags=["type/synthesis", "doc/synthesis"]),
            "Research/T/Gen.md": "---\ntitle: Gen\ntags:\n  - source/generated\ngenerated: true\n---\n\nBody\n",
            "Research/T/NoFm.md": "# No frontmatter\n",
        })
        code, payload = run(root, "--rule", "frontmatter-required")
        self.assertEqual(code, 0)  # warnings only
        got = {f["path"]: f for f in payload["findings"]}
        self.assertEqual(sorted(got), ["Research/T/NoFm.md", "Research/T/Thin.md"])
        self.assertEqual(got["Research/T/Thin.md"]["severity"], "warning")
        self.assertEqual(got["Research/T/Thin.md"]["message"],
                         "missing frontmatter: source, doc_type, date_ingested, depends_on, used_by, aliases")
        self.assertIn("title, tags, source", got["Research/T/NoFm.md"]["message"])
        self.assertEqual(run(root, "--rule", "frontmatter-required", "--strict")[0], 1)

    def test_notes_folder_needs_only_title_and_tags_and_qa_needs_nothing(self):
        root = self.pair(extra={
            "Notes/Mine.md": "---\ntitle: Mine\ntags:\n  - type/note\n---\n\nThought.\n",
            "Notes/Bare.md": "---\ntitle: Bare\n---\n\nThought.\n",
            "Questions-and-Answers/Q - x.md": "---\ndate_asked: 2026-01-01\n---\n\nAnswer.\n",
        })
        _, payload = run(root, "--rule", "frontmatter-required")
        self.assertEqual([(f["path"], f["message"]) for f in payload["findings"]],
                         [("Notes/Bare.md", "missing frontmatter: tags")])


class DocTypeTest(VaultCase):
    def files(self):
        return {
            "Research/T/_Index.md": "---\ntitle: T Index\ntags:\n  - type/index\ndoc_type: index\nconcept_count: 2\n---\n\n"
                                    "- [[FromTag]]\n- [[FromRegistry]]\n- [[Fallback]]\n- [[Odd]]\n",
            "Research/T/FromTag.md": note("FromTag", "See [[Fallback]].\n", doc_type="concept",
                                          tags=["topic/test", "type/concept", "doc/textbook"]),
            "Research/T/FromRegistry.md": note("FromRegistry", "See [[FromTag]].\n", doc_type="overview",
                                               tags=["topic/test", "type/overview"]),
            "Research/T/Fallback.md": note("Fallback", "See [[FromRegistry]].\n", doc_type="theorem",
                                           source="[[raw/other.pdf]]", tags=["type/theorem", "doc/concept"]),
            "Research/T/Odd.md": note("Odd", "See [[FromTag]].\n", doc_type="book"),
            "Research/T/raw/paper.pdf": b"%PDF",
            "Research/T/raw/other.pdf": b"%PDF2",
        }

    REGISTRY = ('{"id": "paper", "raw": "Research/T/raw/paper.pdf", "source_type": "tutorial", "notes": []}\n'
                '{"id": "other", "raw": "Research/T/raw/other.pdf", "source_type": "concept", "notes": []}\n')

    def test_note_role_in_doc_type_is_an_error_with_the_repair_as_suggestion(self):
        root = self.vault({**self.files(), "_meta/sources.jsonl": self.REGISTRY})
        code, payload = run(root, "--rule", "doc-type")
        self.assertEqual(code, 1)
        got = {f["path"]: (f["severity"], f["suggestion"], f["fixable"]) for f in payload["findings"]}
        self.assertEqual(got, {
            "Research/T/_Index.md": ("error", "remove doc_type (index notes carry none)", True),
            "Research/T/FromTag.md": ("error", "doc_type: textbook", True),
            "Research/T/FromRegistry.md": ("error", "doc_type: tutorial", True),
            "Research/T/Fallback.md": ("error", "doc_type: concept-note", True),
            "Research/T/Odd.md": ("error", None, False),
        })
        self.assertEqual(found(payload, "doc-type", "Research/T/FromTag.md")[0]["line"], 10)

    def test_fix_repairs_from_tag_then_registry_then_concept_note(self):
        root = self.vault({**self.files(), "_meta/sources.jsonl": self.REGISTRY})
        before = (root / "Research/T/FromTag.md").read_text()
        code, payload = run(root, "--fix")
        self.assertEqual(code, 1)  # "book" is not a note role, so it stays an error
        self.assertEqual([f["path"] for f in found(payload, "doc-type")], ["Research/T/Odd.md"])
        self.assertEqual(found(payload, "doc-tag"), [])
        self.assertEqual((root / "Research/T/FromTag.md").read_text(), before.replace("doc_type: concept", "doc_type: textbook"))
        reg = lint.common.read_note("Research/T/FromRegistry.md", root)
        self.assertEqual((reg.doc_type, reg.tags), ("tutorial", ["topic/test", "type/overview", "doc/tutorial"]))
        fall = lint.common.read_note("Research/T/Fallback.md", root)
        self.assertEqual((fall.doc_type, fall.tags), ("concept-note", ["type/theorem", "doc/concept-note"]))
        self.assertEqual((root / "Research/T/_Index.md").read_text(),
                         "---\ntitle: T Index\ntags:\n  - type/index\nconcept_count: 2\n---\n\n"
                         "- [[FromTag]]\n- [[FromRegistry]]\n- [[Fallback]]\n- [[Odd]]\n")
        fixed = sorted((f["rule"], f["path"]) for f in payload["fixes"])
        self.assertEqual(fixed, [("doc-tag", "Research/T/Fallback.md"), ("doc-tag", "Research/T/FromRegistry.md"),
                                 ("doc-type", "Research/T/Fallback.md"), ("doc-type", "Research/T/FromRegistry.md"),
                                 ("doc-type", "Research/T/FromTag.md"), ("doc-type", "Research/T/_Index.md")])
        # Idempotent: a second run changes nothing.
        snapshot = {p: p.read_bytes() for p in root.rglob("*.md")}
        _, again = run(root, "--fix")
        self.assertEqual(again["fixes"], [])
        self.assertEqual({p: p.read_bytes() for p in root.rglob("*.md")}, snapshot)

    def test_fix_falls_through_to_concept_note_when_the_registry_is_absent(self):
        root = self.vault(self.files())
        run(root, "--fix", "--rule", "doc-type")
        self.assertEqual(lint.common.read_note("Research/T/FromRegistry.md", root).doc_type, "concept-note")
        self.assertEqual(lint.common.read_note("Research/T/FromTag.md", root).doc_type, "textbook")

    def test_fix_dry_run_reports_and_writes_nothing(self):
        root = self.vault(self.files())
        snapshot = {p: p.read_bytes() for p in root.rglob("*") if p.is_file()}
        code, payload = run(root, "--fix", "--dry-run")
        self.assertTrue(payload["dry_run"])
        self.assertEqual(len([f for f in payload["fixes"] if f["rule"] == "doc-type"]), 4)
        self.assertEqual({p: p.read_bytes() for p in root.rglob("*") if p.is_file()}, snapshot)
        _, text = run_text(root, "--fix", "--dry-run")
        self.assertIn("Would fix", text)
        self.assertIn("nothing written", text)

    def test_index_notes_lose_any_doc_type_and_never_get_one(self):
        index = lambda title, extra: f"---\ntitle: {title}\ntags:\n  - type/index\n{extra}---\n\n- [[A]]\n- [[B]]\n"
        root = self.pair(extra={
            "Research/T/Valid/_Index.md": index("Valid Index", "doc_type: paper\n"),
            "Research/T/Role/_Index.md": index("Role Index", "  - doc/textbook\ndoc_type: concept\n"),
            "_meta/sources.jsonl": '{"id": "paper", "raw": "Research/T/raw/paper.pdf", "source_type": "tutorial", '
                                   '"notes": ["Research/T/Role/_Index.md"]}\n',
        })
        code, payload = run(root, "--rule", "doc-type", "--rule", "doc-tag")
        self.assertEqual(code, 1)
        remove = "remove doc_type (index notes carry none)"
        self.assertEqual([(f["rule"], f["path"], f["severity"], f["suggestion"], f["fixable"]) for f in payload["findings"]], [
            ("doc-type", "Research/T/Role/_Index.md", "error", remove, True),
            ("doc-type", "Research/T/Valid/_Index.md", "error", remove, True)])
        code, fixed = run(root, "--fix", "--rule", "doc-type", "--rule", "doc-tag")
        self.assertEqual((code, fixed["findings"]), (0, []))
        self.assertEqual((root / "Research/T/Valid/_Index.md").read_text(), index("Valid Index", ""))
        self.assertEqual((root / "Research/T/Role/_Index.md").read_text(), index("Role Index", "  - doc/textbook\n"))
        self.assertEqual([(f["rule"], f["message"]) for f in fixed["fixes"]],
                         [("doc-type", "removed doc_type: concept"), ("doc-type", "removed doc_type: paper")])

    def test_valid_doc_type_and_index_without_doc_type_are_clean(self):
        root = self.pair()
        self.assertEqual(run(root, "--rule", "doc-type", "--rule", "doc-tag")[1]["findings"], [])


class DocTagTest(VaultCase):
    def test_tag_must_mirror_doc_type_and_fix_rewrites_only_tags(self):
        root = self.pair(extra={
            "Research/T/Wrong.md": note("Wrong", "See [[A]].\n", tags=["topic/test", "doc/textbook", "type/concept"]),
            "Research/T/Untagged.md": note("Untagged", "See [[A]].\n", tags=["topic/test"]),
        })
        code, payload = run(root, "--rule", "doc-tag")
        self.assertEqual(code, 0)
        self.assertEqual([(f["path"], f["severity"], f["suggestion"], f["fixable"]) for f in payload["findings"]],
                         [("Research/T/Untagged.md", "warning", "doc/paper", True),
                          ("Research/T/Wrong.md", "warning", "doc/paper", True)])
        before = (root / "Research/T/Wrong.md").read_text()
        _, fixed = run(root, "--fix", "--rule", "doc-tag")
        self.assertEqual(len(fixed["fixes"]), 2)
        self.assertEqual(fixed["findings"], [])
        self.assertEqual((root / "Research/T/Wrong.md").read_text(), before.replace("- doc/textbook", "  - doc/paper")
                         .replace("- topic/test", "  - topic/test").replace("- type/concept", "  - type/concept"))
        self.assertEqual(lint.common.read_note("Research/T/Untagged.md", root).tags, ["topic/test", "doc/paper"])


class StatusTest(VaultCase):
    def test_status_values_and_required_counterpart_fields(self):
        root = self.pair(extra={
            "Research/T/Weird.md": note("Weird", "See [[A]].\n", status="done"),
            "Research/T/Legacy.md": note("Legacy", "See [[A]].\n", status="complete"),
            "Research/T/Disp.md": note("Disp", "See [[A]].\n", status="disputed"),
            "Research/T/Sup.md": note("Sup", "See [[A]].\n", status="superseded"),
            "Research/T/Dangling.md": note("Dangling", "See [[A]].\n", status="disputed", disputed_by=["[[Nowhere]]"]),
            "Research/T/Fine.md": note("Fine", "See [[A]].\n", status="reviewed"),
        })
        code, payload = run(root, "--rule", "status")
        self.assertEqual(code, 1)
        got = {f["path"].split("/")[-1]: (f["severity"], f["fixable"], f["suggestion"]) for f in payload["findings"]}
        self.assertEqual(got, {
            "Weird.md": ("error", False, None),
            "Legacy.md": ("error", True, "status: ingested"),
            "Disp.md": ("error", False, None),
            "Sup.md": ("error", False, None),
            "Dangling.md": ("error", False, None),
        })
        messages = {f["path"].split("/")[-1]: f["message"] for f in payload["findings"]}
        self.assertIn("disputed_by", messages["Disp.md"])
        self.assertIn("superseded_by", messages["Sup.md"])
        self.assertIn("[[Nowhere]]", messages["Dangling.md"])

    def test_fix_maps_legacy_complete_to_ingested_only(self):
        root = self.pair(extra={
            "Research/T/Legacy.md": note("Legacy", "See [[A]].\n", status="complete"),
            "Research/T/Weird.md": note("Weird", "See [[A]].\n", status="done"),
        })
        before = (root / "Research/T/Legacy.md").read_text()
        code, payload = run(root, "--fix", "--rule", "status")
        self.assertEqual(code, 1)
        self.assertEqual((root / "Research/T/Legacy.md").read_text(), before.replace("status: complete", "status: ingested"))
        self.assertIn("status: done", (root / "Research/T/Weird.md").read_text())
        self.assertEqual([f["path"] for f in payload["fixes"]], ["Research/T/Legacy.md"])

    def test_reciprocal_fields_are_warned_about(self):
        root = self.pair(extra={
            "Research/T/Old.md": note("Old", "See [[New]].\n", status="superseded", superseded_by=["[[New]]"]),
            "Research/T/New.md": note("New", "See [[Old]].\n"),
            "Research/T/X.md": note("X", "See [[Y]].\n", status="disputed", disputed_by=["[[Y]]"]),
            "Research/T/Y.md": note("Y", "See [[X]].\n", status="disputed", disputed_by=["[[X]]"]),
            "Research/T/P.md": note("P", "See [[Q]].\n", supersedes=["[[Q]]"]),
            "Research/T/Q.md": note("Q", "See [[P]].\n", status="superseded", superseded_by=["[[P]]"]),
        })
        code, payload = run(root, "--rule", "status")
        self.assertEqual(code, 0)
        self.assertEqual([(f["path"], f["severity"]) for f in payload["findings"]], [("Research/T/Old.md", "warning")])
        self.assertIn("supersedes", payload["findings"][0]["message"])


class LinkTest(VaultCase):
    def test_broken_body_and_frontmatter_links_with_closest_suggestion(self):
        root = self.pair(
            a_body="See [[B]] and [[Bayes Theorm]].\n\n```\n[[InCode]]\n```\n",
            depends_on=["[[Gone]]"], used_by=["[[B]]"], source="[[raw/missing.pdf]]", parent="[[../Nope/_Index|Up]]",
            extra={"Research/T/Bayes Theorem.md": note("Bayes Theorem", "See [[A]].\n", aliases=["Bayes Rule"])},
        )
        code, payload = run(root, "--rule", "broken-link")
        self.assertEqual(code, 1)
        got = [(f["line"], f["severity"], f["message"], f["suggestion"]) for f in found(payload, "broken-link", "Research/T/A.md")]
        text = (root / "Research/T/A.md").read_text().split("\n")
        line_of = lambda needle: next(i for i, l in enumerate(text, 1) if needle in l)
        self.assertEqual(got, [
            (line_of("raw/missing.pdf"), "error", "source: [[raw/missing.pdf]] does not resolve", None),
            (line_of("[[Gone]]"), "error", "depends_on: [[Gone]] does not resolve", None),
            (line_of("../Nope"), "error", "parent: [[../Nope/_Index]] does not resolve", None),
            (line_of("Bayes Theorm"), "error", "[[Bayes Theorm]] does not resolve", "[[Bayes Theorem]]"),
        ])

    def test_wikilink_shaped_code_fenced_inside_a_callout_is_not_a_link(self):
        root = self.pair(a_body="See [[B]].\n\n> [!example] Code\n> ```python\n> df[[\"state\", \"year\"]]\n> ```\n")
        self.assertEqual(run(root, "--rule", "broken-link")[1]["findings"], [])

    def test_prose_source_is_not_a_link(self):
        root = self.pair(source="concept note, no raw source")
        self.assertEqual(run(root, "--rule", "broken-link")[1]["findings"], [])

    def test_suggestion_can_come_from_an_alias(self):
        root = self.pair(a_body="See [[B]] and [[Bayes Rulee]].\n",
                         extra={"Research/T/Bayes Theorem.md": note("Bayes Theorem", "See [[A]].\n", aliases=["Bayes Rule"])})
        _, payload = run(root, "--rule", "broken-link")
        self.assertEqual(payload["findings"][0]["suggestion"], "[[Bayes Theorem|Bayes Rule]]")

    def test_ambiguous_link_is_a_warning(self):
        root = self.pair(a_body="See [[B]] and [[Sub/_Index]].\n", extra={
            "Research/X/Sub/_Index.md": INDEX, "Research/Y/Sub/_Index.md": INDEX,
        })
        code, payload = run(root, "--rule", "ambiguous-link", "--rule", "broken-link", "Research/T")
        self.assertEqual(code, 0)
        self.assertEqual([(f["rule"], f["severity"], f["path"]) for f in payload["findings"]],
                         [("ambiguous-link", "warning", "Research/T/A.md")])
        self.assertIn("Research/X/Sub/_Index.md", payload["findings"][0]["message"])


class DependencyInverseTest(VaultCase):
    """depends_on is authoritative: only a depends_on entry without its used_by counterpart is a finding."""

    def build(self):
        return self.pair(a_body="See [[B]].\n", depends_on=["[[B]]"], used_by=["[[C]]"], extra={
            "Research/T/C.md": note("C", "See [[A]].\n", depends_on=["[[A]]"], used_by=["[[B]]"]),
        })

    def test_depends_on_without_the_used_by_entry_is_a_warning_and_the_reverse_is_not(self):
        root = self.build()
        code, payload = run(root, "--rule", "dependency-inverse")
        self.assertEqual(code, 0)
        # C lists B in used_by though B does not depend on C: used_by may list looser downstream uses.
        self.assertEqual([(f["path"], f["severity"], f["message"], f["fixable"]) for f in payload["findings"]], [
            ("Research/T/A.md", "warning", "depends_on [[B]], but B does not list this note in used_by", True),
        ])

    def test_bare_fix_leaves_dependencies_alone(self):
        root = self.build()
        before = (root / "Research/T/B.md").read_text()
        _, payload = run(root, "--fix")
        self.assertEqual(payload["fixes"], [])
        self.assertEqual((root / "Research/T/B.md").read_text(), before)
        self.assertEqual(len(found(payload, "dependency-inverse")), 1)
        self.assertEqual((payload["summary"]["fixable"], payload["summary"]["fixable_when_named"]), (0, 1))
        self.assertIn("1 with --rule dependency-inverse --fix", run_text(root)[1].splitlines()[0])

    def test_named_fix_adds_to_used_by_and_never_to_depends_on(self):
        root = self.build()
        before = {name: (root / f"Research/T/{name}.md").read_text() for name in "AC"}
        code, payload = run(root, "--rule", "dependency-inverse", "--fix")
        self.assertEqual((code, payload["findings"]), (0, []))
        b = lint.common.read_note("Research/T/B.md", root)
        self.assertEqual((b.fm["used_by"], b.fm["depends_on"]), (["[[A]]"], []))
        self.assertEqual({name: (root / f"Research/T/{name}.md").read_text() for name in "AC"}, before)
        self.assertEqual([(f["rule"], f["path"], f["message"]) for f in payload["fixes"]],
                         [("dependency-inverse", "Research/T/B.md", "used_by: added [[A]]")])
        self.assertEqual(run(root, "--rule", "dependency-inverse", "--fix")[1]["fixes"], [])


class MathTest(VaultCase):
    def test_fence_findings_and_fix_port_the_blockquote_math_fixer(self):
        body = (
            "> [!theorem] Bayes\n> $$P(A|B) = \\frac{P(B|A)P(A)}{P(B)} \\tag{1}$$\n\n^thm-bayes\n\n"
            "$$E = mc^2$$\n\n"
            "> $$\\begin{aligned}\n> a &= b \\\\\n> \\end{aligned}$$\n\n"
            "$$\\begin{aligned}\nc &= d\n\\end{aligned}$$\n\n"
            "Inline display $$x = 1$$ in a sentence.\n\n"
            "$$\ny = 2\n$$\n\n"
            "```\n$$not = math$$\n```\n\nSee [[B]].\n"
        )
        root = self.pair(a_body=body)
        code, payload = run(root, "--rule", "math")
        self.assertEqual(code, 1)
        text = (root / "Research/T/A.md").read_text().split("\n")
        start = text.index("> [!theorem] Bayes") + 1
        self.assertEqual([(f["line"] - start, f["severity"], f["fixable"]) for f in payload["findings"]], [
            (1, "error", True), (5, "error", True), (7, "error", True), (9, "error", True),
            (11, "error", True), (13, "error", True), (15, "error", False),
        ])
        code, fixed = run(root, "--fix", "--rule", "math")
        self.assertEqual(code, 1)
        self.assertEqual(len(fixed["fixes"]), 6)
        self.assertEqual(len(fixed["findings"]), 1)  # the mid-sentence one has no safe repair
        new_body = (root / "Research/T/A.md").read_text().split("# A\n\n", 1)[1]
        self.assertEqual(new_body, (
            "> [!theorem] Bayes\n> $$\n> P(A|B) = \\frac{P(B|A)P(A)}{P(B)} \\tag{1}\n> $$\n\n^thm-bayes\n\n"
            "$$\nE = mc^2\n$$\n\n"
            "> $$\n> \\begin{aligned}\n> a &= b \\\\\n> \\end{aligned}\n> $$\n\n"
            "$$\n\\begin{aligned}\nc &= d\n\\end{aligned}\n$$\n\n"
            "Inline display $$x = 1$$ in a sentence.\n\n"
            "$$\ny = 2\n$$\n\n"
            "```\n$$not = math$$\n```\n\nSee [[B]].\n"
        ))
        self.assertEqual(run(root, "--fix", "--rule", "math")[1]["fixes"], [])

    def test_control_characters_from_corrupted_latex(self):
        root = self.pair(a_body="See [[B]].\n\n$a \times b$ and $\x08eta$ and $\x0crac{1}{2}$ and a\ttab.\n")
        code, payload = run(root, "--rule", "math")
        self.assertEqual(code, 1)
        self.assertEqual([(f["severity"], f["fixable"], f["suggestion"]) for f in payload["findings"]], [
            ("error", False, "\\times"), ("error", False, "\\b"), ("error", False, "\\f")])
        before = (root / "Research/T/A.md").read_bytes()
        run(root, "--fix", "--rule", "math")
        self.assertEqual((root / "Research/T/A.md").read_bytes(), before)

    def test_escaped_dollar_inside_inline_math_and_colon_subscripts(self):
        root = self.pair(a_body=(
            "See [[B]].\n\n"
            "Unsafe $\\beta = \\$50$ here.\n"
            "Safe $\\beta=$\\$50 and prices \\$5 to \\$10 and $x$ costs \\$3.\n"
            "Unsafe $A_{:i}$ but safe $A_{\\,:i}$.\n"
        ))
        code, payload = run(root, "--rule", "math")
        self.assertEqual(code, 1)
        text = (root / "Research/T/A.md").read_text().split("\n")
        self.assertEqual([(text[f["line"] - 1][:12], f["severity"], f["fixable"]) for f in payload["findings"]],
                         [("Unsafe $\\bet", "error", False), ("Unsafe $A_{:", "error", False)])
        self.assertIn("\\$", payload["findings"][0]["message"])
        self.assertEqual(payload["findings"][1]["suggestion"], "_{\\,:")


class IndexLinkTest(VaultCase):
    def test_partial_index_links_are_rewritten_to_the_full_path(self):
        root = self.pair(a_body=(
            "See [[B]], [[T/_Index|Topic]], [[Deep/_Index#Notes]], [[Research/T/_Index]], "
            "[[Sub/_Index]], [[_Index]] and `[[T/_Index]]`.\n"
        ), extra={
            "Research/T/Deep/_Index.md": INDEX,
            "Research/X/Sub/_Index.md": INDEX, "Research/Y/Sub/_Index.md": INDEX,
        })
        code, payload = run(root, "--rule", "index-link", "Research/T/A.md")
        self.assertEqual(code, 0)
        self.assertEqual([(f["severity"], f["fixable"], f["suggestion"]) for f in payload["findings"]], [
            ("warning", True, "[[Research/T/_Index]]"), ("warning", True, "[[Research/T/Deep/_Index]]")])
        _, fixed = run(root, "--fix", "--rule", "index-link", "Research/T/A.md")
        self.assertEqual((len(fixed["fixes"]), fixed["findings"]), (2, []))
        self.assertIn(
            "See [[B]], [[Research/T/_Index|Topic]], [[Research/T/Deep/_Index#Notes]], [[Research/T/_Index]], "
            "[[Sub/_Index]], [[_Index]] and `[[T/_Index]]`.\n",
            (root / "Research/T/A.md").read_text())
        self.assertEqual(run(root, "--fix", "--rule", "index-link")[1]["fixes"], [])


class BlockIdTest(VaultCase):
    def test_block_ids_on_title_or_heading_lines_and_missing_ids(self):
        root = self.pair(a_body=(
            "See [[B]].\n\n"
            "> [!theorem] Bayes ^thm-bayes\n> text\n\n"
            "## Results ^results\n\n"
            "> [!definition] Prior\n> text\n\n"
            "> [!theorem] Good\n> text\n\n^thm-good\n\n"
            "> [!note] Free\n> no id needed\n"
        ))
        code, payload = run(root, "--rule", "block-id")
        self.assertEqual(code, 1)
        text = (root / "Research/T/A.md").read_text().split("\n")
        self.assertEqual([(text[f["line"] - 1], f["severity"]) for f in payload["findings"]], [
            ("> [!theorem] Bayes ^thm-bayes", "error"), ("## Results ^results", "error"),
            ("> [!definition] Prior", "warning")])


class DuplicateTest(VaultCase):
    def test_duplicate_titles_and_aliases_ignore_index_notes(self):
        root = self.pair(aliases=["Shared Name", "b"], extra={
            "Research/T/C.md": note("a", "See [[A]].\n", aliases=["shared name"]),
            "Research/U/_Index.md": INDEX.replace("T Index", "A"),
        })
        code, payload = run(root, "--rule", "duplicate-title", "--rule", "duplicate-alias")
        self.assertEqual(code, 0)
        got = sorted((f["rule"], f["path"], f["severity"], f["message"]) for f in payload["findings"])
        self.assertEqual(got, [
            ("duplicate-alias", "Research/T/A.md", "warning", 'alias "Shared Name" is also an alias of Research/T/C.md'),
            ("duplicate-alias", "Research/T/A.md", "warning", 'alias "b" is also the title of Research/T/B.md'),
            ("duplicate-alias", "Research/T/C.md", "warning", 'alias "shared name" is also an alias of Research/T/A.md'),
            ("duplicate-title", "Research/T/A.md", "warning", 'title "A" is also the title of Research/T/C.md'),
            ("duplicate-title", "Research/T/C.md", "warning", 'title "a" is also the title of Research/T/A.md'),
        ])


class OrphanTest(VaultCase):
    def test_orphan_and_unindexed(self):
        root = self.pair(extra={
            "Research/T/Lonely.md": note("Lonely", "See [[A]].\n"),
            "Research/T/Linked.md": note("Linked", "Links itself: [[Linked]].\n"),
            "Research/T/Sub/_Index.md": INDEX.replace("T Index", "Sub") + "- [[Child]]\n",
            "Research/T/Sub/Child.md": note("Child", "See [[A]].\n"),
            "Research/T/NoIndex/Free.md": note("Free", "See [[Lonely]].\n"),
        })
        code, payload = run(root, "--rule", "orphan", "--rule", "unindexed")
        self.assertEqual(code, 0)
        got = sorted((f["rule"], f["path"], f["severity"]) for f in payload["findings"])
        self.assertEqual(got, [
            ("orphan", "Research/T/Linked.md", "warning"),
            ("orphan", "Research/T/NoIndex/Free.md", "warning"),
            ("unindexed", "Research/T/Linked.md", "warning"),
            ("unindexed", "Research/T/Lonely.md", "warning"),
            ("unindexed", "Research/T/Sub/_Index.md", "warning"),
        ])


class ClippingTest(VaultCase):
    def test_clipping_status_rule_covers_clippings_and_inbox(self):
        root = self.pair(extra={
            "Clippings/_Index.md": "# Clippings\n",
            "Clippings/New.md": "---\ntitle: New\n---\n\nText with [[Broken Link]] and $$x$$.\n",
            "Clippings/Bad.md": "---\ntitle: Bad\nstatus: done\n---\n\nText\n",
            "Clippings/Good.md": "---\ntitle: Good\nstatus: processed\n---\n\nText\n",
            "Inbox/Thought.md": "Just a thought.\n",
            "Inbox/Filed.md": "---\nstatus: inbox\n---\n\nText\n",
        })
        code, payload = run(root)
        self.assertEqual(code, 1)
        self.assertEqual(payload["checked"], 8)
        self.assertEqual([(f["rule"], f["path"], f["severity"]) for f in payload["findings"]], [
            ("clipping-status", "Clippings/Bad.md", "error"),
            ("clipping-status", "Clippings/New.md", "warning"),
            ("clipping-status", "Inbox/Thought.md", "warning"),
        ])
        self.assertIn("inbox, processed, archived", payload["findings"][0]["message"])


class SelectionTest(VaultCase):
    def test_paths_limit_findings_but_not_link_resolution(self):
        root = self.pair(a_body="See [[B]] and [[Missing]].\n", b_body="See [[A]] and [[Also Missing]].\n")
        code, payload = run(root, "Research/T/B.md")
        self.assertEqual((code, payload["checked"]), (1, 1))
        self.assertEqual([f["path"] for f in payload["findings"]], ["Research/T/B.md"])
        code, payload = run(root, str(root / "Research" / "T"))
        self.assertEqual(sorted({f["path"] for f in payload["findings"]}), ["Research/T/A.md", "Research/T/B.md"])

    def test_changed_limits_to_files_that_differ_from_head(self):
        root = self.pair(a_body="See [[B]] and [[Missing]].\n", b_body="See [[A]] and [[Also Missing]].\n")
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid", "GIT_CONFIG_GLOBAL": os.devnull}
        git = lambda *a: subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True, env=env)
        git("init", "-q")
        git("add", "-A")
        git("commit", "-q", "-m", "base")
        self.assertEqual(run(root, "--changed")[1]["checked"], 0)
        self.assertEqual(run(root, "--changed")[0], 0)
        (root / "Research/T/B.md").write_text(note("B", "See [[A]] and [[Still Missing]].\n"))   # unstaged
        (root / "Research/T/New Note.md").write_text(note("New Note", "See [[Nope]].\n"))         # untracked
        (root / "Research/T/Staged.md").write_text(note("Staged", "See [[Nope 2]].\n"))
        git("add", "Research/T/Staged.md")                                                        # staged
        code, payload = run(root, "--changed", "--rule", "broken-link")
        self.assertEqual(code, 1)
        self.assertEqual(sorted(f["path"] for f in payload["findings"]),
                         ["Research/T/B.md", "Research/T/New Note.md", "Research/T/Staged.md"])

    def test_changed_outside_a_git_repository_is_an_environment_error(self):
        root = self.pair()
        env_backup = os.environ.get("GIT_CEILING_DIRECTORIES")
        os.environ["GIT_CEILING_DIRECTORIES"] = str(root.parent)
        self.addCleanup(lambda: os.environ.pop("GIT_CEILING_DIRECTORIES") if env_backup is None
                        else os.environ.__setitem__("GIT_CEILING_DIRECTORIES", env_backup))
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(lint.main(["--root", str(root), "--changed"]), 2)

    def test_fix_never_touches_content_or_unselected_notes(self):
        root = self.pair(a_body="See [[B]].\n\n$$x$$\n", b_body="See [[A]].\n\n$$y$$\n", extra={
            "content/Research/T/A.md": note("A", "$$x$$\n"),
        })
        content_before = (root / "content/Research/T/A.md").read_bytes()
        b_before = (root / "Research/T/B.md").read_bytes()
        _, payload = run(root, "--fix", "Research/T/A.md")
        self.assertEqual([f["path"] for f in payload["fixes"]], ["Research/T/A.md"])
        self.assertEqual((root / "content/Research/T/A.md").read_bytes(), content_before)
        self.assertEqual((root / "Research/T/B.md").read_bytes(), b_before)


if __name__ == "__main__":
    unittest.main()
