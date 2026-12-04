---
title: "Ahrens et al 2025 - Implementation Guidance and Caveats"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/machine-learning
  - topic/semiparametric-inference
  - type/reference
  - doc/paper
source: "[[raw/2504.08324 Ahrens et al 2025 - Introduction to Double Debiased Machine Learning.md]]"
source_location: "Sec. 7, pp. 39-42; also Sec. 1, pp. 5-8; Sec. 2.2 limitations, pp. 15-16; Remarks 1-2, p. 21; Sec. 5.1, p. 32; Sec. 6, pp. 38-39"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Ahrens et al 2025 - Introduction to Double Debiased Machine Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]]"
  - "[[Ahrens et al 2025 - Many-Instrument and ATE Simulations]]"
  - "[[Ahrens et al 2025 - Hospital Admission and Split Variability]]"
  - "[[Ahrens et al 2025 - Monopsony, Learner Choice and Stacking]]"
  - "[[Cross-Fitting and Sample Splitting]]"
used_by: []
aliases:
  - DML best practices
  - DML reporting checklist
---

# Ahrens et al 2025 - Implementation Guidance and Caveats

> [!summary]
> Section 7 turns the tutorial's examples into recommendations. Define the target and identification first; DML is an estimation tool, not an identification strategy. Form folds randomly but respect dependence (split by unit or cluster). Use $K=5$ or $10$ by default, more when $n$ is small, and check sensitivity to $K$; a higher-order analysis (Velez 2024) finds performance improving with $K$ up to $K=n$ with diminishing returns. Repeat cross-fitting and report the median and the spread. Treat learner choice as first-order: try a diverse set including parametric baselines, use cross-fitted $R^2$ and CVC or stacking, and report the candidates, tuning and diagnostics. Caveats: off-the-shelf tree and forest defaults may not deliver the needed rates, finite-sample behaviour is sensitive to many choices, unobserved confounding needs sensitivity analysis, dependent data need care, and known functional restrictions or calibration can help.

## Overview

The guidance pulls together lessons from [[Ahrens et al 2025 - Many-Instrument and ATE Simulations]], [[Ahrens et al 2025 - Hospital Admission and Split Variability]] and [[Ahrens et al 2025 - Monopsony, Learner Choice and Stacking]]. It extends the 2018 recommendations recorded in [[Cross-Fitting and Sample Splitting]], which favour DML2, $K=4$ or $5$ and median aggregation.

## Main Content

### Before estimating

- DML is not a panacea and does not say which target to estimate or how it is identified (p. 40). It is useful only after the target parameter is defined and the assumptions are understood (p. 6, citing Heckman & Vytlacil 2007).
- Prefer well-defined flexible targets to convenient linear estimands that may lack a causal interpretation (TWFE DiD, regressions with several treatments, IV with covariates; p. 8).

### Recommendations

| Choice | Recommendation | Basis in the paper |
|---|---|---|
| Score | Use a Neyman orthogonal score; never plug ML nuisances into IPW or regression adjustment | Example 4; Table 3 |
| Cross-fitting | Always cross-fit; orthogonality without it often fails | Sec. 2.3.2; Table 2 |
| Fold formation | Random, but by unit in panels, by cluster with clustered data, blocked for weak time dependence | Remark 1; Secs. 5-6 |
| Number of folds $K$ | Fixed-$K$ asymptotics favour small $K$; Velez (2024) finds gains up to $K=n$ with diminishing returns; $K=5$ or $10$ worked well in simulations; pick a round number given compute; larger $K$ when $n$ is small; check sensitivity | p. 40; $K=15$ in Sec. 5 |
| Repetitions | Repeat the random split, report summaries (median), and use the spread as a diagnostic | Sec. 5.1, eq. (23) |
| Learners | A diverse candidate set: parametric (linear, logistic), regularised regression, trees and ensembles, neural networks; agreement gives confidence, divergence is a warning | Sec. 6; p. 40 |
| Diagnostics | Cross-fitted MSPE and $R^2$ per nuisance; CVC confidence set; stacking or single best | Sec. 6; p. 21 |
| Benchmarks | Compare with a parametric doubly robust estimator; with thin data it may be more precise | Sec. 5 |
| Reporting | Candidate learners, tuning, diagnostics, all repetitions (an appendix is fine) | p. 41 |

> [!theorem] Velez (2024) on the number of folds (as reported, p. 40)
> In a restricted class of models, a higher-order analysis finds that DML's performance improves with the number of folds, peaking at $K=n$, with diminishing returns. The tutorial does not present this as a general theorem; it uses it to argue that larger $K$ is not harmful and that $K=5$ or $10$ is a sensible default.

^thm-velez-folds

### Caveats and open problems (pp. 41-42)

- **Sensitivity to implementation.** Results can depend on how nuisances are estimated, $K$, the number of repetitions and tuning; finite-sample behaviour is not fully understood.
- **Learners without guarantees.** Random forests with default tuning may not converge fast enough (Chi et al. 2022); deep trees may fail to be pointwise consistent (Cattaneo, Klusowski & Yu 2025). Non-smooth or complex nuisances call for other approaches (Robins et al. 2017; Bradic et al. 2022; Zheng, Bonvini & Guo 2025).
- **Unobserved confounding.** Sensitivity analysis for omitted variables in causal ML (Chernozhukov et al. 2024) can be adapted to DML and to misspecification; see [[Sensitivity Analysis in Observational Studies]], [[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]] and [[Wang et al 2026 - OVB in DiD - Overview]].
- **Dependent data.** The choice of partitions and the effective sample size are unresolved challenges.
- **Functional restrictions and calibration.** Calibrating nuisance estimates (van der Laan, Luedtke & Carone 2025) uses the fact that $\eta_0=\mathbb E[Y\mid X]$ cannot be improved in MSPE by any transformation of itself; for a broad class of targets, calibrated DML is asymptotically normal even if only one nuisance attains the usual rate. Known restrictions (for example economically motivated shape constraints) reduce complexity and are a promising direction. Calibration of Riesz representers is in [[Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers]].
- **Alternatives to cross-fitting** exist for specific learners (Remark 2), see [[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]].

**Conclusion of the paper.** DML is not a foolproof mechanical procedure but a structured approach. With complex data it can be the primary analysis; otherwise it is a systematic robustness check.

## Examples

> [!example] Example: a DML lift-study checklist built from the tutorial
> (Application of the paper's guidance to marketing, not from the paper.) For an observational estimate of the effect of exposure to a campaign on conversions with user-level controls:
> 1. State the estimand (ATE or ATT of exposure) and why exposure is as good as random given the controls; plan a sensitivity analysis.
> 2. Use the AIPW (or ATT) score; check propensity overlap.
> 3. Cross-fit with $K=5$, folds by user (or household or geo if those are the clusters); repeat 5-10 times; report the median and the spread.
> 4. Fit a logistic or linear baseline, a lasso, a forest and a boosted model for each nuisance; report cross-fitted $R^2$ (or log loss) per nuisance; stack or use the CVC set.
> 5. Report all learners' estimates in an appendix; if they disagree, say which ones predict well and why those are trusted.

## Connections

- 2018 practical recommendations: [[Cross-Fitting and Sample Splitting]].
- Model averaging background: [[Stacking and Predictive Model Averaging]].
- Overlap problems that inflate split-to-split variability: [[Common Support and Overlap]].
- Experiments as the case with a known propensity: [[Geo-Experiment Methodology - Overview]].

## See Also

- [[Ahrens et al 2025 - Introduction to Double Debiased Machine Learning - Overview]]
- [[Causal Machine Learning - Overview]]
