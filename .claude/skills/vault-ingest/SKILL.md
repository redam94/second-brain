---
name: vault-ingest
description: "Two modes for the research vault. (1) INGEST: turn a source (PDF, arXiv id, DOI, web URL, file or directory) into a full, grounded note set under Research/: registry check, triage against existing notes, raw file storage, interlinked notes, routing indexes, then the lint, grounding, registry and log tools. (2) QUERY: answer a question from the vault's notes with citations, without saving the answer. Use when the user wants to ingest, import, upload or add a paper, book, tutorial, article or folder of sources to the vault, gives an arXiv id or DOI to add, or asks what the vault says about a topic, even if they never say 'ingest'. To save an answer as a note use vault-qa; to fix existing notes use vault-repair."
---

# Vault Ingest Skill

The vault has two jobs, in this order: the owner looks things up in it and learns the material from it, and agents answer questions from it. Notes therefore have to be complete enough to learn from, correct against their source, and easy to find.

`CLAUDE.md` at the repository root is the schema (layout, frontmatter, status, contradictions, tool list). Read it before the first ingest of a session. If this skill and `CLAUDE.md` disagree, follow `CLAUDE.md` and say so in your report.

Two modes:
- **Ingest**: check the registry, triage against the vault, store the raw source, write a full note set, build the indexes, then close with the tools.
- **Query**: search the vault, read the notes, and answer with citations.

## Tools

Run every tool from the vault root as `python3 scripts/vault/<tool>.py`. Exit status 0 means clean or found, 1 means findings or not found, 2 means a usage or environment error. `--json` gives machine-readable output and `--dry-run` previews any command that writes. PDFs need `pdftotext`.

Each step below names the tool it uses. Copy flags from the commands shown or from `--help`; do not guess one.

## Skill Dependencies

| Skill | When to use |
|-------|-------------|
| **obsidian-markdown** | Note formatting: wikilinks, embeds, callouts, frontmatter. Where it differs from the math and block-ID rules in Step 6D, Step 6D wins |
| **defuddle** | Extract clean markdown from a web URL before storing it in `raw/` |
| **obsidian-bases** | The `.base` views of a new topic folder (Step 7e) |

## Rules That Hold Throughout

- **Full capture.** The owner's standing rule: "each source should be fully captured by the notes". Every source gets a note set, never one summary note (Step 4).
- **Never edit** `content/` or `public/` (site build copies), any file already under a `raw/` folder, a card in `Flashcards/`, or text between `<!-- vault:NAME:start -->` and `<!-- vault:NAME:end -->` (a script owns it). Never modify or move the user's original file: copy it.
- **Titles and aliases are unique across the vault.** A collision makes links ambiguous.
- **Never delete an entry from an index.** Add to it.
- **Published scope.** Only `Research/` and `Questions-and-Answers/` reach the site. Ingested notes go under `Research/`; write to `Notes/` only when the owner asks.
- **Status.** New notes carry no `status` (absent means `ingested`). Never write `reviewed` or `evergreen`, never lower a note that has one of them, and never clear `disputed` or `superseded`: those belong to the owner.

## Determining the Mode

If the request makes the mode clear ("add this paper" is ingest, "what do my notes say about X" is query), proceed. Otherwise ask:

```
What would you like to do?
  1. Ingest: add a source to the vault
  2. Query: ask a question of the vault
```

---

# Mode 1: Ingest

## Step 0: Check the Registry and Get the Source

Do this before reading the source in depth. The registry is what stops the same source being ingested twice under different titles.

### 0a. Check the registry

For every source, run:

```bash
python3 scripts/vault/registry.py check "<file path | URL | DOI | arXiv id | title>"
```

Check by identifier **and** by title: many registered sources have no stored identifier, so an identifier lookup alone can miss them.

| Result | Meaning | Do |
|--------|---------|----|
| Exit 0, `registered` | The source is in the vault. The output gives its raw file, overview note and note count | Do not start a second note set. Open the overview's Source Map, find the sections with no note, and plan notes only for those, in the same folder against the same raw file |
| Exit 0, but the record shows no overview and 0 notes | The raw file is stored but nobody has written it up | Write its note set against that raw file. Skip Step 3 and close with `registry.py build` (Step 8c) |
| Exit 1, a "possible" title match | A similar title is registered | Open that record's overview. If it is the same work (a preprint and its published version count as the same work), treat it as registered |
| Exit 1, `not registered` | New source | Continue |

### 0b. Resolve an identifier

When the user gives an arXiv id, an arXiv URL, a DOI or a doi.org URL:

```bash
python3 scripts/vault/resolve.py <arxiv-id|doi>
```

