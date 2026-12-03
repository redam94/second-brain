# Vault system upgrade

Objective: make the second-brain vault trustworthy and navigable for its owner (looking things up, learning) and for agents (answering questions), by implementing every recommendation of the 2026-12-02 audit and updating the ingestion skills.
Branch: `feat/vault-system-upgrade` (from `website`). Delivery: work-unit commits; push, PR and merge are the owner's decisions.
Test runner: `python3 -m pytest scripts/vault/tests -q -p no:cacheprovider`. Site checks: `npx tsc --noEmit`, `npm run build`.

## Specs

### S0. Conventions for every script (applies to all tasks)

- Python 3.12, standard library plus PyYAML. Scripts live in `scripts/vault/` and are run as files (`python3 scripts/vault/lint.py ...`), so they import each other as top-level modules (`import common`).
- Reuse `scripts/vault/common.py` for note discovery, frontmatter parsing and editing (`set_frontmatter_field`, `remove_frontmatter_field`), wikilink extraction and resolution (`LinkIndex`), generated blocks (`upsert_generated_block`), callouts (`iter_callouts`), the registry file (`load_sources`, `save_sources`), the log (`append_log`), raw text (`extract_text`), dates (`today`) and the schema constants. Never re-implement these. If a helper is missing, say so in your report instead of editing `common.py`.
- CLI: `argparse`; `--root PATH` (default `common.vault_root()`); `--json` for machine-readable output; `--dry-run` on every command that writes. Exit 0 = clean or found-as-asked, 1 = findings or not found, 2 = usage or environment error. Human output is short: counts first, then at most a screen of detail.
- Edits to notes are surgical: change only the frontmatter field or generated block concerned and leave every other byte alone. Output is deterministic (sorted) and idempotent: a second run changes nothing.
- Tests: `scripts/vault/tests/test_<module>.py`, unittest style, building throwaway vaults with `helpers.make_vault` and `helpers.note`. Tests never read the real vault, the network, git history or a fixed commit. Network code takes an injectable fetch function so tests can fake it.
- The schema is `CLAUDE.md` at the repository root. Read it before writing code.

### S1. Source registry and append-only log

Recommendation, verbatim: "**Add a source registry and an append-only log.** Dedup today is one prose sentence (`.claude/skills/vault-ingest/SKILL.md:310`), and nothing records which source produced which notes. A registry keyed by DOI, arXiv id, URL or file hash, checked as step 0, stops parallel agents re-ingesting or duplicating."

`scripts/vault/registry.py`:
- `build [--dry-run]`: backfill and refresh `_meta/sources.jsonl`. One record per distinct raw file referenced by a note's `source` field (1,369 notes use `"[[raw/<file>]]"`, 19 use a list, 232 have none). Resolve the raw file with `LinkIndex` from the note's location. Record fields: `id` (slug of the raw file stem, made unique), `title`, `authors` (list), `year`, `source_type` (majority `doc_type` of its notes), `raw` (vault-relative path), `sha256`, `bytes`, `doi`, `arxiv`, `openalex`, `url`, `date_ingested` (earliest among its notes), `overview` (path of its `type/overview` note, or null), `notes` (sorted paths). Title, authors and year come best-effort from the overview note title and from filename patterns such as "Author Year - Title.pdf"; `arxiv` from a filename like `1612.09375v2.pdf` or `1803.09015-...` or from the first two pages of text; `doi` from the first two pages of text. Raw files that no note references are recorded with `notes: []`. Re-running keeps existing ids and any identifier already stored, and refreshes `notes`.
- `check <query> [--json]`: the query is a file path (matched by sha256), a URL, a DOI, an arXiv id, a registry id, or a title (normalised token similarity). Exit 0 and print the matching record(s) when the source is registered; exit 1 when it is not. Title matches below a clear threshold are reported as "possible" and still exit 1.
- `add --raw PATH --title T --type TYPE [--authors ...] [--year N] [--doi D] [--arxiv A] [--url U] [--update]`: register one source. Refuse with exit 1 when its sha256, DOI, arXiv id or URL is already registered, unless `--update`.
- `log <kind> <title> [-d DETAIL]...`: append to `_Log.md` through `common.append_log`.
- `stats`: counts by source type, sources with no notes, sources with no identifier.

### S2. Schema file and doc_type

Recommendation, verbatim: "**Write a root `CLAUDE.md` as the schema.** None exists, so every session and the weekly Dream agent rediscover the conventions. The drift shows: `doc_type` mixes source types (paper 1,042) with note types (concept 108) and is missing on 214 notes."

