---
title: "Index: Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls"
tags:
  - type/index
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - topic/conformal-prediction
parent: "[[Research/Econometrics/Identification Strategies/_Index|Identification Strategies]]"
date_updated: 2026-12-03
concept_count: 5
---

# Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls

> [!abstract] Routing Summary
> This folder captures Chernozhukov, Wüthrich & Zhu (arXiv 1712.09089, v10 2021; JASA 2021), *An Exact and Robust Conformal Inference Method for Counterfactual and Synthetic Controls*: a permutation test over time for the effect of a policy on one treated unit, which fits any counterfactual proxy (DiD, synthetic control, constrained Lasso, penalized regression, factor and matrix completion, autoregressive and fused models) on all periods with a sharp null imposed and permutes the residuals; exact under exchangeability, approximately valid under consistency or estimator stability; pointwise intervals by test inversion; extensions; the Rhode Island decriminalization application and simulations. It contains 6 notes plus this index.
> - Need the paper on one page, headline numbers or the marketing reading? → [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]]
> - Need Assumption 1, the sharp null, $S_q$, iid and moving-block permutations, the p-value (2), Algorithm 1 or Theorem D.1? → [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]]
> - Need how DiD, synthetic control, constrained Lasso, factor, matrix completion or AR proxies are fitted, or Lemmas 1-7? → [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]]
> - Need Assumptions 2-5, Theorem 1 (consistency) or Theorem 2 (stability)? → [[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]]
> - Need average effects, several treated units, placebo tests, the structural-break reading or Theorem C.1? → [[Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets]]
> - Need the Rhode Island results, Tables 1-2, the simulation design or Tables I.1-I.4? → [[Chernozhukov Wuthrich Zhu 2017 - Rhode Island Application and Simulations]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Counterfactual model and conformal permutation test | [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]] | method | [[Fisher Randomization Test and the Sharp Null]], [[Permutation Tests and Exact Inference]] | $\hat p=1-\hat F(S(\hat u))$ with the proxy fitted under the null; exact if data exchangeable (Theorem D.1) |
| Counterfactual proxies | [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]] | method | test note, [[Synthetic Control]] | constrained Lasso $\|w\|_1\le1$ nests DiD and SC; consistent with many controls and dense weights (Lemma 1) |
| Approximate validity | [[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]] | theorem | test and proxy notes | size error $\le C((T_*/T_0)^{1/4}\log T+\dots)$ under consistency; stability bound under misspecification |
| Extensions | [[Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets]] | method | test and validity notes | block averages for average effects; placebo nulls (A.3); prediction sets for random effects (Theorem C.1) |
| Evidence | [[Chernozhukov Wuthrich Zhu 2017 - Rhode Island Application and Simulations]] | application | proxy and extensions notes | Rhode Island p-values 0.04-0.08 (moving block), 0.01-0.03 (iid); size 0.09-0.11 with iid data |

## Notes

- [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]] — CONTAINS: research question, prediction and structural-break recasting, five contributions, headline-numbers table, section-to-note map, related work (ADH placebo, Shaikh-Toulis, asymptotic methods, Cattaneo et al., CWZ18, Andrews 2003), relevance to marketing measurement.
- [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]] — CONTAINS: potential outcomes set-up, Def. Assumption 1 (CMF) and invariance, sharp null (1), data under the null, Def. statistic $S_q$ and choice of $q$, Remark 1, $\Pi_{\text{all}}$ and $\Pi_{\to}$, Def. p-value (2), Algorithm 1, Theorem D.1 and its scope, Figure I.1 comparison, worked five-period moving-block example.
- [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]] — CONTAINS: DiD proxy and consistency, canonical SC (3)-(4) and condition (SC), Def. constrained Lasso (5)-(6), Lemma 1, the "does rely" typo, penalized regression (7), interactive FE (8)-(9), Lemmas 2-4 (PCA, Bai 2009, matrix completion (15)-(16)), AR (10), fused models (11), Lemmas 5-7, worked example on which proxy nests each simulation design.
- [[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]] — CONTAINS: Assumption 2, Remark 2 on heteroscedasticity, Assumption 3, Theorem 1, pseudo-true values, perturbed data $Z_H$, Assumption 4 (stability), Assumption 5, Theorem 2, limits on non-stationarity plus misspecification, Appendix E and F remarks, worked rate example.
- [[Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets]] — CONTAINS: average effects (A.1) by block averaging, multiple treated units (A.2), placebo tests (A.3) and their limits, structural-break null (B.1)-(B.2), Theorem C.1 prediction sets and the $\Delta^P+\Delta^u$ decomposition, worked block-averaging example.
- [[Chernozhukov Wuthrich Zhu 2017 - Rhode Island Application and Simulations]] — CONTAINS: Rhode Island data and set-up, Table 1 placebo p-values, Figure 4 residuals, Table 2, Figure 5 intervals, Figure 6 leave-one-out, Figure 1 and I.1 size results, Appendix G design and DGP table, Tables I.1-I.4 (misspecified cells in full), Figure I.2 power, worked $1/25$ floor example.

## Sources
- [[raw/1712.09089 Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls.md]] — arXiv:1712.09089v10 (20 May 2021), 102 PDF pages; main text, figures, tables and Appendices A-D, G and I read; E, F and H only in part. Sole source.

## See Also
- [[Synthetic Control]], [[Synthetic Control Inference and Diagnostics]] — the method and the cross-unit placebo test this paper replaces.
- [[Conformal Prediction - Overview]] — the conformal ideas adapted here to time series.
- [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]] — experimental synthetic control designs whose exact test rests on Theorem D.1.
- [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]], [[Chen et al 2023 - Supergeo Design - Overview]] — randomized geo designs with assignment-based inference.