It prints the title, authors, year, venue, abstract, DOI, arXiv id and PDF URL. Run `registry.py check "<title>"` on the returned title, then download into the topic's raw folder (choose the topic with Step 2 first if it is not obvious):

```bash
python3 scripts/vault/resolve.py <arxiv-id|doi> --download "Research/<Topic>/raw"
```

The file is saved as `<FirstAuthor> <Year> - <Title>.pdf`. The command refuses (exit 1) when the identifier is already registered. Add `--dry-run` to see the file name without fetching.

### 0c. When a download fails

PMC, Europe PMC and old BMJ PDFs sit behind bot checks. Prefer an arXiv, NBER, JSS or author copy of the same paper. When the paper exists only behind a bot check, stop and ask the owner to download it. Do not write notes from an abstract or a secondary summary: a source is registered through its raw file, and `ground.py` checks the notes against that file.

### 0d. Other sources

- **Local file or directory**: validate the path. It is copied in Step 3.
- **Web page**: extract it with the **defuddle** skill, once the topic is chosen:
  ```bash
  defuddle parse <url> --md -o "Research/<Topic>/raw/<Sanitized Title>.md"
  ```

## Step 1: Classify the Source Type

The source type becomes `doc_type` on every note of the set and sets the extraction depth:

| `doc_type` | Signals | Processing approach |
|------------|---------|---------------------|
| `textbook` | PDF, 50+ pages, chapter structure, numbered theorems and definitions | Multi-pass deep extraction. One note per major concept, not per chapter. Every theorem, definition and worked example gets formal treatment |
| `paper` | PDF, 5-40 pages, abstract / methods / results / discussion | Section extraction that preserves the argument. Full formal statements of all results |
| `tutorial` | Markdown or web page, code blocks, step-by-step instructions | Keep code complete and the sequence intact. Link steps to concept notes |
| `reference` | API docs, specifications, standards, guidance documents | Lookup notes structured for quick retrieval |
| `article` | Blog post, essay, news piece | Key claims and their support, scaled to length |

Two more values exist for notes that have no single raw source: `concept-note` (a concept note written without one source) and `synthesis` (written across several sources by `vault-synthesize`). `doc_type` is always the kind of source, never the note's role.

## Step 2: Choose the Destination

Notes live at `Research/<Topic>/<Sub-topic>/<Source folder>/`. Raw files live at `Research/<Topic>/raw/`.

1. List the topic folders under `Research/` and run `python3 scripts/vault/search.py "<the source's subject>" -k 20` to see where related notes already sit.
2. Put the source in the topic and sub-topic where its closest neighbours are. Propose a new topic folder only when no existing topic fits, and ask the owner before creating it.
3. Give the source its own folder, `<FirstAuthor> <Year> - <Short Title>/`, unless it is a textbook that follows the layout in Step 4b.

## Step 3: Store the Raw File

1. Create `Research/<Topic>/raw/` if it does not exist.
2. Copy the source into it (`resolve.py --download` and defuddle have already done so for identifiers and URLs). Name a PDF `<FirstAuthor> <Year> - <Title>.pdf`, the pattern the rest of the vault uses and the one `registry.py build` reads title, authors and year from. For a directory, copy the whole subtree.
3. From here on the raw file is immutable.

## Step 4: Plan the Note Set

### 4a. Structural scan (Pass 1)

Read the table of contents, the section headings and the first two or three pages of each major section (Read tool, `pages: "1-10"`). List every section, appendix, table and figure. This list becomes the Source Map.

### 4b. Full capture

Plan a note set in which every section of the source has a home:

| Note | Holds |
|------|-------|
| `<Source> - Overview` | Research question, contribution, key result, and a **Source Map**: a table with one row per section or appendix of the source and the note that covers it |
| Setup / motivation | The problem, notation, and why earlier approaches fall short |
| Model / methods | The full formal specification with every assumption |
| One note per major result | The formal statement, its conditions, proof or proof sketch, interpretation |
| Empirical or simulation results | The tables and figures: data, design, estimates as printed |
| Discussion | Limitations, extensions, connections to other work |

Scale the set to the source: about 3-4 notes for a source of 10 pages or fewer, 6-9 for 25 pages or more, in between otherwise. A textbook produces 3-8 notes per chapter. One note per paper is too light.

Layout:

```
Research/<Topic>/
├── raw/                                  # sources, immutable
├── <Sub-topic>/
│   ├── <FirstAuthor> <Year> - <Short Title>/
│   │   ├── <FirstAuthor> <Year> - <Short Title> - Overview.md
│   │   ├── <FirstAuthor> <Year> - <Result or Section>.md
│   │   └── _Index.md
│   └── _Index.md
└── _Index.md
```

