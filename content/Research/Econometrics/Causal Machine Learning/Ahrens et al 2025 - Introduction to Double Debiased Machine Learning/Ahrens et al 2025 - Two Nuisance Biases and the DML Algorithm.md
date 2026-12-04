---
title: "Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/machine-learning
  - topic/semiparametric-inference
  - type/method
  - doc/paper
source: "[[raw/2504.08324 Ahrens et al 2025 - Introduction to Double Debiased Machine Learning.md]]"
source_location: "Sec. 1, pp. 3-5; Sec. 2.1, eq. (2), p. 9; Sec. 2.2, eqs. (13)-(14), pp. 13-16; Sec. 2.3, eqs. (15)-(17), Remarks 1-2, pp. 16-21; Sec. 3, eqs. (18)-(19), Remark 3, Algorithm 1, pp. 22-23"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Ahrens et al 2025 - Introduction to Double Debiased Machine Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Ahrens et al 2025 - Introduction to Double Debiased Machine Learning - Overview]]"
  - "[[Neyman Orthogonality]]"
  - "[[Cross-Fitting and Sample Splitting]]"
  - "[[Regularization Bias and the Partially Linear Model]]"
used_by:
  - "[[Ahrens et al 2025 - Hospital Admission and Split Variability]]"
  - "[[Ahrens et al 2025 - Implementation Guidance and Caveats]]"
  - "[[Ahrens et al 2025 - Many-Instrument and ATE Simulations]]"
  - "[[Ahrens et al 2025 - Monopsony, Learner Choice and Stacking]]"
  - "[[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]]"
aliases:
  - regularization bias and overfitting bias
  - own-observation bias in nuisance estimation
  - DML Algorithm 1 (Ahrens et al)
---

# Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm

> [!summary]
> The tutorial organises DML around a single expansion of the plug-in estimator. Its first-order nuisance term, $J^{-1}n^{-1/2}\sum_i\partial_\eta m(W_i;\theta_0,\eta_0)[\hat\eta-\eta_0]$, does not vanish with machine-learned nuisances for two reasons: **regularization bias** (shrinkage makes $\hat\eta-\eta_0$ systematically non-zero, and $\partial_\eta m$ is not mean zero) and **overfitting bias** ($\hat\eta$ was fitted on the same $W_i$ at which the moment is evaluated, so the product is not mean zero even if each factor is). A Neyman orthogonal score makes $\mathbb E[\partial_\eta m]=0$; cross-fitting makes $\hat\eta$ independent of the $W_i$ it is evaluated at. With both, plus nuisance error of order $o(n^{-1/4})$, the DML estimator is root-$n$ normal with a sandwich variance computed as if $\eta_0$ were known.

## Overview

The general theory is in [[Neyman Orthogonality]] and [[Cross-Fitting and Sample Splitting]], and the canonical partially linear illustration in [[Regularization Bias and the Partially Linear Model]]. This note records the tutorial's own decomposition, its vocabulary, and the remarks that go beyond the 2018 paper (dependence, alternatives to cross-fitting, efficiency).

## Main Content

### The framework

The target $\theta_0$ (dimension $d_\theta$) and nuisance $\eta_0$ satisfy an exactly identified moment condition (eq. (2)):

$$
\mathbb E\big[m(W;\theta_0,\eta_0)\big]=0 .
$$

Data are i.i.d. draws $W_1,\dots,W_n$; panels are handled by letting $W_i$ hold a unit's whole history, $W_i=(Y_{it},D_{it},X_{it})_t$, and clustering at the unit (footnote 4). High-dimensional nuisances arise in three ways (p. 3): few variables but no credible parametric model; many variables entering linearly; many variables entering through unknown functions. The paper's example of the last case is rainfall-based instruments, where the first stage is an unknown function of many weather variables. Weakly identified extensions are cited, not treated (footnote 5).

The **plug-in estimator** (13) solves $\frac1n\sum_i m(W_i;\hat\theta,\hat\eta)=0$ with $\hat\eta$ estimated on the full sample.

### The expansion and the two biases

> [!theorem] Plug-in expansion (eq. (14))
> With $J=\mathbb E[\partial_\theta m(W;\theta_0,\eta_0)]$, a Taylor expansion gives
> $$
> \sqrt n(\hat\theta-\theta_0)=-J^{-1}\frac1{\sqrt n}\sum_{i=1}^n m(W_i;\theta_0,\eta_0)\;-\;\underbrace{J^{-1}\frac1{\sqrt n}\sum_{i=1}^n\partial_\eta m(W_i;\theta_0,\eta_0)\,[\hat\eta-\eta_0]}_{(\star)}\;+\;\text{higher-order terms}.
> $$
> The first term obeys a CLT. With a low-dimensional parametric nuisance, $(\star)$ is handled by a variance adjustment (Newey & McFadden 1994, Sec. 6). With high-dimensional or machine-learned nuisances, $(\star)$ can diverge.

