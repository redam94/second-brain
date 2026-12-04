---
title: "Ahrens et al 2025 - Introduction to Double Debiased Machine Learning - Overview"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/machine-learning
  - topic/semiparametric-inference
  - topic/treatment-effects
  - type/overview
  - doc/paper
source: "[[raw/2504.08324 Ahrens et al 2025 - Introduction to Double Debiased Machine Learning.md]]"
source_location: "Whole paper, arXiv:2504.08324v2 (PDF dated 16 Feb 2026): main text pp. 1-42 (Secs. 1-7, Tables 1-6, Figs. 1-3), appendices pp. 43-51 (A, B, C); references pp. 51-60 not read"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Ahrens et al 2025 - Introduction to Double Debiased Machine Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Causal Machine Learning - Overview]]"
  - "[[Neyman Orthogonality]]"
  - "[[Cross-Fitting and Sample Splitting]]"
  - "[[Regularization Bias and the Partially Linear Model]]"
  - "[[DML Estimators for ATE and the Interactive Model]]"
used_by:
  - "[[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]]"
aliases:
  - Ahrens et al 2025
  - DML tutorial for applied economists
---

# Ahrens et al 2025 - Introduction to Double Debiased Machine Learning - Overview

> [!summary]
> Ahrens, Chernozhukov, Hansen, Kozbur, Schaffer & Wiemann (arXiv 2025, v2 2026) is a tutorial on Double/Debiased Machine Learning (DML) for applied economists. It recasts DML around **two biases** that appear when nuisance functions are estimated with flexible learners: *regularization bias* (the direct effect of nuisance error on the moment) and *overfitting bias* (the nuisance fit being correlated with the observations it is evaluated on). Neyman orthogonal scores remove the first to first order and cross-fitting removes the second; together with a rate of roughly $n^{-1/4}$ for the nuisances they give a root-$n$, asymptotically normal estimator whose standard errors ignore nuisance estimation. What the tutorial adds to the vault's existing DML notes is a catalogue of orthogonal scores for six targets, a recipe for constructing new ones (Riesz representers), two simulations isolating the two biases, a staggered-adoption DiD application showing split-to-split variability, a text-data application showing how much the learner can matter (estimates from -3.9 to 2.1 across 12 learners), and concrete guidance: repeat cross-fitting and take the median, use a diverse set of learners including parametric baselines, check cross-fitted $R^2$, use the CVC test or stacking, and report everything.

## Overview

**What the paper asks.** How should an applied researcher do inference on a low-dimensional target $\theta_0$ defined by a moment condition $\mathbb E[m(W;\theta_0,\eta_0)]=0$ when the nuisance $\eta_0$ (conditional expectations, propensity scores, optimal instruments) is high-dimensional and best estimated with machine learning? And what choices in practice (score, folds, learners, repetitions, diagnostics) does the theory leave open?

**What is already in the vault.** The core theory from Chernozhukov et al. (2018) is in [[Causal Machine Learning - Overview]], [[Regularization Bias and the Partially Linear Model]], [[Neyman Orthogonality]], [[Cross-Fitting and Sample Splitting]] and [[DML Estimators for ATE and the Interactive Model]]; heterogeneous effects are in [[R-Learner and Orthogonal CATE Estimation]]. The notes in this folder do not restate that material. They record the tutorial's framing, its tables of scores and its constructive appendix, its four worked examples with numbers, and its recommendations.

**Stance.** The authors stress that DML is useful only after the target parameter is defined and the identifying assumptions are understood (p. 6); DML does not say what to estimate or why it is identified (p. 40). It also connects to the literature showing that convenient linear estimands (TWFE DiD, regressions with several treatments, IV with covariates) may lack a causal reading, a motivation for estimating flexible, well-defined targets instead (p. 8).

## Main Content

### What the tutorial adds

