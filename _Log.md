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
