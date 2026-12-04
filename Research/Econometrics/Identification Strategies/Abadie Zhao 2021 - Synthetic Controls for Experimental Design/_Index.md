---
title: "Index: Abadie Zhao 2021 - Synthetic Controls for Experimental Design"
tags:
  - type/index
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - topic/geo-experiments
parent: "[[Research/Econometrics/Identification Strategies/_Index|Identification Strategies]]"
date_updated: 2026-12-03
concept_count: 4
---

# Abadie Zhao 2021 - Synthetic Controls for Experimental Design

> [!abstract] Routing Summary
> This folder captures Abadie & Zhao (arXiv 2108.02196, v5 2025), *Synthetic Controls for Experimental Design*: choosing which few aggregate units (markets, stores) to treat and which to use as controls, with weights, so that a synthetic treated unit and a synthetic control unit both reproduce the population's pre-experiment predictors; a bias bound under a linear factor model; an exact permutation test and conformal-style intervals built from held-out "blank" pre-experiment periods; and a Walmart placebo experiment plus simulations against randomized designs. It contains 5 notes plus this index.
> - Need the paper on one page, headline numbers or the marketing reading? → [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]]
> - Need the estimand, the weight constraints, designs (6), (8), (9), (11), clustering, the swapping rule or how to compute them? → [[Abadie Zhao 2021 - Synthetic Control Design Formulations]]
> - Need the factor model, Assumptions 1-4, Theorem 1's bias bounds, the proof idea or the ATT version? → [[Abadie Zhao 2021 - Factor Model and Bias Bounds]]
> - Need blank periods, the null (17), the p-value (19), Theorem 2, the intervals (20)-(21) or Theorem 3? → [[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]]
> - Need the Walmart results, Tables 1-5 or the simulation design? → [[Abadie Zhao 2021 - Walmart Illustration and Simulations]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Synthetic control designs | [[Abadie Zhao 2021 - Synthetic Control Design Formulations]] | method | [[Synthetic Control]] | choose $w,v$ with $w_jv_j=0$ so $\sum w_jX_j\approx\sum v_jX_j\approx\bar X$; $\hat\tau_t=\sum w^*_jY_{jt}-\sum v^*_jY_{jt}$ |
| Bias bound | [[Abadie Zhao 2021 - Factor Model and Bias Bounds]] | theorem | designs note, [[Synthetic Control Bias Theory]] | bias $\le C\sqrt{2\log(2J)}\,\bar\sigma/\sqrt{T_E}$ under perfect fit |
| Blank-period inference | [[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]] | method | bias note, [[Permutation Tests and Exact Inference]] | $\alpha-1/\lvert\Pi\rvert\le\Pr(\hat p\le\alpha)\le\alpha$; interval $\hat\tau_t\pm\hat q_{1-\alpha}$ |
| Empirical and simulation evidence | [[Abadie Zhao 2021 - Walmart Illustration and Simulations]] | application | designs and inference notes | Walmart RMSE 0.018 vs 0.312 random; simulated RMSE 0.97 vs 3.01 |

## Notes

- [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]] — CONTAINS: ride-sharing motivation, the two goals for treated units, four contributions, headline-numbers table, section-to-note map, related work, conclusions, relevance to marketing measurement.
- [[Abadie Zhao 2021 - Synthetic Control Design Formulations]] — CONTAINS: Def. target effect (1), weight constraints (2), goals (3)-(5), Def. base design (6) Unconstrained and Constrained, estimator (7), swap symmetry, Weakly-targeted (8), Unit-level (9)-(10), clustered design and Figure 1, Penalized (11), OA.1 penalized unit-level and bias-corrected estimator, sparsity of each variant, OA.4 swapping rule, OA.5 enumeration and QCQP, worked four-market example.
- [[Abadie Zhao 2021 - Factor Model and Bias Bounds]] — CONTAINS: Def. factor model (12a)-(12b), fitting periods and predictors, Assumptions 2-4, Theorem 1 bounds (15)-(16), paper's remarks on the bound, proof idea (A.1), OA.3 ATT Assumptions 5-6 and Theorem OA.5, worked scaling example.
- [[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]] — CONTAINS: blank periods, Def. null (17), placebo gaps, $\lvert\Pi\rvert$, statistic (18), Def. p-value (19), Theorem 2 and relaxations, Theorem OA.1, proof route via Chernozhukov-Wüthrich-Zhu Theorem D.1, Theorem OA.6, comparison with earlier permutation methods, Def. interval (20)-(21), Theorem 3, Theorem A.2, worked smallest-p-value and quantile examples.
- [[Abadie Zhao 2021 - Walmart Illustration and Simulations]] — CONTAINS: Walmart data and set-up, Figures 2-3 findings, OA.6, Table 1, simulation design, metrics (22), Tables 2-5 in full, nonlinear model (23), OA.7 noisier outcomes, worked Table 1 reading.

## Sources
- [[raw/2108.02196 Abadie Zhao 2021 - Synthetic Controls for Experimental Design.md]] — arXiv:2108.02196v5 (23 Apr 2025), 80 PDF pages; main text read in full, appendices partly. Sole source.

## See Also
- [[Synthetic Control]], [[Abadie 2021 - Overview]] — the observational method these designs adapt.
- [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]] — conformal permutation inference that the exact test builds on.
- [[Chen et al 2023 - Supergeo Design - Overview]], [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]] — randomized matched geo designs for when many units can be treated.
- [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]] — using geo-test results to estimate an MMM.