^thm-plugin-expansion

> [!definition] Regularization bias and overfitting bias
> **Regularization bias** is the direct effect of nuisance error on the moment, $m(W;\theta_0,\hat\eta)$ versus $m(W;\theta_0,\eta_0)$. Learners trade bias for variance, so $\hat\eta-\eta_0$ is not mean zero, and if $\partial_\eta m$ is not mean zero either, $(\star)$ drifts at rate $\sqrt n$ times the nuisance bias.
>
> **Overfitting bias** (also called own-observation bias) arises because $\hat\eta$ depends on the very observations $W_i$ that enter the sample moment. The product $\partial_\eta m(W_i)[\hat\eta-\eta_0]$ can then fail to be mean zero even when each factor is.

^def-two-biases

The fix for each is separate:

| Bias | Cause | Remedy | Sec. 4 simulation where it dominates |
|---|---|---|---|
| Regularization | $\mathbb E[\partial_\eta m]\neq0$ and biased $\hat\eta$ | Neyman orthogonal score: $\mathbb E[\partial_\eta m]=0$ | 401(k)-calibrated ATE |
| Overfitting | $\hat\eta$ depends on $W_i$ | cross-fitting: $\hat\eta$ for $W_i$ is fitted without $W_i$ | many instruments |

Footnote 1 lists the other names for orthogonal scores: locally robust moments, debiased moments, influence functions, pathwise derivatives.

**Higher-order terms.** A sufficient condition is $\sqrt n\,\|\hat\eta-\eta_0\|^2\to_p0$, so the commonly cited benchmark is a nuisance rate faster than $n^{-1/4}$ (footnote 9). The paper lists learners with such guarantees under conditions (lasso under sparsity; neural networks per Farrell, Liang & Misra 2021b and Schmidt-Hieber 2020; random forests with honesty per Wager & Athey 2018 and Athey, Tibshirani & Wager 2019) and limits: off-the-shelf defaults can void the guarantees, trees without suitable depth or subsampling choices can be pointwise inconsistent or slow in $L_2$ (Chi et al. 2022; Cattaneo, Klusowski & Yu 2025), and for fully nonparametric high-dimensional $\eta_0$ no method attains $n^{-1/4}$ (p. 16).

### Orthogonality and cross-fitting

> [!definition] Neyman orthogonality (eq. (15))
> $$
> \frac{\partial}{\partial\lambda}\,\mathbb E\big[m(W;\theta_0,\eta_0+\lambda(\eta-\eta_0))\big]\Big|_{\lambda=0}=0\quad\text{for all }\eta\text{ in the nuisance space}.
> $$
> It implies (eq. (16)) that $\sqrt n\cdot\frac1n\sum_i\partial_\eta m(W_i;\theta_0,\eta_0)[\hat\eta-\eta_0]\approx0$.

^def-neyman-orth-ahrens

The tutorial adds two practical readings (p. 17). First, inference does not depend on the detailed properties of $\hat\eta$, only on its rate. Second, orthogonal scores are useful even with low-dimensional parametric nuisances, because they remove the need for variance corrections or resampling. Intuition (p. 19): an orthogonal score uses only the variation in $Y$ and $D$ that is mean-independent of $X$, and errors in one nuisance are offset by the other; a non-orthogonal score behaves like a regression with an omitted variable (see [[Omitted Variables Bias]]).

**Cross-fitting** (eq. (17)) splits the sample into $K$ folds $I_1,\dots,I_K$, fits $\hat\eta_{-k}$ on the complement of fold $k$, and solves
$$
\frac1n\sum_{k=1}^K\sum_{i\in I_k}m(W_i;\hat\theta,\hat\eta_{-k})=0 .
$$
Rotating the folds restores full-sample efficiency. Orthogonality alone is not enough, and the simulations show that cross-fitting with a non-orthogonal score helps little while orthogonality without cross-fitting often fails; both together were the most robust (p. 21).

**A free diagnostic.** The cross-fitted residuals are exactly $K$-fold cross-validation errors, so out-of-sample mean squared prediction error and $R^2$ for each nuisance come at no extra cost (p. 21). Section 6 uses them to rank learners ([[Ahrens et al 2025 - Monopsony, Learner Choice and Stacking]]).

