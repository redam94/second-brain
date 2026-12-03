---
name: vault-repair
description: "Repair and enrich the vault's existing notes. Detection comes from lint.py, registry.py stats and ground.py; the mechanical fixes come from lint.py --fix and indexes.py fix; this skill adds the judgment work the tools cannot do: resolving broken links, filling missing frontmatter, verifying ungrounded figures, deepening shallow notes, writing notes for orphaned raw files, and upgrading indexes to the routing format. Use whenever the user wants to fix, repair, clean up, enrich or improve existing vault notes, mentions broken links, missing metadata, lint errors, shallow notes, orphaned raw files, ungrounded numbers or inconsistent tags, or wants old notes brought up to the current vault-ingest standard."
---

# Vault Repair Skill

Brings existing notes up to the standard `vault-ingest` produces. The tools in `scripts/vault/` find the problems and apply every mechanical fix. This skill is the order to run them in and the judgment work they leave: do not detect or repair by hand anything a tool covers.

`CLAUDE.md` at the repository root is the schema. Read it first. Run every tool from the vault root as `python3 scripts/vault/<tool>.py`; exit 0 means clean, 1 means findings, 2 means a usage error; `--dry-run` previews any command that writes.

## Skill Dependencies

| Skill | When to use |
|-------|-------------|
| **vault-ingest** | The target standard: note-set recipes, frontmatter (Step 6C), body template, math and block-ID rules (Step 6D), index format (Step 7) |
| **obsidian-markdown** | Note formatting: wikilinks, embeds, callouts, frontmatter |
| **obsidian-bases** | Creating a missing `.base` view |

## The Repair Pipeline

1. **Audit** with the tools (read-only)
2. **Apply the mechanical fixes** with the tools
3. **Resolve what lint could not fix** (judgment)
4. **Ground** the notes and resolve each miss (judgment)
5. **Deepen shallow notes** (judgment)
6. **Write notes for orphaned raw files** (judgment)
7. **Upgrade indexes** to the routing format (judgment)
8. **Close and report**

When the user names a folder or a kind of problem, pass that folder to the tools and run only the matching steps.

---

## Step 1: Audit

Nothing is modified in this step.

### 1a. Lint

```bash
python3 scripts/vault/lint.py --json
```

Add a path (`python3 scripts/vault/lint.py "Research/<Topic>" --json`) to audit one folder. The output has:
- `summary`: `errors`, `warnings`, `fixable`, `fixable_when_named`, and `by_rule` (counts per rule and severity)
- `findings`: one object per finding with `rule`, `severity`, `path`, `line`, `message`, `suggestion` and `fixable`

The rules cover frontmatter (`frontmatter-parse`, `frontmatter-required`, `doc-type`, `doc-tag`, `status`), links (`broken-link`, `ambiguous-link`, `index-link`, `dependency-inverse`), rendering (`math`, `block-id`), naming (`duplicate-title`, `duplicate-alias`), coverage (`orphan`, `unindexed`) and captures (`clipping-status`).

### 1b. Orphaned raw files

```bash
python3 scripts/vault/registry.py stats
```

"sources with no notes" lists the raw files no note cites: these are the orphaned raws for Step 6. "sources with no identifier" lists sources without a DOI, arXiv id or URL.

### 1c. Shallow sources

No tool measures depth. Read `_meta/sources.jsonl` (one JSON record per source, with `raw`, `overview` and `notes`; read it, never edit it) and flag a source as shallow when:
- it has one or two notes, or fewer than full capture calls for (about 3-4 notes for a source of 10 pages or fewer, 6-9 for 25 pages or more), or
- it has no overview note, or its overview has no Source Map, or
- its notes are thin (under about 40 lines of content each).

### 1d. Index format

`lint.py` and `indexes.py` check that an index links its notes, not how useful it is. Flag each `_Index.md` that lacks a `> [!abstract] Routing Summary` with conditional routing lines, a Concept Map table, or CONTAINS / COVERS annotations.

### 1e. Present the audit

```
Vault Repair Audit
==================

Lint:               N errors, N warnings (N fixed by --fix, N by the dependency-inverse fix)
  by rule:          <rule>: N, ...
Left for judgment:  N broken links, N missing frontmatter fields, N duplicate titles or aliases, ...

Content depth:
  - N sources fully captured
  - N shallow sources (need deepening)
  - N orphaned raw files (need notes)

Indexes:
  - N indexes without a routing summary or concept map

Estimated work: ~N notes to modify, ~N notes to create
```

