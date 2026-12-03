---
name: vault-review
description: "Trigger: review session, quiz me, what should I review, mark as reviewed, how much have I reviewed. Run an owner review or quiz session over vault notes from review.py queue and the flashcard decks, then record the notes the owner accepts."
user-invocable: true
argument-hint: "[topic or note]"
---

# Vault Review

Help the owner learn the material and vouch for it. `reviewed` means the owner read the note and accepts it, so only the owner's word in this session can set it. The agent picks the order, quizzes, and fixes what the owner finds wrong.

Run every command from the vault root.

## Activation Contract

| The owner says | Do |
|---|---|
| "review session", "what should I review" | Steps 1-5, one note at a time, until the owner stops |
| "quiz me" (on a topic or a note) | Steps 1-3; continue to 4-5 only when the owner raises a problem or accepts the note |
| "mark X as reviewed" | Step 5 for the named notes only |
| "how much have I reviewed", "open disputes" | Step 6 |

## Hard Rules

- Never run `review.py mark` on a note the owner has not confirmed in this session. A correct quiz answer is not acceptance, acceptance of one note says nothing about the next, and several notes are marked together only when the owner named each one.
- Set `evergreen` only when the owner says evergreen or says the note is settled knowledge they will maintain. Otherwise set `reviewed`.
- Never clear or work around `disputed` or `superseded`. `review.py mark` refuses those notes; show the owner both claims and leave the status until they decide.
- Never edit a file in `Flashcards/`. Decks are generated, and the comment under each card holds the owner's schedule. Change the callout in the note and rebuild.
- Ask one question at a time and wait for the owner's answer before showing the callout.

## Execution Steps

1. **Pick.** `python3 scripts/vault/review.py queue` (add `--topic "<Topic folder>"` to stay in one topic, `-n N` to list more than 10). The queue lists never-reviewed notes first and holds a note back until its unreviewed prerequisites in the same topic were offered, so take the notes in the order given. When the owner names a note instead, review that note and name any note in its `depends_on` that is not yet reviewed.

2. **Present** the note: its path, its `> [!summary]` callout, and its key results in a few lines (the titles of its theorem and definition callouts and the main findings). Do not paste the whole note.

3. **Quiz.**
   - From the note: for each `> [!theorem]` and `> [!definition]` callout, state its title and ask for the statement or the definition. After the owner answers, show the callout and say what matched and what was missing (conditions, assumptions, notation).
   - From the deck: when `Flashcards/<Topic folder>.md` exists, use it for a quiz across a whole topic. A card is a front line (`State the theorem: <title> (from [[Note]])` or `Give the definition: ...`), a line holding only `?`, then the back as a block quote ending in `> [[Note#^block-id]]`. Ask the front, wait, then show the back.
   - Then ask whether anything in the note looks wrong or unclear.

4. **Correct.**
   - The owner doubts a claim: read the raw file named in the note's `source` at its `source_location`. For numbers and quotations, `python3 scripts/vault/ground.py "<note path>"` lists the ones it cannot find in the source. A miss means "verify this figure against the source", not "wrong"; worked examples compute their own numbers and are skipped.
   - A real error is a place where the note misstates its source, or where the mathematics or notation is wrong or does not render. Fix only the wrong lines and leave `status` and every other field alone. Then run `python3 scripts/vault/lint.py "<note path>"` and fix what it reports until it shows no errors.
   - A theorem or definition callout with no title or no block ID produces no card. Add what is missing. A new block ID goes on its own line after the callout, with one blank line between; never on the callout title line.
   - After changing any theorem or definition callout, run `python3 scripts/vault/cards.py build --topic "<Topic folder>"` so the card matches the note. The rebuild keeps the owner's schedule.
   - Record every fix: `python3 scripts/vault/registry.py log repair "<Note title>" -d "<what changed and why>"`.
   - The owner disagrees with the source itself: the note still reports its source, so do not rewrite it. Offer to record the owner's view in `Notes/` from `Templates/Own Note.md`, and write it only when they say yes.
   - The owner asks something the note does not answer: `python3 scripts/vault/search.py "<question>" -k 20`, answer from the notes found and cite them.

5. **Mark**, only after the owner says they accept the note:
   - `python3 scripts/vault/review.py mark "<note path>"` sets `status: reviewed` and `last_reviewed`.
   - `python3 scripts/vault/review.py mark "<note path>" --status evergreen` when the owner says so.
   - The command appends the `review` log entry itself; do not log the review again. Exit 1 means it refused and changed nothing: report the reason it prints.
   - When the owner does not accept the note, leave its status and say what is still open.

6. **Report progress.** `python3 scripts/vault/review.py stats` prints the count of notes by status for each topic and the open disputes. Give the totals, the topics the owner asked about, and each open dispute with the two notes involved.

## Flashcard Decks

- The decks in `Flashcards/` are read by the Obsidian Spaced Repetition community plugin (`st3v3nmw/obsidian-spaced-repetition`). The owner installs it from Obsidian's community plugins; an agent cannot. Daily spaced repetition happens there, and a quiz in this conversation does not change the plugin's schedule.
- `python3 scripts/vault/cards.py build` rebuilds every deck and reports how many callouts it skipped. Run it when a deck is missing or after callouts changed.
- A callout yields a card only when it has both a title and a block ID. A callout holding a line with `::` is skipped, because the plugin would read that line as a card of its own.
- `Flashcards/` is not published to the site.

## Output Contract

End the session with:

- the notes presented, in order;
- the notes marked, each with the status set;
- each fix: note, what changed, the lint result;
- the notes the owner did not accept, and why;
- open disputes, and the next notes in the queue.