- **Textbooks** follow the book's own structure (Parts, Chapters, Sections) as sub-folders, with a `<Book Title> - Overview.md` at the topic level that maps the book's structure to the folders.
- Prefix source-specific notes with `<FirstAuthor> <Year> - ` so their titles stay unique across the vault.
- The index of every folder is named exactly `_Index.md`, never `<Author> - Index.md`.
- Folder names: short, descriptive, Title Case with spaces. Add a third level only when a sub-topic has five or more notes.

### 4c. Dependency mapping

For each planned note, decide what the reader must have read first. This becomes `depends_on` and drives the learning paths and the prerequisites shown on the site.

- `depends_on` lists strict prerequisites only and is authoritative. A "see also" relation is not a dependency.
- `used_by` lists every note that depends on this one and may also list looser downstream uses.
- The chapter notes of a set may depend on its overview. The overview must not list its own chapter notes in `depends_on`: that creates a cycle in the learning path. It lists only prerequisites outside its own set.

### 4d. Present the plan

Show the folder, the planned notes with the sections each covers, and the note count. Wait for the owner's approval unless the run was already approved (for example a batch whose coordinator holds the plan).

## Step 5: Triage Each Planned Note Against the Vault

Before writing, find out what the vault already says. For each planned note:

```bash
python3 scripts/vault/search.py "<the concept, in the field's own terms>" -k 20
```

Run a second phrasing before concluding the vault has nothing: the right note is in the top 5 for about three quarters of paraphrased questions and in the top 20 for about 93%. `--topic "<Topic>"` and `--type <role>` narrow the search. Open the top hits, read their summaries and the relevant sections, then classify the planned note:

| Class | When | What to do |
|-------|------|------------|
| **New** | No existing note covers the concept | Write the note |
| **Update** | An existing note covers the same concept and the source adds to it without disagreeing | Write the source-specific note (what this source states, derives or measures) and link to the existing note for the shared background instead of re-deriving it. Add a See Also line, and a `used_by` entry where the new note depends on it, to the existing note. Do not paste this source's figures into a note whose `source` is another file: `ground.py` checks each note against its own source |
| **Disputed** | The source contradicts a claim in an existing note: a different value for the same quantity, an opposite conclusion, or a result shown not to hold | Write the note and apply the contradiction rules below. Never overwrite either side |
| **Nothing new** | Existing notes already contain everything the planned note would say (typical for background sections) | Do not write a duplicate. Point that section's Source Map row at the existing note |

Also check each planned title and alias against the search results. If one is taken, change yours, not the existing note's.

### Contradictions

These are the rules of `CLAUDE.md`:

1. Set `status: disputed` and `disputed_by: ["[[Other Note]]"]` on **both** notes.
2. Add this callout to each, stating both claims and where each source makes its claim:

   ```markdown
   > [!warning] Disputed
   > This note states <claim A> (<Source A>, Sec. 3, p. 7). [[Other Note]] states <claim B>
   > (<Source B>, Table 2, p. 12). <One sentence on why they differ, if the sources say.>
   ```

3. When a newer source simply replaces an older result (an erratum, a new edition, a corrected estimate), use `supersedes: ["[[Old Note]]"]` on the new note and `status: superseded` with `superseded_by: ["[[New Note]]"]` on the old one.

Name every dispute and supersession in your report: only the owner clears them. `lint.py` reports a `disputed` note without `disputed_by`, a `superseded` note without `superseded_by`, a link among these that does not resolve, and a counterpart that lacks the reciprocal field.

## Step 6: Write the Notes

### 6A. Multi-Pass PDF Reading

A PDF cannot be captured in one read. Pass 1 was the structural scan in Step 4a.

**Pass 2: section-level deep extraction.** For each chapter or major section, read the full content in chunks of 10-20 pages (`pages: "45-65"`). From each chunk extract:
- **Definitions**: the full formal statement with all notation defined
- **Theorems, lemmas, corollaries**: the complete statement with all conditions and assumptions
- **Proofs**: key steps and logical structure (complete for short proofs, a sketch for long ones)
- **Examples**: full worked problems with setup, solution steps and interpretation
- **Figures and tables**: caption, what they show, the values that matter, page reference
- **Intuition and narrative**: the "why" behind the formalism: motivation, interpretation, connections

**Pass 3: cross-reference verification.** After all notes exist, re-scan the sections that reference other chapters or sections and confirm that:
- every theorem a later section relies on has its formal statement in a note
- every row of the Source Map points at a note that covers that section
- the `depends_on` chains are complete

Link resolution is checked by `lint.py` in Step 8, not by hand.

### 6B. Recipes by Source Type

#### Textbooks (`doc_type: textbook`)

