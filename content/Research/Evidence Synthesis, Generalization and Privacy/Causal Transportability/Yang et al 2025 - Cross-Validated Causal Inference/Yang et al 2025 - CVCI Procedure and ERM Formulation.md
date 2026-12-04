---
title: "Yang et al 2025 - CVCI Procedure and ERM Formulation"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/method
  - doc/paper
source: "[[raw/2511.00727 Yang et al 2025 - Cross-Validated Causal Inference.md]]"
source_location: "Sec. 1 (Eqs. 1-2), pp. 2-3; Sec. 2, pp. 4-5; Sec. 3.1-3.3 (Eqs. 3-11), pp. 5-9; App. B.1-B.2 CVCI implementation, p. 24; App. F (derivations, Lemma F.1), pp. 42-44; App. G.1 closed form, pp. 44-45"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Yang et al 2025 - Cross-Validated Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Yang et al 2025 - Cross-Validated Causal Inference - Overview]]"
  - "[[Potential Outcomes Framework]]"
used_by:
  - "[[Yang et al 2025 - Simulation Comparisons]]"
  - "[[Yang et al 2025 - LaLonde Case Study]]"
  - "[[Yang et al 2025 - Finite-Sample and Robustness Guarantees]]"
aliases:
  - CVCI cross-validation weight
  - CVCI empirical risk minimization
---

# Yang et al 2025 - CVCI Procedure and ERM Formulation

