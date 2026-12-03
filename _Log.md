---
title: "Vault Log"
tags:
  - type/log
---

# Vault Log

Append-only record of what changed in the vault and when. Newest entries are at the bottom.
Find entries with: grep "^## \[" _Log.md

## [2026-12-03] migrate | Vault system upgrade
- Schema in CLAUDE.md; tools in scripts/vault (registry, resolve, citations, lint, ground, indexes, learning_paths, search, retrieval_eval, review, cards, synthesis_candidates)
- Registered 245 sources in _meta/sources.jsonl; 184 matched on OpenAlex, 246 citation links written into overview notes
- lint.py --fix applied to the source notes: 2,484 display-math fences, 645 index links, 130 doc_type values, 1,003 used_by entries; 307 block IDs added; lint now reports 0 errors
- ground.py checked 22,820 facts in 1,315 notes: 89% found, 567 notes marked grounded, 464 notes have at least one figure or quotation not found in the source
- Generated 14 learning paths and 14 flashcard decks (3,541 cards); every clipping has a status; landing page lists all 14 topics
- Skills updated: vault-ingest, vault-repair, vault-qa, vault-graph; new: vault-review, vault-inbox, vault-synthesize

## [2026-12-03] synthesis | Synthesis section seeded with eight notes
- Hierarchical Models, Posterior Predictive Checking, Potential Outcomes Framework, Instrumental Variables, Differences-in-Differences, Power Analysis and Sample Size, Researcher Degrees of Freedom, Model Selection and Overfitting
- Each draws on 7 to 10 sources; no flat contradictions between notes were found, so no dispute status was set
- Concept notes gained used_by and See Also links to their synthesis

## [2026-12-03] repair | Five note-level slips found by the synthesis writers
- Li et al 2022 - Overview: Bayesian inference no longer listed as Frequentist (source p. 2)
- Instrumental Variables and Principal Stratification: ^def-cace now states randomization and the exclusion restriction (source Sec. 7a)
- Hierarchical Models: See Also gloss no longer says non-centring is required
- Instrumental Variables: See Also gloss no longer calls IV the remedy for activity bias
- Bayesian Difference in Differences: Card and Krueger heading no longer dated 1992
- lint: 0 errors before, 0 after; ground: 3 misses before, 3 after