One note per major concept, theorem or technique, not one per chapter. Every theorem, definition and example gets formal treatment in a callout:

```markdown
> [!definition] Definition: Exchangeability (BDA3, Ch. 5, Def. 5.1)
> A sequence of random variables $y_1, y_2, \ldots, y_n$ is **exchangeable** if
> the joint probability $p(y_1, \ldots, y_n)$ is invariant to permutation of the indices.
> Formally, for any permutation $\pi$:
> $$
> p(y_1, \ldots, y_n) = p(y_{\pi(1)}, \ldots, y_{\pi(n)})
> $$

^def-exchangeability

> [!theorem] Theorem: de Finetti's Theorem (BDA3, Ch. 5, Thm. 5.2)
> If $y_1, y_2, \ldots$ is an infinitely exchangeable sequence, then the joint
> distribution can be written as a mixture:
> $$
> p(y_1, \ldots, y_n) = \int \prod_{i=1}^{n} p(y_i \mid \theta) \, p(\theta) \, d\theta
> $$
> for some parameter $\theta$ and prior $p(\theta)$.
>
> **Significance:** Exchangeability implies the existence of a parameter and a prior,
> which justifies the Bayesian modeling approach.
>
> **Proof sketch:** Exchangeability implies the empirical distribution converges to a
> limiting distribution, which serves as $\theta$...

^thm-de-finetti

> [!example] Example: Beta-Binomial Conjugacy (BDA3, Ch. 2, Ex. 2.1)
> **Setup:** Observe $y$ successes in $n$ trials, with prior $\theta \sim \text{Beta}(\alpha, \beta)$.
>
> **Solution:**
> $$
> p(\theta \mid y) \propto \theta^y (1-\theta)^{n-y} \cdot \theta^{\alpha-1}(1-\theta)^{\beta-1} = \theta^{\alpha+y-1}(1-\theta)^{\beta+n-y-1}
> $$
>
> Therefore $\theta \mid y \sim \text{Beta}(\alpha + y, \beta + n - y)$.
>
> **Interpretation:** The posterior mean $\frac{\alpha+y}{\alpha+\beta+n}$ is a weighted average
> of the prior mean and the sample proportion, with weight set by $n$ relative to $\alpha+\beta$.
```

Every theorem referenced elsewhere in the text needs a note containing its full statement. Do not write "by Theorem 5.2" without including or linking the statement.

#### Papers (`doc_type: paper`)

Preserve the paper's argument. Write the set planned in Step 4b:
- **`<Paper> - Overview.md`**: research question, contribution and key result in a few sentences, then the Source Map
- **Motivation / setup note**: the problem and why existing approaches fall short
- **Model / methods note**: the full formal specification with all assumptions stated
- **Main result notes**: one per major result, each with its formal statement. Keep the paper's notation and define every symbol
- **Empirical or simulation note** (when the paper has one): data, design, the tables as printed, interpretation
- **Discussion note**: limitations, extensions, connections to other work

#### Tutorials (`doc_type: tutorial`)

- Preserve the step-by-step structure completely
- Code blocks must be complete and runnable: never abbreviate
- Link each step to the underlying concept note (for example "This implements [[Markov Chain Monte Carlo]]")
- Put the theory in separate concept notes; the tutorial notes hold the practical workflow

#### References (`doc_type: reference`)

Lookup notes organised the way a reader searches the document: one note per part or requirement group, with the defined terms in definition callouts.

#### Articles (`doc_type: article`)

- Extract the page with **defuddle** into the topic's `raw/` folder
- Write the key claims and the support given for each, with the source link and date, scaled to the article's length
- Where the article covers a concept already in `Research/`, link to the existing note instead of duplicating it
- A page the owner only wants to keep for later is a clipping, not an ingest: that is `vault-inbox`'s job

### 6C. Frontmatter Schema

Every note under `Research/` carries this frontmatter, exactly as `CLAUDE.md` defines it:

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
- **The role is the `type/*` tag**: `index`, `overview`, `concept`, `theorem`, `definition`, `example`, `proof`, `method`, `application`, `reference`, `synthesis`, `qa`, `note`, `learning-path`.
- **The `doc/*` tag mirrors `doc_type`** (`doc_type: paper` goes with `doc/paper`).
- **`source` keeps the file extension.** `"[[raw/Smith 2020 - Title]]"` without `.pdf` does not resolve.
- **`source_location`** is as specific as the source allows, with page numbers: `"Ch. 5, Sec. 5.2, pp. 117-125"`. It lets a reader or an agent jump to the right pages.
- **`depends_on` and `used_by` are inverses** (Step 4c). Write both sides for the notes of your own set.
- **`status` and `last_reviewed`**: leave both out at ingest. The ladder is `ingested` (default, set by ingest) → `grounded` (set by `ground.py --mark`) → `reviewed` (set by `review.py mark` when the owner accepts the note) → `evergreen` (the owner), with two exception states set at triage: `disputed` (needs `disputed_by`) and `superseded` (needs `superseded_by`).
- A concept note written during an ingest without one raw source uses `doc_type: concept-note` and `doc/concept-note`, and may omit `source`.
- `method/<tool>` tags (for example `method/pymc`) may be added for computational tools.

