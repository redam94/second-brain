---
title: "Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - topic/conformal-prediction
  - type/method
  - doc/paper
source: "[[raw/1712.09089 Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls.md]]"
source_location: "Sec. 2.1-2.2, Assumption 1, Eqs. (1)-(2), Remark 1, Algorithm 1, Figure 2, pp. 7-11; Appendix D, Theorem D.1, Figure I.1, pp. 46-47 and 100"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]]"
  - "[[Fisher Randomization Test and the Sharp Null]]"
  - "[[Permutation Tests and Exact Inference]]"
  - "[[Split Conformal Prediction and the Coverage Guarantee]]"
used_by:
  - "[[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]]"
  - "[[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]]"
  - "[[Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets]]"
  - "[[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]]"
aliases:
  - CSC counterfactual model
  - moving block permutation test
  - Chernozhukov Wuthrich Zhu Theorem D.1
---

# Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test

> [!summary]
> The treated unit's untreated outcome is a mean-unbiased proxy plus a stationary error, $Y^N_{1t}=P^N_t+u_t$, and the policy adds $\theta_t$ in post periods. A sharp null on the whole post-period path $\theta$ reveals the counterfactual, so the proxy is re-estimated on all $T$ periods with the null imposed, residuals are formed, and a statistic of the post-period residuals is compared with its values under permutations of the residuals over time (all permutations, or cyclic moving blocks). Theorem D.1: if the data are exchangeable under the null and the estimator is invariant to reordering the data, the test is exact. Inverting the test over a grid gives pointwise confidence intervals for each $\theta_t$.

## Overview

The idea is easiest with one post period and a known proxy: under the null one can compute $Y^N_{1t}$ and $u_t$ in every period, and if $\{u_t\}$ is stationary, weakly dependent and unaffected by the intervention, $u_{T_0+1}$ has the same distribution as the pre-period errors. P-values then come from permuting (blocks of) residuals across time. The rest of the paper replaces "known proxy" with "estimated proxy" and works out when that is harmless.

## Main Content

### The counterfactual model

There are $T$ periods for the treated unit $j=1$: the first $T_0$ untreated, the remaining $T_*=T-T_0$ treated, with $T_*$ typically short relative to $T_0$. Potential outcomes are $Y^I_{1t}$ and $Y^N_{1t}$, the effect is $\theta_t=Y^I_{1t}-Y^N_{1t}$, and the observed outcome is $Y_{1t}=Y^N_{1t}+D_t(Y^I_{1t}-Y^N_{1t})$ with $D_t=1(t>T_0)$. There are $J\ge1$ untreated control units $j=2,\dots,J+1$, with $Y_{jt}=Y^N_{jt}$, and covariates $X_{jt}$.

> [!definition] Definition: Assumption 1, counterfactual model (Chernozhukov Wuthrich Zhu 2017, Assumption 1)
> $\{P^N_t\}$ is a sequence of mean-unbiased proxies for the counterfactual, $\{\mathbb E(P^N_t)\}=\{\mathbb E(Y^N_{1t})\}$, and $\{\theta_t\}$ is a fixed sequence with $\theta_t=0$ for $t\le T_0$. The model (CMF) is
> $$
> Y^N_{1t}=P^N_t+u_t,\qquad Y^I_{1t}=P^N_t+\theta_t+u_t,\qquad \mathbb E(u_t)=0,\quad t=1,\dots,T,
> $$
> where $\{u_t\}$ is a centered stationary stochastic process.

^def-cwz-counterfactual-model

The proxy may be fixed or random, and the dependence between $P^N_t$ and $u_t$ is unrestricted. The model also postulates that $\{u_t\}$ is **invariant under the intervention**, which the authors call the fundamental identifying assumption: the timing of the intervention must be independent of whatever would change the distribution of $u_t$. If the policy does change that distribution, the test can be read as a structural break test or the effect can be treated as random (see [[Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets]]).

### Sharp null and data under the null

With $\theta=(\theta_{T_0+1},\dots,\theta_T)'$, the null is

$$
H_0:\theta=\theta^0. \tag{1}
$$

It is sharp: in post periods $Y^N_{1t}=Y_{1t}-\theta^0_t$. The data under the null are $Z=(Z_1,\dots,Z_T)'$ with $Z_t=(Y^N_{1t},Y^N_{2t},\dots,Y^N_{J+1,t},X'_{1t},\dots,X'_{J+1,t})'$ for $t\le T_0$, and the first entry replaced by $Y^I_{1t}-\theta^0_t$ for $t>T_0$. The proxy $\hat P^N_t$ is estimated from $Z$, that is **under the null and using all periods**, giving residuals $\hat u_t=Y^N_{1t}-\hat P^N_t$. The paper stresses that this is essential for small-sample performance, and that fitting on pre-treatment data only, without imposing the null, does not give exact validity even with iid data.

### Statistic, permutations and p-value

> [!definition] Definition: test statistic (Chernozhukov Wuthrich Zhu 2017, Sec. 2.2)
> $$
> S(\hat u)=S_q(\hat u)=\Big(\frac{1}{\sqrt{T_*}}\sum_{t=T_0+1}^{T}|\hat u_t|^q\Big)^{1/q},
> $$
> with large values indicating rejection.

^def-cwz-test-statistic

The choice of $q$ targets the alternative: $q=\infty$ has power against a large effect lasting a few periods, $q=1$ or $2$ against an effect that persists. The application uses $S_1$, which behaves well with heavy tails. Remark 1 notes other statistics, for example $S(\hat u)=T_*^{-1/2}\big|\sum_{t=T_0+1}^T\hat u_t\big|$ for the average effect.

