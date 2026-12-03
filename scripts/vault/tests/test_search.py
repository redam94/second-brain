import contextlib
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

import common
from helpers import make_vault, note

SCRIPT = Path(__file__).resolve().parent.parent / "search.py"
FILLER = "Plain filler words describe nothing in particular here.\n"


def run(root, *args):
    """Call the CLI entry point in-process; return (exit code, stdout, stderr)."""
    import search

    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = search.main([*args, "--root", str(root)])
        except SystemExit as exc:
            code = exc.code
    return code, out.getvalue(), err.getvalue()


def results(root, *args):
    code, out, err = run(root, *args, "--json")
    assert code in (0, 1), (code, err)
    return json.loads(out)["results"]


def paths(root, *args):
    return [r["path"] for r in results(root, *args)]


def snapshot(root):
    """Hash every file outside the cache directory, to prove the vault is not written."""
    out = {}
    for p in sorted(Path(root).rglob("*")):
        rel = p.relative_to(root).as_posix()
        if p.is_file() and not rel.startswith(common.CACHE_DIR + "/"):
            out[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


def uniform(title="Plain One", heading="Section", tag="topic/test", summary="Short statement here.",
            body="Ordinary filler words.", alias="other name"):
    """Notes that differ from each other in exactly one field."""
    return note(title, f"## {heading}\n\n> [!summary]\n> {summary}\n\n{body}\n",
                tags=["source/ingested", tag, "type/concept", "doc/paper"], aliases=[alias])


class VaultCase(unittest.TestCase):
    def vault(self, files):
        root = make_vault(files)
        self.addCleanup(shutil.rmtree, root)
        return root


class TokenTest(unittest.TestCase):
    def test_light_stemming_joins_inflected_forms(self):
        import search

        for a, b in [("lags", "lag"), ("choosing", "choose"), ("randomised", "randomized"),
                     ("studies", "study"), ("modelling", "model"), ("estimation", "estimates"),
                     ("optimisation", "optimizing")]:
            self.assertEqual(search.stem(a), search.stem(b), (a, b))
        self.assertNotEqual(search.stem("prior"), search.stem("priority"))

    def test_tokenize_drops_stopwords_folds_accents_and_splits_punctuation(self):
        import search

        self.assertEqual(search.tokenize("How do I use the Schrödinger time-series BG/NBD?"),
                         [search.stem(w) for w in ("use", "schrodinger", "time", "series", "bg", "nbd")])


class RankingTest(VaultCase):
    def test_fields_rank_title_and_aliases_then_headings_tags_summary_body(self):
        root = self.vault({
            "Research/T/Zebrafish One.md": uniform(title="Zebrafish One"),
            "Research/T/Plain Two.md": uniform(title="Plain Two", alias="zebrafish name"),
            "Research/T/Plain Three.md": uniform(title="Plain Three", heading="Zebrafish"),
            "Research/T/Plain Four.md": uniform(title="Plain Four", tag="topic/zebrafish"),
            "Research/T/Plain Five.md": uniform(title="Plain Five", summary="Short zebrafish here."),
            "Research/T/Plain Six.md": uniform(title="Plain Six", body="Ordinary zebrafish words."),
            "Research/T/Plain Seven.md": uniform(title="Plain Seven"),
        })
        got = paths(root, "zebrafish")
        self.assertEqual(set(got[:2]), {"Research/T/Zebrafish One.md", "Research/T/Plain Two.md"})
        self.assertEqual(got[2:], ["Research/T/Plain Three.md", "Research/T/Plain Four.md",
                                   "Research/T/Plain Five.md", "Research/T/Plain Six.md"])

    def test_more_matching_terms_and_rarer_terms_rank_higher(self):
        root = self.vault({
            "Research/T/A.md": note("A", "Adstock decay and saturation shape the response.\n" + FILLER),
            "Research/T/B.md": note("B", "Adstock alone is discussed.\n" + FILLER),
            "Research/T/C.md": note("C", "Nothing relevant.\n" + FILLER),
        })
        self.assertEqual(paths(root, "adstock saturation"), ["Research/T/A.md", "Research/T/B.md"])

    def test_ties_are_broken_by_path(self):
        body = note("Same", "Identical quokka text.\n")
        root = self.vault({"Research/T/b.md": body, "Research/T/a.md": body, "Research/T/c.md": body})
        self.assertEqual(paths(root, "quokka"), ["Research/T/a.md", "Research/T/b.md", "Research/T/c.md"])

    def test_stemmed_query_matches_other_word_forms(self):
        root = self.vault({
            "Research/T/Lag Length.md": note("Lag Length", "Choose the lag by an information criterion.\n"),
            "Research/T/Other.md": note("Other", FILLER),
        })
        self.assertEqual(paths(root, "choosing lags"), ["Research/T/Lag Length.md"])


class AliasExpansionTest(VaultCase):
    def files(self):
        return {
            "Research/T/Marketing Mix Modeling.md": note(
                "Marketing Mix Modeling", "Regression of sales on media.\n", aliases=["MMM"]),
            "Research/T/Budget Planning.md": note(
                "Budget Planning", "Planners rely on marketing mix modeling outputs.\n"),
            "Research/T/DiD Estimator.md": note(
                "DiD Estimator", "Compares changes across groups.\n", aliases=["Difference in Differences"]),
            "Research/T/Parallel Trends.md": note(
                "Parallel Trends", "The DiD estimator needs this assumption.\n"),
            "Research/T/Unrelated.md": note("Unrelated", FILLER),
        }

    def test_alias_in_query_also_scores_the_notes_title(self):
        root = self.vault(self.files())
        self.assertNotIn("mmm", (root / "Research/T/Budget Planning.md").read_text().lower())
        code, out, _ = run(root, "MMM", "--json")
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual([r["path"] for r in data["results"]],
                         ["Research/T/Marketing Mix Modeling.md", "Research/T/Budget Planning.md"])
        self.assertEqual(data["expansions"], [{"alias": "MMM", "titles": ["Marketing Mix Modeling"]}])

    def test_multi_word_alias_phrase_is_expanded(self):
        root = self.vault(self.files())
        code, out, _ = run(root, "what is difference in differences", "--json")
        data = json.loads(out)
        self.assertEqual([r["path"] for r in data["results"]],
                         ["Research/T/DiD Estimator.md", "Research/T/Parallel Trends.md"])
        self.assertEqual(data["expansions"], [{"alias": "Difference in Differences", "titles": ["DiD Estimator"]}])

    def test_no_expansion_without_an_alias_phrase(self):
        root = self.vault(self.files())
        code, out, _ = run(root, "differences", "--json")
        data = json.loads(out)
        self.assertEqual(data["expansions"], [])
        self.assertEqual([r["path"] for r in data["results"]], ["Research/T/DiD Estimator.md"])

    def test_alias_must_match_word_for_word_including_stop_words_and_letters(self):
        files = self.files()
        files["Research/T/Sanity Checks.md"] = note("Sanity Checks", "Run the checks.\n", aliases=["A/A Trials"])
        files["Research/T/Significance.md"] = note("Significance", "Many trials of sanity.\n")
        root = self.vault(files)
        data = json.loads(run(root, "which trials", "--json")[1])
        self.assertEqual(data["expansions"], [])
        self.assertEqual([r["path"] for r in data["results"]],
                         ["Research/T/Sanity Checks.md", "Research/T/Significance.md"])
        data = json.loads(run(root, "a/a trials and A/A trials", "--json")[1])
        self.assertEqual(data["expansions"], [{"alias": "A/A Trials", "titles": ["Sanity Checks"]}])

    def test_one_word_alias_that_is_a_common_word_is_not_expanded(self):
        files = {f"Research/T/N{i}.md": note(f"N{i}", "A product of two terms.\n") for i in range(7)}
        files["Research/T/Categorical Products.md"] = note(
            "Categorical Products", "Limits of discrete diagrams.\n", aliases=["product", "CatProd"])
        files["Research/T/Diagrams.md"] = note("Diagrams", "See categorical constructions.\n")
        root = self.vault(files)
        data = json.loads(run(root, "product", "--json")[1])
        self.assertEqual(data["expansions"], [])
        self.assertNotIn("Research/T/Diagrams.md", [r["path"] for r in data["results"]])
        data = json.loads(run(root, "catprod", "--json")[1])
        self.assertEqual(data["expansions"], [{"alias": "CatProd", "titles": ["Categorical Products"]}])
        self.assertEqual([r["path"] for r in data["results"]][:2],
                         ["Research/T/Categorical Products.md", "Research/T/Diagrams.md"])


class ScopeTest(VaultCase):
    def files(self):
        generated = note("Topic - Learning Path", "Quokka path.\n", generated=True,
                         tags=["type/learning-path", "source/generated", "topic/test"])
        return {
            "Research/T/Real.md": note("Real", "Quokka facts.\n"),
            "Research/T/_Index.md": "---\ntitle: T Index\ntags:\n  - type/index\n---\n\n# T\n\nQuokka routing.\n",
            "Research/T/Learning Path.md": generated,
            "Research/T/raw/source.md": "Quokka raw source text.\n",
            "Flashcards/Deck.md": note("Deck", "Quokka card.\n"),
            "Templates/Template.md": note("Template", "Quokka template.\n"),
            "content/Research/T/Real.md": note("Copy", "Quokka site copy.\n"),
            "public/page.md": note("Page", "Quokka public page.\n"),
            "Questions-and-Answers/Q - Quokka.md": note("Q - Quokka", "Quokka answer.\n",
                                                        tags=["type/qa", "topic/test"]),
            "Notes/Thought.md": "---\ntitle: Thought\ntags:\n  - type/note\n---\n\nQuokka musing.\n",
        }

    def test_raw_flashcards_templates_and_site_copies_are_never_searched(self):
        root = self.vault(self.files())
        searched = {"Research/T/Real.md", "Questions-and-Answers/Q - Quokka.md", "Notes/Thought.md"}
        self.assertEqual(set(paths(root, "quokka")), searched)
        self.assertEqual(set(paths(root, "quokka", "--include-indexes")),
                         searched | {"Research/T/_Index.md", "Research/T/Learning Path.md"})

    def test_topic_and_type_filters(self):
        root = self.vault({
            "Research/Alpha/A.md": note("A", "Quokka one.\n"),
            "Research/Alpha/Sub/B.md": note("B", "Quokka two.\n", tags=["topic/x", "type/theorem"]),
            "Research/Beta/C.md": note("C", "Quokka three.\n", tags=["topic/x", "type/theorem", "type/example"]),
        })
        self.assertEqual(set(paths(root, "quokka", "--topic", "Alpha")), {"Research/Alpha/A.md", "Research/Alpha/Sub/B.md"})
        self.assertEqual(paths(root, "quokka", "--topic", "beta"), ["Research/Beta/C.md"])
        self.assertEqual(set(paths(root, "quokka", "--type", "theorem")), {"Research/Alpha/Sub/B.md", "Research/Beta/C.md"})
        self.assertEqual(paths(root, "quokka", "--type", "type/example"), ["Research/Beta/C.md"])
        self.assertEqual(paths(root, "quokka", "--topic", "Alpha", "--type", "theorem"), ["Research/Alpha/Sub/B.md"])

    def test_unknown_topic_and_type_are_usage_errors(self):
        root = self.vault({"Research/Alpha/A.md": note("A", "Quokka.\n")})
        code, out, err = run(root, "quokka", "--topic", "Gamma")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("Alpha", err)
        code, out, err = run(root, "quokka", "--type", "paper")
        self.assertEqual((code, out), (2, ""))
        self.assertIn("theorem", err)


class OutputTest(VaultCase):
    def files(self):
        return {
            "Research/T/Reviewed.md": note(
                "Reviewed Wombat",
                "> [!summary]\n> **Bold claim** about [[Dir/Other Note|the thing]] holds, e.g. in 0.5 of cases\n"
                "> (Smith et al. 2020). Second sentence.\n\n^summary\n\nWombat body.\n", status="reviewed"),
            "Research/T/Legacy.md": note(
                "Legacy", "> [!abstract] Summary\n> Wombat chapter overview. More detail follows.\n\nText.\n",
                status="complete"),
            "Research/T/Bare.md": note("Bare", "Wombat with no summary callout.\n"),
        }

    def test_each_result_has_rank_score_path_title_summary_and_status(self):
        root = self.vault(self.files())
        code, out, err = run(root, "wombat", "--json")
        self.assertEqual((code, err), (0, ""))
        data = json.loads(out)
        self.assertEqual((data["query"], data["count"], data["searched"]), ("wombat", 3, 3))
        got = {r["path"]: r for r in data["results"]}
        self.assertEqual([r["rank"] for r in data["results"]], [1, 2, 3])
        scores = [r["score"] for r in data["results"]]
        self.assertEqual(scores, sorted(scores, reverse=True))
        self.assertTrue(all(isinstance(s, float) and s > 0 for s in scores))
        self.assertEqual(data["results"][0]["path"], "Research/T/Reviewed.md")
        self.assertEqual(
            {k: got["Research/T/Reviewed.md"][k] for k in ("title", "summary", "status")},
            {"title": "Reviewed Wombat", "status": "reviewed",
             "summary": "Bold claim about the thing holds, e.g. in 0.5 of cases (Smith et al. 2020)."})
        self.assertEqual((got["Research/T/Legacy.md"]["summary"], got["Research/T/Legacy.md"]["status"]),
                         ("Wombat chapter overview.", "ingested"))
        self.assertEqual((got["Research/T/Bare.md"]["summary"], got["Research/T/Bare.md"]["status"]), ("", "ingested"))
        self.assertEqual(set(data["results"][0]), {"rank", "score", "path", "title", "summary", "status"})

    def test_math_and_code_are_not_indexed_but_the_summary_keeps_its_math(self):
        root = self.vault({
            "Research/T/Decay.md": note(
                "Decay",
                "> [!summary]\n> Over $L$ numbat periods the effect decays as $\\zeta_{quokka}$. More text.\n\n"
                "Before.\n\n$$\n\\operatorname{quokka}(x)\n$$\n\nAfter the wombat display block.\n\n"
                "> [!theorem] T\n> $$\n> \\mathrm{quokka}\n> $$\n> Callout platypus text.\n\n"
                "```python\nquokka = 1\n```\n\nInline $$quokka$$ and `quokka` end with bilby.\n"),
        })
        self.assertEqual(run(root, "quokka")[0], 1)
        for word in ("wombat", "platypus", "bilby", "numbat"):
            self.assertEqual(paths(root, word), ["Research/T/Decay.md"], word)
        self.assertEqual(results(root, "numbat")[0]["summary"],
                         "Over $L$ numbat periods the effect decays as $\\zeta_{quokka}$.")

    def test_first_sentence_skips_labels_initialisms_and_keeps_inline_code_words(self):
        def summary_of(text):
            root = self.vault({"Research/T/N.md": note("N", f"> [!summary]\n> {text}\n\nWombat body.\n")})
            return results(root, "wombat")[0]["summary"]

        self.assertEqual(summary_of("**Question.** How large must the sample be? **Answer.** Large."),
                         "Question. How large must the sample be?")
        self.assertEqual(summary_of("The U.S. market grew by a fifth. Next sentence."), "The U.S. market grew by a fifth.")
        self.assertEqual(summary_of("`bayesmeta` evaluates the posterior without sampling. More."),
                         "bayesmeta evaluates the posterior without sampling.")
        self.assertEqual(summary_of("No full stop at the end"), "No full stop at the end")
        long = "word " * 100
        self.assertEqual(summary_of(long), ("word " * 60)[:299].rstrip() + "…")

    def test_k_limits_the_results(self):
        root = self.vault(self.files())
        code, out, _ = run(root, "wombat", "-k", "1", "--json")
        data = json.loads(out)
        self.assertEqual((code, data["count"], len(data["results"]), data["matched"]), (0, 1, 1, 3))
        self.assertEqual(run(root, "wombat", "-k", "0")[0], 2)

    def test_human_output_puts_counts_first_then_one_block_per_result(self):
        root = self.vault(self.files())
        code, out, err = run(root, "wombat", "-k", "2")
        self.assertEqual((code, err), (0, ""))
        lines = out.splitlines()
        self.assertEqual(lines[0], '2 of 3 matching notes for "wombat" (3 searched)')
        self.assertRegex(lines[1], r"^ 1\. +\d+\.\d{2}  Reviewed Wombat  \[reviewed\]$")
        self.assertEqual(lines[2].strip(), "Research/T/Reviewed.md")
        self.assertEqual(lines[3].strip(), "Bold claim about the thing holds, e.g. in 0.5 of cases (Smith et al. 2020).")
        self.assertNotIn("Bare", out)

    def test_exit_codes(self):
        root = self.vault(self.files())
        self.assertEqual(run(root, "wombat")[0], 0)
        code, out, err = run(root, "platypus")
        self.assertEqual((code, out, err), (1, '0 notes match "platypus" (3 searched)\n', ""))
        code, out, _ = run(root, "platypus", "--json")
        self.assertEqual((code, json.loads(out)["results"]), (1, []))
        for bad in ("", "the of and"):
            code, out, err = run(root, bad)
            self.assertEqual((code, out), (2, ""), bad)
            self.assertIn("no searchable terms", err)
        code, out, err = run(root / "missing", "wombat")
        self.assertEqual((code, out), (2, ""))

    def test_runs_as_a_file_and_finds_the_root_from_the_environment(self):
        root = self.vault(self.files())
        env = {**os.environ, "VAULT_ROOT": str(root)}
        done = subprocess.run([sys.executable, str(SCRIPT), "wombat", "-k", "1", "--json"],
                              capture_output=True, text=True, env=env, cwd=str(root))
        self.assertEqual((done.returncode, done.stderr), (0, ""))
        self.assertEqual(json.loads(done.stdout)["results"][0]["path"], "Research/T/Reviewed.md")
        done = subprocess.run([sys.executable, str(SCRIPT), "platypus"], capture_output=True, text=True, env=env)
        self.assertEqual(done.returncode, 1)


class CacheTest(VaultCase):
    def files(self):
        return {"Research/T/A.md": note("A", "Quokka text.\n"), "Research/T/B.md": note("B", "Wombat text.\n")}

    def cache(self, root):
        return root / common.CACHE_DIR / "search-index.json"

    def test_search_writes_only_the_cache_and_a_second_run_changes_nothing(self):
        root = self.vault(self.files())
        before = snapshot(root)
        first = run(root, "quokka", "--json")
        self.assertTrue(self.cache(root).is_file())
        self.assertEqual(snapshot(root), before)
        stamp = (self.cache(root).stat().st_mtime_ns, self.cache(root).read_bytes())
        self.assertEqual(run(root, "quokka", "--json"), first)
        self.assertEqual((self.cache(root).stat().st_mtime_ns, self.cache(root).read_bytes()), stamp)
        self.assertEqual(snapshot(root), before)

    def test_cache_is_invalidated_by_edits_additions_and_deletions(self):
        root = self.vault(self.files())
        self.assertEqual(paths(root, "quokka"), ["Research/T/A.md"])
        (root / "Research/T/A.md").write_text(note("A", "Numbat text, rewritten at length.\n"), encoding="utf-8")
        self.assertEqual(paths(root, "quokka"), [])
        self.assertEqual(paths(root, "numbat"), ["Research/T/A.md"])
        (root / "Research/T/C.md").write_text(note("C", "Quokka again.\n"), encoding="utf-8")
        self.assertEqual(paths(root, "quokka"), ["Research/T/C.md"])
        (root / "Research/T/C.md").unlink()
        self.assertEqual(paths(root, "quokka"), [])
        self.assertEqual(paths(root, "wombat"), ["Research/T/B.md"])

    def test_same_size_edit_is_detected_through_the_modification_time(self):
        root = self.vault(self.files())
        target = root / "Research/T/A.md"
        self.assertEqual(paths(root, "quokka"), ["Research/T/A.md"])
        stat = target.stat()
        target.write_text(target.read_text(encoding="utf-8").replace("Quokka", "Numbat"), encoding="utf-8")
        self.assertEqual(target.stat().st_size, stat.st_size)
        os.utime(target, ns=(stat.st_atime_ns, stat.st_mtime_ns + 2_000_000_000))
        self.assertEqual(paths(root, "numbat"), ["Research/T/A.md"])
        self.assertEqual(paths(root, "quokka"), [])

    def test_corrupt_or_outdated_cache_is_rebuilt(self):
        root = self.vault(self.files())
        expected = paths(root, "quokka")
        good = self.cache(root).read_bytes()
        other_code = [[name, mtime - 1, size] for name, mtime, size in json.loads(good)["code"]]
        self.assertEqual([entry[0] for entry in other_code], ["search.py", "common.py"])
        for junk in (b"{not json", b"[]", json.dumps({"version": -1, "docs": {}}).encode(),
                     json.dumps({**json.loads(good), "code": other_code}).encode(),
                     json.dumps({**json.loads(good), "docs": {"Research/T/A.md": {"sig": 1}}}).encode()):
            self.cache(root).write_bytes(junk)
            self.assertEqual(paths(root, "quokka"), expected, junk[:20])
            self.assertEqual(self.cache(root).read_bytes(), good)


if __name__ == "__main__":
    unittest.main()