### 6D. Note Body

Every note follows this template, so a reader or an agent knows where each kind of content sits:

```markdown
# Title

> [!summary]
> 2-3 sentence summary of what this note covers and why it matters.
> Include the key result or takeaway, so a reader of this box alone
> can decide whether to read further.

## Overview

Brief narrative introduction. Why this concept matters. Where it fits
in the broader framework. What problem it solves.

## Main Content

The substance of the note. For concept notes, this contains:
- Formal definitions (> [!definition] callouts)
- Theorems with full statements (> [!theorem] callouts)
- Derivations and proof sketches
- Mathematical notation with all symbols defined

For tutorials, this contains the step-by-step workflow.
For papers, this contains the methods or results.

## Examples

Worked examples with complete setup, solution and interpretation.
Use > [!example] callouts. Include the full solution: do not abbreviate
or say "the reader can verify."

## Connections

How this concept relates to other ideas in the vault:
- What it generalizes or specializes
- Where it appears in practice
- Contrasts with alternative approaches

## See Also
- [[Related Note]] — brief description of the relationship
```

The first sentence of the summary callout is what search results, folder indexes and learning paths show for the note. Make it state the note's content, not announce it.

**Callouts and block IDs**

- Every `> [!theorem]` and `> [!definition]` callout has a title and a block ID. The block ID sits on its own line after the callout, with a blank line between (see the examples in 6B). Flashcards are built only from callouts that have both.
- Never put a block ID on a callout title line or on a heading: it renders as text on the site.
- Do not put a line containing `::` inside a theorem or definition callout: the flashcard for it is skipped.

**Math**

- Display math sits on its own fence lines: `$$` alone on a line, and `> $$` alone on a line inside a callout. A mid-line `$$...$$` is parsed as inline math on the site.
- Keep currency outside math (`$\beta=$\$50`), and write `A_{\,:i}`, not `A_{:i}`.
- Write notes with the file-writing tool, not through a Python or JSON string: there `\t`, `\a`, `\b` and `\f` become control characters (`\times` turns into a tab plus `imes`).

**Numbers and quotations**

`ground.py` looks up every decimal, percentage, integer of three or more digits, number with a unit or thousands separator, and quotation of five or more words in the raw source. So:
- Outside examples, write a figure the way the source prints it. Do not round it or convert its unit.
- Put text in double quotes or a `>` quote line only when it is verbatim.
- Put numbers the note computes itself in an `> [!example]` callout or the Examples section: those are not checked against the source.

### 6E. Linking

- Link the notes of the set to each other with `[[Note Name]]`.
- Link to existing vault notes wherever a concept overlaps. Find them with `search.py` (the triage in Step 5 already found most).
- A link to a raw file keeps its extension: `[[raw/Smith 2020 - Title.pdf]]`.
- A link to a folder index uses the full vault path, `[[Research/<Topic>/<Sub-topic>/_Index|<Sub-topic>]]`: the site resolves a partial `_Index` path to the wrong page.
- Add aliases for alternate names of a concept, after checking they are not already a title or alias elsewhere.
- Use block references `[[Note#^block-id]]` to point at a specific theorem or definition.

## Step 7: Build the Indexes (Routing Tables)

An index serves a reader browsing and an agent searching. After reading it, either should know which note to open next without opening every note in the folder. Index notes carry the `type/index` tag and no `doc_type`.

### 7a. Source or leaf folder index

```markdown
---
title: "Index: <Folder Name>"
tags:
  - type/index
  - source/ingested
  - topic/<domain>
parent: "[[../_Index|<Parent Folder>]]"
date_updated: YYYY-MM-DD
concept_count: N
---

# <Folder Name>

> [!abstract] Routing Summary
> This folder covers [DOMAIN DESCRIPTION]. Contains N notes spanning [CONCEPT LIST].
> - Need [concept X]? → [[Note A]]
> - Need [concept Y]? → [[Note B]]
> - Need [worked example of Z]? → [[Note C]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---------|------|------|-----------|------------|
| Beta-Binomial conjugacy | [[Single-Parameter Models]] | theorem | [[Bayes Theorem]] | Posterior is Beta(a+y, b+n-y) |
| Jeffreys prior | [[Single-Parameter Models]] | definition | — | $p(\theta) \propto \sqrt{I(\theta)}$ |
| Normal approximation | [[Large-Sample Inference]] | theorem | [[Single-Parameter Models]] | Posterior ~ Normal at mode |

## Notes

- [[Note 1]] — CONTAINS: [the specific theorems, definitions, examples in this note]
- [[Note 2]] — CONTAINS: [specific content]

## Sources
- [[raw/file1.pdf]] — which source these notes derive from

## See Also
- [[Other Note]] — crosslink to related notes in sibling or parent folders
```

