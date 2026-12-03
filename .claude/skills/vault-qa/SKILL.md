---
name: vault-qa
description: "Answer a question from the vault's notes, found with search.py, and save the answer as a cross-linked note in Questions-and-Answers/, then lint it and log it. Use when the user asks a question about their knowledge base and wants the answer kept as a permanent note, says /vault-qa, or asks to 'save the answer' or 'add to Q&A'. For an answer that is not saved, use vault-ingest's query mode."
user-invocable: true
argument-hint: "[question]"
---

# Vault Q&A Skill

Answer questions by searching the vault knowledge base, then save the answer as a richly cross-linked Obsidian markdown note in the `Questions-and-Answers/` folder. Every answer note becomes a new node in the knowledge graph, linking back to source notes and forward to related concepts.

Saved answers are published on the site and are searched by later agents, so an answer must be traceable to the notes it came from. `CLAUDE.md` at the repository root is the vault schema. Run the tools from the vault root as `python3 scripts/vault/<tool>.py`.

## Skill Dependencies

| Skill | When to use |
|-------|-------------|
| **vault-ingest** | The note standard the source notes follow, and its math and block-ID rules (Step 6D) |
| **obsidian-markdown** | All note formatting — wikilinks, callouts, frontmatter, LaTeX |

## Workflow

### Step 1: Parse the Question

Extract from the user's message:
- **The question** itself (use `$ARGUMENTS` if provided, otherwise parse from conversation)
- **Key concepts/terms** to search for
- **Scope**: specific folder/topic, or whole vault?

### Step 2: Search the Vault

Start with `search.py`, not with grep over the tree or a walk down the indexes:

```bash
python3 scripts/vault/search.py "<the question or its key terms>" -k 20
```

1. **Use `-k 20`.** The right note is in the top 5 for about 81% of questions (75% when the question is a paraphrase) and in the top 20 for about 93% of paraphrases, so the note you need is often below the first few results.
2. **Search a second time before concluding the vault lacks something**, with a phrasing that uses the field's own terms (the method's name, the estimator, the author). Only after both searches may a gap go into the Gaps section.
3. **Narrow when useful**: `--topic "<Topic>"` limits the search to one topic folder and `--type <role>` to one role. Raw sources are never searched.
4. **Read the synthesis first when there is one**: a result under `Synthesis/` gives the overall picture of a concept across sources and links each source's notes, so open it before the individual notes and cite both.

5. **Find earlier answers**: `python3 scripts/vault/search.py "<the question>" --type qa -k 20` lists saved answers on the subject. Link them in `related_questions`. If one already answers this question, tell the user and write a new note only for what it does not cover.
6. **Read the top notes**, then follow `depends_on` and `used_by` from them, read the folder's `_Index.md` for neighbouring notes, and follow the wikilinks that bear on the question.
7. **Trace to raw sources**: use each note's `source_location` to verify claims against the original PDF or file.
8. **Mind each note's status** (shown in the search results). When a note you rely on is `disputed`, give both sides and cite the note in its `disputed_by` as well. For a `superseded` note, answer from the note in its `superseded_by`.

Collect:
- All relevant notes (paths and key content)
- Raw source references with page/section numbers
- Related notes that provide context even if not directly answering the question

### Step 3: Compose the Answer

Write a complete, self-contained answer that:
- Directly answers the question with precision
- Includes formal definitions, theorems, or examples from the vault where relevant
- Cites every claim with wikilinks to source notes and raw files
- Uses LaTeX for any mathematical content (`$...$` inline; display math with `$$` alone on its own lines, and `> $$` inside a callout, because the site parses a mid-line `$$...$$` as inline math)
- Identifies gaps where the vault lacks information
- Draws only on `Research/` and `Questions-and-Answers/` notes unless the owner asks otherwise: `Notes/`, `Inbox/` and `Clippings/` are not published, so a link to them is dead on the site and a quotation from them publishes the owner's private text

### Step 4: Create the Q&A Note

#### 4a. Folder setup

Ensure `Questions-and-Answers/` exists at the vault root. Create it if needed.

#### 4b. Generate filename

Use a descriptive, concise filename derived from the question:
- Format: `Q - <Short Question Summary>.md`
- Example: `Q - How Does Partial Pooling Handle Multiple Comparisons.md`
- Keep under 80 characters
- Title Case, no special characters except hyphens

#### 4c. Write the note

Use the **obsidian-markdown** skill conventions. Every note MUST follow this template:

