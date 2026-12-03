# Synthesis section

Objective: give the vault a third top-level section, `Synthesis/`, beside `Research/` and `Questions-and-Answers/`, and seed it with eight synthesis notes.
Branch: `website` (the owner's working and deploy branch). Delivery: work-unit commits; push is the owner's decision.
Test runner: `python3 -m pytest scripts/vault/tests -q -p no:cacheprovider`. Site checks: `npx tsc --noEmit`, `bash scripts/sync-content.sh && npx quartz build -o <scratch>`.

## Specs

### S1. The section exists and every tool treats it as knowledge

- `Synthesis/` holds one note per concept, named `<Concept> - Synthesis.md`, and an `_Index.md`.
- `common.KNOWLEDGE_DIRS` includes it, so search, lint and note discovery cover it. `lint.py` requires `title`, `tags`, `doc_type` and `sources` on a synthesis note and checks the links in `sources`. `indexes.py` keeps the section index complete. `review.py` offers synthesis notes for review.
- The site publishes it: `scripts/sync-content.sh` copies the folder, the nav bar links it, and the landing page lists the synthesis notes.
- `CLAUDE.md` and the skills say where synthesis notes live (`vault-synthesize` writes there; question answering reads there first).

### S2. A synthesis note

Frontmatter:

```yaml
---
title: "<Concept> - Synthesis"
tags:
  - source/ingested
  - type/synthesis
  - doc/synthesis
  - topic/<domain>            # every topic the concept spans
doc_type: synthesis
concept: "[[<Concept note>]]" # the vault's main note on the concept
sources:                      # the overview note of every source the synthesis draws on
  - "[[<Source> - Overview]]"
date_ingested: 2026-12-03
depends_on:                   # strict prerequisites only, as concept notes
  - "[[<Concept note>]]"
used_by: []
aliases:
  - "<a phrase that names this synthesis and collides with no other title or alias>"
---
```

Body, in this order:

1. `# <Concept> - Synthesis`, then a `> [!summary]` callout of two or three sentences giving what the sources jointly establish.
2. `## The idea in brief`: the concept in plain terms and its central formula or definition, linking the vault's canonical statement (`[[Note#^block-id]]`) instead of restating it as a new theorem or definition callout.
3. `## How the sources use it`: a table with one row per source drawn on: the source (linked overview), what it uses the concept for, and the note that carries its key result.
4. `## Where the sources agree`.
5. `## Where they disagree or differ in emphasis`: each side's claim with the note that makes it. When two notes flatly contradict each other, say so here and report it; do not edit the other notes.
6. `## In practice`: what this means for applied work, taken from the notes (marketing measurement where the sources cover it).
7. `## Open questions`.
8. `## Sources`: every source in `sources`, each with what it contributes.

Rules:

- Every claim links the note it comes from. Nothing is stated that the vault's notes do not say; no new facts from outside the vault.
- Draw on the sources that treat the concept in depth: at least three, usually six to twelve. The candidate counts measure mentions, so most of a long candidate list is passing references. List in `sources` and `## Sources` only what was read and used.
- 900 to 1,600 words. Math and block-ID rules as in `CLAUDE.md`. No theorem or definition callouts (they would become duplicate flashcards).
- Title and aliases are unique across the vault. The concept's bare name is not an alias: it belongs to the concept note.
- `python3 scripts/vault/lint.py "Synthesis/<file>"` reports no errors and no warnings for the note.

### S3. The eight seed notes

| Note | Concept note(s) | Also covers |
|---|---|---|
| Hierarchical Models - Synthesis | `Research/Bayesian Statistics/Inference Fundamentals/Hierarchical Models.md` | partial pooling, shrinkage |
| Posterior Predictive Checking - Synthesis | `Research/Bayesian Statistics/Workflow/Evaluating and Comparing/Posterior Predictive Checking.md`, `Research/Bayesian Statistics/Model Assessment/Model Checking.md` | prior predictive checking |
| Potential Outcomes Framework - Synthesis | `Research/Bayesian Statistics/Causal Inference/Foundations/Potential Outcomes Framework.md` | the selection problem, the experimental ideal |
| Instrumental Variables - Synthesis | `Research/Econometrics/Identification Strategies/Instrumental Variables.md` | local average treatment effects, principal stratification |
| Differences-in-Differences - Synthesis | `Research/Econometrics/Identification Strategies/Differences-in-Differences.md` | staggered adoption, synthetic difference-in-differences |
| Power Analysis and Sample Size - Synthesis | `Research/Research Methodology/Experimental Design/Power Analysis and Sample Size.md` | Type S and Type M errors |
| Researcher Degrees of Freedom - Synthesis | `Research/Research Methodology/Researcher Degrees of Freedom.md` | the garden of forking paths |
| Model Selection and Overfitting - Synthesis | `Research/Bayesian Statistics/Workflow/Evaluating and Comparing/Model Selection and Overfitting.md` | cross-validation, information criteria |

## Tasks

| ID | Specs | Route | Status | Evidence |
|---|---|---|---|---|
| T1 | S1 (tools) | inline | done | 5 tests in `test_synthesis_section.py`, RED then GREEN |
| T2 | S2, S3 (eight notes) | delegated: four parallel writers, two notes each | done | each note lints with 0 errors; all wikilinks and block IDs resolve; 7-10 sources per note |
| T3 | S1 (site, schema, skills, index, landing, backlinks) | inline | done | landing test RED then GREEN; 273 tests pass; `lint.py` 0 errors; sync and build publish 8 synthesis pages plus the index, 0 katex-error pages |
| T4 | all (seam: tests, lint, site build; one independent verifier because the deploy sync script changes) | inline plus verifier | done | verifier: S1 pass, S2 structure pass after one fix, S2 accuracy pass (43 claims in two notes, all supported), S3 pass; one correction batch applied and rechecked |

Route evidence: T2 is four independent units (two notes each, disjoint files, each a long read of dozens of notes) launched together.

## Log

- L1 (2026-12-03, owner, verbatim): "Should there be a synthesis section beyond the research and q and a section. also the theme should be more in line with my other github pages sites"
- L2 (2026-12-03, owner, verbatim, in answer to "Do you want me to build the Synthesis section and seed it with the top eight concepts from the candidate list?"): "commit and push and then create the synthesis section,"
- L3 (2026-12-03): The eight concepts are the top candidates of `synthesis_candidates.py` after merging overlapping ones (forking paths into researcher degrees of freedom; cross-validation and information criteria into model selection; prior into posterior predictive checking) and leaving out two narrower notes whose counts are inflated by mentions. Existing synthesis-type notes under `Research/` are not moved, so their published addresses stay valid.
- L4 (2026-12-03, owner, verbatim, sent while the notes were being written): "commit and push the synthesis notes and  the 3d graph note previews don't show latex math correctly fix this commit and push those changes as well to website as soon as it is finished"
- L5 (2026-12-03): Writers reported no flat contradictions, but several note-level slips for the owner to check: three different years for Card and Krueger across the DiD notes (1992, 1993, 1994); `Li et al 2022 - Overview` calls Bayesian inference a "Frequentist" approach; the See Also gloss in `Hierarchical Models` says non-centred parameterisation "is required", against the Betancourt note; the gloss in `Instrumental Variables` calls IV the remedy for activity bias, against the ad-measurement note; `^def-cace` omits the exclusion restriction. The alias "SDID vs DiD vs Synthetic Control synthesis" was removed because it made the candidate tool count Synthetic Control as covered. `lint.py` does not check that a `#^block-id` exists in its target.
- L6 (2026-12-03): Independent verifier on `e5aa66c`. One blocker by the letter of S2 (a four-sentence summary) and these advisories, all fixed in one batch: two figures in the Power note had no link in their paragraph, the IV note dropped the qualifier "absent strong cost shifters", the `vault-synthesize` skill still described the old headings and empty aliases, and `scripts/merge-tags.py` did not list the new folder. Recheck: the summary has three sentences, `lint.py Synthesis` reports 0 errors and 0 warnings, 273 tests pass. Left as is and reported to the owner: the nav label "Questions and answers" became "Q&A" so four section links fit on a phone.
- L7 (2026-12-03, owner, verbatim, in answer to "Do you want me to correct those five note-level slips against their raw sources?"): "yes"
- L8 (2026-12-03): The five slips of L5 corrected against the raw sources, uncommitted pending the owner. Li et al. p. 2 names three approaches and calls only the first two Frequentist. Li et al. Sec. 7a identifies the complier effect under randomization, monotonicity and the exclusion restriction. BDA3 never mentions non-centring, so the gloss now follows the Betancourt note. The activity-bias paper proposes no instrument and advocates randomized experiments. Mostly Harmless Econometrics cites Card and Krueger (1994); the PyMC tutorial cites a 1993 version and dates the policy to April 1992. One flashcard changed with the definition. Not changed, reported: the See Also line in `Efficient MCMC` attributes non-centring to "BDA3 Ch. 13", which the book does not contain.