### 7b. Parent indexes (sub-topic and topic)

Add the new folder to its parent `_Index.md`: one routing line in the Routing Summary and one entry under Sub-topics. A new sub-topic or topic folder gets its own index in this format:

```markdown
---
title: "Index: <Topic Name>"
tags:
  - type/index
  - source/ingested
parent: "[[../_Index|<Parent Folder>]]"
date_updated: YYYY-MM-DD
---

# <Topic Name>

> [!abstract] Routing Summary
> This topic covers [BROAD DESCRIPTION]. Contains M sub-topics and N total notes.
> - For [sub-domain A] → [[Research/<Topic>/<Sub-topic A1>/_Index|Sub-topic A1]]
> - For [sub-domain B] → [[Research/<Topic>/<Sub-topic A2>/_Index|Sub-topic A2]]
> - For an overview of the whole topic → [[Topic Overview]]

## Sub-topics
- [[Research/<Topic>/<Sub-topic A1>/_Index|Sub-topic A1]] — COVERS: [the concepts and results that live here]
- [[Research/<Topic>/<Sub-topic A2>/_Index|Sub-topic A2]] — COVERS: [the concepts and results that live here]

## Cross-Cutting Concepts
Concepts that span several sub-topics:
- **Concept X**: appears in [[Note A]] (as theory) and [[Note B]] (as application)

## Sources
- [[raw/file1.pdf]] — brief description
```

A new topic folder is also added to `Research/_Index.md` in the same routing format.

### 7c. Vault root index

Update the **Topic Map** in `_Vault_Index.md`: add the new overview note (and any other entry point) to its topic's line, or add a line for a new topic. Do not add a "Recent Ingestions" entry: the record of an ingest is the `_Log.md` entry written in Step 8.

### 7d. Index update rules

- Re-read an existing index before editing it, merge new entries in, and never delete an existing entry.
- Keep the CONTAINS / COVERS annotations: they are what lets a reader choose without opening the note.
- Update `date_updated` on every change.
- `indexes.py fix` (Step 8) lists any note an index still misses in a generated "Also in this folder" block. It is a safety net. The routing lines you write by hand are what make an index useful.

### 7e. Dynamic views (new topic folder only)

Existing topic folders already have their `.base` views. For a new topic folder, create these with the **obsidian-bases** skill:

- **`Ingested Notes.base`**: columns file.name, doc_type, source, source_location, date_ingested; filter `file.hasTag("source/ingested")` AND `file.inFolder("<topic folder>")`; sort date_ingested DESC
- **`Concept Dependencies.base`**: columns file.name, depends_on, used_by, tags; filter `file.hasTag("source/ingested")` AND NOT `file.hasTag("type/index")`; group by folder
- **`Theorems and Definitions.base`**: columns file.name, source, source_location; filter `file.hasTag("type/theorem")` OR `file.hasTag("type/definition")`; sort file.name ASC

## Step 8: Close With the Tools

Run these in order. They replace checking links, frontmatter and figures by hand.

### 8a. Lint

```bash
python3 scripts/vault/lint.py --changed --fix
```

`--changed` covers every file that differs from `HEAD`. `--fix` applies the safe repairs (status, doc-type, doc-tag, math fences, index links) and prints them. Fix what remains by hand, then rerun `python3 scripts/vault/lint.py --changed` until it reports no errors.

| Finding | Usual cause | Fix |
|---------|-------------|-----|
| `broken-link` | A raw link without `.pdf`; a link to a note that was planned but not written; a misspelled title | Use the suggested title, add the extension, or write the missing note |
| `duplicate-title`, `duplicate-alias` | The new note reuses a title or alias | Rename the new note or drop the alias. If the two notes are the same source ingested twice, stop and tell the owner |
| `block-id` | A block ID on a callout title line or a heading, or a theorem / definition callout without one | Move or add the ID on its own line after the callout |
| `math` (not auto-fixed) | Display math in the middle of a sentence; control characters; `\$` inside inline math; an `_{:` subscript | Rewrite to the safe forms in Step 6D |
| `frontmatter-required` | A missing field | Add it (Step 6C) |
| `status` | A dispute or supersession field missing, dangling or not reciprocated | Complete both sides (Step 5) |
| `unindexed`, `orphan` | A note its folder index does not link | Add the routing line (Step 7); `indexes.py fix` covers what is left |
| `dependency-inverse` | A note in `depends_on` does not list this note in `used_by` | `python3 scripts/vault/lint.py --changed --rule dependency-inverse --fix` adds the missing `used_by` entries. It writes into the prerequisite notes, so in a parallel run only the coordinator runs it |

