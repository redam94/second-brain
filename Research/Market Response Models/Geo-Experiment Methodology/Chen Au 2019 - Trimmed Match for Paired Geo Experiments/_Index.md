---
title: "Index: Chen Au 2019 - Trimmed Match for Paired Geo Experiments"
tags:
  - type/index
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
parent: "[[../_Index|Geo-Experiment Methodology]]"
date_updated: 2026-12-03
concept_count: 6
---

# Chen Au 2019 - Trimmed Match for Paired Geo Experiments

> [!abstract] Routing Summary
> This folder captures Chen & Au (arXiv 1908.02922, 2019; Annals of Applied Statistics 2022), *Robust Causal Inference for Incremental Return on Ad Spend with Randomized Paired Geo Experiments*: the iROAS estimand, the "uninfluenced response" assumption that tolerates budget interference, the symmetry of paired residuals, sign- and rank-test estimators, the Trimmed Match estimator with its studentized interval and fast algorithm, the data-driven trim rate, simulations under heavy-tailed geo sizes, and three real case studies. It contains 6 notes plus this index.
> - Need the paper on one page, headline numbers or the marketing reading? → [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]]
> - Need the iROAS definition, Lemma 1, Assumptions 0-1, or Proposition 2 (symmetric paired residuals)? → [[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]]
> - Need the critique of GBR/TBR, or the sign-test and signed-rank estimators (Proposition 3, Eq. 4.1)? → [[Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives]]
> - Need the Trimmed Match equation, the estimator, its confidence interval, Algorithm 1 or the existence theorem? → [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]]
> - Need how the trim rate is chosen, the simulation design, or Tables 2-3 and Figure 1? → [[Chen Au 2019 - Trim Rate Selection and Simulation Study]]
> - Need the real-data Table 4, the residual symmetry check, open questions or practical guidance? → [[Chen Au 2019 - Case Studies and Discussion]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Overall iROAS, uninfluenced response | [[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]] | definition | [[Potential Outcomes Framework]] | $\epsilon_i(\theta^*)=(Z_{i_1}-Z_{i_2})A_i$ is symmetric about 0 (Prop. 2) |
| Sign and signed-rank estimators | [[Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives]] | method | estimand note | invert $\lvert M_n(\theta)\rvert\le q_{1-\alpha/2}$; midpoint of minimisers |
| Trimmed Match | [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]] | method | estimand note | $\hat\theta^{(trim)}_\lambda=\sum_{\mathcal I}Y_i/\sum_{\mathcal I}X_i$; $O(n^2\log n)$ algorithm |
| Data-driven trim rate, simulations | [[Chen Au 2019 - Trim Rate Selection and Simulation Study]] | application | estimator note | minimise 50% interval width; most robust RMSE across three geo-size laws |
| Real case studies | [[Chen Au 2019 - Case Studies and Discussion]] | application | simulation note | kurtosis 10-80; rank interval almost 74% wider in case B |

## Notes

- [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]] — CONTAINS: research question, three contributions, headline-numbers table, section-to-note map, relevance to marketing measurement.
- [[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]] — CONTAINS: Def. geo-level and overall iROAS (Eqs. 1.1-1.2), empirical estimator (1.3), spillover vs budget interference, Lemma 1, Def. Assumption 0 and when it holds, Proposition 1, Def. Assumption 1, paired design and Table 1 notation, Proposition 2 with proof, Eq. 3.3.
- [[Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives]] — CONTAINS: Sec. 2 summary and critique of GBR and TBR, Rosenbaum's IV statistic, sign and signed-rank statistics, Proposition 3, test-inversion interval, Def. Eq. 4.1 estimator.
- [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]] — CONTAINS: Def. trimmed mean (5.1), Trimmed Match equation (5.2), symmetric-deviation tie-break (5.3), Def. estimator (5.4-5.5), interpretation and the separately-trimmed-ratio pitfall, stronger-instrument link, studentized statistic and winsorized variance (5.6), Def. interval (5.7), Lemma 2, Algorithm 1, Theorem 1, worked five-pair example.
- [[Chen Au 2019 - Trim Rate Selection and Simulation Study]] — CONTAINS: Def. data-driven trim rate, simulation steps and virtual-experiment truth, metrics, Tables 2 and 3 in full, Figure 1 findings under heterogeneous iROAS.
- [[Chen Au 2019 - Case Studies and Discussion]] — CONTAINS: experiments A-C and why Assumption 0 holds, Table 4 in full, symmetry-check p-values, Figures 2-4, Sec. 9 open questions, practical guidance.

## Sources
- [[raw/1908.02922 Chen Au 2019 - Trimmed Match for Paired Geo Experiments.md]] — arXiv:1908.02922v3 (6 Jun 2021), 20 PDF pages incl. Appendix A. Sole source.

## See Also
- [[Geo-Experiment Methodology - Overview]] — GBR and TBR, the model-based estimators Trimmed Match is contrasted with.
- [[Chen et al 2023 - Supergeo Design - Overview]] — generalised matching design evaluated against Trimmed Match.
- [[Randomization Inference - Overview]] — design-based inference foundations.
- [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]], [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]] — using geo-test results in an MMM.
