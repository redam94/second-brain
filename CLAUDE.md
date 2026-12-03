# Second Brain

A research vault in Obsidian: notes distilled from papers and books on Bayesian statistics, causal inference, marketing measurement and machine learning. It has two jobs, in this order:

1. The owner looks things up in it and learns the material from it.
2. Agents answer questions from it.

Agents write most of the notes. This file is the schema they follow. `scripts/vault/common.py` holds the same constants in code, so change both together.

## Layout

| Path | Holds | Rule |
|---|---|---|
| `Research/<Topic>/...` | Knowledge notes, with an `_Index.md` in every folder | Source of truth |
| `Research/**/raw/` | Original sources (PDFs, clipped markdown) | Immutable: never edit or delete |
| `Synthesis/` | One note per concept several sources cover, `<Concept> - Synthesis.md`: what the sources jointly say | Written by `vault-synthesize`. States nothing the notes under `Research/` do not say |
| `Questions-and-Answers/` | Saved answers, `Q - <summary>.md` | Written by `vault-qa` |
| `Notes/` | The owner's own thinking; daily notes in `Notes/Daily/` | Agents write here only when asked. Not published |
| `Inbox/` | Captures nobody has processed yet | Processed by `vault-inbox`. Not published |
| `Clippings/` | Web clips, each with a `status` | Not published |
| `Flashcards/` | Spaced-repetition decks built from theorem and definition callouts | Generated: never hand-edit a card |
| `Templates/` | Obsidian templates | |
| `Dream/_Index.md` | Research-gap tracker kept by the weekly cleanup run | |
| `_Vault_Index.md` | Top-level routing index | |
| `_Log.md` | Append-only record of changes | Append with `registry.py log`; never rewrite |
| `_meta/` | Source registry, citation data, retrieval questions | Machine-written |
| `content/`, `public/` | Site build copies | Rebuilt by `scripts/sync-content.sh`: never edit |
| `quartz/`, `quartz.*.ts` | Site code, on the `website` branch only | |

Branches: `main` is the vault. `website` is the vault plus the Quartz site, and a push to it deploys.

## Note schema

Frontmatter for a note under `Research/`:

```yaml
---
title: "Note Title"                  # unique across the vault, as are aliases
tags:
  - source/ingested                  # source/own for the owner's notes, source/generated for generated ones
  - topic/<domain>
  - type/<role>                      # the note's role: see below
  - doc/<doc_type>                   # mirrors doc_type
source: "[[raw/Original File.pdf]]"  # keep the extension
source_location: "Sec. 3, pp. 4-7"
date_ingested: 2026-01-31
folder: "<Topic>/<Sub-topic>"
doc_type: paper
depends_on:                          # prerequisites: read these first
  - "[[Concept A]]"
used_by:                             # notes that build on this one
  - "[[Concept B]]"
aliases:
  - alternate name
status: ingested                     # optional: absent means ingested
last_reviewed: 2026-02-14            # optional: the owner's last review
---
```

