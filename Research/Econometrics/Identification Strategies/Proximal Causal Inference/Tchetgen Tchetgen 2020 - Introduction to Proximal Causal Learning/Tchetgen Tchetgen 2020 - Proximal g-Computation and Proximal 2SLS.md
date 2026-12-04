---
title: "Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/method
  - doc/paper
source: "[[raw/2009.10982 Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning.md]]"
source_location: "Sec. 5, Eqs. (25)-(31), Remark 5, pp. 12-16; Appendix, closed forms for binary Y and generalized recursive least squares, pp. 22-24"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]"
  - "[[Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments]]"
  - "[[Instrumental Variables]]"
used_by:
  - "[[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]]"
  - "[[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]]"
  - "[[Ringlein et al 2025 - PCI Estimators Compared]]"
  - "[[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]]"
  - "[[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]]"
  - "[[Hung Chen 2026 - Multiply Robust Estimation and Efficiency]]"
aliases:
  - proximal g-computation
  - proximal two-stage least squares
  - P2SLS
  - proximal recursive least squares
---

# Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS

> [!summary]
> **Proximal g-computation** sidesteps the ill-posed bridge equation by positing a parametric model $h(W,A,X;\eta)$ for the outcome bridge and a model for the proxies, fitting $\eta$ by regressing $Y$ on the implied mean $E\{h(W,A,X;\eta)\mid A,X,Z\}$, and averaging $h(W,a,X;\hat\eta)$. With a linear bridge this is **proximal two-stage least squares (P2SLS)**: regress $W$ on $(1,Z,A,X)$, then regress $Y$ on $A$, $X$ and the fitted $\widehat W$; any 2SLS software does it, with $W$ as the endogenous regressor and $Z$ as its instrument. For time-varying treatments a **proximal recursive least squares** algorithm chains such regressions and stays consistent even if the linear models for the proxies are wrong, provided the bridges are linear in $\bar W$.

## Overview

Directly modelling the bridge function avoids solving an integral equation that is well known to be ill-posed and can have unstable solutions; the authors call the modelling choice "a form of regularization". The cost is that the parametric models must be correctly specified. Semiparametric or nonparametric bridge models (partially linear, single index, generalized additive models, reproducing kernels, neural networks) are mentioned as options that the paper does not pursue.

## Main Content

### Point treatment: proximal g-computation

Observe an i.i.d. sample of size $n$ on $(A,L=(X,Z,W))$, plus $Y$. Specify

- an outcome bridge model $h(W,A,X)=h(W,A,X;\eta)$;
- a model for the joint law $f(L,A)=f(L,A;\theta)$.

Together they imply $\mu(A;\eta,\theta)=E(Y\mid A,X,Z;\eta,\theta)=\sum_wf(w\mid Z,A,X;\theta)h(w,A,X;\eta)$, an assumption appropriate only when the outcome mean admits this representation.

1. Estimate $\theta$ by maximum likelihood; let $\hat f_{W\mid Z,A}(W)=f(W\mid Z,A,X;\hat\theta)$.
2. Fit the regression model
$$
\hat\mu(A;\eta)=\sum_w\hat f_{W\mid Z,A}(w)\,h(w,A,X;\eta) \qquad (25)
$$
by least squares for continuous $Y$, $\hat\eta=\arg\min_\eta E_n\{Y-\hat\mu(A;\eta)\}^2$, where $E_n$ is the sample average. For binary $Y$ use a link (logit or probit) in $h$ so that $\mu\in(0,1)$, and maximise $E_n\{Y\log\hat\mu+(1-Y)\log(1-\hat\mu)\}$.
3. Estimate $\hat\beta(a)=E_n\{h(W,a,X;\hat\eta)\}$.

If all models are correct, $\hat\beta(a)$ is consistent and asymptotically normal. The authors recommend the nonparametric bootstrap for standard errors and confidence intervals. When the sum or integral in (25) over a high-dimensional $w$ has no closed form, Monte Carlo approximation of $\hat\mu$ is suggested.

### Linear case: proximal two-stage least squares

