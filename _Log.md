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

## [2026-12-04] ingest | Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion
- 8 notes in Research/Applied Bayesian Model Families/Causal Sensitivity and Mediation/Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion (arXiv 2611.37514)
- triage: 8 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Tian et al 2026 - Cross-World Correlation Bounds
- 5 notes in Research/Bayesian Statistics/Causal Inference/Sensitivity and Complex Mechanisms/Tian et al 2026 - Cross-World Correlation Bounds (arXiv 2611.32615)
- triage: 5 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls
- 6 notes in Research/Econometrics/Identification Strategies/Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls (arXiv 1712.09089)
- triage: 6 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning
- 6 notes in Research/Econometrics/Identification Strategies/Proximal Causal Inference/Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning (arXiv 2009.10982)
- triage: 6 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment
- 7 notes in Research/Econometrics/Difference-in-Differences/Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment (arXiv 2107.02637)
- triage: 7 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Abadie Zhao 2021 - Synthetic Controls for Experimental Design
- 5 notes in Research/Econometrics/Identification Strategies/Abadie Zhao 2021 - Synthetic Controls for Experimental Design (arXiv 2108.02196)
- triage: 5 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Shi et al 2021 - Proximal Causal Inference for Synthetic Controls
- 6 notes in Research/Econometrics/Identification Strategies/Proximal Causal Inference/Shi et al 2021 - Proximal Causal Inference for Synthetic Controls (arXiv 2108.13935)
- triage: 6 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Liu et al 2024 - Regression-Based Proximal Causal Inference
- 6 notes in Research/Econometrics/Identification Strategies/Proximal Causal Inference/Liu et al 2024 - Regression-Based Proximal Causal Inference (arXiv 2402.00335)
- triage: 6 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Sun Xie Zhang 2025 - DiD Meets Synthetic Control
- 6 notes in Research/Econometrics/Difference-in-Differences/Sun Xie Zhang 2025 - DiD Meets Synthetic Control (arXiv 2503.11375)
- triage: 6 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Baker et al 2025 - DiD Designs Practitioners Guide
- 7 notes in Research/Econometrics/Difference-in-Differences/Baker et al 2025 - DiD Designs Practitioners Guide (arXiv 2503.13323)
- triage: 7 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Ahrens et al 2025 - Introduction to Double Debiased Machine Learning
- 8 notes in Research/Econometrics/Causal Machine Learning/Ahrens et al 2025 - Introduction to Double Debiased Machine Learning (arXiv 2504.08324)
- triage: 8 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Ringlein et al 2025 - Demystifying Proximal Causal Inference
- 6 notes in Research/Econometrics/Identification Strategies/Proximal Causal Inference/Ringlein et al 2025 - Demystifying Proximal Causal Inference (arXiv 2512.24413)
- triage: 6 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Wang et al 2026 - OVB in DiD
- 7 notes in Research/Econometrics/Difference-in-Differences/Wang et al 2026 - OVB in DiD (arXiv 2609.19386)
- triage: 7 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Hong Gao Liu 2026 - Contrastive Proxy Forests
- 7 notes in Research/Econometrics/Identification Strategies/Proximal Causal Inference/Hong Gao Liu 2026 - Contrastive Proxy Forests (arXiv 2611.32708)
- triage: 7 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves
- 7 notes in Research/Econometrics/Causal Machine Learning/Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves (arXiv 2611.33440)
- triage: 7 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Athey Chetty Imbens 2020 - Experimental Selection Correction
- 6 notes in Research/Evidence Synthesis, Generalization and Privacy/Causal Transportability/Athey Chetty Imbens 2020 - Experimental Selection Correction (arXiv 2006.09676)
- triage: 6 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Shi Pan Miao 2021 - Data Integration in Causal Inference
- 7 notes in Research/Evidence Synthesis, Generalization and Privacy/Causal Transportability/Shi Pan Miao 2021 - Data Integration in Causal Inference (arXiv 2110.01106)
- triage: 7 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Yang et al 2025 - Cross-Validated Causal Inference
- 6 notes in Research/Evidence Synthesis, Generalization and Privacy/Causal Transportability/Yang et al 2025 - Cross-Validated Causal Inference (arXiv 2511.00727)
- triage: 6 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Chen Au 2019 - Trimmed Match for Paired Geo Experiments
- 6 notes in Research/Market Response Models/Geo-Experiment Methodology/Chen Au 2019 - Trimmed Match for Paired Geo Experiments (arXiv 1908.02922)
- triage: 6 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Chen et al 2023 - Supergeo Design
- 5 notes in Research/Market Response Models/Geo-Experiment Methodology/Chen et al 2023 - Supergeo Design (arXiv 2301.12044)
- triage: 5 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Heusch 2026 - Structural MMM Estimation from Geo-Experiments
- 5 notes in Research/Market Response Models/Bayesian Media Mix Modeling/Heusch 2026 - Structural MMM Estimation from Geo-Experiments (arXiv 2608.21128)
- triage: 5 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Chen Lim 2026 - When Predictive Fit Misleads
- 7 notes in Research/Market Response Models/Bayesian Media Mix Modeling/Chen Lim 2026 - When Predictive Fit Misleads (arXiv 2611.06111)
- triage: 7 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Athey Chetty Imbens Kang 2016 - Surrogate Index
- 7 notes in Research/Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Athey Chetty Imbens Kang 2016 - Surrogate Index (arXiv 1603.09326)
- triage: 7 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Zhang et al 2023 - Surrogate Index at Netflix
- 5 notes in Research/Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Zhang et al 2023 - Surrogate Index at Netflix (arXiv 2311.11922)
- triage: 5 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Jia Kallus Yu 2023 - Clustered Switchback Designs
- 6 notes in Research/Research Methodology/Experimental Design/Online Experimentation/Jia Kallus Yu 2023 - Clustered Switchback Designs (arXiv 2312.15574)
- triage: 6 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Yang et al 2024 - Spatially Randomized Designs
- 5 notes in Research/Research Methodology/Experimental Design/Online Experimentation/Yang et al 2024 - Spatially Randomized Designs (arXiv 2403.11400)
- triage: 5 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover
- 5 notes in Research/Research Methodology/Experimental Design/Online Experimentation/Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover (arXiv 2501.14602)
- triage: 5 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] ingest | Hung Chen 2026 - Proximal Surrogate Index
- 6 notes in Research/Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Hung Chen 2026 - Proximal Surrogate Index (arXiv 2601.17712)
- triage: 6 new, 0 update, 0 disputed; existing concept notes linked through depends_on and See Also
- read from the arXiv PDF page by page; the raw record (Markdown, no PDF) says which pages were not read
- ground: not run, because the raw record holds only metadata and the abstract

## [2026-12-04] repair | Vault Index and Research index brought up to date
- _Vault_Index.md: Recent Ingestions entry for the 28 papers of 2026-12-04, Research count 1375 to 1548, Clippings 13 to 20, concept_count 748 to 1472, one routing line
- Research/_Index.md: topic counts set to the current note counts, routing line, key concepts and raw records for the 2026-12-04 ingest