- **`doc_type` is the kind of source**, never the note's role: `textbook`, `paper`, `tutorial`, `article`, `reference`, `concept-note` (no single raw source) or `synthesis` (written across several sources). Index notes carry no `doc_type`.
- **The role is the `type/*` tag**: `index`, `overview`, `concept`, `theorem`, `definition`, `example`, `proof`, `method`, `algorithm`, `application`, `tutorial`, `reference`, `synthesis`, `qa`, `note`, `learning-path`.
- **A synthesis note** (under `Synthesis/`) has no `source`. It carries `doc_type: synthesis`, the tag `type/synthesis`, `concept` (the vault's main note on the idea) and `sources` (the overview note of every source it draws on).
- **`depends_on` is authoritative and strict:** list only what a reader must know first. It drives the learning paths, the review queue and the prerequisites shown on the site. `used_by` must include every note that depends on this one and may also list looser downstream uses. An overview note never lists its own chapter notes in `depends_on`: that creates a cycle.

### Status

`status` says how far a note can be trusted. Each step has one owner.

| Status | Meaning | Set by |
|---|---|---|
| `ingested` (default) | Written by an agent, not yet checked | ingest |
| `grounded` | Every number and quotation was found in the raw source | `ground.py --mark` |
| `reviewed` | The owner has read it and accepts it; sets `last_reviewed` | `review.py mark` |
| `evergreen` | The owner maintains it as settled knowledge | the owner |
| `disputed` | Another note or source contradicts it; needs `disputed_by` | ingest triage |
| `superseded` | A newer note replaces it; needs `superseded_by` | ingest triage |

Never lower a `reviewed` or `evergreen` note to an earlier step, and never clear `disputed` or `superseded` without the owner.

### Contradictions

When a new source disagrees with an existing note, do not overwrite either side:

1. Set `status: disputed` and `disputed_by: ["[[Other Note]]"]` on both notes.
2. Add a `> [!warning] Disputed` callout to each, stating both claims and where each source makes its claim.
3. When a newer source simply replaces an older result, use `supersedes` on the new note and `status: superseded` with `superseded_by` on the old one.

### Body

Use the template in `.claude/skills/vault-ingest/SKILL.md`: a `> [!summary]` callout, then Overview, Main Content, Examples, Connections, See Also. Each source gets a full note set (an Overview with a section-to-note map, then setup, methods, one note per major result, tables, discussion), never one summary note per paper.

- Every `> [!theorem]` and `> [!definition]` callout gets a block ID on its own line after the callout, with a blank line between. A block ID on the callout title line or on a heading renders as text on the site.
- Display math sits on its own fence lines (`$$` alone on a line, also inside callouts as `> $$`). A mid-line `$$...$$` is parsed as inline math.
- Keep currency outside math (`$\beta=$\$50`), and write `A_{\,:i}`, not `A_{:i}`.
- Notes written through Python or JSON strings can turn `\t`, `\a`, `\b`, `\f` into control characters (`\times` becomes a tab plus `imes`). `lint.py` catches this.

### Generated blocks

Scripts own any text between `<!-- vault:NAME:start -->` and `<!-- vault:NAME:end -->`. Do not edit inside the markers; rerun the script. Everything outside them belongs to the note's author.

## Tools

All tools live in `scripts/vault/`, take `--root` and `--json` (after the subcommand, where a tool has subcommands), and accept `--dry-run` wherever they write. They exit 0 when clean, 1 when they found something, 2 on a usage error. They need PyYAML, and `pdftotext` for PDFs.

| Command | Use it to |
|---|---|
| `search.py "<question>" -k 20` | Find notes. Start every lookup here, not with grep over the tree |
| `registry.py check <file\|url\|doi\|arxiv-id\|title>` | Ask whether a source is already in the vault (exit 0 means yes) |
| `registry.py add ...`, `registry.py build` | Register a new source; rescan notes into the registry |
| `registry.py log <kind> "<title>" -d "<detail>"` | Append an entry to `_Log.md` |
| `resolve.py <arxiv-id\|doi> [--download DIR]` | Get a paper's metadata and PDF from its identifier |
| `lint.py [--changed] [--fix]` | Check links, frontmatter, math and status rules; `--fix` applies the safe repairs |
| `ground.py <note>... [--mark]` | Check a note's numbers and quotations against its raw source (worked examples are skipped) |
| `indexes.py check`, `indexes.py fix`, `indexes.py landing` | Keep every note listed in its folder index; rebuild the site landing table |
| `learning_paths.py build` | Rebuild each topic's `Learning Path.md` from `depends_on` |
| `citations.py fetch`, `citations.py apply` | Link paper overviews by who cites whom |
| `cards.py build` | Rebuild the flashcard decks |
| `review.py queue`, `review.py mark`, `review.py stats` | Pick what the owner should review next and record a review |
| `synthesis_candidates.py` | List concepts covered by three or more sources with no synthesis note |
| `retrieval_eval.py` | Measure search recall on the question set in `_meta/retrieval-eval/` |

Run the tests with `python3 -m pytest scripts/vault/tests -q`.

## Workflows

**Answering a question.** Run `search.py` with `-k 20`, open the top notes (a `Synthesis/` note first when one covers the concept: it gives the overall picture and links the sources), follow `depends_on` and the folder `_Index.md` for context, and cite the notes used. Search is lexical: on the benchmark in `_meta/retrieval-eval/` it puts the right note in the top 5 for 81% of questions and in the top 20 for 93% of paraphrased ones, so try a second phrasing in the field's own terms before saying the vault lacks something. Save answers worth keeping with `vault-qa`.

**Ingesting a source** (`vault-ingest` has the detail):

1. `registry.py check` first. If the source is registered, extend its note set; do not start a second one.
2. Triage each planned note against the vault with `search.py`: new, an update to an existing note, or a dispute with one.
3. Write the notes, then run `lint.py --changed --fix` and `ground.py` on them, and fix what they report.
4. `registry.py add`, `indexes.py fix`, `learning_paths.py build`, then `registry.py log ingest ...`.

**Parallel ingests.** One agent per source. Each writes only inside its own new subfolder and its topic's `raw/`. The coordinator alone edits shared files: parent `_Index.md` files, `_Vault_Index.md`, `Dream/_Index.md`, the registry, the log, and backlinks into existing notes.

**After any write to the vault.** `lint.py --changed` must report no errors before you commit.

## Rules

- Never edit `content/`, `public/` or anything under a `raw/` folder.
- Never delete an entry from an index; add to it.
- Titles and aliases are unique across the vault. A colliding alias makes links ambiguous.
- Use conventional commits with no AI attribution.