> [!definition] Definition: proximal two-stage least squares, P2SLS (Tchetgen Tchetgen et al 2020, Eqs. 26-27)
> With a linear bridge $h(W,A,X;\eta)=\beta_aA+\eta_w'W+\eta_x'X$ (so $E(Y_a)=\beta_0+\beta_aa$ with $\beta_0=\eta_w'E\{W\}+\eta_x'E\{X\}$, $\eta_x'X$ including an intercept), and a multivariate linear model
> $$
> W=(1,Z',A,X')\Theta+\varepsilon_W, \qquad (26)
> $$
> estimate $\beta_a=E(Y_{a+1}-Y_a)$ by the coefficient on $A$ in the least squares fit of
> $$
> Y=\beta_aA+\eta_w'\widehat W+\eta_x'X+\varepsilon_y, \qquad (27)
> $$
> where $\widehat W=(1,Z',A,X')\widehat\Theta$ is the element-wise least squares regression of $W$ on $(1,Z',A,X')$.

^def-proximal-2sls

The name reflects the close relationship to 2SLS in the instrumental variable setting. In practice, off-the-shelf IV software that performs 2SLS with a multivariate endogenous variable gives $\hat\beta_a$ and confidence intervals that account for the first stage: take $W$ as the endogenous variable, $Z$ as the instrument and $A$ as a covariate. Model (27) emulates a standard regression adjustment for $X$ while also adjusting for $\widehat W$ as a proxy for $U$, "deconfounding" the standard regression; hence the name proximal control variable for $\widehat W$.

**Remark 5.** If $\dim(Z)<\dim(W)$, $\eta_w$ may not be uniquely identified, but every least squares solution for $\hat\eta_w$ gives a consistent $\hat\beta_a$. Either way, a test of the null hypothesis that all components of $\eta_w$ are zero is a standard test for the presence of confounding bias, available even when $\dim(Z)<\dim(W)$.

### Time-varying treatments: parametric proximal g-computation

With an i.i.d. sample on $(\bar A,\bar L=(\bar X,\bar Z,\bar W))$, specify bridge models $h_1(\bar W,\bar A,\bar X(j);\eta_1)$ and $h_0(W(0),\bar A,X(0);\eta_0)$ and a joint law $f(\bar L,\bar A;\theta)$, fit $\theta$ by maximum likelihood, and form $\hat f_1(\bar W)=f(\bar W\mid\bar Z,\bar A,\bar X;\hat\theta)$ and $\hat f_0(W(0))=f(w(0)\mid A(0),X(0),Z(0);\hat\theta)$. Then, following Result 1, fit recursively by ordinary least squares

$$
\hat\mu_1(\eta_1)=\sum_{\bar w}\hat f_1(\bar w)h_1(\bar w,\bar A,\bar X;\eta_1),\qquad \hat\mu_0(A(1);\eta_0)=\sum_{w(0)}\hat f_0(w(0))h_0(w(0),\bar A,X(0);\eta_0),
$$

regressing $Y$ on $\hat\mu_1$ and then $H_1(\hat\eta_1)$ on $\hat\mu_0$. The estimator $\hat\beta(\bar a)=E_n\{h_0(W(0),\bar a,X(0);\hat\eta_0)\}$ is consistent and approximately normal if all models are correct; standard errors again come from the nonparametric bootstrap. This is the proximal analogue of Robins' parametric g-computation.

### Proximal recursive least squares

With additive bridges

$$
h_1(\bar W,\bar A,\bar X(j);\eta_1)=(1,c_a(\bar A),c_w(\bar W)',c_x(\bar X)',X'(0))\,\eta_1, \qquad (28)
$$

$$
h_0(W(0),\bar A,X(0);\eta_0)=(1,c_a(\bar A),W'(0),X'(0))\,\eta_0, \qquad (29)
$$

where $c_b(\bar B)$ is a user-specified function of a history, such as $\text{cum}(\bar B)=B(0)+B(1)$ (the paper prints $c_w(\bar X)$ in (28); $c_x$ is meant), the algorithm is:

1. Fit $c_w(\bar W)=(1,c_z(\bar Z)',c_a(\bar A)',c_x(\bar X)',X'(0))\Theta_1+\varepsilon_W$ (30) by least squares entry by entry; keep the fitted $\hat c_w$.
2. Regress $Y$ on $(1,c_a(\bar A)',\hat c_w',c_x(\bar X)',X'(0))$ to get $\hat\eta_1$, and set $\widehat H_1(\bar A)=(1,c_a(\bar A)',c_w(\bar W)',c_x(\bar X)',X'(0))\hat\eta_1$ using the **observed** $c_w(\bar W)$.
3. Fit $W(0)=(1,Z(0)',c_a(\bar A)',X(0)')\Theta_0+\varepsilon_W$ (31); regress $\widehat H_1$ on $(1,c_a(\bar A)',\widehat W'(0),X'(0))$ to get $\hat\eta_0$; set $\widehat H_0(\bar A)=(1,c_a(\bar A)',W'(0),X'(0))\hat\eta_0$.
4. Evaluate $\hat\beta(\bar a)=E_n\{\widehat H_0(\bar a)\}=(1,c_a(\bar a)',E_n\{W'(0)\},E_n\{X'(0)\})\hat\eta_0$.

The steps can include polynomials, splines and interactions; options for $c_a(\bar A)$ include $(A(0),A(1),A(0)\times A(1))$, $\text{cum}(\bar A)$ or simply $A(1)$, chosen by goodness of fit. The Appendix generalises the algorithm to $J$ periods with period-specific functions $c_{z,j},c_{a,j},c_{x,j}$ and $\widehat H_J=Y$.

### Robustness of the least squares versions

> [!theorem] Theorem: robustness of proximal recursive least squares to proxy-model misspecification (Tchetgen Tchetgen et al 2020, Sec. 5 and Appendix Eqs. 32-33)
> If the bridges $H_0$ and $H_1$ are linear in $\bar W$ (more generally, if $E\{H_j(\bar a)\mid\bar Z(j),\bar a(j),\bar X(j)\}$ has the linear form implied by the $j$-th bridge model), the proximal recursive least squares estimator of $\beta(\bar a)$ is consistent even if the linear models (30) and (31) for $\bar W$ and $W(0)$ are misspecified. In the point treatment setting, $\hat\beta(a)$ from P2SLS remains consistent even if (26) is misspecified, provided the bridge model is correct.

^thm-proximal-rls-robustness

**Why.** The fitted $\hat c_{w,j}$ is the least squares projection of $c_{w,j}(\bar W(j))$ onto $(1,c_{a,j}(\bar A),c_{z,j}(\bar Z(j))',c_{x,j}(\bar X(j)),X'(0))$, a space that contains every second-stage regressor. So the residual $\hat c_{w,j}-c_{w,j}$ is orthogonal to the second-stage regressors, and the second-stage normal equations (32) are equivalent to normal equations (33) with the observed $c_{w,j}$ in place of the fitted one. Those are unbiased estimating equations because $E(Y-H_{J-1}(\eta_{J-1})\mid\bar A,\bar X,\bar Z)=0$. The paper's practical reading: ordinary least squares gives extra protection against misspecifying $W$ as linear, including for binary or discrete components of $W$. This does not hold for proximal g-computation in general, which also needs $f(\bar L,\bar A;\theta)$ correct. A recursive generalized method of moments (RGMM) estimator of $h_0$ and $h_1$, which needs no model for $f(\bar L,\bar A)$, is cited for the point-treatment case (Miao and Tchetgen Tchetgen) and left for future work longitudinally. When $f(\bar L,\bar A;\theta)$ is correct, proximal g-computation can be expected to be more efficient than recursive least squares and RGMM.

### Closed forms for binary outcomes (Appendix)

For binary $Y$ and continuous scalar $W$, suppose $W=(1,Z',A,X')\Theta+\varepsilon_W$ with $\varepsilon_W\perp\!\!\!\perp(A,Z,X)$, $\varepsilon_W\sim f_{\varepsilon_W}$, and $g(h(w,A,X;\eta))=(1,W',A,X')\eta$ for a known link $g$. If $f_{\varepsilon_W}$ is chosen to match the bridge distribution of the link (Wang and Louis 2003), then

$$
\mu(A;\eta,\Theta)=g^{-1}\big((1,(1,Z',A,X')\Theta,A,X')\eta^*\big),\qquad\eta^*=\eta\times\phi,\quad0<\phi<1.
$$

For the probit link, $f_{\varepsilon_W}$ is a zero-mean Gaussian with variance $\sigma^2$ and $\phi=\{1+\sigma^2\eta_w^2\}^{-1/2}$; for the logit link, $\phi=\{1+3\sigma^2\eta_w^2/\pi^2\}^{-1/2}$ with the logistic bridge function of Wang and Louis. All parameters are estimated by maximising the log pseudo-likelihood $E_n\{Y\log\mu+(1-Y)\log(1-\mu)+\log f_{\varepsilon_W}(\varepsilon_W;\Theta,\sigma^2)\}$. For multivariate $W$ with continuous components $W_c$ and discrete components $W_d$, factorise $f_{W\mid Z,A}=f_{W_c\mid W_d,Z,A}f_{W_d\mid Z,A}$ and, with a probit link and $W_c\mid W_d,Z,A,X$ multivariate Gaussian with covariance $\Sigma$, sum the probit closed form over $w_d$ with attenuation factor $\{1+\eta_{w,c}'\Sigma\eta_{w,c}\}^{-1/2}$.

## Examples

> [!example] P2SLS as an IV call (the paper's R syntax)
> With R's `ivreg` (the paper's suggestion), the RHC analysis is `ivreg(Y ~ A + X + W | A + X + Z, data = rhc)`: the formula before the bar lists the regressors (treatment $A$, covariates $X$, outcome-inducing proxies $W$), and the formula after it lists the instruments ($A$ and $X$ instrument themselves; $Z$ instruments $W$). The coefficient on $A$ is $\hat\beta_a$ and the coefficients on $W$ are $\hat\eta_w$, whose joint test is the test for confounding of Remark 5. In a marketing panel the same call would read `ivreg(sales ~ spend + controls + W | spend + controls + Z)`, with $W$ a demand proxy that spend cannot move and $Z$ a planning-side proxy that does not move sales.

## Connections

- Identification results that the estimators implement: [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]], [[Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments]].
- Standard 2SLS and its exclusion restriction, which P2SLS reuses computationally but replaces conceptually: [[Instrumental Variables]].
- Standard g-computation for time-varying treatments: [[Time-Varying Treatments and G-computation]].
- The doubly robust estimators announced in the Discussion, and later regression-based proximal estimators: [[Q - The Common Structure of Doubly-Robust Estimators]], [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]].

## See Also

- [[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]] — both algorithms applied to data.
