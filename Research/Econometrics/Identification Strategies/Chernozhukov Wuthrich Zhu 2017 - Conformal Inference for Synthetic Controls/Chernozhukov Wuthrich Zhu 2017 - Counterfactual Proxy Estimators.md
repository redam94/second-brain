---
title: "Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - type/method
  - doc/paper
source: "[[raw/1712.09089 Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls.md]]"
source_location: "Sec. 2.3-2.4, Eqs. (3)-(11), pp. 11-17; Sec. 4, Eqs. (12)-(16), Lemmas 1-7, pp. 22-29"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]]"
  - "[[Synthetic Control]]"
  - "[[Differences-in-Differences]]"
  - "[[Generalized Synthetic Control Method]]"
used_by:
  - "[[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]]"
  - "[[Chernozhukov Wuthrich Zhu 2017 - Rhode Island Application and Simulations]]"
aliases:
  - constrained Lasso for synthetic control
  - l1-constrained least squares synthetic control
  - CSC proxy estimators
---

# Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators

> [!summary]
> The test works with any estimator of the proxy $P^N_t$ that is fitted to the data with the null imposed. The paper lists difference-in-differences, canonical synthetic control, a new **constrained Lasso** ($\ell_1$-ball constrained least squares with radius 1, which nests both DiD and synthetic control and needs no tuning), penalized regression (Lasso, Elastic Net, Lava), interactive fixed effects and factor models, nuclear-norm matrix completion, autoregressions and "fused" panel-plus-autoregression models. Section 4 gives primitive conditions under which each is consistent in the sense the validity theory needs, including a new result for synthetic control and constrained Lasso with very many controls and no sparsity.

## Overview

All estimators below are computed on the data under the null $Z(\theta^0)$, so the paper writes $Y^N_{1t}$ even for post periods where it means $Y^I_{1t}-\theta^0_t$. Section 3's consistency route needs only pointwise and prediction-norm consistency of $\hat P^N_t$ ([[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]]); Section 4 supplies the conditions. Those results take $T_0\to\infty$ and, where the model has controls, $J\to\infty$.

## Main Content

### Difference-in-differences (Secs. 2.3.1, 4.1)

The proxy is $P^N_t=\mu+\frac1J\sum_{j=2}^{J+1}Y^N_{jt}$ (as in Doudchenko and Imbens 2016), estimated by

$$
\hat P^N_t=\frac1T\sum_{s=1}^T\Big(Y^N_{1s}-\frac1J\sum_{j=2}^{J+1}Y^N_{js}\Big)+\frac1J\sum_{j=2}^{J+1}Y^N_{jt}.
$$

Then $\hat P^N_t-P^N_t=\hat\mu-\mu=\frac1T\sum_tu_t$, so the consistency assumption holds as soon as $T^{-1}\sum_tu_t=o_P(1)$, which the paper calls very weak.

### Synthetic control and constrained Lasso (Secs. 2.3.2, 4.2)

Canonical synthetic control (Abadie and Gardeazabal 2003; ADH 2010, 2015) takes

$$
P^N_t=\sum_{j=2}^{J+1}w_jY^N_{jt},\qquad w_j\ge0,\ \sum_jw_j=1, \tag{3}
$$

identified for example by **(SC)**: $\mathbb E(u_tY^N_{jt})=0$ for $2\le j\le J+1$. The weights solve

$$
\hat w=\arg\min_w\sum_{t=1}^{T}\Big(Y^N_{1t}-\sum_{j=2}^{J+1}w_jY^N_{jt}\Big)^2\ \text{ s.t. }\ w\ge0,\ \textstyle\sum_jw_j=1, \tag{4}
$$

where the sum runs over all $T$ periods, unlike the usual pre-period fit. The paper also allows a more flexible model with an intercept and an $\ell_1$ bound,

$$
P^N_t=\mu+\sum_{j=2}^{J+1}w_jY^N_{jt},\qquad \|w\|_1\le1, \tag{5}
$$

estimated by the **constrained Lasso** (Raskutti et al. 2011):

