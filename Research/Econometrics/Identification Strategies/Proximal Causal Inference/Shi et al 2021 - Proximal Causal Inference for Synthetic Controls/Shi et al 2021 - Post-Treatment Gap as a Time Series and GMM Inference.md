---
title: "Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - type/method
  - doc/paper
source: "[[raw/2108.13935 Shi et al 2021 - Proximal Causal Inference for Synthetic Controls.md]]"
source_location: "Sec. 3.2, Assumption 5, Eqs. (15)-(16), Theorem 3, Remarks 4-5, pp. 16-21"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Shi et al 2021 - Proximal Causal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]]"
used_by:
  - "[[Shi et al 2021 - Simulations and German Reunification]]"
aliases:
  - constant average treatment effect on the treated (CATT)
  - proximal synthetic control GMM inference
  - stacked SC weights and effect GMM
---

# Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference

> [!summary]
> Each post-treatment period has one observation, so $\tau_t$ cannot be estimated period by period. Instead, the gap between the treated unit and the SC, $e_t=Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}=\tau_t+r_t$, is treated as a time series: $\tau_t$ is a deterministic trend (secular or seasonal) and $r_t$ a mean-zero, stationary, weakly dependent residual. For a constant effect $\tau$ (the **CATT**), the weight equations and the post-period mean are stacked into one GMM problem whose estimator is asymptotically normal (Theorem 3), with HC or HAC standard errors and an off-the-shelf `gmm` call in R. With serially independent homoskedastic errors it reduces to two-stage least squares. When the post-period is short, conformal prediction intervals (Chernozhukov et al. 2021) are used instead.

## Overview

The asymptotic regime is $T_0,T_1\to\infty$ with $T_0/T_1\to\rho\in(0,\infty)$. That lets the analyst pool information across time by smoothing, for instance with a parametric trend $\tau_t=\tau(t/T;\gamma)$, $\gamma\in\mathbb R^k$, such as $\tau_t=\gamma_0+\gamma_1t/T$.

## Main Content

### The post-treatment contrast

For post-treatment periods (the PDF prints "$t\le T_0$" here; the contrast is defined after treatment),

$$
e_t=Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}=\tau_t+r_t,\qquad r_t=\varepsilon_{0t}-\sum_{i\in\mathcal D}\alpha_i\varepsilon_{it}.
$$

**Assumption 5.** The process $r_t$ is stationary (identically distributed across periods) and weakly dependent ($\operatorname{corr}(r_t,r_{t+h})\to0$ as $h\to\infty$).

**Remark 4.** It suffices that $\varepsilon_{0t}$ and each $\varepsilon_{it}$ be stationary and weakly dependent. Ferman and Pinto's (2019) lagged-outcome method assumed errors independent across units and over time; Abadie et al.'s (2010) finite-sample bias bound relies on independent errors, though it could in principle be extended (a reviewer noted that under MA(1) errors one could drop the last pre-treatment period from the fit). The proximal analysis allows dependence across donors and over time, e.g. MA(1) or AR(1) errors; weak dependence replaces i.i.d. errors while keeping ergodic laws of large numbers and central limit theorems.

**Estimating $\tau_t$ from the estimated gap.** Given a consistent $\hat\alpha$ from pre-treatment data, compute $\hat e_t=Y_t-\sum_{i\in\mathcal D}\hat\alpha_iW_{it}$ for $t>T_0$ and analyse it as time series data: inspect it to pick a functional form $\tau(t/T;\gamma)$ and fit $\gamma$ by regression; smooth with moving averages; fit secular and seasonal components with ARMA-type models to obtain stationary residuals ("pre-whitening"); or use series estimators such as splines, polynomials or wavelets (Dong and Linton 2018); see Hamilton (1994). Abadie and Gardeazabal (2003) already fitted a smooth effect curve with moving averages of $e_t$ for the economic costs of terrorism in the Basque Country.

### Constant effect: estimator and stacked GMM

With $\tau_t=\tau$, the constant average treatment effect on the treated (CATT); if the effect is not constant, CATT estimates a (weighted) average effect over the post-treatment period. From Theorem 1,

$$
\hat\tau=\frac{1}{\sum_{t=T_0+1}^Tv_t}\sum_{t=T_0+1}^Tv_t\Big(Y_t-\sum_{i\in\mathcal D}\hat\alpha_iW_{it}\Big) \qquad (15)
$$

for user weights $v_t$; with $v_t=1$, $\hat\tau=\sum_{t>T_0}\{Y_t-\sum_{i\in\mathcal D}\hat\alpha_iW_{it}\}/T_1$.

> [!definition] Definition: stacked GMM for SC weights and CATT (Shi et al 2021, Eq. 16)
> Let $\mathcal D_t=(W_{it,i\in\mathcal D}^\top,\mathbb 1(t>T_0))^\top\in\mathbb R^{|\mathcal D|+1}$, $\mathcal V_t=(\mathbb 1(t\le T_0)g(Z_t)^\top,\mathbb 1(t>T_0))^\top\in\mathbb R^{d+1}$ and $\theta=(\alpha^\top,\tau)^\top$. Then
> $$
> \tilde U_t(\theta)=\mathcal V_t\,(Y_t-\mathcal D_t^\top\theta)=\begin{pmatrix}\mathbb 1(t\le T_0)g(Z_t)\\ \mathbb 1(t>T_0)\end{pmatrix}\Big(Y_t-\mathbb 1(t>T_0)\tau-\sum_{i\in\mathcal D}\alpha_iW_{it}\Big), \qquad (16)
> $$
> $E[\tilde U_t(\theta)]=0$ (Supplement Section D), and
> $$
> \hat\theta=\arg\min_\theta\ \tilde m(\theta)^\top\tilde\Omega\,\tilde m(\theta),\qquad \tilde m(\theta)=\frac1T\sum_{t=1}^T\tilde U_t(\theta),
> $$
> where $\tilde\Omega$ is $(d+1)\times(d+1)$ with upper-left block $\Omega$, lower-right entry 1 and zeros elsewhere. This reproduces the two-stage estimator ($\hat\alpha$ from pre-treatment data, then (15) with $v_t=1$).