```markdown
---
title: "Q: <Full Question>"
tags:
  - type/qa
  - topic/<domain>
  - topic/<sub-domain>
date_asked: YYYY-MM-DD
answered_from:
  - "[[Source Note 1]]"
  - "[[Source Note 2]]"
related_questions:
  - "[[Q - Related Question]]"
aliases:
  - <alternate phrasing of the question>
---

# <Full Question>

> [!summary]
> 2-3 sentence direct answer. This should stand alone — a reader
> (or LLM) should get the core answer from just this callout.

## Answer

The full, detailed answer organized with clear headings.

Each claim cites its source with wikilinks:
"Partial pooling shrinks estimates toward the group mean ([[Partial Pooling as Multiple Comparisons Correction]], [[raw/multiple2f.pdf|Gelman et al. 2009, Sec. 3.2]])."

Use callouts for formal content pulled from source notes:

> [!theorem] Theorem: Name ([[Source Note#^thm-id]])
> Full statement reproduced or embedded.

> [!example] Example: Name ([[Source Note#^example-id]])
> Worked example with setup, solution, interpretation.

### Practical Implications

What this means in practice — actionable takeaways.

## Source Notes

| Note | Relevance |
|------|-----------|
| [[Note A]] | Main source for X |
| [[Note B]] | Provides context on Y |
| [[raw/file.pdf]] | Original source, Ch. 3 pp. 45-52 |

## Related Concepts

- [[Concept A]] — how it connects to this question
- [[Concept B]] — related but distinct idea
- [[Q - Related Question]] — related Q&A entry

## Gaps

If the vault doesn't fully cover the question:
- "No vault coverage of X — consider ingesting sources on this topic."
- Or: "Partial coverage — [[Note]] covers the basics but lacks advanced treatment."

## Follow-Up Questions

- Suggested questions the user might want to explore next
- These become candidates for future `/vault-qa` invocations
```

A `> [!theorem]` or `> [!definition]` callout reproduced in the answer needs its own block ID on a separate line after the callout, with a blank line between (`lint.py` warns otherwise). To show a statement without restating it, embed it: `![[Source Note#^thm-id]]`.

### Step 5: Update Source Notes with Backlinks

For each note referenced in `answered_from`, check if it has a `used_by` property. If so, add the new Q&A note to that list:

```yaml
used_by:
  - "[[Q - How Does Partial Pooling Handle Multiple Comparisons]]"
```

This creates bidirectional links, strengthening the knowledge graph. Only add backlinks to notes that already have `used_by` in their frontmatter — do not add the property to notes that lack it.

### Step 6: Update the Q&A Index

Create or update `Questions-and-Answers/_Index.md`:

```markdown
---
title: "Index: Questions and Answers"
tags:
  - type/index
date_updated: YYYY-MM-DD
question_count: N
---

# Questions and Answers

> [!abstract] Routing Summary
> Answered questions from the vault knowledge base. Each answer is cross-linked
> to its source notes and related concepts.
> Browse by topic below or search for keywords.

## By Topic

### <Topic A>
- [[Q - Question 1]] — brief answer summary
- [[Q - Question 2]] — brief answer summary

### <Topic B>
- [[Q - Question 3]] — brief answer summary

## Recent Questions

| Question | Date | Key Sources |
|----------|------|-------------|
| [[Q - Question 1]] | YYYY-MM-DD | [[Source A]], [[Source B]] |

## All Questions

- [[Q - Question 1]] — one-line summary
- [[Q - Question 2]] — one-line summary
```

When updating an existing index:
- Re-read it first to avoid overwriting
- Merge new entries into the appropriate topic section
- Add to the Recent Questions table
- Update `question_count` and `date_updated`

### Step 7: Lint the Answer and Log It

Lint the saved note:

```bash
python3 scripts/vault/lint.py "Questions-and-Answers/Q - <Short Question Summary>.md"
```

Fix every error and rerun until it reports none. The usual findings are a `broken-link` (a source note's title misspelled, or a raw link without its `.pdf` extension: use the suggested target), a `math` fence that is not on its own line, and a `duplicate-title` or `duplicate-alias` (rephrase the alias; titles and aliases are unique across the vault). Then run `python3 scripts/vault/lint.py --changed` to cover the index and the source notes edited in Steps 5 and 6; it must report no errors.

Append a `qa` entry to the vault log:

```bash
python3 scripts/vault/registry.py log qa "<Short Question Summary>" \
  -d "Questions-and-Answers/Q - <Short Question Summary>.md" \
  -d "answered from <N> notes" \
  -d "gaps: <what the vault lacks, or none>"
```

Never edit `_Log.md` directly.

### Step 8: Report to User

After saving, report:
- The answer (displayed in conversation)
- Path to the saved note
- Number of cross-links created
- Any gaps identified
- Any `disputed` or `superseded` note the answer relied on
- Suggested follow-up questions

## Rules

1. **Always search before answering**, with `search.py -k 20` — never answer from general knowledge alone when vault content exists, and never report a gap after a single search
2. **Always cite sources** with wikilinks and location references
3. **Be honest about gaps** — clearly mark what the vault covers vs. what it doesn't
4. **Maximize cross-links** — the primary goal beyond answering is to increase graph connectivity. Link to:
   - Source notes (in `answered_from` and inline)
   - Related Q&A entries (in `related_questions`)
   - Concept notes mentioned in the answer
   - Raw source files with page numbers
5. **Use consistent tags** — always include `type/qa` plus relevant `topic/` tags from the vault's existing tag taxonomy
6. **Don't duplicate content** — embed or link to existing notes rather than copying large blocks. Use `![[Note#Section]]` for key passages.
7. **Integrate with the obsidian-markdown skill** for all formatting decisions
8. **Never edit** `content/`, `public/`, anything under a `raw/` folder, or text between `<!-- vault:NAME:start -->` and `<!-- vault:NAME:end -->` markers
9. **Do not change a source note's `status`.** If the answer exposes an error or a contradiction in a source note, report it to the user; contradictions are handled by the rules in `CLAUDE.md`
