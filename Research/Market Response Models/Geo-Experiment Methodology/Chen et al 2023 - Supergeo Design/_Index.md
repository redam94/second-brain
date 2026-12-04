---
title: "Index: Chen et al 2023 - Supergeo Design"
tags:
  - type/index
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
parent: "[[../_Index|Geo-Experiment Methodology]]"
date_updated: 2026-12-03
concept_count: 5
---

# Chen et al 2023 - Supergeo Design

> [!abstract] Routing Summary
> This folder captures Chen, Doudchenko, Jiang, Stein & Ying (arXiv 2301.12044, 2023), *Supergeo Design: Generalized Matching for Geographic Experiments*: pairing groups of geos instead of single geos, the bias that trimming poorly matched pairs introduces under heterogeneous iROAS, the strong NP-hardness of the design problem and its covering MIP, half-synthetic results on 210 US DMAs against Trimmed Match, and the case for many small supergeo pairs. It contains 5 notes plus this index.
> - Need the paper on one page, headline numbers or the marketing reading? → [[Chen et al 2023 - Supergeo Design - Overview]]
> - Need the definitions, Assumptions 1-4, the variance formula or the err1/err2/err3 bias argument? → [[Chen et al 2023 - Supergeo Model and the Bias of Trimming]]
> - Need the loss, the size constraint, Theorem 5 and its proof, the covering MIP or the heuristics? → [[Chen et al 2023 - NP-Hardness and MIP Formulation]]
> - Need Tables 1-3, the half-synthetic set-up or future work? → [[Chen et al 2023 - Empirical Evaluation on DMA Data]]
> - Need Eq. (8), how the maximum supergeo size was chosen (Tables 4-5), or how to test and build intervals? → [[Chen et al 2023 - Supergeo Size, Robustness and Inference]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Supergeo pairs, trimming bias | [[Chen et al 2023 - Supergeo Model and the Bias of Trimming]] | theorem | [[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]] | $\operatorname{Var}[\hat\theta]=B^{-2}\sum_k(Z_{G_{k,+}}-Z_{G_{k,-}})^2$; $\mathbb E[err_3]\ne0$ once geos are excluded |
| Hardness and MIP | [[Chen et al 2023 - NP-Hardness and MIP Formulation]] | method | model note | strongly NP-hard for groups of 3; exact-cover MIP solved with SCIP |
| DMA evaluation | [[Chen et al 2023 - Empirical Evaluation on DMA Data]] | application | MIP note | supergeo + empirical: RMSE 0.42/0.30 vs 0.97/2.03 for pairs; bias 0.003/0.004 vs 0.43/0.51 for Trimmed Match under size-dependent iROAS |
| Size cap, robustness, inference | [[Chen et al 2023 - Supergeo Size, Robustness and Inference]] | method | MIP note | worst-case variance term $\eta^2\sum_k(Z_{G_{k,+}}+Z_{G_{k,-}})^2$; best size 3-4 |

## Notes

- [[Chen et al 2023 - Supergeo Design - Overview]] — CONTAINS: research question, four contributions, headline-numbers table, section-to-note map, relevance to marketing measurement.
- [[Chen et al 2023 - Supergeo Model and the Bias of Trimming]] — CONTAINS: Def. unit-level and global iROAS, Eqs. (1)-(2), Def. Assumptions 1-2, Def. supergeo design, Assumption 3, Eq. (3) variance result, Def. Assumption 4, Eqs. (4)-(6), three-error-term result, worked trimming-bias example.
- [[Chen et al 2023 - NP-Hardness and MIP Formulation]] — CONTAINS: Def. loss (7), reasons to cap pair size, score function, Theorem 5 and Appendix F reduction, Def. covering MIP, $O(N^2)$ vs $O(N^u)$ formulations, partition and per-geo heuristics, worked reduction example.
- [[Chen et al 2023 - Empirical Evaluation on DMA Data]] — CONTAINS: Def. half-synthetic heavy-up evaluation, design- vs analysis-stage trimming, Tables 1-3 in full, Figures 1-3 and 5 findings, Sec. 5 future work.
- [[Chen et al 2023 - Supergeo Size, Robustness and Inference]] — CONTAINS: adversarial-noise model, Eq. (8) result, Figure 6, Tables 4-5 in full, Figure 7, Def. permutation test and interval, $t$-approximation route.

## Sources
- [[raw/2301.12044 Chen et al 2023 - Supergeo Design.md]] — arXiv:2301.12044v1 (28 Jan 2023), 36 PDF pages incl. Appendices A-F. Sole source.

## See Also
- [[Geo-Experiment Methodology - Overview]] — classical geo designs and estimators.
- [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]] — the analysis-stage estimator compared throughout.
- [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]] — optimisation-based design for few treated units.
- [[Randomization Inference - Overview]] — design-based inference foundations.