- `CLAUDE.md` exists at the root and defines layout, frontmatter, status, contradictions, body rules, tools and workflows (done in T0).
- `doc_type` is strictly the source kind, one of `common.DOC_TYPES`. Notes whose `doc_type` holds a note role (`concept`, `index`, `overview`, `theorem`, ...) are repaired by `lint.py --fix`: take the value from the note's `doc/<x>` tag when that names a valid doc type; else from its source's registry `source_type`; else `concept-note`. Index notes need no `doc_type` and lose a `doc_type: index`. Finding (measured): the 214 "missing" are index notes, which is correct.

### S3. Scripted lint on the source

Recommendation, verbatim: "**Run a scripted lint on the source, not the copy.** Validation is a manual checklist, and the KaTeX and link fixers only patch the generated `content/` copy, so `Research/` stays broken and you re-fix the same things."

`scripts/vault/lint.py [PATH...] [--changed] [--fix] [--rule ID]... [--strict] [--json]`: lint the knowledge folders (`common.KNOWLEDGE_DIRS`) plus `Clippings/` and `Inbox/` for the clipping rule. `--changed` limits it to files that differ from `HEAD` (staged, unstaged, untracked). Exit 1 when any error-level finding remains (`--strict`: also on warnings). Each finding has rule id, severity, path, line, message and, where known, a suggestion. Rules:

- `frontmatter-parse` (error): YAML does not parse or is not a mapping.
- `frontmatter-required` (warning): a `Research/` note that is not an index and not generated lacks `title`, `tags`, `source`, `doc_type`, `date_ingested`, `depends_on`, `used_by` or `aliases` (`source` is not required for `concept-note` and `synthesis`). Notes under `Notes/` need only `title` and `tags`.
- `doc-type` (error; fixable as in S2) and `doc-tag` (warning; fixable: make the `doc/*` tag match `doc_type`).
- `status` (error): value outside `common.STATUSES` (fixable for the legacy `complete` -> `ingested`); `disputed` without `disputed_by`; `superseded` without `superseded_by`; a `disputed_by`/`superseded_by`/`supersedes` link that does not resolve. Warning when the counterpart note lacks the reciprocal field.
- `broken-link` (error): a body wikilink or a `depends_on`/`used_by`/`source`/`parent` target that `LinkIndex.resolve` cannot find. Suggest the closest existing title or alias. `ambiguous-link` (warning): `LinkIndex.is_ambiguous`.
- `dependency-inverse` (warning; fixable only when named with `--rule dependency-inverse --fix`): A depends on B but B does not list A in `used_by`, or the reverse.
- `math` (error; fixable where the existing fixers already know how): port the checks and repairs of `scripts/fix-blockquote-math.py` (mid-line or malformed `$$` fences in blockquotes and callouts) so they apply to the source notes; control characters from corrupted LaTeX (`[\x07\x08\x0b\x0c]`, or a tab followed by `imes`); `\$` inside inline math; `_{:` subscripts. The safe forms are in `CLAUDE.md`.
- `index-link` (warning; fixable): port `scripts/fix-index-links.py` (partial `_Index` wikilinks) to the source.
- `block-id` (error): a block ID on a callout title line or a heading line; a `theorem` or `definition` callout without a block ID (warning).
- `duplicate-title` and `duplicate-alias` (warning): two notes share a title, or an alias equals another note's title or alias (case-insensitive). Index notes are exempt.
- `orphan` (warning): a non-index note that no other note links to. `unindexed` (warning): a note its folder's `_Index.md` does not link to.
- `clipping-status` (warning when a file in `Clippings/` or `Inbox/` other than `_Index.md` has no `status`; error when the value is outside `common.CLIPPING_STATUSES`).

`--fix` applies only the fixable rules above, surgically, and prints what it changed; it never touches `content/`. The existing `scripts/fix-*.py` and `scripts/sync-content.sh` stay as they are.

### S4. Ingest triage and grounding

Recommendation, verbatim: "**Add triage and grounding to ingest.** Classify each source as new, update or disputed, and check by script that every number and quote exists verbatim in the raw file. Several Karpathy-style skills do this; for a statistics vault it is the main defence against wrong figures."

