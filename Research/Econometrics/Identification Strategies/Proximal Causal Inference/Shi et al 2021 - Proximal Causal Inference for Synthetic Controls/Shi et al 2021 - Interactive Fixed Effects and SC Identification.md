---
title: "Shi et al 2021 - Interactive Fixed Effects and SC Identification"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - type/theorem
  - doc/paper
source: "[[raw/2108.13935 Shi et al 2021 - Proximal Causal Inference for Synthetic Controls.md]]"
source_location: "Sec. 2, Assumptions 1-3, Eqs. (1)-(9), Figure 1, Theorem 1, Remarks 1-2, pp. 6-11"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Shi et al 2021 - Proximal Causal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Synthetic Control]]"
  - "[[Synthetic Control Bias Theory]]"
  - "[[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]"
used_by:
  - "[[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]]"
  - "[[Shi et al 2021 - Nonparametric Confounding Bridge for SC]]"
aliases:
  - existence of synthetic control assumption
  - synthetic control as latent factor matching
  - OLS synthetic control inconsistency
---

# Shi et al 2021 - Interactive Fixed Effects and SC Identification

> [!summary]
> Under an interactive fixed effects model, the latent common factors $\lambda_t$ are an unmeasured confounder of the treated unit's outcome and its treatment status. If some weights $\alpha_i$ (any real numbers, not necessarily non-negative or summing to one) reproduce the treated unit's factor loadings from the donors' loadings, then $E[Y_t(0)]=E[\sum_{i\in\mathcal D}\alpha_iW_{it}]$ and the effect on the treated is $\tau_t=E[Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}]$ (Theorem 1). Identifying the effect therefore reduces to identifying the weights. The usual constrained least-squares weights do not do that: donor outcomes are noisy measurements of $\lambda_t$, so the regression has an errors-in-variables problem and the weights are inconsistent unless the pre-treatment fit is near perfect.

## Overview

Section 2 reviews classical synthetic control in a form that sets up the proximal reading. The data are $N+1$ units over $T$ periods; unit $0$ is treated after period $T_0$, and $T_1=T-T_0$. Asymptotics take $T_0$ and $T_1$ to infinity at the same rate with $N$ fixed. $Y_t$ is the treated unit's outcome and $W_{it}$ that of control $i$; potential outcomes are $(Y_t(1),Y_t(0))$ and $(W_{it}(1),W_{it}(0))$. The target is the average treatment effect on the treated at each post-treatment time, $\tau_t=E[Y_t(1)-Y_t(0)]$. (The PDF writes the range as $t\ge T_0$; post-treatment periods are $t>T_0$.)

## Main Content

### Assumptions 1-2: consistency and the interactive fixed effects model

**Assumption 1 (consistency).** $Y_t=Y_t(0)$ and $W_{it}=W_{it}(0)$ for $t\le T_0$; $Y_t=Y_t(1)$ and $W_{it}=W_{it}(1)$ for $t>T_0$.

> [!definition] Definition: interactive fixed effects model for synthetic control (Shi et al 2021, Assumption 2)
> Following Bai (2009),
> $$
> Y_t=\begin{cases}\beta_t+\mu_0^\top\lambda_t+\varepsilon_{0t}, & t>T_0\\ \mu_0^\top\lambda_t+\varepsilon_{0t}, & t\le T_0\end{cases}\qquad W_{it}=\mu_i^\top\lambda_t+\varepsilon_{it}, \qquad (1)
> $$
> with $E[\varepsilon_{it}\mid\lambda_t]=E[\varepsilon_{it}]=0$ for all $i,t$ (2). Here $\beta_t$ is a fixed time-varying treatment coefficient, $\lambda_t\in\mathbb R^r$ are unmeasured common factors (random, with no distributional restrictions, and either stationary or nonstationary), and $\mu_i$ are fixed $r\times1$ factor loadings.

^def-shi-interactive-fixed-effects

Treatment status is not exogenous: it may depend on $\mu_i^\top\lambda_t$. The interactive term is the main source of unmeasured confounding, so $\lambda_t$ plays the role of the unmeasured confounder $U$ of [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]. Figure 1 of the paper draws a DAG with $\lambda_t\to\lambda_{t+1}$, $\lambda_t$ pointing to treatment, to $Y_t$ and to each $W_{1t},\dots,W_{Nt}$.

The model implies $Y_t=Y_t(0)=\mu_0^\top\lambda_t+\varepsilon_{0t}$ for $t\le T_0$ (3), $Y_t(1)=Y_t(0)+\beta_t$ for $t>T_0$ (4), and $W_{it}=W_{it}(1)=W_{it}(0)=\mu_i^\top\lambda_t+\varepsilon_{it}$ (5). Because $\beta_t$ is deterministic, $\beta_t=Y_t(1)-Y_t(0)=\tau_t$. Equation (5) is a no-interference assumption: the controls are not affected by the treatment.

**Remark 1 (additive fixed effects).** The model can include time and unit effects, $Y_t(0)=\mu_0^\top\lambda_t+\delta_t+\zeta_0+\varepsilon_{0t}$ and $W_{it}=\mu_i^\top\lambda_t+\delta_t+\zeta_i+\varepsilon_{it}$ (Ferman and Pinto 2021).

### Assumption 3 and Theorem 1

Let $\mathcal D$ be the donor pool, a subset of the controls, with size $|\mathcal D|$.

