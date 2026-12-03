import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

import cards
import common
from helpers import make_vault, note

SCRIPT = Path(cards.__file__).resolve()

SINGLE, SINGLE_REVERSED, MULTI, MULTI_REVERSED, CLOZE = "single", "single-reversed", "multi", "multi-reversed", "cloze"


def _has_inline_marker(text, marker):
    idx = text.find(marker)
    if idx == -1:
        return False
    before = text[:idx].count(chr(96))
    after = text[idx + len(marker):].count(chr(96))
    return not (before % 2 == 1 and after % 2 == 1)


def plugin_parse(text):
    """Line-for-line port of parse() in the Spaced Repetition plugin (src/parser.ts, v1.15)
    with its default options: "::" and ":::" inline separators, "?" and "??" multi-line
    separators, no end-of-card marker, highlights as clozes. Returns (type, text) pairs."""
    found = []
    card_text, card_type = "", None
    lines = text.replace("\r\n", "\n").split("\n")
    i = 0
    while i < len(lines):
        current, trimmed = lines[i], lines[i].strip()
        if current.startswith("<!--") and not current.startswith("<!--SR:"):
            while i + 1 < len(lines) and "-->" not in current:  # upstream never re-reads the line
                i += 1
            i += 2
            continue
        if trimmed == "":
            if card_type is not None:
                found.append((card_type, card_text.rstrip()))
                card_type = None
            card_text = ""
            i += 1
            continue
        if card_text:
            card_text += "\n"
        card_text += current.rstrip()
        for marker, kind in ((":::", SINGLE_REVERSED), ("::", SINGLE)):
            if _has_inline_marker(current, marker):
                card_type = kind
                break
        if card_type in (SINGLE, SINGLE_REVERSED):
            card_text = current
            if i + 1 < len(lines) and lines[i + 1].startswith("<!--SR:"):
                card_text += "\n" + lines[i + 1]
                i += 1
            found.append((card_type, card_text))
            card_type, card_text = None, ""
        elif trimmed == "?":
            if len(card_text) > 1:
                card_type = MULTI
        elif trimmed == "??":
            if len(card_text) > 1:
                card_type = MULTI_REVERSED
        elif current.startswith(chr(96) * 3) or current.startswith("~~~"):
            close = re.match(r"`+|~+", current).group(0)
            while i + 1 < len(lines) and not lines[i + 1].startswith(close):
                i += 1
                card_text += "\n" + lines[i]
            card_text += "\n" + close
            i += 1
        elif card_type is None and re.search(r"==.+?==", current):
            card_type = CLOZE
        i += 1
    if card_type is not None and card_text:
        found.append((card_type, card_text.rstrip()))
    return found


def deck_cards(root, topic):
    """What the plugin would read from a deck file: its frontmatter is blanked out first."""
    text = (root / "Flashcards" / f"{topic}.md").read_text(encoding="utf-8")
    return plugin_parse(common.parse_frontmatter(text)[2])