> [!summary]
> CVCI fits a full outcome model $\theta$ whose treatment coefficient $\beta(\theta)$ is the causal parameter, by minimizing $(1-\lambda)$ times an experimental loss $(\beta(\theta)-\hat\tau^{\mathrm{exp}})^2$ plus $\lambda$ times an observational loss (the model's fit to the observational data). Step 1 chooses $\lambda$ by K-fold cross-validation over the experimental data only, scoring each $\lambda$ by the squared gap between the held-out experimental estimate and the combined estimate fitted on the other folds plus all observational data. Step 2 refits with $\hat\lambda$ on everything. Without covariates the combined estimate is a convex combination of the two sample means; with a linear model it solves a linear system; in general it is any strongly convex smooth ERM.

## Overview

The experiment is assumed to be a valid randomized (or unconfounded) study; the observational data carry no assumptions at all. Three cases build up: no covariates (Sec. 3.1), a linear outcome model (Sec. 3.2), a general parametric model (Sec. 3.3).

## Main Content

### Setup and assumptions (Sec. 2)

Experimental units $X_i^{\mathrm{exp}}=(Y_i,W_i,Z_i)$, $i=1,\dots,N^{\mathrm{exp}}$, with outcome $Y\in\mathbb R$, treatment $W\in\{0,1\}$ and covariates $Z\in\mathbb R^{d_{\mathrm{exp}}}$; observational units $X^{\mathrm{obs}}$ likewise, with their own covariates. Potential outcomes $Y_i^s=Y_i^s(W_i)$, $s\in\{\mathrm{exp},\mathrm{obs}\}$.

> [!definition] Definition: Experimental assumptions and estimand (Yang et al 2025, Sec. 2)
> (1) $(Y(1),Y(0),W,Z)$ are iid from $P^{\mathrm{exp}}$; (2) no unobserved confounding, $(Y(1),Y(0))\perp W\mid Z$; (3) overlap, $P(W=1\mid Z)\in(0,1)$. The estimand is the ATE in the experimental population,
> $$
> \tau^\star:=\mathbb E\big[Y^{\mathrm{exp}}(1)-Y^{\mathrm{exp}}(0)\big].
> $$

^def-cvci-experimental-assumptions

"For the observational data, we impose no distributional assumptions. In particular, we permit unmeasured confounders and selection bias." The two sources may differ in covariate distribution (covariate shift) and outcome model (label shift), and the observational data may be non-iid, because they are used whole and only the experimental data are split. "If the observational data are highly biased, the final estimator will effectively ignore them. To benefit from incorporating observational data, we need them to meet a certain quality standard, though the quality threshold here is more flexible than existing methods."

### Case I: no covariates (Sec. 1, Sec. 3.1, App. F.1)

The illustration targets one mean, e.g. the control mean, with experimental and observational control units (as in LaLonde's observational control groups); the treated mean is handled the same way. The combined estimate is

$$
\hat\theta(\lambda)=(1-\lambda)\,\bar Y^{\mathrm{exp}}_C+\lambda\,\bar Y^{\mathrm{obs}}_C,\qquad\lambda\in[0,1],
$$

which is also the minimizer of $(1-\lambda)(\bar Y^{\mathrm{exp}}-\theta)^2+\lambda(\bar Y^{\mathrm{obs}}-\theta)^2$ (Eq. 3). With folds $B_1,\dots,B_K$ of the experimental sample,

$$
\hat\lambda=\arg\min_{\lambda\in[0,1]}\frac1K\sum_{k=1}^K\Big(\bar Y^{\mathrm{exp}}_{C,B_k}-\big[(1-\lambda)\bar Y^{\mathrm{exp}}_{C,-B_k}+\lambda\bar Y^{\mathrm{obs}}_C\big]\Big)^2 .
$$

The first term is the held-out estimate (one fold), the bracket is the combined estimate (the other $K-1$ folds plus all observational data). The final estimate is $\hat\theta(\hat\lambda)$ on all data. "If the experimental sample is large, then even if the bias in the observational sample is very small, as long as there is some bias we would like $\lambda$ to be close to zero. If on the other hand the bias in the observational sample is negligible, then we would like to choose $\lambda$ close to one."

Treated and control means can get separate $\hat\lambda$, or the difference in means can be combined as a whole: "When the observational treated and control groups have different levels of selection bias, separate estimation may be preferable as it allows each group to receive a different weight. When the biases in the two means may largely cancel, the alternative may be more effective."

**Closed form (from the proof of Prop. 6.1, App. G.1).** With equal folds, let $A$ be the full experimental mean, $A_k$ the fold means, $S=K^{-1}\sum_k(A_k-A)^2$ and $d=\bar Y^{\mathrm{obs}}-A$. Then

$$
\mathrm{CV}(\lambda)=S\Big(\frac{K-\lambda}{K-1}\Big)^2+\lambda^2d^2,
$$

and the CVCI estimate is $A+w(d)\,d$ with

$$
w(d)=\min\Big\{1,\ \frac{KS}{(K-1)^2d^2+S}\Big\}.
$$

This map from $\bar Y^{\mathrm{obs}}$ to the estimate is 1-Lipschitz (slope 1 where $w=1$, slope $w(2w/K-1)\in[-1,0]$ where $w<1$).

### Case II: linear outcome model (Sec. 3.2, App. F.3)

The observational outcome model is $\mathbb E(Y^{\mathrm{obs}}\mid W,Z)=\beta W+\theta_Z^\top Z$ with $\theta^\top=(\beta,\theta_Z^\top)$ and an intercept appended to $Z$. Two things change: the held-out estimate becomes any consistent experimental ATE estimator, and the combined estimate becomes the treatment coefficient of a model fitted with the combined loss.

> [!definition] Definition: CVCI combined estimate as weighted ERM (Yang et al 2025, Eqs. 7 and 9)
> $$
> \hat\theta(\lambda;X^{\mathrm{exp}},X^{\mathrm{obs}})=\arg\min_{\theta}\Big\{(1-\lambda)\,L^{\mathrm{exp}}\big(\beta(\theta);X^{\mathrm{exp}}\big)+\lambda\,L^{\mathrm{obs}}\big(\theta;X^{\mathrm{obs}}\big)\Big\},
> $$
> with experimental loss $L^{\mathrm{exp}}(\beta;X^{\mathrm{exp}})=(\beta-\hat\tau^{\mathrm{exp}}(X^{\mathrm{exp}}))^2$, which "evaluates the validity of the causal parameter", and observational loss, in the linear case
> $$
> L^{\mathrm{obs}}(\theta;X^{\mathrm{obs}})=\frac1{N^{\mathrm{obs}}}\sum_{i=1}^{N^{\mathrm{obs}}}\Big(Y_i^{\mathrm{obs}}-(W_i^{\mathrm{obs}},Z_i^{\mathrm{obs}\top})\,\theta\Big)^2,
> $$
> which "aims at the predictive fit of the full model on observational data". The causal estimate is $\beta(\hat\theta(\hat\lambda))$.

^def-cvci-weighted-erm

In the linear case the minimizer solves (Eq. 8)

$$
\Big((1-\lambda)e_1e_1^\top+\frac{\lambda}{N^{\mathrm{obs}}}\begin{bmatrix}W\\Z\end{bmatrix}\begin{bmatrix}W\\Z\end{bmatrix}^\top\Big)\theta=(1-\lambda)\,\hat\tau^{\mathrm{exp}}e_1+\frac{\lambda}{N^{\mathrm{obs}}}\begin{bmatrix}W\\Z\end{bmatrix}Y^{\mathrm{obs}} .
$$

"Intuitively, the first term on both sides regularizes the treatment coefficient toward the experimental estimate, while the second term on both sides fits the full model to the observational data." At $\lambda=0$ every solution has $\beta(\theta)=\hat\tau^{\mathrm{exp}}$; at $\lambda=1$ it is OLS on the observational data.

**Experimental estimators (Eqs. 5-6).** Each is an average $\hat\tau^{\mathrm{exp}}(X_{B_k})=|B_k|^{-1}\sum_{i\in B_k}\phi(X_i)$ with

| Estimator | $\phi(X_i)$ |
|---|---|
| Difference in means | $\dfrac{\lvert B_k\rvert}{\lvert\{j\in B_k:W_j=W_i\}\rvert}(2W_i-1)Y_i$ |
| Plug-in (outcome model $\hat\mu$) | $\hat\mu(1,Z_i)-\hat\mu(0,Z_i)$ |
| AIPW (propensity $\hat\pi$, known propensities allowed) | $\dfrac{W_i}{\hat\pi(Z_i)}(Y_i-\hat\mu(1,Z_i))+\hat\mu(1,Z_i)-\Big[\dfrac{1-W_i}{1-\hat\pi(Z_i)}(Y_i-\hat\mu(0,Z_i))+\hat\mu(0,Z_i)\Big]$ |

The squared loss is used because it is strongly convex in $\beta$ and has an additive structure for such averages: Lemma F.1 shows $(t-N^{-1}\sum_i f(x_i))^2$ and $N^{-1}\sum_i(t-f(x_i))^2$ differ only by a constant in $t$, so aggregate- and unit-level experimental losses give the same minimizer.

### Case III: general parametric model (Sec. 3.3)

Any outcome model $\theta\in\Theta$ with the causal parameter $\beta(\theta)$ a linear function of $\theta$, e.g. a partially linear model $\mathbb E(Y\mid W,Z)=\beta W+f_{\theta_Z}(Z)$ with a neural network $f$ (Robinson 1988), or $\theta$ a concatenation of nuisance parameters. The ERM is solved by gradient methods when no closed form exists. The observational loss must be strongly convex with bounded second and third derivatives (Assumption (OBS), see [[Yang et al 2025 - Finite-Sample and Robustness Guarantees]]): squared loss, ridge and $L_p$ losses with $p\ge3$ qualify; LASSO, elastic net and Huber do not.

> [!definition] Definition: CVCI weight selection (Yang et al 2025, Eqs. 10-11)
> $$
> \hat\lambda=\arg\min_{\lambda\in[0,1]}\frac1K\sum_{k=1}^K\Big(\hat\tau^{\mathrm{exp}}\big(X^{\mathrm{exp}}_{B_k}\big)-\beta\big(\hat\theta(\lambda;X^{\mathrm{exp}}_{-B_k},X^{\mathrm{obs}})\big)\Big)^2,
> $$
> the experimental loss on the held-out fold of the combined estimate fitted without that fold. "CV quantifies how well the estimated treatment effect aligns with experimental evidence."

^def-cvci-weight-selection

"When the causal estimate from the combined data is well aligned (consistent) with the experimental evidence, and more stable (with smaller variance because of observational data) across held-out splits, cross-validation favors those models. Otherwise, it reverts toward the experimental data to control for potential bias."

### Implementation used in the experiments (App. B.2, C.1, D.1)

- No covariates: Eq. (3) with leave-one-out cross-validation ($K=N^{\mathrm{exp}}$).
- With covariates: the closed form of Eq. (8); $\lambda$ on a grid of 50 values in $[0,1]$; 5-fold cross-validation stratified by treatment; AIPW with known propensity 0.5 and two-fold cross-fitting, or OLS, as the experimental estimator.
- The fold assignment is random, so $\hat\lambda$ and the estimate vary across splits; the LaLonde results average over 5,000 splits.

## Examples

> [!example] Example: The CVCI weight in the no-covariate case
> Take $K=5$ equal folds and suppose the fold-mean spread $S$ equals its expected value $(K-1)s^2=4s^2$, where $s$ is the standard error of the experimental mean. The weight formula becomes $w(d)=\min\{1,\ 5/(4(d/s)^2+1)\}$.
> - $d=s$ (observational mean one SE away): $w=5/5=1$, so the estimate is the observational mean.
> - $d=2s$: $w=5/17\approx0.29$, so the estimate moves $0.29\times2s\approx0.59s$ toward the observational mean.
> - $d=5s$: $w=5/101\approx0.05$, a shift of about $0.25s$.
>
> The shift $w(d)\,d$ rises and then falls back toward zero as the disagreement grows, so a wildly biased observational source is ignored. The value of $S$ and all numbers here are computed for illustration and do not appear in the paper.

## Connections

- The theory for this procedure: [[Yang et al 2025 - Finite-Sample and Robustness Guarantees]].
- Shrinkage toward the experimental estimate with a data-driven weight, without cross-validation: [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]], [[James-Stein Estimator]].
- Predictive cross-validation, which the paper deliberately replaces with a causal objective: [[Cross Validation Checking]], [[Stacking and Predictive Model Averaging]].

## See Also

- [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]]
- [[Yang et al 2025 - Simulation Comparisons]] — how the procedure performs.
