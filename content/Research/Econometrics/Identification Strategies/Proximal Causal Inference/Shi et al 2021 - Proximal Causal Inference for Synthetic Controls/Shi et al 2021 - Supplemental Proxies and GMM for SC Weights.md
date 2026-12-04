---
title: "Shi et al 2021 - Supplemental Proxies and GMM for SC Weights"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - type/method
  - doc/paper
source: "[[raw/2108.13935 Shi et al 2021 - Proximal Causal Inference for Synthetic Controls.md]]"
source_location: "Sec. 3 intro and Sec. 3.1, Assumption 4, Eqs. (10)-(14), Theorem 2, Remark 3, Example 1, pp. 12-16"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Shi et al 2021 - Proximal Causal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Shi et al 2021 - Interactive Fixed Effects and SC Identification]]"
  - "[[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]"
  - "[[Instrumental Variables]]"
used_by:
  - "[[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]]"
  - "[[Shi et al 2021 - Nonparametric Confounding Bridge for SC]]"
aliases:
  - proximal synthetic control weights
  - existence of proxy assumption (synthetic control)
  - supplemental control units as proxies
---

# Shi et al 2021 - Supplemental Proxies and GMM for SC Weights

> [!summary]
> The SC weights become identifiable once a **supplemental proxy** $Z_t$ is available: a variable that depends on the latent factors $\lambda_t$ but is independent of the treated and donor outcomes given $\lambda_t$ (Assumption 4). The natural candidates are the outcomes of control units **not** in the donor pool, including units excluded because of spillovers or competing interventions, and contemporaneous covariates of the donors. Then the weights satisfy the conditional moment condition $E[Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}\mid Z_t]=0$ in the pre-treatment period (Theorem 2), and can be estimated by GMM with instruments $g(Z_t)$. In proximal terms, donor outcomes are outcome-inducing proxies $W$ and the left-out units are treatment-inducing proxies $Z$; the linear SC is the outcome confounding bridge.

## Overview

The idea in one sentence, from the introduction: split the available proxies of the latent factors into two sets, one set to build the synthetic control and the other to help estimate it. This is the instrumental variables fix for errors in variables, with the extra proxies playing the instrument, but the paper derives it from the proximal causal inference framework, which also gives the nonparametric extension in [[Shi et al 2021 - Nonparametric Confounding Bridge for SC]].

## Main Content

### Assumption 4 and where proxies come from

> [!definition] Definition: existence of a supplemental proxy for synthetic control (Shi et al 2021, Assumption 4)
> There is an observed $Z_t$ such that
> $$
> Z_t\perp\!\!\!\perp\{Y_t,\ W_{it},\ i\in\mathcal D\}\mid\lambda_t\quad\text{for any } t\le T_0.
> $$
> Measured covariates can be added; the paper treats them in Supplement Section C.

^def-shi-supplemental-proxy

The authors argue such proxies are often available in SC settings.

- **Controls outside the donor pool.** If the errors of the donors and the treated unit are independent of those of the other controls, $\{\varepsilon_{0t},\varepsilon_{it},i\in\mathcal D\}\perp\!\!\!\perp\varepsilon_{jt}$ for $j\in[N]\setminus\mathcal D$, then $Z_t=W_{jt}$, $j\in[N]\setminus\mathcal D$, qualifies. Restricting the donor pool to units with similar pre-treatment trajectories and covariates is customary (donor selection methods: Doudchenko and Imbens 2016; Chernozhukov et al. 2021; Li and Bell 2017).
- **Units excluded for spillover or a conflicting intervention.** Such units violate the no-interference condition (5) and so cannot be donors, but they remain valid proxies. In the California tobacco study (Abadie et al. 2010), 38 of 50 states were considered, 11 states that introduced similar interventions were excluded from the donor pool, and only 5 states ended up forming the SC; the excluded data "may be repurposed towards identification".
- **Contemporaneous covariates of donor units** that have no causal effect on the outcomes but are associated with $\lambda_t$ and the measured covariates.

### Theorem 2: the moment condition

Under Assumptions 2-3, in the pre-treatment period $E[Y_t\mid\lambda_t]=E[\sum_{i\in\mathcal D}\alpha_iW_{it}\mid\lambda_t]$ (10). Assumption 4 lets one add $Z_t$ to the conditioning set (11), and integrating over $f(\lambda_t\mid Z_t)$ gives

$$
E[Y_t\mid Z_t]=E\Big[\sum_{i\in\mathcal D}\alpha_iW_{it}\,\Big|\,Z_t\Big],\quad t\le T_0. \qquad (12)
$$

> [!theorem] Theorem: moment condition for the SC weights (Shi et al 2021, Theorem 2)
> Under Assumptions 1-4, the SC weights $\alpha_i$, $i\in\mathcal D$, satisfy
> $$
> E\Big[Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}\,\Big|\,Z_t\Big]=0\quad\text{for any } t\le T_0.
> $$

