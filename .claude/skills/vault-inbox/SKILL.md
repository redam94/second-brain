---
name: vault-inbox
description: "Trigger: process my inbox, triage clippings, what is in my inbox. Route each Inbox/ capture and each clipping with status inbox to an ingest, the owner's Notes/, a saved answer or the archive, then record where it went."
user-invocable: true
argument-hint: "[file or folder]"
---

# Vault Inbox

Empty the capture folders: decide what each capture is, send it to the right place, and record where it went.

Run every command from the vault root.

## Activation Contract

Use on "process my inbox", "triage clippings", or a question about what is waiting. The batch is:

- every file in `Inbox/` except `_Index.md`, of any file type, whose `status` is not `archived`;
- every file in `Clippings/` except `_Index.md` with `status: inbox` or with no `status`. `python3 scripts/vault/lint.py --rule clipping-status Clippings Inbox` lists captures whose status is missing or invalid.

## Hard Rules

- Remove a file from `Inbox/` only after its content is safely in its new place and you have checked that (Step 4). A capture exists nowhere else.
- Never move, delete or rewrite a clipping. Only its `status` and `processed_into` fields change.
- Ask the owner at most once per batch, never once per item.
- Never ingest a source the registry already knows: that creates a second note set under another title.
- The owner's own words go into `Notes/` unchanged. Do not rewrite, summarise or correct them.
- When an item fails part-way, leave it in place with `status: inbox` and report it.
- Never edit `content/`, `public/` or anything under a `raw/` folder. `Inbox/`, `Clippings/` and `Notes/` are not published.

## Decision Gates

The intent the owner stated in the file decides: the "Why I saved this:" line of a capture, or any instruction in the body. Classify the rest by content.

| The capture is | Signals | Route |
|---|---|---|
| A source to ingest | A PDF or other document; a `source` or `source_url` link; a DOI or arXiv id; a clipped article or tutorial | Registry check, then the `vault-ingest` skill (Step 3a) |
| The owner's own thinking | First-person prose, an idea, a reaction, a comparison, a plan; no external source | A note in `Notes/` (Step 3b) |
| A question | The capture asks something the vault may answer | The `vault-qa` skill (Step 3c) |
| Nothing | Duplicate, dead link, no longer wanted | `status: archived` (Step 3d) |

## Execution Steps

1. **List** the batch. Read each item: its frontmatter (`status`, `source` or `source_url`), the "Why I saved this:" line, and the body.

2. **Classify** each item with the table. When every item states its intent, go on without asking. Otherwise show the whole batch as one table (item, proposed route, reason), ask once for corrections, and wait.

3. **Route** each item.

   a. *Source.* Run `python3 scripts/vault/registry.py check "<query>"` with the file path, URL, DOI or arXiv id, and again with the title, because the same source can arrive under a different title.
      - Exit 0, registered: do not ingest it. Its destination is the notes the registry lists for that source. Extend that note set only when the capture adds material those notes lack.
      - Exit 1 with a "possible" title match: open the matched record and its notes and compare before deciding.
      - Exit 1 with no match: run the `vault-ingest` skill on the item, starting at its registry check. That skill copies the raw file, writes the full note set, registers the source and logs the ingest.
      - A paper that sits only behind a bot check (PMC, Europe PMC, old BMJ PDFs): look for an arXiv, NBER, JSS or author copy; when none exists, leave the item `status: inbox` and ask the owner to download it.
      - Several sources in one batch: follow the parallel-ingest rule of `vault-ingest`. This skill's agent is the coordinator and alone edits clipping fields, `Inbox/`, `Notes/_Index.md` and the log.

   b. *Own thinking.* Create `Notes/<Title>.md` with the frontmatter of `Templates/Own Note.md`: `title`, tags `source/own` and `type/note`, `date_created` (the capture's date), `aliases: []`. The title must not equal any existing title or alias in the vault. The body is the owner's text, unchanged. Add one line linking the new note to `Notes/_Index.md`; `indexes.py` does not maintain that index.

   c. *Question.* Run the `vault-qa` skill with the question. It saves `Questions-and-Answers/Q - <summary>.md` and logs the answer.

   d. *Nothing.* Set `status: archived`.

4. **Record** where each item went.
   - Clipping, routed by a, b or c: set `status: processed` and `processed_into` to a list of quoted wikilinks to the notes written from it (for an ingest, the overview note first), for example `- "[[Synthetic Control]]"`. A clipping whose source was already registered links the existing notes.
   - Clipping, archived: `status: archived`, no `processed_into`.
   - `Inbox/` file, routed by a, b or c: check the destination first, then delete the file from `Inbox/`.
     - Source: `python3 scripts/vault/registry.py check "<Inbox file>"` exits 0 (the raw copy has the same hash), or for a link capture the check on its URL exits 0.
     - Own thinking: the note in `Notes/` exists and holds the full text.
     - Question: the `Q - ...` note exists.
   - `Inbox/` file, archived: delete it only when the owner said to discard it. Otherwise set `status: archived` and leave it; later runs skip it.

5. **Lint.** `python3 scripts/vault/lint.py --changed` must report no errors. Fix what it reports in the files this run wrote or edited.

6. **Log** the batch once, with one detail line per item:

   ```bash
   python3 scripts/vault/registry.py log capture "Inbox processed: <N> items" \
     -d "<item> -> ingested: <overview note>" \
     -d "<item> -> note: Notes/<Title>" \
     -d "<item> -> archived"
   ```

   `vault-ingest` and `vault-qa` write their own `ingest` and `qa` entries; this entry records only the routing.

## Output Contract

Report one row per item: item, route, destination (note links or "archived"), final status. Then list the items left in `Inbox/` or still `status: inbox` with the reason, anything waiting on the owner (a paper to download, a discard to confirm), and the lint result.