^def-shi-stacked-gmm

> [!theorem] Theorem: asymptotic normality of the proximal SC estimator (Shi et al 2021, Theorem 3)
> Under Assumptions 1-5 with $\tau_t=\tau$, regularity conditions D.1-D.10 (Supplement Section D), and full rank of $E[g(Z_t)W_{it,i\in\mathcal D}]$ for any $t\le T_0$,
> $$
> \sqrt T(\hat\theta-\theta)\xrightarrow{d}N(0,\Sigma),\quad T\to\infty,
> $$
> where $\Sigma=\Sigma_0S\Sigma_0^\top$, $S=\lim_{T\to\infty}\operatorname{Var}[\sqrt T\,\tilde m(\theta)]$, and $\Sigma_0=(E[\mathcal V_t\mathcal D_t^\top]^\top\tilde\Omega E[\mathcal V_t\mathcal D_t^\top])^{-1}E[\mathcal V_t\mathcal D_t^\top]^\top\tilde\Omega$.

^thm-shi-proximal-sc-asymptotics

Supplement Section D generalises Theorem 3 to any user-specified parametric model for a time-varying effect.

**Variance estimation.** $\hat\Sigma=\hat\Sigma_0\hat S\hat\Sigma_0^\top$, with $\hat S$ the heteroskedasticity-consistent (HC) estimator (White 1980) when $U_t$ is serially uncorrelated and the heteroskedasticity-and-autocorrelation-consistent (HAC) estimator (Newey and West 1986) when it is serially correlated; $\hat\Sigma_0$ plugs in $\hat\theta$.

**Software.** The R package `gmm`: `gmm::gmm(g = Y ~ X + W, x = ~ X + Z)`, where `Z` holds $\mathbb 1(t\le T_0)Z_t$, `W` holds $W_{it,i\in\mathcal D}$, `X` holds $\mathbb 1(t>T_0)$ and `Y` holds $Y_t$; the user states whether $U_t$ is serially independent or correlated. When $U_t$ is serially independent and homoskedastic, the estimator equals simple two-stage least squares, as in [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]].

### Remark 5: joint estimation from pre- and post-treatment data

If $Z_t\perp\!\!\!\perp(Y_t,W_{it,i\in\mathcal D})\mid\lambda_t$ for every $t$ (stronger than Assumption 4, which only covers $t\le T_0$), then under the CATT model $E[Y_t\mid Z_t]=E[\mathbb 1(t>T_0)\tau+\sum_{i\in\mathcal D}\alpha_iW_{it}\mid X_t=x_t,Z_t]$ for all $t$ (as printed), and one can estimate $\theta$ jointly with

$$
\tilde U_t(\theta)=\tilde g(Z_t,\mathbb 1(t>T_0))\Big(Y_t-\mathbb 1(t>T_0)\tau-\sum_{i\in\mathcal D}\alpha_iW_{it}\Big),\quad t=1,\dots,T,
$$

with $\tilde g$ of dimension $\tilde d\ge1+|\mathcal D|$, possibly $\tilde g(t,Z_t)$ to use subsets of periods. The choice $\tilde g=(\mathbb 1(t\le T_0)g(Z_t)^\top,\mathbb 1(t>T_0))^\top$ recovers the two-stage approach. Joint estimation can improve efficiency when the pre-treatment period is short relative to the post-treatment period, because post-treatment data then also inform $\alpha$. In R: `gmm::gmm(g = Y ~ X + W, x = ~ X + Z)` with `Z` holding $Z_t$ itself.

### Few post-treatment periods

Pooling over time needs many post-treatment periods. With only a few, Chernozhukov et al. (2021) give conformal tests and prediction intervals for $\eta_t=Y_t(1)-Y_t(0)$ without smoothing, and the paper adapts them to proximally estimated weights in Supplement Section A (see [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]]). The discussion also mentions Cattaneo et al. (2021) prediction intervals as a possible combination, left to future research.

## Examples

> [!example] Two-stage CATT by hand (illustrative, not from the paper)
> Suppose GMM on 52 pre-campaign weeks gives $\hat\alpha=(0.7,0.5)$ for two donor markets (they need not sum to one). In the 26 campaign weeks the treated market sells on average 1,000 units a week and the donors 900 and 400, so the average synthetic counterfactual is $0.7(900)+0.5(400)=830$ and $\hat\tau=1{,}000-830=170$ units a week. The standard error must account for $\hat\alpha$ being estimated; Theorem 3 delivers it through the stacked system, and if weekly gaps are autocorrelated the HAC version of $\hat S$ is the one to use. Plotting the 26 weekly gaps $\hat e_t$ shows whether a constant $\tau$ is reasonable or a trend $\gamma_0+\gamma_1t/T$ fits better.

## Connections

- The weight equations that are stacked here: [[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]].
- The empirical use of this machinery: [[Shi et al 2021 - Simulations and German Reunification]].
- Classical SC inference (placebo and permutation) for comparison: [[Synthetic Control Inference and Diagnostics]].
- Linear proximal estimation in the cross-sectional case: [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]].

## See Also

- [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]] — the paper on one page.
- [[Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets]] — prediction sets for short post-periods.