### 8b. Ground

```bash
python3 scripts/vault/ground.py "Research/<Topic>/<Sub-topic>/<Source folder>"
```

A folder argument checks every note in it. A miss means "verify this figure against the source", not automatically "wrong". For each miss, open the raw file at the note's `source_location` and resolve it:

| What you find | Do |
|---------------|----|
| The note's figure or quotation is wrong | Correct it from the source |
| The figure is right but written differently (rounded, another unit) | Write it as the source prints it |
| The note computed the figure itself | Move the computation into an `> [!example]` callout or the Examples section |
| The quoted text is a paraphrase | Make it verbatim or remove the quote marks |
| The figure comes from another source | Cite that source in the sentence and list the miss in your report |
| The raw file cannot be read (a scanned PDF) | Say so in your report; the notes stay `ingested` |

Rerun until every miss is resolved or explained, then mark the clean notes:

```bash
python3 scripts/vault/ground.py "Research/<Topic>/<Sub-topic>/<Source folder>" --mark
```

`--mark` sets `status: grounded` on notes with nothing missing and at least one fact checked.

### 8c. Register the source

```bash
python3 scripts/vault/registry.py add --raw "Research/<Topic>/raw/<FirstAuthor> <Year> - <Title>.pdf" \
  --title "<Title>" --type paper --authors "<First Author>" "<Second Author>" --year <YYYY> --arxiv <arxiv-id>
```

`--raw`, `--title` and `--type` are required; pass `--doi`, `--arxiv` or `--url` for every identifier you have. Run it after the notes exist: it records the notes whose `source` points at the raw file, and the overview. When you extended a source that was already registered, run `python3 scripts/vault/registry.py build` instead: it keeps the record's id and identifiers and refreshes its note list.

`registry.py add` refuses (exit 1) when the file hash, DOI, arXiv id or URL is already registered. If you were not knowingly extending that source, Step 0 missed a match: stop and tell the owner, because the vault may now hold two note sets for one source. `--update` is for correcting the metadata of an existing record, not for getting past this refusal.

### 8d. Indexes and learning paths

```bash
python3 scripts/vault/indexes.py fix
python3 scripts/vault/learning_paths.py build
```

The first lists any note its folder index does not yet link. The second rebuilds each topic's `Learning Path.md` from `depends_on`; if it reports a new cycle, correct the `depends_on` that causes it (usually an overview depending on its own chapter notes).

When the ingest created a new topic folder and the site's landing table should show it, run `python3 scripts/vault/indexes.py landing` **after** `learning_paths.py build`: the table links a learning path only when its file exists. This script owns that table; nothing under `content/` is edited by hand.

### 8e. Log

```bash
python3 scripts/vault/registry.py log ingest "<FirstAuthor> <Year> - <Title>" \
  -d "<N> notes in Research/<Topic>/<Sub-topic>/<Source folder>" \
  -d "triage: <a> new, <b> update, <c> disputed, <d> nothing new" \
  -d "ground: <x> facts checked, <y> unresolved"
```

This appends one entry to `_Log.md`. Never edit that file directly.

### 8f. Final lint and coverage check

Run `python3 scripts/vault/lint.py --changed` once more: steps 8b-8d changed files, and it must report no errors before anything is committed.

Then check what no tool can:
- Every row of the Source Map points at a note that covers that section, and no section of the source is missing from the map
- Every theorem and definition the source states has its formal statement, with all conditions, in a note
- Every worked example in the source is captured with setup, solution and interpretation

## Step 9: Report

- Raw files stored and the source registered (registry id)
- Notes created, by role, and the folder tree
- Triage counts, and every dispute or supersession with both notes named
- `ground.py` result: facts checked, found, and each unresolved miss with its reason
- `lint.py` warnings left, if any
- Indexes created or updated
- Follow-on gaps: companion papers, supplements or prerequisites the vault lacks

`citations.py` (citation links between overviews) and `cards.py` (flashcard decks) read what an ingest adds but are not part of it. Run them only when the owner or the coordinator asks.

## Parallel Ingests