Then proceed with the repairs unless the user asked for the audit only.

---

## Step 2: Apply the Mechanical Fixes

Preview, then apply:

```bash
python3 scripts/vault/lint.py --fix --dry-run
python3 scripts/vault/lint.py --fix
```

`--fix` repairs these rules surgically and prints each change:

| Rule | What `--fix` does |
|------|-------------------|
| `doc-type` | Replaces a note role that leaked into `doc_type` (`concept`, `overview`, `theorem`, ...) with the source kind; removes `doc_type` from index notes |
| `doc-tag` | Makes the `doc/*` tag mirror `doc_type` |
| `status` | Maps the legacy `complete` to `ingested` |
| `math` | Moves `$$` fences onto their own lines where that is safe, in callouts and blockquotes too |
| `index-link` | Rewrites a partial-path `_Index` link to the full path |

Then make `depends_on` and `used_by` inverses. This fix runs only when named:

```bash
python3 scripts/vault/lint.py --rule dependency-inverse --fix
```

It adds each note to the `used_by` of every note it depends on. `depends_on` is authoritative and is never edited; `used_by` may also hold looser downstream uses, so nothing is removed.

Then list every note in its folder index, which also gives each orphan an inbound link:

```bash
python3 scripts/vault/indexes.py fix
```

Add a path to either `lint.py` command to limit it to one folder.

---

## Step 3: Resolve What Lint Could Not Fix

Rerun `python3 scripts/vault/lint.py --json` and work through what remains. Read a note before editing it.

### Broken links (`broken-link`)

1. If the finding has a suggestion and it is the same concept, use it.
2. A raw link without its extension: add it (`[[raw/Smith 2020 - Title.pdf]]`).
3. The target was renamed: point the link at the new name.
4. No such note exists: if three or more notes link to the concept, write the note (`vault-ingest` Step 6); otherwise replace the link with plain text.

`ambiguous-link`: replace the link with the target's full vault path.

### Missing frontmatter (`frontmatter-required`)

**`doc_type`** is the kind of source, never the note's role. Choose it from the note's `source`:

| `doc_type` | The source is |
|------------|---------------|
| `textbook` | A book or book chapter |
| `paper` | A research paper, preprint or report |
| `tutorial` | A step-by-step guide or notebook with code |
| `article` | A blog post, essay or news piece |
| `reference` | API documentation, a specification, a standard or guidance document |
| `concept-note` | No single raw source |
| `synthesis` | Several sources, written as a `<Concept> - Synthesis` note |

Index notes carry no `doc_type`. The note's role goes in its `type/*` tag: `index`, `overview`, `concept`, `theorem`, `definition`, `example`, `proof`, `method`, `application`, `reference`, `synthesis`, `qa`, `note`, `learning-path`. Map any other `type/` tag to the nearest of these (for example `type/book-overview` to `type/overview`) and keep `method/<tool>` tags.

**`source_location`** should let a reader jump to the right pages:
1. If the note mentions pages, chapters or sections, use those.
2. If it names a chapter but no pages, read the source's table of contents (first 5-10 pages) for the page range.
3. Formats, best first: `"Ch. 5, Sec. 5.2, pp. 117-125"`, `"Ch. 2, pp. 31-52"`, `"pp. 45-67"`, and `"Sec. 3-4"` only when page numbers cannot be determined.

**`depends_on`** holds strict prerequisites only. Add an entry where the note's text shows a real prerequisite ("building on", "requires", "using the result from [[B]]"), not for every mention; a See Also link is not a dependency. An overview must not depend on its own chapter notes: that creates a cycle in the learning path. Write an empty list (`depends_on: []`) when a note has none. Do not edit `used_by` to match: rerun the `dependency-inverse` fix from Step 2.

**`source`**, `date_ingested`, `aliases`, `title`, `tags`: fill from the note's folder, its sibling notes and the registry record of its source. `source` keeps the file extension.

### Duplicate titles and aliases (`duplicate-title`, `duplicate-alias`)

- An alias that equals another note's title or alias: remove it from the note it fits less well, or make it more specific.
- Two notes with one title and different content: make the source-specific one distinct with its `<FirstAuthor> <Year> - ` prefix, then rerun lint to find links that used the old title.
- Two notes that are the same source ingested twice: do not delete or merge either. Report the pair to the owner.