$$
(\hat\mu,\hat w)=\arg\min_{(\mu,w)}\sum_{t=1}^{T}\Big(Y^N_{1t}-\mu-\sum_{j=2}^{J+1}w_jY^N_{jt}\Big)^2\ \text{ s.t. }\ \|w\|_1\le1. \tag{6}
$$

> [!definition] Definition: constrained Lasso proxy (Chernozhukov Wuthrich Zhu 2017, Eqs. 5-6)
> The counterfactual proxy is an intercept plus a weighted sum of control outcomes whose weights lie in the $\ell_1$ ball of radius 1, fitted by least squares over all periods under the null. It nests DiD ($w=(1/J,\dots,1/J)'$) and canonical synthetic control ($\mu=0$, $w\ge0$), giving one regression framework for both.

^def-cwz-constrained-lasso

The paper lists its advantages: essentially no tuning, no sparsity conditions on the weights, consistency for dependent data under weak assumptions, and the stability property needed for validity under misspecification. It differs from cross-validated Lasso (Valero 2015; Doudchenko and Imbens 2016 use cross-validated Elastic Net). Covariates can be added to (4) and (6), and the test also works with augmented synthetic control (Ben-Michael et al. 2018).

Section 4.2 writes both as $Y=Xw+u$ with $X=(Y^N_2,\dots,Y^N_{J+1})$ and parameter sets $W=\{v\ge0,\|v\|_1=1\}$ for synthetic control (13) and $W=\{v:\|v\|_1\le K\}$ for constrained Lasso (14), with $K=1$ the natural choice.

> [!theorem] Theorem: constrained least squares estimators (Chernozhukov Wuthrich Zhu 2017, Lemma 1)
> Let $\hat w=\arg\min\|Y-Xv\|_2$ subject to $v\in W\subseteq\{\|v\|_1\le K\}$ with $K$ bounded and $w\in W$. If the data are $\beta$-mixing at an exponential rate, (SC) holds and the remaining regularity conditions hold, then $\frac1T\sum_t(\hat P^N_t-P^N_t)^2=o_P(1)$ and $\hat P^N_t-P^N_t=o_P(1)$ for every post period $T_0+1\le t\le T$.

^thm-cwz-constrained-ls-consistency

Features the paper highlights: $J$ may be large relative to $T$, as long as $\log J=o(T^c)$ for a $c>0$ set by the mixing coefficients (relevant when $J$ and $T$ are of similar order, as in the application); the weights may be dense; and the result is new for canonical synthetic control with time-series data and many controls. One sentence on p. 24 reads that, compared with Lasso or the Dantzig selector, "our estimator does rely on tuning parameters that can be difficult to choose in times series settings", which contradicts the surrounding argument and is probably a typo for "does not rely".

### Penalized regression (Sec. 2.3.3)

With the same model and (SC),

$$
(\hat\mu,\hat w)=\arg\min_{(\mu,w)}\sum_{t=1}^T\Big(Y^N_{1t}-\mu-\sum_jw_jY^N_{jt}\Big)^2+\mathcal P(w), \tag{7}
$$

with Lasso $\lambda\|w\|_1$, Elastic Net $\lambda\big((1-\alpha)\|w\|_2^2+\alpha\|w\|_1\big)$ or Lava $\inf_{a+b=w}\lambda\big((1-\alpha)\|a\|_2^2+\alpha\|b\|_1\big)$. One can shrink toward a reference such as the DiD weights by penalizing $w-w_0$. Since only pointwise and prediction-norm consistency are needed, any sufficient conditions from the literature carry over.

### Factor models, interactive fixed effects and matrix completion (Secs. 2.3.4, 4.3)

The interactive fixed effects model is

$$
Y^N_{jt}=\lambda_j'F_t+X_{jt}'\beta+u_{jt},\qquad 1\le j\le J+1,\ 1\le t\le T, \tag{8}
$$

nesting the pure factor model ($\beta=0$) and two-way fixed effects ($\lambda_j'F_t=\lambda_j+F_t$), identified by **(FE)**: $u_{jt}$ uncorrelated with $(X_{jt},F_t,\lambda_j)$ plus the conditions of Bai (2009). The proxy is

$$
P^N_t=\lambda_1'F_t+X_{1t}'\beta. \tag{9}
$$

Under the null nothing is missing, so any factor estimator can be applied to the complete panel; this is not inference for the original papers' prediction methods. With $N=J+1$:

- **Pure factor, principal components** (Lemma 2, under Bai 2003 conditions): $\hat P^N_t-P^N_t=O_P(1/\sqrt N+1/\sqrt T)$ and the mean squared error is $O_P(1/N+1/T)$, with no restriction on how $N$ and $T$ grow.
- **Interactive fixed effects, Bai (2009) iterative least squares** (Lemma 3): the same rates.
- **Matrix completion** (Lemma 4): $Y^N_{jt}=M_{jt}+u_{jt}$ with nuclear norm $\|M\|_*\le K$ (15), estimated by $\hat M=\arg\min_A\sum_t\sum_j(Y^N_{jt}-A_{jt})^2$ subject to $\|A\|_*\le K$ (16). Consistency needs no sub-Gaussian errors and no explicit low-rank condition, only a growth restriction on $K$; with strong factors $K\asymp\sqrt{NT}$. There is no clear guidance for choosing $K$; Athey et al. (2018) cross-validate, and a pilot thresholded SVD followed by a somewhat larger $K$ is suggested.

### Time series and fused models (Secs. 2.4, 4.4)

- **Autoregression without controls** (10): $Y^N_{1t}-\mu=\rho(Y^N_{1,t-1}-\mu)+u_t$ with iid $u_t$, and the effect enters additively without feeding forward. Lemma 5 gives OLS consistency for AR($K$) under bounded fourth moments and roots bounded away from the unit circle; Lemma 6 covers nonlinear autoregressions (for example neural networks, Chen and White 1999) given a rate for $\hat\rho$ and a Lipschitz-type bound.
- **Fused panel and time series** (11): $Y^N_{1t}=C^N_t+\varepsilon_t$, $\varepsilon_t=\rho(\varepsilon_{t-1})+u_t$ with iid $u_t$ independent of $\{C^N_t\}$. The proxy $P^N_t=C^N_t+\rho(\varepsilon_{t-1})$ improves on $C^N_t$ by predicting the shock from its lag. Estimation is in two stages: fit $C^N_t$ by a panel method, then an AR to $\hat\varepsilon_t=Y^N_{1t}-\hat C_t$, and permute the AR residuals. Lemma 7 shows the proxy is consistent when $\hat C$ is. The paper reports that this filtering often improves size accuracy.

## Examples

> [!example] Example: which simulation designs each proxy can represent (vault arithmetic)
> The simulations in Appendix G use treated outcomes $\sum_jw_jY^N_{jt}+u_t$ with four weight vectors. Equal weights $(1/J,\dots,1/J)'$ have $\|w\|_1=1$, all non-negative, summing to one, so DiD, synthetic control and constrained Lasso all contain them. $(1/3,1/3,1/3,0,\dots,0)'$ is in the simplex but is not the DiD vector, so only synthetic control and constrained Lasso contain it. $-(1/J,\dots,1/J)'$ has $\|w\|_1=1$ but negative entries, so only the constrained Lasso ball contains it. $(1,-1,0,\dots,0)'$ has $\|w\|_1=2>1$, outside every set. This reproduces the paper's table of "correctly specified" models per design (see [[Chernozhukov Wuthrich Zhu 2017 - Rhode Island Application and Simulations]]).

## Connections

- Background on each estimator in the vault: [[Synthetic Control]], [[Differences-in-Differences]], [[Generalized Synthetic Control Method]] (interactive fixed effects in the synthetic control setting, Xu 2017), [[Synthetic Difference-in-Differences - Overview]].
- Penalized and bias-corrected synthetic control variants: [[Synthetic Control Extensions]].
- Why consistency is all the test needs, and what replaces it when the model is wrong: [[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]].

## See Also

- [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]] — where the proxy enters the test.
- [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]] — the paper on one page.