When several sources are ingested at once, one agent takes each source and a coordinator owns everything shared. The split exists because two agents merging into the same index or registry file overwrite each other.

**Each ingest agent**

- Writes only inside its own new source folder and its topic's `raw/` folder.
- Runs Steps 0-6 and writes the `_Index.md` of its own folder (Step 7a).
- Lints its own folder only, because `--changed` would also rewrite files other agents are still writing:
  ```bash
  python3 scripts/vault/lint.py "Research/<Topic>/<Sub-topic>/<Source folder>" --fix
  ```
  Then fixes what remains by hand and grounds its folder exactly as in Step 8b. The `unindexed` and `dependency-inverse` warnings that point at shared files stay open for the coordinator.
- Does not edit parent `_Index.md` files, `Research/_Index.md`, `_Vault_Index.md`, `Dream/_Index.md`, the registry, the log, or any existing note. It does not run `registry.py add`, `registry.py log`, `indexes.py`, `learning_paths.py` or the `dependency-inverse` fix.
- Reports to the coordinator: the `registry.py add` arguments (raw path, title, type, authors, year, identifiers); the routing line for the parent index; suggested See Also and `used_by` backlinks for existing notes; any dispute or supersession that touches an existing note, with the callout text; unresolved `ground.py` misses; follow-on gaps.

**The coordinator**

- Runs Step 0 for every source before assigning it, so no two agents receive the same source, and gives each agent its folder.
- After the agents return, applies their reports to the shared files: parent indexes, `Research/_Index.md`, the `_Vault_Index.md` Topic Map, `Dream/_Index.md` (follow-on gaps), See Also and `used_by` backlinks, and the existing-note side of each dispute.
- Runs Step 8 once for the whole batch: `lint.py --changed --fix`, the `dependency-inverse` fix, `registry.py add` per source, `indexes.py fix`, `learning_paths.py build`, `registry.py log ingest` per source, then the final `lint.py --changed`.

---

# Mode 2: Query

Answer a question from the vault with citations. To keep the answer as a note, use `vault-qa` instead.

## Step 1: Understand the question

Identify the key concepts, the scope (one topic or the whole vault) and the depth wanted (a quick answer or a deep dive).

## Step 2: Search

Start every lookup with `search.py`, not with grep over the tree or a walk down the indexes:

```bash
python3 scripts/vault/search.py "<the question or its key terms>" -k 20
```

- Use `-k 20`: the right note is in the top 5 for about 81% of questions (75% when the question is a paraphrase) and in the top 20 for about 93% of paraphrases.
- Before concluding the vault lacks something, search again with a second phrasing that uses the field's own terms (the method's name, the estimator, the author).
- `--topic "<Topic>"` limits the search to one topic folder; `--type <role>` to one role (for example `--type overview` or `--type qa`). Raw sources are never searched.
- Each result shows the note's path, the first sentence of its summary and its status.
- When a result is under `Synthesis/`, open it first: it gives the overall picture of the concept across sources and links each source's notes.

## Step 3: Read and expand

1. Open the top notes and read them.
2. Follow `depends_on` backward for prerequisites and `used_by` forward for applications and extensions. This surfaces context a keyword search misses.
3. Read the folder's `_Index.md` for neighbouring notes, and follow the wikilinks that bear on the question.
4. To verify a claim or get more detail, read the raw source at the note's `source_location` (Read tool, `pages: "117-137"`), not the whole document.
5. Mind each note's status. Say so when a note you rely on is `disputed` and present both sides, citing the note in its `disputed_by`. For a `superseded` note, answer from the note in its `superseded_by`.

## Step 4: Compile the answer

```markdown
## Answer

> [!summary]
> 1-3 sentence direct answer to the question.

### Details

Expanded explanation organized by sub-topic, with clear headings.
Each claim has an inline source reference:
"The system uses batch processing ([[raw/architecture.pdf|Source, p.3]])."

### Sources

| Source | Location | Relevance |
|--------|----------|-----------|
| [[raw/file1.pdf]] | Ch. 3, pp. 45-52 | Main source for X |
| [[Note Name]] | — | Summary of Y concept |

### Related Notes
- [[Note A]] — how it relates
- [[Note B]] — how it relates

### Gaps
If the vault does not fully answer the question:
- "No information found about X — consider ingesting sources on this topic."
```

### Answer rules

1. **Cite every claim** with wikilinks and page or section numbers; cite both the note and its raw source where you checked the source.
2. **Be honest about gaps.** Report one only after the second search phrasing. Do not fill a gap from general knowledge without saying so.
3. **Use the concept graph**: include the prerequisites the reader may need.

## Step 5: Offer follow-ups

Suggest related questions, notes to read next, and sources that would fill the gaps found.
