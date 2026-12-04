---
title: "Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/method
  - doc/paper
source: "[[raw/1603.09326 Athey Chetty Imbens Kang 2016 - Surrogate Index.md]]"
source_location: "Sec. 6.1-6.4 (Eqs. 6.1-6.5), pp. 27-30; GAIN specifications Sec. 7.2 (Eqs. 7.1-7.3), pp. 33-34"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Athey Chetty Imbens Kang 2016 - Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]]"
  - "[[Propensity Score and the Balancing Property]]"
used_by:
  - "[[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]]"
  - "[[Zhang et al 2023 - Auto-Surrogate Index and Training Designs]]"
  - "[[Hung Chen 2026 - Multiply Robust Estimation and Efficiency]]"
aliases:
  - surrogate index estimator
  - surrogate score estimator
  - double matching estimator for surrogates
---

# Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators

> [!summary]
> Four estimators follow from the representations of the estimand. The **surrogate index** estimator imputes $\hat\mu(S,X,\mathrm O)$ for each experimental unit and takes a normalised inverse-propensity contrast; with a linear index and random assignment it is $\hat\gamma_S^\top(\bar S_1-\bar S_0)$. The **surrogate score** estimator reweights observed outcomes in the observational sample. The **influence-function** estimator combines both and is doubly robust. The **double matching** estimator matches on $X$ within the experiment and on $(S,X)$ across samples. The first three reach the efficiency bound under regularity conditions and are first-order equivalent (Newey 1994); matching is not efficient.

## Overview

The surrogate index estimator is the one earlier work used, with the index treated as known. The surrogate score, influence-function and matching estimators are new in the paper.

## Main Content

### 1. Surrogate index estimator (Sec. 6.1)

Estimate $\hat\mu(s,x,\mathrm O)$ in the observational sample and $\hat\rho(x)$ in the experiment, then over the experimental sample

$$
\hat\tau^{\mathrm E}=\frac{\sum_{i:P_i=\mathrm E}\hat\mu(S_i,X_i,\mathrm O)\,W_i/\hat\rho(X_i)}{\sum_{i:P_i=\mathrm E}W_i/\hat\rho(X_i)}-\frac{\sum_{i:P_i=\mathrm E}\hat\mu(S_i,X_i,\mathrm O)\,(1-W_i)/(1-\hat\rho(X_i))}{\sum_{i:P_i=\mathrm E}(1-W_i)/(1-\hat\rho(X_i))}. \tag{6.1}
$$

The weights are normalised to sum to one in each arm (Hirano, Imbens and Ridder 2003; Busso, DiNardo and McCrary 2014).

**Linear case.** With $\mu(s,x,\mathrm O)=\gamma_0+\gamma_S^\top s+\gamma_X^\top x$, $\hat\tau^{\mathrm E}=\hat\gamma_S^\top\hat\tau_S$ where $\hat\tau_S$ is the estimated effect on the surrogates; under complete randomisation without covariates, $\hat\tau^{\mathrm E}=\hat\gamma_S^\top(\bar S_1-\bar S_0)$. The product-of-coefficients form is familiar from mediation (Baron and Kenny 1986) and from surrogacy (Day and Duffy 1996). Interactions between $S$ and $X$ can make the linear index inadequate.

### 2. Surrogate score estimator (Sec. 6.2)

Estimate $\hat\rho(s,x)$ and $\hat\rho(x)$ in the experiment and $\hat\varphi(s,x)$ on the pooled samples; then over the observational sample

$$
\hat\tau^{\mathrm O}=\frac{\sum_{i:P_i=\mathrm O}Y_i\,\omega_{1,i}}{\sum_{i:P_i=\mathrm O}\omega_{1,i}}-\frac{\sum_{i:P_i=\mathrm O}Y_i\,\omega_{0,i}}{\sum_{i:P_i=\mathrm O}\omega_{0,i}}, \tag{6.2}
$$

$$
\omega_{w,i}=\frac{\hat\rho(S_i,X_i)^w\,(1-\hat\rho(S_i,X_i))^{1-w}\;\hat\varphi(S_i,X_i)\,(1-\hat\varphi)}{\hat\rho(X_i)^w\,(1-\hat\rho(X_i))^{1-w}\;(1-\hat\varphi(S_i,X_i))\,\hat\varphi}. \tag{6.3}
$$

No outcome model is fitted: the long-term outcome enters only as observed in O.

### 3. Influence-function estimator (Sec. 6.3)

Plug estimates of all nuisance functions into the influence function:

$$
\begin{aligned}
\hat\tau^{\mathrm{E,O}}=\sum_{i=1}^N\Bigg\{&\frac{\mathbf 1_{P_i=\mathrm E}}{\hat\varphi}\left(\frac{W_i\hat\mu(S_i,X_i,\mathrm O)}{\hat\rho(X_i)}-\frac{(1-W_i)\hat\mu(S_i,X_i,\mathrm O)}{1-\hat\rho(X_i)}\right)+\frac{\mathbf 1_{P_i=\mathrm E}}{\hat\varphi}\left(\hat\mu(1,X_i)\Big(1-\frac{W_i}{\hat\rho(X_i)}\Big)-\hat\mu(0,X_i)\Big(1-\frac{1-W_i}{1-\hat\rho(X_i)}\Big)\right)\\
&+\frac{\mathbf 1_{P_i=\mathrm O}}{1-\hat\varphi}\,\frac{\hat\varphi(S_i,X_i)}{1-\hat\varphi(S_i,X_i)}\,\frac{1-\hat\varphi}{\hat\varphi}\,\big(Y_i-\hat\mu(S_i,X_i,\mathrm O)\big)\frac{\hat\rho(S_i,X_i)-\hat\rho(X_i)}{\hat\rho(X_i)(1-\hat\rho(X_i))}\Bigg\}.
\end{aligned} \tag{6.4}
$$

The sum is printed without a $1/N$ factor; read it as the sample analogue of (4.5). The doubly robust literature (Chernozhukov et al. 2016) suggests it may behave better in small samples than the other two.

### 4. Double matching estimator (Sec. 6.4)

For an experimental treated unit $i$ with $(X_i,S_i)=(x,s)$:

1. Find the closest experimental control $j$ in $X$ (so $x\approx x'$, while $s'$ may differ from $s$).
2. Match $i$ to the observational unit $i'$ closest in $(X,S)$ and take its $Y_{i'}$.
3. Match $j$ to the observational unit $j'$ closest in $(X,S)$ and take $Y_{j'}$.

$$
\widehat{Y_i(1)-Y_i(0)}=Y_{i'}-Y_{j'},\qquad\hat\tau^{\mathrm{match}}=\frac1{N_{\mathrm E}}\sum_{i:P_i=\mathrm E}\Big\{W_i(Y_{i'}-Y_{j'})+(1-W_i)(Y_{j'}-Y_{i'})\Big\}. \tag{6.5}
$$

It is intuitive but not efficient (Rubin 2006; Abadie and Imbens 2006, 2016).

### How the GAIN application fitted the nuisances (Sec. 7.2)

| Function | Sample | Specification |
|---|---|---|
| Surrogate index $\mu(S^t,X,\mathrm O)$ | observational | OLS $Y=\beta_0+\beta_S^\top S^t+\beta_X^\top X+\varepsilon$ (7.1) |
| Surrogate score $\rho(S^t,X)$ | experimental | logit on $(S^t,X)$ |
| Propensity score $\rho(X)$ | experimental | logit on $X$ (coefficients near zero by randomisation) |
| Sampling score $\varphi(S^t,X)$ | pooled | logit on $(S^t,X)$ |

$S^t$ stacks the quarterly employment, earnings and aid indicators for the first $t$ quarters. With the index, the estimate is the plain difference in mean predicted outcomes between arms (7.2). With all 36 quarterly employment indicators as surrogates, the regression fits the 36-quarter average exactly and the index estimator reproduces the experimental estimate.

| Estimator | Needs outcome model | Needs scores | Efficient | Doubly robust |
|---|---|---|---|---|
| Surrogate index | $\mu(s,x,\mathrm O)$ | $\rho(x)$ | yes | no |
| Surrogate score | none | $\rho(s,x)$, $\rho(x)$, $\varphi(s,x)$ | yes | no |
| Influence function | $\mu(s,x,\mathrm O)$, $\mu(w,x)$ | all | yes | yes |
| Double matching | none (nearest neighbours) | none | no | no |

## Examples

> [!example] Example: a linear index for an ad test (illustrative, not from the paper)
> **Setup.** Surrogates are week-one sessions and week-one orders. A historical cohort regression of 26-week revenue on them gives $\hat\gamma_{\mathrm{sessions}}=0.80$ and $\hat\gamma_{\mathrm{orders}}=30$, both in \$ of revenue per unit.
>
> **Experiment.** The test lifts sessions by 0.5 per user and orders by 0.02 per user.
>
> **Estimate.** $\hat\tau=0.80\times0.5+30\times0.02=0.40+0.60=1.00$, that is \$1.00 of 26-week revenue per user.
>
> **Caveat.** The figure is only as good as Surrogacy (no channel from the ad to revenue that bypasses sessions and orders) and Comparability (the historical cohort's revenue-on-behaviour relation applies to this test's users).

## Connections

- Representations they estimate: [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]].
- The score-weighting logic follows [[Propensity Score and the Balancing Property]]; the influence-function estimator is a cross-sample relative of [[DML Estimators for ATE and the Interactive Model]].
- Applied to GAIN in [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]].
- [[Athey Chetty Imbens 2020 - Estimators and Inference]] gives the analogous estimators when treatment is observed in the observational sample.

## See Also

- [[Zhang et al 2023 - Surrogate Index at Netflix - Overview]] — a large-scale test of the linear index estimator, with the first 14 days of the outcome itself as surrogates.