### Block IDs (`block-id`)

- Error, an ID on a callout title line or a heading: move it to its own line after the callout, with a blank line between.
- Warning, a theorem or definition callout without an ID: add one (`^thm-name`, `^def-name`) the same way. Flashcards are built only from callouts that have both a title and a block ID.

### Math (`math`) left after `--fix`

- Display math in the middle of a sentence: move the equation onto its own `$$` fence lines.
- A control character or a tab followed by `imes`: a LaTeX command was corrupted (`\times`, `\beta`, `\frac`, `\alpha`). Restore the command from context, checking the raw source when unsure.
- `\$` inside inline math: move the currency outside the math (`$\beta=$\$50`).
- An `_{:` subscript: write `A_{\,:i}`.

### Status (`status`)

- `disputed` without `disputed_by`, or `superseded` without `superseded_by`: find the counterpart (the note's `> [!warning] Disputed` callout usually names it) and complete both sides. If you cannot identify it, report the note.
- Never clear `disputed` or `superseded`, and never lower a `reviewed` or `evergreen` note: those belong to the owner.

### Orphans left after `indexes.py fix` (`orphan`, `unindexed`)

These sit in folders that have no `_Index.md`. Create the index in the routing format (Step 7).

### Captures (`clipping-status`)

Files in `Clippings/` and `Inbox/` belong to `vault-inbox`. Report these findings; do not process captures here.

---

## Step 4: Ground the Notes

```bash
python3 scripts/vault/ground.py "Research/<Topic>"
```

A folder argument checks every note in it; work one topic or sub-folder at a time. `ground.py` looks up each note's numbers and quotations in its raw source and skips worked examples (example callouts and the Examples section), whose numbers the note computes itself. A miss means "verify this figure against the source", not automatically "wrong". For each miss, open the raw file at the note's `source_location`:

| What you find | Do |
|---------------|----|
| The note's figure or quotation is wrong | Correct it from the source |
| The figure is right but written differently (rounded, another unit) | Write it as the source prints it |
| The note computed the figure itself | Move the computation into an `> [!example]` callout or the Examples section |
| The quoted text is a paraphrase | Make it verbatim or remove the quote marks |
| The figure comes from another source | Cite that source in the sentence and list the miss in the report |
| The raw file cannot be read (a scanned PDF) | List the source in the report |

Then mark the clean notes:

```bash
python3 scripts/vault/ground.py "Research/<Topic>" --mark
```

`--mark` sets `status: grounded` only on `ingested` notes with nothing missing and at least one fact checked. It never changes `reviewed`, `evergreen`, `disputed` or `superseded` notes. Tell the owner about every wrong figure you corrected in a `reviewed` or `evergreen` note.

---

## Step 5: Deepen Shallow Notes

For each source flagged in Step 1c:

### 5a. Find what is missing

1. Read the raw source (for PDFs, the Read tool with `pages`, using the three-pass strategy of `vault-ingest` Step 6A).
2. Read the existing notes written from it.
3. List the source's sections, appendices, tables and figures, and mark each one no note covers. Look in particular for:
   - **Theorems or definitions mentioned but not stated**: the note says "by Theorem X" without the statement
   - **Examples skipped**: the source has worked examples the notes do not cover
   - **Derivations abbreviated**: "it can be shown that" where the source shows the key steps
   - **Tables and figures not captured**: results the notes never report

### 5b. Enrich the notes

1. Add a missing theorem or definition in the standard callout, with its block ID on its own line:
   ```markdown
   > [!theorem] Theorem: Name (Source, Ch. X, Thm Y.Z)
   > Full formal statement with all conditions.

   ^thm-name
   ```
2. Add a missing example:
   ```markdown
   > [!example] Example: Description (Source, Ch. X, Ex. Y)
   > Setup, solution and interpretation.
   ```
3. If a note lacks the standard structure (summary callout, Overview, Main Content, Examples, Connections, See Also), restructure it and keep all existing content.

### 5c. Complete the note set

Where the source covers material no existing note holds, write new notes following `vault-ingest` Steps 4-6 in the source's existing folder. Give the source an Overview note with a Source Map (one row per section, pointing at the note that covers it) if it has none. The target is full capture: every section of the source has a home.

---

## Step 6: Write Notes for Orphaned Raw Files

For each source listed under "sources with no notes" in Step 1b:

1. **Decide whether it is a source.** A figure or supplementary file that belongs to another source, or a second copy of a source that already has notes, needs no note set: list it in the report and leave the file alone.
2. **Otherwise ingest it** with `vault-ingest`, starting at Step 1 (the raw file is already stored, and Step 0 will report it as registered with no notes): classify, plan the full note set, triage against the vault, write, index.
3. Orphaned markdown files are usually tutorials: keep the code blocks complete, put the theory in separate concept notes, and write a tutorial overview note.

Never move, rename or delete a file under `raw/`.

---

## Step 7: Upgrade Indexes

For each `_Index.md` flagged in Step 1d, add the routing content in the `vault-ingest` index format (its Step 7), keeping every existing entry:

```markdown
> [!abstract] Routing Summary
> This folder covers [DOMAIN]. Contains N notes spanning [CONCEPTS].
> - Need [concept X]? → [[Note A]]
> - Need [concept Y]? → [[Note B]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---------|------|------|-----------|------------|
| ... | ... | ... | ... | ... |

## Notes
- [[Note 1]] — CONTAINS: [specific theorems, definitions, examples]
```

- Build the routing summary from each note's `> [!summary]` callout and the concept map from the notes' `depends_on`.
- Never delete an entry from an index, and do not edit inside a `<!-- vault:unlisted:start -->` block: when you write a routing line for a note listed there, `indexes.py fix` removes it from the block on its next run.
- Add any folder or entry-point note created during the repair to the Topic Map in `_Vault_Index.md`.
- If a topic folder lacks its `.base` views (`Ingested Notes.base`, `Concept Dependencies.base`, `Theorems and Definitions.base`), create them with the **obsidian-bases** skill as described in `vault-ingest` Step 7e.

---

## Step 8: Close and Report

Run in order:

```bash
python3 scripts/vault/lint.py --changed --fix
python3 scripts/vault/indexes.py fix
python3 scripts/vault/registry.py build
python3 scripts/vault/learning_paths.py build
python3 scripts/vault/lint.py --changed
```

- `registry.py build` rescans notes into the registry, so sources that gained notes show them. Skip it when no note was created and no `source` field changed.
- `learning_paths.py build` rebuilds the reading order from `depends_on`. Skip it when no `depends_on` changed and no note was created.
- The last `lint.py --changed` must report no errors.

Then record the run:

```bash
python3 scripts/vault/registry.py log repair "<scope of the repair>" \
  -d "lint: <N> errors before, <N> after" \
  -d "<N> notes deepened, <N> notes created for <N> orphaned raw files" \
  -d "ground: <N> misses resolved, <N> left"
```

Report to the user:

```
Vault Repair Complete
=====================

Tool fixes:
  - lint.py --fix: N changes (by rule)
  - dependency-inverse: N used_by entries added
  - indexes.py fix: N entries listed

Judgment repairs:
  - N broken links resolved
  - N notes: frontmatter completed
  - N duplicate titles or aliases resolved

Grounding:
  - N notes marked grounded
  - N figures corrected (list them)
  - N misses left, with reasons

Content:
  - N shallow sources deepened (M theorems, K examples added)
  - N notes created from N orphaned raw files
  - N indexes upgraded to the routing format

Lint now: N errors, N warnings
Needs the owner: duplicate ingests, unresolved disputes, unreadable sources, misses left
Files modified: [list]
Files created: [list]
```

---

## General Rules

- **Tools first.** Never find or fix by hand what `lint.py`, `indexes.py`, `registry.py` or `ground.py` covers.
- **Read before modifying**, and preserve existing content: repairs add or restructure. Delete only what is clearly wrong, such as a broken link being replaced.
- **Never edit** `content/`, `public/`, anything under a `raw/` folder, `_meta/`, `Flashcards/`, `_Log.md` (append with `registry.py log`), or text between `<!-- vault:NAME:start -->` and `<!-- vault:NAME:end -->` markers.
- **Status belongs to its owner.** Do not set `reviewed` or `evergreen`, do not lower them, and do not clear `disputed` or `superseded`.
- **Titles and aliases stay unique.** Check with `python3 scripts/vault/search.py "<title>" -k 20` before adding either.
- **Respect the existing hierarchy.** Repair notes in place; do not reorganize folders.
- **Batch progress updates.** In a large vault, report every 10-15 notes, not per file.
- **The target state** of every repaired note is what `vault-ingest` would have produced, under the schema in `CLAUDE.md`.