- `scripts/vault/ground.py NOTE... [--mark] [--json]`: for each note whose `source` resolves to a raw file, collect checkable facts from the body outside frontmatter, code, math and wikilinks: numeric tokens that carry information (decimals, percentages, integers of three or more digits, numbers with units or thousands separators; not list numbering, heading numbers or section/page references) and quotations (text in double quotes or `>` quote lines of at least five words). Look each up in the source text (`common.extract_text`) after normalising whitespace, hyphenation at line breaks, Unicode minus and dashes, thousands separators and ligatures. Report per note: facts checked, found, and each missing fact with its line. Exit 1 when anything is missing or a source cannot be read. `--mark` sets `status: grounded` on notes with nothing missing and at least one fact checked, but only when the status is `ingested`; it never changes `reviewed`, `evergreen`, `disputed` or `superseded`.
- Triage (new / update / disputed / nothing new) is a step of the `vault-ingest` skill (S14), using `registry.py check` and `search.py`.

### S5. Identifiers and citation links

Recommendation, verbatim: "**Resolve papers by identifier.** Accept an arXiv id or DOI, and pull cites and cited-by edges from OpenAlex to link your paper notes to each other."

- `scripts/vault/resolve.py IDENTIFIER [--download DIR] [--json]`: accept an arXiv id or URL, or a DOI or doi.org URL. Return `title`, `authors`, `year`, `venue`, `abstract`, `doi`, `arxiv`, `openalex`, `pdf_url` from the arXiv API, Crossref and OpenAlex. `--download DIR` saves the PDF as "<FirstAuthor> <Year> - <Title>.pdf" and refuses when `registry.py check` already knows the identifier. Send no personal data: no email in the User-Agent or a `mailto` parameter.
- `scripts/vault/citations.py fetch [--limit N]`: for each registry source, find its OpenAlex work (by DOI or arXiv id; else by title search, accepted only when the title similarity is at least 0.9 and the year agrees within one), store the OpenAlex id back into the registry, and store its reference list in `_meta/citations.json`. Cache so a rerun only fetches what is missing. Back off on HTTP 429.
- `citations.py apply [--dry-run]`: for each pair of registered sources where one cites the other, write a generated block `citations` into each source's overview note, before "## See Also" when present: a "## Citation Links" heading, then "Cites:" and "Cited by:" lines of wikilinks to the other overview notes. Sources without an overview note are skipped and counted.
- `citations.py stats`: sources resolved, unresolved, edges inside the vault.

### S6. Reading paths

Recommendation, verbatim: "**Surface `depends_on` as reading paths.** About 85% of notes carry it, but the site never shows it. Render "Prerequisites" and "Builds toward" on each note, and generate an ordered learning path per topic."