> [!definition] Definition: existence of a synthetic control (Shi et al 2021, Assumption 3)
> There exist weights $\alpha_i\in\mathbb R$, $i\in\mathcal D$, such that
> $$
> \mu_0=\sum_{i\in\mathcal D}\alpha_i\mu_i. \qquad (6)
> $$

^def-shi-existence-of-sc

> [!theorem] Theorem: identification of the effect on the treated given SC weights (Shi et al 2021, Theorem 1)
> Under Assumptions 1-3, $E[Y_t(0)]=E[\sum_{i\in\mathcal D}\alpha_iW_{it}]$ for any $t$, and the effect on the treated is
> $$
> \tau_t=E\Big[Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}\Big],\quad t>T_0. \qquad (7)
> $$
> The proof is in Supplement Section B.

^thm-shi-sc-identification

**Remark 2 (constraints on the weights).** Abadie, Diamond and Hainmueller (2010) restrict the weights to be non-negative and sum to one, so the SC lies in the convex hull of the donors. Sum-to-one is implied by Assumption 3 when there are common factors $\delta_t$ with constant loadings (Remark 1). Non-negativity is mainly for interpretation, and when $|\mathcal D|$ exceeds the sample size the convex hull removes the need for regularisation (relaxations in Doudchenko and Imbens 2016). Weights satisfying Assumption 3 need not be unique, but all of them give the same $E[Y_t(0)]$, so the effect is identified as long as one set of weights is identified. The framework does not preclude convex-hull weights; it just does not require them.

### Why the usual SC weights fail without a good fit

In the pre-treatment period the model gives

$$
Y_t=\sum_{i\in\mathcal D}\alpha_iW_{it}+\Big(\varepsilon_{0t}-\sum_{i\in\mathcal D}\alpha_i\varepsilon_{it}\Big),\quad t\le T_0, \qquad (8)
$$

so the donor outcomes $W_{it}$ are proxies of $\lambda_t$ measured with error. The classical estimator is constrained least squares,

$$
\hat\alpha=\arg\min_{\alpha_i\ge0,\ \sum\alpha_i=1}\ \frac1{T_0}\sum_{t=1}^{T_0}\Big(Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}\Big)^2. \qquad (9)
$$

The residual in (8) is correlated with the regressors $W_{it}$ through $\varepsilon_{it}$, so $\hat\alpha$ is generally inconsistent even as $T_0\to\infty$, and the effect estimate is biased (Ferman and Pinto 2021), unless the $\varepsilon_{it}$ are zero. Ferman and Pinto (2019) and Powell (2018) show that $\hat\alpha$ converges to weights that both match the latent factors and minimise the noise in the synthetic outcome. The authors stress that this does not contradict Abadie, Diamond and Hainmueller (2010), whose bias bound (see [[Synthetic Control Bias Theory]]) assumes a near-perfect fit of observed outcomes and covariates, i.e. the objective in (9) close to zero, and who recommend against SC when the pre-treatment fit is poor. The proximal approach instead matches the underlying population parameters (the loadings) rather than the observed trajectories, which lets it accommodate an imperfect pre-treatment match.

**Related remedies discussed in the introduction.** Ferman and Pinto (2019) use lagged control outcomes as instruments, and Amjad, Shah and Shen (2018) de-noise the donor matrix by singular value thresholding; both require idiosyncratic errors independent across units and over time. The proximal approach allows serial correlation and both stationary and nonstationary factors.

## Examples

> [!example] One factor, one donor: the attenuation in numbers (illustrative, not from the paper)
> Let $r=1$, $\mu_0=\mu_1=1$, so the true weight is $\alpha_1=1$. Pre-treatment, $\lambda_t$ is stationary with mean 0 and variance 4, and $\varepsilon_{0t},\varepsilon_{1t}$ have variance 1, independent of everything else. Least squares of $Y_t=\lambda_t+\varepsilon_{0t}$ on $W_{1t}=\lambda_t+\varepsilon_{1t}$ converges to
> $$
> \frac{\operatorname{Cov}(W_1,Y)}{\operatorname{Var}(W_1)}=\frac{4}{4+1}=0.8,
> $$
> the textbook errors-in-variables attenuation. The synthetic unit then carries only 80% of the factor, and 20% of any post-treatment movement in $\lambda_t$ is misattributed to the treatment. A second control $W_{2t}=\lambda_t+\varepsilon_{2t}$, left out of the donor pool and with independent noise, fixes it: $\operatorname{Cov}(W_2,Y)/\operatorname{Cov}(W_2,W_1)=4/4=1$. That ratio is the proximal moment condition of [[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]] in its simplest form.

## Connections

- The classical method and its bias bound: [[Synthetic Control]], [[Synthetic Control Bias Theory]], [[Abadie 2021 - Overview]].
- The proximal vocabulary used here, with $\lambda_t$ as $U$ and donor outcomes as outcome-inducing proxies: [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]].
- Another factor-model treatment of SC, which also drops the convex-hull constraint: [[Generalized Synthetic Control Method]].
- The next step, identifying $\alpha$ with extra proxies: [[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]].
- The nonparametric version of Assumption 3: [[Shi et al 2021 - Nonparametric Confounding Bridge for SC]].

## See Also

- [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]] — the paper on one page.
- [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]] — the same factor model used to choose which units to treat.