^thm-shi-sc-weight-moment

Theorems 1 and 2 connect SC to proximal causal inference (Miao, Geng and Tchetgen Tchetgen 2018; Miao, Shi and Tchetgen Tchetgen 2018; Tchetgen Tchetgen et al. 2020; Cui et al. 2020): the SC formulation is a special case with $W_{it}$ and $Z_t$ as proxies of the latent factors $\lambda_t$. Compare the bridge equation of [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]: $\sum_{i\in\mathcal D}\alpha_iW_{it}$ is a linear outcome confounding bridge $h(W)$, and Theorem 2 is the bridge equation $E[Y-h(W)\mid Z]=0$ restricted to the untreated period.

### GMM estimation

> [!definition] Definition: proximal GMM estimator of the SC weights (Shi et al 2021, Eqs. 13-14)
> With a $d$-dimensional vector of user-specified functions $g(\cdot)$, $d\ge|\mathcal D|$, define
> $$
> U_t(\alpha)=g(Z_t)\Big(Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}\Big),\quad t=1,\dots,T_0. \qquad (13)
> $$
> Then $E[U_t(\alpha)]=0$ for any $t\le T_0$ (14; shown in Supplement Section D), and the GMM estimator (Hansen 1982) is
> $$
> \hat\alpha=\arg\min_{\alpha}\ m(\alpha)^\top\Omega\,m(\alpha),\qquad m(\alpha)=\frac1{T_0}\sum_{t=1}^{T_0}U_t(\alpha),
> $$
> with $\Omega$ a user-specified $d\times d$ symmetric positive-definite weight matrix.

^def-shi-proximal-sc-gmm

**Remark 3 (uniqueness).** A sufficient condition for a unique solution of (14) is that the $d\times|\mathcal D|$ matrix $E[g(Z_t)W_{it,i\in\mathcal D}]$ has full rank for any $t\le T_0$ (the paper says "full row rank"; with $d\ge|\mathcal D|$ the binding requirement is rank $|\mathcal D|$). The paper assumes this from here on. For multiple sets of weights in the categorical setting it points to Shi, Miao, Nelson and Tchetgen Tchetgen (2020), and for criteria that pick an "optimal" set to Supplement Section E.

### Example 1: why the left-out controls work and OLS does not

With supplemental controls as proxies and conditionally independent errors, $\{\varepsilon_{0t},\varepsilon_{it,i\in\mathcal D}\}\perp\!\!\!\perp\varepsilon_{jt,j\in[N]\setminus\mathcal D}\mid\lambda_t$ for all $t$, the method uses

$$
U_{PI,t}(\alpha)=g\big(W_{jt,j\in[N]\setminus\mathcal D}\big)\Big(Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}\Big),\quad t=1,\dots,T_0.
$$

The residual $Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}=\varepsilon_{0t}-\sum_{i\in\mathcal D}\alpha_i\varepsilon_{it}$ is independent of the supplemental controls given $\lambda_t$ in the pre-treatment period, so $U_{PI,t}$ is an unbiased estimating function. Classical OLS-based SC instead solves the normal equation

$$
U_{OLS,t}(\alpha)=W_{it,i\in\mathcal D}\Big(Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}\Big),
$$

which does not have mean zero because the donor outcomes are correlated with the residual.

## Examples

> [!example] Two donors, three left-out controls (illustrative, not from the paper)
> Suppose a brand runs a campaign in one market and has 10 comparison markets. Two markets with closely matching sales histories form the donor pool $\mathcal D$; three markets dropped because they border the treated market (possible spillover) and five others are available as proxies. With $g(Z_t)=(1,W_{3t},\dots,W_{10t})^\top$, $d=9\ge|\mathcal D|=2$, the GMM problem is an over-identified linear IV regression of $Y_t$ on $(W_{1t},W_{2t})$ with the eight other markets' sales as instruments, fitted on pre-campaign weeks. The bordering markets are fine as proxies as long as their noise is independent of the treated and donor markets' noise given the common factors; they only fail as donors. (The constant in $g$ is the user's choice; any intercept in the outcome model would also need a column in the regression.)

## Connections

- The identification result these weights feed into: [[Shi et al 2021 - Interactive Fixed Effects and SC Identification]].
- Effect estimation and inference after the weights: [[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]].
- The general proxy conditions and bridge equation: [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]], [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]].
- Linear proximal estimation as IV with $W$ endogenous and $Z$ the instrument: [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]], [[Instrumental Variables]].
- Donor-pool selection, which this approach repurposes rather than discards: [[Synthetic Control Requirements]].

## See Also

- [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]] — the paper on one page.
- [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]] — the conformal paper's catalogue of counterfactual estimators, which treats the SC fit as one choice among many.
