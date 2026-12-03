---
name: vault-synthesize
description: "Trigger: synthesize X, what do my sources say about X overall, synthesis candidates. Write a '<Concept> - Synthesis' note that records where the vault's sources on one concept agree and disagree, with every claim linked to its note."
user-invocable: true
argument-hint: "[concept]"
---

# Vault Synthesize

Write one note that brings together what several sources in the vault say about one concept: what they jointly establish, where they agree, where they disagree, and what stays open.

Run every command from the vault root.

## Activation Contract

| The owner says | Do |
|---|---|
| "synthesis candidates" | Step 1 only |
| "synthesize X" | Steps 2-7 |
| "what do my sources say about X overall" | `python3 scripts/vault/search.py "<X>" --type synthesis`. The search also returns synthesis notes that only share words with X, so a result counts only when its title is `<X> - Synthesis` or it plainly covers X. When one exists, answer from it. Otherwise run Steps 2-7 and answer from the new note |

## Hard Rules

- No new facts. Every statement comes from a note in the vault and links that note. Nothing from general knowledge. When a raw source says something relevant that none of its notes record, report an ingest gap and leave it out.
- Copy figures exactly as the cited note gives them. `ground.py` cannot check a synthesis, because the note has no raw source of its own.
- Name it exactly: file `Synthesis/<Concept> - Synthesis.md`, title `<Concept> - Synthesis`, tag `type/synthesis`, `doc_type: synthesis`, where `<Concept>` is the concept note's title. `synthesis_candidates.py` recognises coverage by that title and tag, so any other name leaves the concept on the candidate list.
- One synthesis per concept. When one exists, extend it; do not write a second.
- Do not give the synthesis the bare concept name as an alias: it collides with the concept note, and a colliding alias makes links ambiguous.
- Link only into `Research/`, `Synthesis/` and `Questions-and-Answers/`. `Notes/` is not published, so a link into it is dead on the site.
- Never overwrite either side of a disagreement, and do not pick a winner unless a note in the vault does.
- Never edit `content/`, `public/` or anything under a `raw/` folder.

## Execution Steps

1. **List candidates.** `python3 scripts/vault/synthesis_candidates.py` (`-n N` lists more than 20, `--min-sources N` changes the threshold of 3). Warn the owner that the counts measure mentions: a source counts as soon as one of its notes links the concept, so the top of the list is basic concepts everything cites and the tail is noisy. A good candidate is treated in depth by at least three sources, meaning each defines, derives, tests or applies it as a main subject. Recommend a few of those and let the owner choose.

2. **Collect the notes for the concept.** `python3 scripts/vault/synthesis_candidates.py --json -n 1000` gives every source and note per candidate; take the entry whose `concept` matches, and raise `-n` when `total` is larger. When the concept is not there, it has fewer than three sources or is listed under `covered_concepts`. For a concept with too few listed sources, look for its notes with `python3 scripts/vault/search.py "<X>" -k 20` and a second phrasing in the field's own terms. A candidate with dozens of sources is too broad for one note: agree a narrower concept with the owner before reading.

3. **Read** every listed note in full, and the overview note of each note's source (`python3 scripts/vault/registry.py check "<source id>"` prints its `overview` path; the id is in the JSON). For each source record what it claims about the concept, under which assumptions and in which setting, and in which note. Separate the sources that treat the concept in depth from those that only mention it; mentions are not evidence. With fewer than three in-depth sources, stop and tell the owner.

4. **Write** `Synthesis/<Concept> - Synthesis.md` from `Templates/Synthesis.md`. All synthesis notes live in the top-level `Synthesis/` folder, whatever topic the concept belongs to, because the concepts worth synthesising cut across topics. Keep the template's headings.
   - Frontmatter: `title`; tags `source/ingested`, a `topic/<domain>` tag for every topic the concept spans, `type/synthesis`, `doc/synthesis`; `doc_type: synthesis`; `concept` (a link to the vault's main note on the idea); `sources` (the overview note of each in-depth source, or its main note when it has no overview); `date_ingested` (today); `depends_on`; `used_by: []`; `aliases` (one phrase that names this synthesis and collides with no other title or alias, plus "<Concept note title> synthesis" for each further concept note it covers, so `synthesis_candidates.py` counts that concept as covered). No `source` field.
   - `depends_on` lists the concept notes the synthesis draws on, as strict prerequisites. Overview notes belong in `sources`, not here.
   - `> [!summary]`: what the sources jointly establish, in two or three sentences.
   - `## The idea in brief`: the concept in plain terms and its central formula or definition, linking the vault's canonical statement by block instead of restating it. No theorem or definition callouts: they would become duplicate flashcards.
   - `## How the sources use it`: a table with one row per source: the source (its overview, linked), what it uses the concept for, and the note that carries its key result.
   - `## Where the sources agree`: each shared claim once, linked to every note that makes it. Link a theorem or definition by block, `[[Note#^block-id]]`.
   - `## Where they disagree or differ in emphasis`: for each disagreement, each side's claim with its note link and source location, and what differs between them (assumptions, data, estimand, definition) when the notes say so.
   - `## In practice`: what this means for applied work, taken from the notes (marketing measurement where the sources cover it).
   - `## Open questions`: what the sources leave unresolved or none addresses, written as questions, linked to the note that raises each.
   - `## Sources`: one line per source, `- [[<Source overview>]] — what it contributes`.
   - Follow the body rules of `CLAUDE.md` for math fences and block IDs.

5. **Apply the dispute rules when two notes contradict each other.** Two notes contradict when they assert incompatible things about the same claim under the same conditions. A difference in setting or assumptions is a disagreement to describe in Step 4, not a dispute.
   - First check each note against its raw source at its `source_location`. A note that misstates its source is a note error: fix the note, and there is no dispute.
   - For a real contradiction follow "Contradictions" in `CLAUDE.md`: on both notes set `status: disputed` and `disputed_by: ["[[Other Note]]"]`, and add a `> [!warning] Disputed` callout to each that states both claims and where each source makes its claim.
   - When a newer source simply replaces an older result: `supersedes` on the new note, `status: superseded` with `superseded_by` on the old one.
   - Tell the owner about every status you set. Only the owner clears `disputed` or `superseded`.

6. **Add backlinks.** Add the synthesis to `used_by` of every note in its `depends_on` (the two fields are inverses), and add one line to the concept note's `## See Also`: `- [[<Concept> - Synthesis]] — where the sources agree and disagree`. Change only those lines.

7. **Check, index and log.**

   ```bash
   python3 scripts/vault/lint.py "Synthesis/<Concept> - Synthesis.md"
   python3 scripts/vault/lint.py --changed
   python3 scripts/vault/indexes.py fix
   python3 scripts/vault/learning_paths.py build
   python3 scripts/vault/registry.py log synthesis "<Concept> - Synthesis" -d "sources: <N>" -d "disputes set: <notes, or none>"
   ```

   Both lint runs must report no errors; the second covers the notes edited in Steps 5 and 6. Then rerun `python3 scripts/vault/synthesis_candidates.py --json` and confirm the concept is under `covered_concepts`.

When running as one of several parallel agents, write only the synthesis file and report Steps 5-7 to the coordinator, who alone edits existing notes, indexes, learning paths and the log.

## Output Contract

Report: the path of the synthesis; the sources used in depth and the sources set aside as mentions; each disagreement in one line; every note whose status changed; ingest gaps found; and the result of each command in Step 7.