- Site: a Quartz component `quartz/components/Prerequisites.tsx` that renders the note's `depends_on` as "Prerequisites" and `used_by` as "Builds toward", as links resolved to the right pages (targets are wikilink strings; resolve by note name the way the site's shortest-path links do, and render an unresolvable target as plain text). It also shows the note's `status` when that is set and not `ingested`. Nothing renders when a note has none of these. Placed in the note layout where a reader sees it before the body or beside it.
- Vault: `scripts/vault/learning_paths.py build [--dry-run] [--topic NAME]` writes `Research/<Topic>/Learning Path.md` for each topic folder: frontmatter (`title: "<Topic> - Learning Path"`, tags `type/learning-path`, `source/generated`, the topic tag most used in the folder; `generated: true`; `date_updated`), then the notes of that topic in an order where every note comes after its prerequisites, grouped into numbered stages (a note's stage is one more than the deepest of its in-topic prerequisites), each stage grouped by sub-folder, each note with the first sentence of its summary callout. Prerequisites outside the topic are listed at the top under "Before you start". Cycles are broken deterministically and listed under "Cycles". Index, generated and learning-path notes are not listed. `date_updated` changes only when the content changes.

### S7. Landing page, indexes, recent notes

Recommendation, verbatim: "**Generate the landing page and indexes.** `content/index.md` lists 4 of 15 domains, and 245 `_Index` files are merged by hand. `RecentNotes` already exists in `quartz/components` but is not in the layout."

- `scripts/vault/indexes.py check`: for every folder under `Research/` and `Questions-and-Answers/` that has an `_Index.md`, report each note in that folder the index does not link to and each immediate sub-folder index it does not link to. Exit 1 when anything is unlisted.
- `indexes.py fix [--dry-run]`: add the unlisted ones to a generated block `unlisted` in that index ("## Also in this folder", one line per note: link, then the first sentence of its summary callout), before "## See Also" when present. Entries leave the block when the hand-written part of the index links them. Hand-written index text is never changed and no entry is ever removed from it.
- `indexes.py landing [--dry-run]`: regenerate the "Knowledge Base" table in `content/index.md` so it lists every topic folder under `Research/`, each linking to its index, with its note count and a short topic description taken from the topic index's routing summary, and a link to its learning path. Only the table between its heading and the next heading changes.
- `RecentNotes` is added to the site layout so the newest notes are reachable from the landing page.

### S8. Search for agents

Recommendation, verbatim: "**Give agents real search.** Karpathy puts index-file navigation at roughly hundreds of pages and recommends hybrid search (qmd) beyond that. Exclude `raw/` and measure recall with a small question set."

- `scripts/vault/search.py QUERY [-k N] [--topic NAME] [--type ROLE] [--include-indexes] [--json]`: ranked full-text search over the knowledge folders with BM25 weighted by field (title and aliases highest, then headings, tags, the summary callout, then body). `raw/`, `Flashcards/`, `Templates/`, `content/` and `public/` are never searched. Index and generated notes are left out unless `--include-indexes`. Queries are expanded with the vault's own aliases (a query phrase equal to a note's alias also scores that note's title), and tokens are lightly stemmed. Each result gives rank, score, path, title, the first sentence of the summary, and status. It answers in about a second on the full vault; a cache under `.vault-cache/` is allowed and must be invalidated by file changes.
- `scripts/vault/retrieval_eval.py [--questions FILE] [-k N] [--json]`: score search against `_meta/retrieval-eval/questions.jsonl` (each line: `q`, `gold` list of note paths, `kind`: `paraphrase` or `keyword`). Report recall@1, @5, @10 and MRR, overall and by kind, for full search and for a title-only baseline (matching the query against titles, aliases and file names only), so the gain is measured. Exit 2 when a gold path does not exist.
- The question set: at least 60 questions spread across all topic folders, at least 40 of them paraphrases that avoid the gold note's title words.
- Assumption (marked as ours, not the owner's): qmd is not installed on this machine and needs local models, so this delivers a dependency-free lexical search with a measured recall figure; the report states the paraphrase recall so the owner can decide whether to add qmd.

### S9. Orphans

Recommendation, verbatim: "**Link the orphans.** 244 notes have no inbound wikilinks; that count matched by filename and may include some index notes."

- `lint.py` reports orphans exactly (rule `orphan`), using resolved links. `indexes.py fix` gives every note an inbound link from its folder index. After the migration, `lint.py --rule orphan` reports none among non-index notes in folders that have an index.

### S10. A layer for the owner's thinking

Recommendation, verbatim: "**A layer for your own thinking.** There are 2 synthesis notes against 1,042 paper notes, and no inbox or folder for your notes. Other systems auto-create a synthesis page when a concept appears in three or more sources."

- `Inbox/`, `Notes/`, `Notes/Daily/` and `Templates/` exist with templates for a daily note, an own note, a synthesis note and a capture (done in T0).
- `scripts/vault/synthesis_candidates.py [--min-sources N=3] [-n N] [--json]`: list concepts that notes from at least N distinct sources cover (matched through shared titles and aliases after normalisation, and through notes linking to a common concept note) and that no `type/synthesis` note covers. For each: the concept, the sources, the notes per source. Ranked by number of sources.
- Skills `vault-inbox` and `vault-synthesize` (S14).

### S11. Contradiction and freshness state

Recommendation, verbatim: "**Contradiction and freshness state.** Nothing flags a new paper disagreeing with an existing note; others use a disputed status or `supersedes` fields."

- The schema defines `status: disputed` with `disputed_by`, and `superseded` with `superseded_by` / `supersedes`, plus the `> [!warning] Disputed` callout (T0). `lint.py` enforces them (S3). `vault-ingest` applies them at triage (S14). `review.py stats` lists open disputes.

### S12. Maturity, review and spaced repetition

Recommendation, verbatim: "**Maturity and review.** There is no confidence or last-reviewed field. Your 275 theorem and 246 definition callouts already have block IDs, so spaced-repetition cards are cheap to generate." (Measured since: 3,561 theorem and definition callouts, 3,254 with block IDs.)

- `scripts/vault/review.py queue [-n N=10] [--topic NAME] [--json]`: the notes the owner should review next: status `ingested` or `grounded`, never reviewed first, then oldest `last_reviewed`; a note is not offered before its unreviewed in-topic prerequisites; ties go to the note more notes depend on. `review.py mark NOTE... [--status reviewed|evergreen]`: set the status and `last_reviewed` to today, refuse on `disputed` or `superseded` notes, and append a `review` log entry. `review.py stats [--json]`: counts by status per topic, and the open disputes.
- `scripts/vault/cards.py build [--dry-run] [--topic NAME] [--anki FILE]`: one deck per topic folder at `Flashcards/<Topic>.md`, in the format of the Obsidian Spaced Repetition community plugin (verify the format against the plugin's documentation), one card per `theorem` or `definition` callout that has a block ID and a title. The front asks for the statement or definition by name and names the note; the back is the callout body followed by a link to `[[Note#^block-id]]`. Rebuilding keeps the scheduling data the plugin has written on existing cards, keyed by the block link, and drops cards whose callout is gone. `--anki` also writes a tab-separated file Anki can import. Callouts skipped for lacking a title or ID are counted.

### S13. Clippings status

Recommendation, verbatim: "**Clippings status.** 8 of 20 clippings are missing from their index and none has a processed flag."

- Every file in `Clippings/` has `status` (`inbox`, `processed`, `archived`) and, when processed, `processed_into` linking the notes written from it. `Clippings/_Index.md` lists all of them (T6). `lint.py` rule `clipping-status` keeps it so.

### S14. Skills

The owner, verbatim: "I also have ingestion skills that help with source ingestion that might need updating".

- `.claude/skills/vault-ingest/SKILL.md`: step 0 registry check and identifier resolution; triage (new, update, disputed, nothing new); contradiction handling per `CLAUDE.md`; after writing: `lint.py --changed --fix`, `ground.py`, `registry.py add`, `indexes.py fix`, `learning_paths.py build`, `registry.py log`; the parallel-ingest ownership rule; query mode searches with `search.py`. The frontmatter schema it states matches `CLAUDE.md`.
- `vault-repair`: delegate detection to `lint.py` and the fixable rules to `lint.py --fix`; keep only the judgment work (deepening shallow notes, orphaned raws via `registry.py stats`).
- `vault-qa`: search with `search.py`; log each saved answer.
- `vault-graph`: point orphan and index findings at `lint.py` and `indexes.py`.
- New skills: `vault-review` (run a review or quiz session from `review.py queue` and the decks, then `review.py mark`), `vault-inbox` (process `Inbox/` and clippings with `status: inbox`), `vault-synthesize` (write a synthesis note for a candidate from `synthesis_candidates.py`, recording agreement, disagreement and sources).

## Tasks

| ID | Specs | Route | Status | Evidence |
|---|---|---|---|---|
| T0 | S2, S10, S11 (schema, shared helpers, capture folders) | inline | done | `38b9479`; seam fixes `af01d28`, `ffe5624` |
| T1 | S1, S5 (`registry.py`, `resolve.py`, `citations.py`) | delegated: parallel unit | done | `ceb9fba`; 86 tests; live arXiv, Crossref and OpenAlex check in a scratch vault |
| T2 | S2, S3, S4 (`lint.py`, `ground.py`) | delegated: parallel unit | done | `3591a12`; 82 tests; math port byte-identical to the old fixer on all notes |
| T3 | S6, S7, S9 (`indexes.py`, `learning_paths.py`, Quartz) | delegated: parallel unit | done | `38c529b`, `c603b1a`; 43 Python and 16 site tests; `tsc --noEmit` clean |
| T4 | S8 (`search.py`, `retrieval_eval.py`, question set) | delegated: parallel unit | done | `69883ee`; recall@5 0.809 overall, 0.746 paraphrase; title-only baseline 0.223 |
| T5 | S10, S12 (`review.py`, `cards.py`, `synthesis_candidates.py`) | delegated: parallel unit | done | `ed4199f`, `c41e9c0`; 71 tests |
| T6 | S1, S2, S7, S9, S12, S13 (run the tools on the vault) | inline (parent owns vault data and git) | done | `46d37d4` clippings, `bd88d40` registry, `124a2f6` lint fixes, `01f1452` used_by, `45d37f1` residual errors, `c64f278` learning paths and landing, `07ff377` grounded, `a34c8ad` citations, `07cce4d` decks |
| T7 | S14 (skills) | delegated: two parallel units (existing skills, new skills) | done | `0a0cbda`, `ce0a23a`; every command in the skills checked against `--help` |
| T8 | all (seam check: tests, lint, site build) | inline | done | 267 tests pass; `lint.py`: 0 errors, 13 ambiguous-link warnings; `indexes.py check`: nothing unlisted; site build: 1,669 files, 0 katex-error pages, 0 literal block IDs, prerequisites on 1,383 pages |

Route evidence: T1-T5 are five independent units with disjoint files, each several hundred lines with tests, launched together (Writer trigger a). Writers never edit vault notes; the parent runs every tool against the vault in T6 so note edits have one owner.

## Log

- L1 (2026-12-02, owner, verbatim): "How can I make this second brain system better. think about improvements to navigation, how files are ingested using the claude skills features that other second brains have that this might be missing. The recommendations should offer concrete improvements, research second brains and ask any questions that would guide your recommendations"
- L2 (2026-12-02, owner, verbatim, after the recommendations were presented): "It is mainly for me looking things up and learning the material but I also want agents to use it to answer questions. Make all the recommendations, I also have ingestion skills that help with source ingestion that might need updating"
- L3 (2026-12-02): Measured on the vault with `common.py`: 1,650 notes, 0 frontmatter parse errors, 28,187 body links of which 131 unresolved (54 distinct targets, many `../_Index` relative links, now resolved by `LinkIndex`), 13 ambiguous, 12 unresolved frontmatter links; 3,561 theorem and definition callouts, 3,254 with block IDs; 283 distinct `source` values; `status: complete` on 24 notes, absent elsewhere.
- L4 (2026-12-02): Decisions made by the implementer, open to the owner's correction. (a) `doc_type` stays the source kind and the note role stays in `type/*` tags, so no new field and no churn on 1,600 notes. (b) One `status` ladder covers maturity, grounding, review, disputes and supersession; absent means `ingested`. (c) Lexical search plus a measured recall figure now; qmd left as the owner's call because it needs a local install and models. (d) No CI or deploy-script change: lint runs locally and from the skills. (e) `Notes/`, `Inbox/`, `Flashcards/`, `Templates/` are not published, since the site sync copies only `Research/` and `Questions-and-Answers/`.
- L5 (2026-12-02): Forecast is several thousand authored lines, above the 400-line budget. Commits are sliced per work unit so either chain strategy can be built from them; the chain question is put to the owner at delivery, together with the main/website question (the Dream weekly run works from `main`, which has no site code and will not see these skills until the vault changes reach it).
- L6 (2026-12-02): Receipt-driven development is off globally (`gentle-ai review mode status`), so no native review runs.
- L7 (2026-12-03): Corrections to the audit, measured with the tools. The "244 orphans" figure came from filename matching: with resolved links the vault had 0 orphan notes and 1 unlisted sub-folder index. The "214 notes missing doc_type" were index notes, which carry none. Theorem and definition callouts number 3,561, not 521.
- L8 (2026-12-03): Decisions taken during the seam, open to the owner's correction. (a) `depends_on` is authoritative; `used_by` must contain its inverse and may list more, because `used_by` held 2,009 looser entries that would have created dependency cycles if mirrored into `depends_on`. (b) `ground.py` skips worked examples (example callouts and the Examples section), since about 70% of misses were numbers the note computed itself. (c) Index notes carry no `doc_type`. (d) RecentNotes lists overview notes first within a day.
- L9 (2026-12-03): Findings left for the owner. 464 notes have at least one number or quotation that `ground.py` did not find in the raw source (2,574 facts): a review list, not a list of errors. 61 sources did not match on OpenAlex and 69 have no identifier. 10 raw files have no notes. Learning paths report dependency cycles in 8 topics, mostly overview notes that list their own chapters in `depends_on`. The Obsidian Spaced Repetition plugin is not installed. The skill copies uploaded to the owner's Claude account and the user-level `vault-search` agent are outside this repository and were not changed.
- L10 (2026-12-03): Behaviour changes in `vault-ingest` made by the skills writer for the owner to confirm: articles are ingested under `Research/` (keep-for-later pages go through `vault-inbox`) instead of into `Clippings/`; the "ask before more than 20 notes" prompt is replaced by plan approval; `_Log.md` replaces the "Recent Ingestions" section of `_Vault_Index.md`, which stops growing.
- L11 (2026-12-03): This clone has a local pre-commit hook that runs `scripts/sync-content.sh` and stages `content/`, so each commit above also carries the published copy as it stood at that moment. After the last commit a fresh sync changes nothing.