def run(root, *argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = cards.main(["--root", str(root), *argv])
    return code, out.getvalue()


def snapshot(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


BAYES = """> [!theorem] Bayes' rule
> For events $A$ and $B$ with $P(B) > 0$:
>
> $$
> P(A \\mid B) = \\frac{P(B \\mid A)\\,P(A)}{P(B)}
> $$
>
> where $P(B) = \\sum_i P(B \\mid A_i)P(A_i)$.

^thm-bayes

Some prose between the callouts.

> [!definition] Prior
> The distribution $p(\\theta)$ held before seeing data.

^def-prior
"""

BAYES_THEOREM_CARD = """State the theorem: Bayes' rule (from [[Bayes]])
?
> For events $A$ and $B$ with $P(B) > 0$:
>
> $$
> P(A \\mid B) = \\frac{P(B \\mid A)\\,P(A)}{P(B)}
> $$
>
> where $P(B) = \\sum_i P(B \\mid A_i)P(A_i)$.
>
> [[Bayes#^thm-bayes]]"""

BAYES_DEFINITION_CARD = """Give the definition: Prior (from [[Bayes]])
?
> The distribution $p(\\theta)$ held before seeing data.
>
> [[Bayes#^def-prior]]"""


class BuildTest(unittest.TestCase):
    def vault(self, files):
        root = make_vault(files)
        self.addCleanup(shutil.rmtree, root)
        return root

    def test_build_writes_one_deck_per_topic_in_the_plugin_format(self):
        root = self.vault({
            "Research/Stats/_Index.md": note("Stats", tags=["type/index"]),
            "Research/Stats/Bayes.md": note("Bayes", BAYES),
            "Research/Causal Inference, Applied/Sub/DAG.md": note(
                "DAG", "> [!definition] Collider\n> A node with two incoming arrows.\n\n^def-collider\n"),
            "Research/Empty/Plain.md": note("Plain", "No callouts here.\n"),
        })
        notes_before = {k: v for k, v in snapshot(root).items() if k.startswith("Research/")}
        code, out = run(root, "build")
        self.assertEqual(code, 0)
        self.assertEqual(sorted(p.name for p in (root / "Flashcards").iterdir()),
                         ["Causal Inference, Applied.md", "Stats.md"])
        text = (root / "Flashcards/Stats.md").read_text(encoding="utf-8")
        fm = common.parse_frontmatter(text)[0]
        self.assertEqual(fm["title"], "Flashcards - Stats")
        self.assertEqual(fm["tags"], ["flashcards/stats", "source/generated"])
        self.assertIs(fm["generated"], True)
        self.assertEqual(deck_cards(root, "Stats"), [(MULTI, BAYES_THEOREM_CARD), (MULTI, BAYES_DEFINITION_CARD)])
        other = common.parse_frontmatter((root / "Flashcards/Causal Inference, Applied.md").read_text("utf-8"))[0]
        self.assertEqual(other["tags"][0], "flashcards/causal-inference-applied")
        self.assertEqual(deck_cards(root, "Causal Inference, Applied"), [
            (MULTI, "Give the definition: Collider (from [[DAG]])\n?\n> A node with two incoming arrows.\n>\n"
                    "> [[DAG#^def-collider]]")])
        self.assertTrue(out.startswith("3 cards in 2 decks"), out)
        self.assertIn("Flashcards/Stats.md", out)
        self.assertEqual({k: v for k, v in snapshot(root).items() if k.startswith("Research/")}, notes_before)

    def test_callouts_without_title_or_block_id_are_skipped_and_counted(self):
        root = self.vault({"Research/Stats/Mixed.md": note("Mixed", "\n".join([
            "> [!theorem] Kept", "> Statement.", "", "^thm-kept", "",
            "> [!theorem] No ID", "> Statement.", "",
            "> [!definition]", "> No title.", "", "^def-untitled", "",
            "> [!definition]", "> Neither.", "",
            "> [!note] Not a card", "> Text.", "", "^note-1", "",
            "> [!example] Also not a card", "> Text.", "", "^ex-1", ""]))})
        code, out = run(root, "build", "--json")
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(data["cards"], 1)
        self.assertEqual(data["skipped"], {"callouts": 3, "no_block_id": 2, "no_title": 2, "unsafe": 0, "empty": 0})
        self.assertEqual(data["decks"], [{"topic": "Stats", "path": "Flashcards/Stats.md", "cards": 1, "new": 1,
                                         "kept_schedules": 0, "dropped": 0, "dropped_scheduled": 0,
                                         "changed": True}])
        self.assertEqual([c[1].splitlines()[0] for c in deck_cards(root, "Stats")],
                         ["State the theorem: Kept (from [[Mixed]])"])
        code, out = run(root, "build")
        self.assertIn("3 callouts skipped (no block ID 2, no title 2", out)

    def test_content_that_ends_or_splits_a_plugin_card_cannot_cut_or_merge_cards(self):
        fence = chr(96) * 3
        tricky = "\n".join([
            "> [!theorem] Title with $x_i == y_i$ and ==highlight==",
            "> First paragraph.",
            ">",
            ">",
            "> ?",
            "> ??",
            "> A line with ==marked== text and " + chr(96) + "pkg::fn()" + chr(96) + " in code.",
            "> <!-- a comment -->",
            "> #flashcards/other tag-like line",
            "> $$",
            "> \\begin{aligned}",
            "> a &= b \\\\",
            "> c &= d",
            "> \\end{aligned}",
            "> $$",
            "> " + fence + "stan",
            "> real x;",
            ">",
            "> real y;",
            "> " + fence,
            "> > [!note] Nested",
            "> > Inner text.",
            ">",
            "> Last line.   ",
            "",
            "^thm-tricky",
            "",
            "> [!definition] Next one",
            "> Short body.",
            "",
            "^def-next",
            ""])
        root = self.vault({"Research/Stats/Tricky.md": note("Tricky", tricky)})
        code, _ = run(root, "build")
        self.assertEqual(code, 0)
        parsed = deck_cards(root, "Stats")
        self.assertEqual([kind for kind, _ in parsed], [MULTI, MULTI])
        first = parsed[0][1].split("\n")
        self.assertEqual(first[0], "State the theorem: Title with $x_i == y_i$ and ==highlight== (from [[Tricky]])")
        self.assertEqual(first[1], "?")
        self.assertEqual(first[2:], [
            "> First paragraph.", ">", ">", "> ?", "> ??",
            "> A line with ==marked== text and " + chr(96) + "pkg::fn()" + chr(96) + " in code.",
            "> <!-- a comment -->", "> #flashcards/other tag-like line",
            "> $$", "> \\begin{aligned}", "> a &= b \\\\", "> c &= d", "> \\end{aligned}", "> $$",
            "> " + fence + "stan", "> real x;", ">", "> real y;", "> " + fence,
            "> > [!note] Nested", "> > Inner text.", ">", "> Last line.",
            ">", "> [[Tricky#^thm-tricky]]"])
        self.assertEqual(parsed[1][1], "Give the definition: Next one (from [[Tricky]])\n?\n> Short body.\n>\n"
                                       "> [[Tricky#^def-next]]")

    def test_callouts_with_the_plugin_separator_outside_inline_code_are_skipped(self):
        fence = chr(96) * 3
        root = self.vault({"Research/Stats/Sep.md": note("Sep", "\n".join([
            "> [!definition] Grammar", "> A rule is written lhs ::= rhs.", "", "^def-grammar", "",
            "> [!definition] Title :: with separator", "> Body.", "", "^def-title", "",
            "> [!definition] Fenced", "> " + fence + "r", "> dplyr::mutate(x)", "> " + fence, "", "^def-fenced", "",
            "> [!definition] Fake schedule", "> <!--SR:!2026-01-01,3,250-->", "", "^def-fake", "",
            "> [!definition] Empty", "", "^def-empty", "",
            "> [!definition] Safe", "> Call " + chr(96) + "lme4::glmer" + chr(96) + " here.", "", "^def-safe", ""]))})
        code, out = run(root, "build", "--json")
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(data["cards"], 1)
        self.assertEqual(data["skipped"], {"callouts": 5, "no_block_id": 0, "no_title": 0, "unsafe": 4, "empty": 1})
        parsed = deck_cards(root, "Stats")
        self.assertEqual(len(parsed), 1)
        self.assertEqual(parsed[0][0], MULTI)
        self.assertTrue(parsed[0][1].endswith("> [[Sep#^def-safe]]"))

    def test_repeated_block_id_in_a_note_yields_one_card(self):
        root = self.vault({"Research/Stats/Dup.md": note("Dup", "\n".join([
            "> [!definition] First", "> One.", "", "^def-same", "",
            "> [!definition] Second", "> Two.", "", "^def-same", ""]))})
        code, out = run(root, "build", "--json")
        data = json.loads(out)
        self.assertEqual((code, data["cards"], data["skipped"]["callouts"], data["skipped"]["unsafe"]), (0, 1, 1, 1))
        self.assertEqual([c[1].split("\n")[0] for c in deck_cards(root, "Stats")],
                         ["Give the definition: First (from [[Dup]])"])

    def test_front_does_not_repeat_the_kind_word_from_the_callout_title(self):
        root = self.vault({"Research/Stats/Words.md": note("Words", "\n".join([
            "> [!definition] Definition: Collider (Sec 2)", "> A node.", "", "^def-collider", "",
            "> [!theorem] Theorem 3.1 - Identification", "> Holds.", "", "^thm-ident", "",
            "> [!theorem] Lemma: Not a theorem word", "> Holds.", "", "^thm-lemma", ""]))})
        run(root, "build")
        self.assertEqual([c[1].split("\n")[0] for c in deck_cards(root, "Stats")],
                         ["Give the definition: Collider (Sec 2) (from [[Words]])",
                          "State the theorem: Theorem 3.1 - Identification (from [[Words]])",
                          "State the theorem: Lemma: Not a theorem word (from [[Words]])"])

    def test_links_use_a_path_when_the_note_name_is_ambiguous(self):
        body = "> [!definition] Term\n> Meaning.\n\n^def-term\n"
        root = self.vault({"Research/A/Overview.md": note("A Overview", body),
                           "Research/B/Overview.md": note("B Overview", body)})
        run(root, "build")
        index = common.LinkIndex(root)
        for topic in ("A", "B"):
            card = deck_cards(root, topic)[0][1]
            self.assertEqual(card.split("\n")[0], f"Give the definition: Term (from [[Research/{topic}/Overview|Overview]])")
            self.assertEqual(card.split("\n")[-1], f"> [[Research/{topic}/Overview#^def-term]]")
            links = common.extract_wikilinks(card)
            self.assertEqual({index.resolve(l.target, f"Flashcards/{topic}.md") for l in links},
                             {f"Research/{topic}/Overview.md"})

    def test_dry_run_writes_nothing_and_reports_the_same_counts(self):
        root = self.vault({"Research/Stats/Bayes.md": note("Bayes", BAYES)})
        before = snapshot(root)
        code, out = run(root, "build", "--dry-run", "--json", "--anki", str(root / "anki.tsv"))
        self.assertEqual(code, 0)
        self.assertEqual(snapshot(root), before)
        data = json.loads(out)
        self.assertEqual((data["cards"], data["dry_run"], data["decks"][0]["cards"], data["decks"][0]["changed"]),
                         (2, True, 2, True))
        code, out = run(root, "build", "--dry-run")
        self.assertIn("dry run", out)
        self.assertTrue(out.startswith("2 cards in 1 deck"), out)
        self.assertEqual(snapshot(root), before)

    def test_topic_limits_the_build_and_unknown_topic_is_a_usage_error(self):
        body = "> [!definition] Term\n> Meaning.\n\n^def-term\n"
        root = self.vault({"Research/A/One.md": note("One", body), "Research/B/Two.md": note("Two", body)})
        code, out = run(root, "build", "--topic", "B", "--json")
        self.assertEqual(code, 0)
        self.assertEqual([p.name for p in (root / "Flashcards").iterdir()], ["B.md"])
        self.assertEqual([d["topic"] for d in json.loads(out)["decks"]], ["B"])
        before = snapshot(root)
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code, _ = run(root, "build", "--topic", "Nope")
        self.assertEqual(code, 2)
        self.assertIn("Nope", err.getvalue())
        self.assertEqual(snapshot(root), before)


class RebuildTest(unittest.TestCase):
    NOTE = "\n".join([
        "> [!theorem] One", "> Old statement.", "", "^thm-one", "",
        "> [!theorem] Two", "> Second.", "", "^thm-two", "",
        "> [!theorem] Three", "> Third.", "", "^thm-three", "",
        "> [!theorem] Four", "> Fourth.", "", "^thm-four", "",
        "> [!theorem] Five", "> Fifth.", "", "^thm-five", ""])

    def setUp(self):
        self.root = make_vault({"Research/Stats/Thms.md": note("Thms", self.NOTE)})
        self.addCleanup(shutil.rmtree, self.root)
        self.deck = self.root / "Flashcards/Stats.md"
        self.assertEqual(run(self.root, "build")[0], 0)
        # What the plugin writes after reviews, in its three storage styles.
        text = self.deck.read_text(encoding="utf-8")
        text = text.replace("> [[Thms#^thm-one]]\n", "> [[Thms#^thm-one]]\n<!--SR:!2026-05-01,4,270-->\n")
        text = text.replace("> [[Thms#^thm-two]]\n", "> [[Thms#^thm-two]] <!--SR:!2026-06-01,10,250-->\n")
        text = text.replace("> [[Thms#^thm-three]]\n",
                            "> [[Thms#^thm-three]]\n> [!sr|card-metadata] \n> <!--SR:!2026-07-01,2,230-->\n")
        text = text.replace("> [[Thms#^thm-four]]\n", "> [[Thms#^thm-four]]\n<!--SR:!2026-08-01,30,290-->\n")
        self.assertEqual(text.count("<!--SR:"), 4)
        self.deck.write_text(text, encoding="utf-8")

    def test_rebuild_without_changes_keeps_the_deck_byte_identical(self):
        before = self.deck.read_bytes()
        code, out = run(self.root, "build", "--json")
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(self.deck.read_bytes(), before)
        self.assertEqual(data["decks"][0], {"topic": "Stats", "path": "Flashcards/Stats.md", "cards": 5, "new": 0,
                                           "kept_schedules": 4, "dropped": 0, "dropped_scheduled": 0,
                                           "changed": False})

    def test_rebuild_keeps_schedules_updates_text_and_drops_removed_cards(self):
        path = self.root / "Research/Stats/Thms.md"
        text = path.read_text(encoding="utf-8")
        text = text.replace("> Old statement.", "> New statement.\n>\n> $$\n> x = 1\n> $$")
        text = text.replace("> [!theorem] Four\n> Fourth.\n\n^thm-four\n\n", "")
        text += "\n> [!definition] Six\n> Sixth.\n\n^def-six\n"
        path.write_text(text, encoding="utf-8")
        code, out = run(self.root, "build", "--json")
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual(data["decks"][0], {"topic": "Stats", "path": "Flashcards/Stats.md", "cards": 5, "new": 1,
                                           "kept_schedules": 3, "dropped": 1, "dropped_scheduled": 1,
                                           "changed": True})
        self.assertEqual(deck_cards(self.root, "Stats"), [
            (MULTI, "State the theorem: One (from [[Thms]])\n?\n> New statement.\n>\n> $$\n> x = 1\n> $$\n>\n"
                    "> [[Thms#^thm-one]]\n<!--SR:!2026-05-01,4,270-->"),
            (MULTI, "State the theorem: Two (from [[Thms]])\n?\n> Second.\n>\n"
                    "> [[Thms#^thm-two]] <!--SR:!2026-06-01,10,250-->"),
            (MULTI, "State the theorem: Three (from [[Thms]])\n?\n> Third.\n>\n"
                    "> [[Thms#^thm-three]]\n> [!sr|card-metadata]\n> <!--SR:!2026-07-01,2,230-->"),
            (MULTI, "State the theorem: Five (from [[Thms]])\n?\n> Fifth.\n>\n> [[Thms#^thm-five]]"),
            (MULTI, "Give the definition: Six (from [[Thms]])\n?\n> Sixth.\n>\n> [[Thms#^def-six]]"),
        ])
        deck_text = self.deck.read_text(encoding="utf-8")
        self.assertIn("> [!sr|card-metadata] \n", deck_text)
        self.assertNotIn("thm-four", deck_text)
        self.assertNotIn("2026-08-01", deck_text)
        after = self.deck.read_bytes()
        code, out = run(self.root, "build", "--json")
        self.assertEqual(self.deck.read_bytes(), after)
        self.assertFalse(json.loads(out)["decks"][0]["changed"])

    def test_human_summary_reports_kept_and_dropped_schedules(self):
        path = self.root / "Research/Stats/Thms.md"
        path.write_text(path.read_text(encoding="utf-8").replace(
            "> [!theorem] Four\n> Fourth.\n\n^thm-four\n\n", ""), encoding="utf-8")
        code, out = run(self.root, "build", "--dry-run")
        self.assertEqual(code, 0)
        self.assertIn("3 schedules kept", out)
        self.assertIn("1 dropped (1 with a schedule)", out)

    def test_deck_is_emptied_when_every_callout_is_gone(self):
        (self.root / "Research/Stats/Thms.md").write_text(note("Thms", "Nothing left.\n"), encoding="utf-8")
        code, out = run(self.root, "build", "--json")
        data = json.loads(out)
        self.assertEqual(code, 0)
        self.assertEqual((data["cards"], data["decks"][0]["cards"], data["decks"][0]["dropped"],
                          data["decks"][0]["dropped_scheduled"]), (0, 0, 5, 4))
        self.assertEqual(deck_cards(self.root, "Stats"), [])
        self.assertTrue(self.deck.exists())


class AnkiTest(unittest.TestCase):
    def test_anki_file_has_one_tab_separated_line_per_card(self):
        dup = "> [!definition] Prior\n> Same name, a < b & c.\n\n^def-prior-2\n"
        root = make_vault({"Research/Stats/Bayes.md": note("Bayes", BAYES + "\n" + dup)})
        self.addCleanup(shutil.rmtree, root)
        target = root / "out" / "anki.tsv"
        code, out = run(root, "build", "--anki", str(target))
        self.assertEqual(code, 0)
        lines = target.read_text(encoding="utf-8").split("\n")
        self.assertEqual(lines[:4], ["#separator:tab", "#html:true", "#columns:Front\tBack\tDeck", "#deck column:3"])
        rows = [line.split("\t") for line in lines[4:] if line]
        self.assertEqual(lines[-1], "")
        self.assertEqual([len(r) for r in rows], [3, 3, 3])
        self.assertEqual(rows[0], [
            "State the theorem: Bayes' rule (from Bayes)",
            "For events \\(A\\) and \\(B\\) with \\(P(B) &gt; 0\\):<br><br>"
            "\\[<br>P(A \\mid B) = \\frac{P(B \\mid A)\\,P(A)}{P(B)}<br>\\]<br><br>"
            "where \\(P(B) = \\sum_i P(B \\mid A_i)P(A_i)\\).<br><br>Source: Bayes ^thm-bayes",
            "Stats"])
        self.assertEqual(rows[1][0], "Give the definition: Prior (from Bayes) [^def-prior]")
        self.assertEqual(rows[2][0], "Give the definition: Prior (from Bayes) [^def-prior-2]")
        self.assertIn("a &lt; b &amp; c.", rows[2][1])
        self.assertIn(str(target), out)


class ScriptTest(unittest.TestCase):
    def test_runs_as_a_file(self):
        root = make_vault({"Research/Stats/Bayes.md": note("Bayes", BAYES)})
        self.addCleanup(shutil.rmtree, root)
        done = subprocess.run([sys.executable, str(SCRIPT), "build", "--root", str(root), "--dry-run", "--json"],
                              capture_output=True, text=True, cwd=str(root))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(json.loads(done.stdout)["cards"], 2)
        self.assertFalse((root / "Flashcards").exists())


if __name__ == "__main__":
    unittest.main()