1. **Two named biases.** The plug-in expansion's first-order nuisance term diverges for two separate reasons, each with its own remedy. See [[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]].
2. **A table of orthogonal scores** for linear-regression coefficients, the partially linear model, linear IV, the ATE, partially linear IV and the average structural derivative (Table 1), plus Appendix C scores for weighted average potential outcomes, the ATT, LATE, flexible partially linear IV and fixed-effects panels. See [[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]].
3. **A recipe for building orthogonal scores** from any identifying moment by adding a "partialling-out" correction per nuisance, with the adjustment factors identified as Riesz representers and an optional calibration step. See [[Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers]].
4. **Two simulations** that separate the biases: many weak instruments (overfitting bias dominates; cross-fitting is what matters) and an ATE design calibrated to 401(k) data (regularization bias dominates; orthogonality is what matters). See [[Ahrens et al 2025 - Many-Instrument and ATE Simulations]].
5. **Staggered adoption with DML.** Callaway-Sant'Anna group-time ATTs as DML targets in an application to hospital admission and out-of-pocket medical spending, with five random splits, median aggregation and a parametric AIPW comparison. See [[Ahrens et al 2025 - Hospital Admission and Split Variability]].
6. **Learner choice is first-order.** Reanalysis of a text-heavy monopsony study with 12 learners, cross-fitted $R^2$, the cross-validation with confidence (CVC) test and stacking. See [[Ahrens et al 2025 - Monopsony, Learner Choice and Stacking]].
7. **Recommended practice and caveats.** See [[Ahrens et al 2025 - Implementation Guidance and Caveats]].

### Headline numbers

| Item | Value | Where |
|---|---|---|
| Nuisance rate benchmark | faster than $n^{-1/4}$ | Sec. 2.2, p. 15 |
| Many-IV simulation, 95% coverage | 2SLS 0.000; boosted first stage without cross-fitting 0.000; split-sample IV 0.938; DML with boosted trees 0.959 | Table 2 |
| ATE simulation (true ATE about 6,889), bias | DML 47.3; regression adjustment (cross-fitted) 594.9; IPW (cross-fitted) 756.4; AIPW without cross-fitting 142.0 | Table 3 |
| Hospital admission, group 9 first-period effect | 3204 to 3486 across five splits, about 30% of its standard error | Sec. 5.1, Table 4 |
| Monopsony, 12 learners | point estimates from -3.9 to 2.1 | Table 5 |
| Monopsony, stacking | $\hat\theta=-0.0544$ (se 0.0198), elasticity about 0.054 | Table 6 |

### Source Map

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1 (pp. 1-8) | motivation via Dube et al. (2020), two biases in brief, roadmap, literature | this note; [[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]] |
| Sec. 2.1 (pp. 9-12), Examples 1-4 | moment-condition framework; linear regression, PLR, linear IV and ATE scores | [[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]] |
| Secs. 2.2-2.3, 3 (pp. 13-23), Remarks 1-3, Algorithm 1 | plug-in expansion (14), the two biases, orthogonality (15)-(16), cross-fitting (17), DML estimator (18), variance (19) | [[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]] |
| Table 1 (p. 19); Apps. A, C (pp. 43-44, 47-51) | six orthogonal scores and their verification; ATT, LATE, PLIV, FE scores | [[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]] |
| App. B (pp. 44-47), Remarks 4-5 | constructing orthogonal scores, Riesz representers, calibration | [[Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers]] |
| Sec. 4 (pp. 24-29), Tables 2-3, Figs. 1-2 | many-instrument and 401(k)-calibrated ATE simulations | [[Ahrens et al 2025 - Many-Instrument and ATE Simulations]] |
| Sec. 5 (pp. 29-35), Table 4, Fig. 3 | staggered adoption, hospital admission, median aggregation | [[Ahrens et al 2025 - Hospital Admission and Split Variability]] |
| Sec. 6 (pp. 35-39), Tables 5-6 | monopsony on MTurk, text embeddings, 12 learners, CVC, stacking | [[Ahrens et al 2025 - Monopsony, Learner Choice and Stacking]] |
| Sec. 7 (pp. 39-42) | folds, repetitions, learners, reporting; caveats | [[Ahrens et al 2025 - Implementation Guidance and Caveats]] |
| References (pp. 51-60) | bibliography | not read |
| (not in paper) | reading for MMM, geo tests and ad lift | the section below |