### The estimator and its variance

> [!theorem] DML estimator and variance (eqs. (18)-(19))
> The DML estimator $\hat\theta_{\mathrm{DML}}$ solves $\frac1n\sum_k\sum_{i\in I_k}m(W_i;\hat\theta_{\mathrm{DML}},\hat\eta_{-k})=0$. Under the paper's conditions, $\sqrt n\,\hat\Sigma^{-1/2}(\hat\theta_{\mathrm{DML}}-\theta_0)\to N(0,I)$ with
> $$
> \hat\Sigma=\hat J^{-1}\Big(\frac1n\sum_{k}\sum_{i\in I_k}m(W_i;\hat\theta_{\mathrm{DML}},\hat\eta_{-k})\,m(W_i;\hat\theta_{\mathrm{DML}},\hat\eta_{-k})'\Big)\hat J^{-1\prime},\qquad \hat J=\frac1n\sum_k\sum_{i\in I_k}\partial_\theta m(W_i;\theta,\hat\eta_{-k})\big|_{\theta=\hat\theta_{\mathrm{DML}}}.
> $$
> Standard errors are $\sqrt{\operatorname{diag}(\hat\Sigma)/n}$: computed as if the nuisance were known, heteroskedasticity-robust in cross-sections and clustered in panels.

^thm-dml-estimator-variance

> [!definition] Algorithm 1 (generic DML)
> **Input:** sample $\{W_i\}$, an orthogonal score $m$, a nuisance estimator, a number of folds $K$.
> 1. Randomly split the indices into $K$ folds $I_1,\dots,I_K$.
> 2. For each $k$, compute $\hat\eta_{-k}$ from the observations outside $I_k$.
> 3. Solve (18) for $\hat\theta_{\mathrm{DML}}$.
> 4. Compute $\hat\Sigma$ by (19).
>
> The design choices left open (fold scheme, $K$, learners, repetitions) are the subject of Sec. 7, see [[Ahrens et al 2025 - Implementation Guidance and Caveats]].

^alg-dml-generic

### Remarks beyond the core theorem

- **Remark 1, dependence.** In fixed-$T$ panels, partition by unit, not by observation. Multiway clustering is in Chiang et al. (2022); time series and dynamic panels with weak dependence in Semenova et al. (2023) and Ballinari & Wehrli (2025).
- **Remark 2, alternatives to cross-fitting.** Estimators tailored to a learner can avoid splitting (lasso-based post-selection and debiased lasso work by Belloni, Chernozhukov, Hansen and others, van de Geer et al. 2014, Javanmard & Montanari 2014, Zhang & Zhang 2014; neural networks in Farrell, Liang & Misra 2021b; Wiemann 2026). Few machine learning tools have such results; in the authors' simulations (Ahrens et al. 2025) DML with flexible learners performed similarly when those estimators' conditions held and better otherwise.
- **Remark 3, efficiency.** DML is semiparametrically efficient when the orthogonal score equals the efficient influence function. The scores in Examples 1-3 are efficient under homoskedasticity; the ATE score and the group-time ATT score are efficient.

## Examples

> [!example] Example: why overfitting bias survives a mean-zero error
> (An illustration, not from the paper.) Take a nuisance fit that interpolates its training data, so that at each training point $\hat\eta(X_i)$ is pulled toward the realised $Y_i$. Even if $\hat\eta-\eta_0$ averages to zero over new points, at the training points it is positively correlated with the noise in $Y_i$, which also enters $m(W_i)$. The cross term then has a non-zero mean that grows with the learner's flexibility, which is the many-instrument problem of Sec. 4.1: a 200-instrument first stage carries the endogenous noise into the fitted values. Evaluating each $W_i$ with a fit from other folds breaks that correlation.

## Connections

- Formal statements of orthogonality, rate conditions and DML1/DML2: [[Neyman Orthogonality]], [[Cross-Fitting and Sample Splitting]].
- The canonical bias picture in the partially linear model: [[Regularization Bias and the Partially Linear Model]].
- The scores to plug into Algorithm 1: [[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]]; how to build a new one: [[Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers]].
- Honest forests as nuisance learners: [[Honest Trees and Causal Forests]].

## See Also

- [[Ahrens et al 2025 - Many-Instrument and ATE Simulations]] — each bias isolated in a simulation.
- [[Causal Machine Learning - Overview]]