A permutation $\pi$ is a one-to-one map of $\{1,\dots,T\}$ onto itself; a set $\Pi$ of permutations contains the identity. Two choices:

- **iid permutations** $\Pi_{\text{all}}$: all $T!$ permutations;
- **moving block permutations** $\Pi_{\to}=\{\pi_j:0\le j\le T-1\}$ with $\pi_j(i)=i+j$ if $i+j\le T$ and $i+j-T$ otherwise, so each $\pi_j$ shifts the series cyclically.

Under exchangeable residuals the choice does not affect exactness, and $\Pi_{\text{all}}$ gives more precise p-values and smaller attainable levels. Under the consistency results of Section 3 the choice depends on the dependence in $\{u_t\}$. A footnote mentions "iid block" permutations that split the series into blocks (natural block length $T_*$) and permute the blocks.

> [!definition] Definition: permutation p-value (Chernozhukov Wuthrich Zhu 2017, Eq. 2)
> With $\hat u_\pi=(\hat u_{\pi(1)},\dots,\hat u_{\pi(T)})'$,
> $$
> \hat p=1-\hat F(S(\hat u)),\qquad \hat F(x)=\frac{1}{|\Pi|}\sum_{\pi\in\Pi}1\{S(\hat u_\pi)<x\}. \tag{2}
> $$

^def-cwz-p-value

If the estimator is invariant to reordering the data over time, as many proxies in [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]] are, permuting residuals is equivalent to permuting the data.

### Pointwise confidence intervals

For a single period, $H_0:\theta_t=\theta^0_t$ uses the data $Z=(Z_1,\dots,Z_{T_0},Z_t)'$.

**Algorithm 1 (pointwise confidence intervals).**

1. Choose a fine grid $\Theta_t=\{\theta^0_{1t},\dots,\theta^0_{Gt}\}$ of $G$ candidate values.
2. For each candidate, form the data under that null and compute the p-value by (2).
3. Return $C_{1-\alpha}(t)=\{\theta\in\Theta_t:\hat p(\theta)>\alpha\}$.

### Exact validity under exchangeability (Appendix D)

> [!theorem] Theorem: exact validity (Chernozhukov Wuthrich Zhu 2017, Theorem D.1)
> Let $\Pi=\Pi_{\to}$ or $\Pi_{\text{all}}$. Suppose that under the null the data $\{Z_t\}$ are iid or exchangeable with respect to $\Pi$, that $\hat u_t=g(Z_t,\hat\beta)$, and that $\hat\beta=\hat\beta(\{Z_t\})$ is invariant to any permutation of the data. Then under the null $\{\hat u_t\}$ is exchangeable and the permutation p-value is unbiased in level, $\Pr(\hat p\le\alpha)\le\alpha$. If in addition $\{S(\hat u_\pi)\}_{\pi\in\Pi}$ has a continuous distribution,
> $$
> \alpha-\frac{1}{|\Pi|}\le\Pr(\hat p\le\alpha).
> $$

^thm-cwz-exact-validity

The invariance requirement holds for regression-based synthetic control, constrained Lasso and penalized regression once the null is imposed; it may fail for dynamic models such as linear or nonlinear autoregressions. Residuals can be exchangeable even when the data are not: in DiD an arbitrary common trend is removed by differencing. The authors present this as the source of robustness: a high-dimensional proxy may overfit in a short sample, but the test does not rely on the proxy being right, only on the symmetry created by imposing the null. Even when exchangeability fails, imposing the null matters most when $T_0$ is small, which is common in applications (the paper cites ADH 2003, 2010, 2015; Doudchenko and Imbens 2016; Cunningham and Shah 2018). Figure I.1 adds $T_0=99$ to Figure 1: imposing the null still helps there, and the size with $T_0=19$ under the null is better than the size with $T_0=99$ fitted on pre-periods only.

## Examples

> [!example] Example: a moving-block p-value with five periods (vault arithmetic)
> Take $T=5$, $T_0=4$, $T_*=1$, and suppose the residuals fitted under the null are $\hat u=(0.2,-0.1,0.3,-0.4,1.0)$. With $q=1$ the statistic is the absolute post-period residual, $S(\hat u)=1.0$. The shift $\pi_j$ puts $\hat u_{\pi_j(5)}$ in the post slot: $j=0$ gives $1.0$, $j=1$ gives $\hat u_1=0.2$, $j=2$ gives $|-0.1|=0.1$, $j=3$ gives $0.3$, $j=4$ gives $|-0.4|=0.4$. Four of the five permuted statistics fall below 1.0, so $\hat F(1.0)=4/5$ and $\hat p=0.2$. That is already the smallest value possible: with moving blocks $|\Pi|=T$, so $\hat p\ge1/T$, while $\Pi_{\text{all}}$ has $5!=120$ permutations and can go lower when $T_*>1$.

## Connections

- The conformal logic, fitting on the augmented sample and ranking the test point's residual, is the same as in full conformal prediction: [[Split Conformal Prediction and the Coverage Guarantee]], [[Conformal Inference for Counterfactuals and ITEs]].
- The sharp null is Fisher's, but the permutation is over time rather than over assignment: [[Fisher Randomization Test and the Sharp Null]], [[Sharp vs Weak Null Hypotheses]].
- Theorem D.1 is the result Abadie and Zhao invoke for their blank-period test: [[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]].
- When exchangeability fails, validity comes from [[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]].

## See Also

- [[Synthetic Control Inference and Diagnostics]] — the cross-unit placebo test this replaces.
- [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]] — the paper on one page.