### Relevance to marketing measurement

- **Observational ad lift with rich controls.** The partially linear and interactive models are the natural DML targets for "effect of exposure or spend given everything the planner knew"; [[Dillon et al - Observed Confounding and Double ML for Ad Spend]] is the vault's marketing instance. The tutorial's ATE simulation is a warning for practitioners who plug a random forest into IPW or a regression-adjustment estimator: without an orthogonal score, bias was about 600-750 against a true effect of about 6,900 and coverage fell to 0.82-0.85.
- **Learner choice is not a detail.** The monopsony example is the closest analogue to marketing data with text or creative features (ad copy, product descriptions, search queries as controls): different reasonable learners gave estimates of opposite sign. Cross-fitted $R^2$ for the outcome and the treatment (spend or exposure) is cheap to report and was the clearest signal of which estimates to trust. The same CVC and stacking tools apply to the nuisance models in any DML lift study; compare [[Stacking and Predictive Model Averaging]].
- **Geo and staggered rollouts.** Campaigns launched market by market are staggered adoption designs. Section 5 shows how to estimate group-time ATTs with flexible covariate adjustment and why the split should be repeated; see [[Doubly-Robust Estimands for ATT(g,t)]] and [[Difference-in-Differences with Multiple Time Periods - Overview]]. With few geos, the paper's own finding applies: DML can be much less precise than a parametric doubly robust estimator when cells are small, so use it as a robustness check.
- **MMM diagnostics.** An MMM is not a DML estimator, but the tutorial's reporting standard (several learners, out-of-sample fit for each nuisance, repeated splits, all results in an appendix) is a template for robustness checks on any model whose causal reading rests on adjustment for confounders. Time-series dependence needs blocked folds (Remark 1); see [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview]].

## Examples

> [!example] Example: when does a parametric benchmark win?
> In Section 5, for event time -3 only one cohort (163 treated, 65 never-treated households) contributes. DML's interval there is much wider than the parametric AIPW interval of Sant'Anna & Zhao (2020). The authors read this as functional-form restrictions doing work when data are thin, not as a failure of DML. The practical rule is to report both and to treat agreement as reassurance.

## Connections

- Theory this tutorial builds on: [[Neyman Orthogonality]], [[Cross-Fitting and Sample Splitting]], [[Regularization Bias and the Partially Linear Model]], [[DML Estimators for ATE and the Interactive Model]].
- Doubly robust structure across the vault: [[Q - The Common Structure of Doubly-Robust Estimators]].
- Identification assumptions behind the ATE and ATT scores: [[Potential Outcomes Framework]], [[Conditional Independence Assumption]], [[Common Support and Overlap]].
- Sensitivity to unobserved confounding, which the paper recommends adapting to DML: [[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]], [[Sensitivity Analysis in Observational Studies]].
- A difference in emphasis: [[Causal Machine Learning - Overview]] records Chernozhukov et al.'s (2018) Pennsylvania bonus example, where learner choice was second-order. The tutorial's monopsony example shows that this need not hold: with text controls, the learner changed the sign of the estimate. The two are not in conflict; the tutorial's point is that the importance of the learner is an empirical question to check.

## See Also

- [[Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview]] — DML ideas carried to whole dose-response curves.
- [[Metalearners for CATE]] — learner-based estimators of heterogeneous effects.
- [[Instrumental Variables]], [[Local Average Treatment Effects]] — the IV targets in Table 1 and Appendix C.
