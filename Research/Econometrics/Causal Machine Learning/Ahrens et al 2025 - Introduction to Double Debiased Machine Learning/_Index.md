---
title: "Index: Ahrens et al 2025 - Introduction to Double Debiased Machine Learning"
tags:
  - type/index
  - source/ingested
  - topic/causal-inference
  - topic/machine-learning
  - topic/semiparametric-inference
parent: "[[../_Index|Causal Machine Learning]]"
date_updated: 2026-12-03
concept_count: 8
---

# Ahrens et al 2025 - Introduction to Double Debiased Machine Learning

> [!abstract] Routing Summary
> This folder captures Ahrens, Chernozhukov, Hansen, Kozbur, Schaffer & Wiemann (arXiv 2504.08324, 2025; v2 2026), *An Introduction to Double/Debiased Machine Learning*: a tutorial for applied researchers that frames DML around regularization bias and overfitting bias, catalogues orthogonal scores, shows how to build new ones, and works through two simulations and two applications (staggered adoption with group-time ATTs; text controls in a monopsony study) before giving implementation guidance. It complements, and does not restate, the cluster's Chernozhukov et al. (2018) notes. It contains 7 notes plus the overview and this index.
> - Need the paper on one page, the Source Map or the reading for ad lift, geo rollouts and MMM? → [[Ahrens et al 2025 - Introduction to Double Debiased Machine Learning - Overview]]
> - Need the plug-in expansion, the two biases, the DML estimator, the variance formula, Algorithm 1 or Remarks 1-3? → [[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]]
> - Need an orthogonal score for a regression coefficient, PLR, IV, ATE, PLIV, average derivative, ATT, LATE or fixed effects? → [[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]]
> - Need to build an orthogonal score for a new target, Riesz representers or calibration? → [[Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers]]
> - Need the many-instrument or 401(k) ATE simulation numbers (Tables 2-3)? → [[Ahrens et al 2025 - Many-Instrument and ATE Simulations]]
> - Need DML for staggered DiD, the group-time ATT score, median aggregation or Table 4? → [[Ahrens et al 2025 - Hospital Admission and Split Variability]]
> - Need how much the learner matters, cross-fitted $R^2$, the CVC test or stacking (Tables 5-6)? → [[Ahrens et al 2025 - Monopsony, Learner Choice and Stacking]]
> - Need the recommended practice on folds, repetitions, learners, reporting and the caveats? → [[Ahrens et al 2025 - Implementation Guidance and Caveats]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Framing, marketing reading | [[Ahrens et al 2025 - Introduction to Double Debiased Machine Learning - Overview]] | overview | [[Neyman Orthogonality]], [[Cross-Fitting and Sample Splitting]] | learner estimates -3.9 to 2.1; stacked -0.0544 (0.0198) |
| Two biases and the estimator | [[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]] | method | overview | orthogonality removes regularization bias, cross-fitting removes overfitting bias; rate $o(n^{-1/4})$; sandwich variance (19) |
| Orthogonal scores | [[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]] | reference | two biases | Table 1 (six targets), App. C (ATT, LATE, PLIV, FE); AIPW bias is $-\lambda^2\mathbb E[\Delta\alpha\Delta\ell]$ |
| Constructing scores | [[Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers]] | method | scores | $\psi=m+\sum_h\alpha^{(h)}(A^{(h)}-\gamma^{(h)})$; IPW becomes AIPW |
| Simulations | [[Ahrens et al 2025 - Many-Instrument and ATE Simulations]] | example | two biases, scores | many IV: coverage 0 without cross-fitting, 0.959 DML; ATE: bias 47.3 DML vs 595-756 RA/IPW |
| Staggered DiD application | [[Ahrens et al 2025 - Hospital Admission and Split Variability]] | application | scores, [[Doubly-Robust Estimands for ATT(g,t)]] | split range 3204-3486; median aggregation (23); DML 937 vs parametric 2534 |
| Learner choice | [[Ahrens et al 2025 - Monopsony, Learner Choice and Stacking]] | application | two biases | XGBoost $R^2$ about 85%/74%; CVC keeps XGB2, XGB3; stacking -0.0544 |
| Guidance | [[Ahrens et al 2025 - Implementation Guidance and Caveats]] | reference | all of the above | $K=5$ or 10; repeat and take the median; diverse learners; report diagnostics |

## Notes

- [[Ahrens et al 2025 - Introduction to Double Debiased Machine Learning - Overview]] — CONTAINS: research question, relation to the vault's 2018 DML notes, seven contributions, headline numbers, Source Map, relevance to observational ad lift, text features, staggered geo rollouts and MMM diagnostics, contrast with the Pennsylvania bonus "learner is second-order" result.
- [[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]] — CONTAINS: moment framework (2), three sources of high-dimensional nuisances, plug-in expansion (14), definitions of regularization and overfitting bias, $n^{-1/4}$ benchmark and learner caveats, orthogonality (15)-(16), cross-fitting (17), cross-fitted residuals as CV errors, DML estimator (18), variance (19), Algorithm 1, Remarks 1-3.
- [[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]] — CONTAINS: Table 1 in full, Examples 1-4 with naive vs orthogonal scores and the App. A derivative checks, IPW and RA as non-orthogonal, AIPW second-order theorem, App. C table (weighted potential outcome, ATT, LATE, PLIV, flexible PLIV, first-differenced FE) with relevance conditions.
- [[Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers]] — CONTAINS: App. B setting, eq. (25), adjustment factor (26)-(27), orthogonalised score (28) with proof idea, IPW-to-AIPW derivation, Remark 4 (Riesz representer, auto-DML), Remark 5 (calibrated Riesz representer), mean-under-treatment worked example.
- [[Ahrens et al 2025 - Many-Instrument and ATE Simulations]] — CONTAINS: many-IV design, estimators and tuning, Table 2, SSIV and jackknife IV links; 401(k) calibration, RA score (20), Table 3, footnote 14 coverage; comparison table of which bias dominates.
- [[Ahrens et al 2025 - Hospital Admission and Split Variability]] — CONTAINS: HRS sample, ATT(g,t) target (21) and identification, score (22), $K=15$ and forest settings, split variability, median aggregation (23), Table 4 selected cells, parametric AIPW comparison, event-time aggregation (24), Fig. 3 reading, other-learner results.
- [[Ahrens et al 2025 - Monopsony, Learner Choice and Stacking]] — CONTAINS: MTurk data and PLR model, DeBERTa/LoRA text embeddings, DML settings, Table 5 in full, learner specifications, cross-fitted $R^2$, CVC test definition, stacking by constrained least squares, Table 6, authors' takeaways.
- [[Ahrens et al 2025 - Implementation Guidance and Caveats]] — CONTAINS: pre-estimation stance, recommendations table (score, cross-fitting, folds, $K$, repetitions, learners, diagnostics, benchmarks, reporting), Velez (2024) on folds, caveats (tree learners, sensitivity analysis, dependence, calibration), conclusion, lift-study checklist.

## Sources
- [[raw/2504.08324 Ahrens et al 2025 - Introduction to Double Debiased Machine Learning.md]] — arXiv:2504.08324v2 (v1 11 Apr 2025; v2 12 Feb 2026), 60 pp.; main text pp. 1-42 and appendices pp. 43-51 read in full, references pp. 51-60 not read. Sole source.

## See Also
- [[Causal Machine Learning - Overview]], [[Regularization Bias and the Partially Linear Model]], [[DML Estimators for ATE and the Interactive Model]] — the 2018 theory this tutorial builds on.
- [[Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview]] — sibling source folder in this cluster.
- [[Dillon et al - Observed Confounding and Double ML for Ad Spend]] — DML for advertising.
