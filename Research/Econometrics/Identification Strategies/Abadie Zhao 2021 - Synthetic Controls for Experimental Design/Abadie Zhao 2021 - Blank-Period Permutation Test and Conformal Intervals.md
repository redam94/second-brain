---
title: "Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - topic/inference
  - type/method
  - doc/paper
source: "[[raw/2108.02196 Abadie Zhao 2021 - Synthetic Controls for Experimental Design.md]]"
source_location: "Sec. 3, Eqs. (17)-(21), Theorems 2-3, pp. 19-22; Appendix A.2-A.3 and Theorem A.2, pp. 42-46; Online Appendix OA.2 (Theorem OA.1) and OA.3 (Theorem OA.6)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Abadie Zhao 2021 - Synthetic Controls for Experimental Design"
doc_type: paper
status: ingested
depends_on:
  - "[[Abadie Zhao 2021 - Factor Model and Bias Bounds]]"
  - "[[Synthetic Control Inference and Diagnostics]]"
  - "[[Permutation Tests and Exact Inference]]"
  - "[[Split Conformal Prediction and the Coverage Guarantee]]"
  - "[[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]]"
used_by:
  - "[[Abadie Zhao 2021 - Walmart Illustration and Simulations]]"
aliases:
  - blank periods
  - blank-period permutation test
  - Abadie Zhao Theorem 2
---

# Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals

> [!summary]
> Split the pre-experiment periods into **fitting periods**, used to choose the weights, and **blank periods**, left unused. In each blank period the gap between synthetic treated and synthetic control units is a placebo effect. Under the null that treatment changes nothing beyond the distribution-preserving shocks, the experimental-period gaps and the blank-period placebos are exchangeable, so ranking a statistic of the experimental gaps among all re-labellings of blank and experimental periods gives a p-value that is exact when the factors are exchangeable over time (Theorem 2). An interval of $\pm$ the $(1-\alpha)$-quantile of the absolute blank-period placebos around each estimate has approximate pointwise coverage, a split-conformal construction (Theorem 3).

## Overview

With a handful of designed (not randomized) treated units, the usual placebo-in-space inference of observational synthetic controls is not appropriate: the treated and control units were picked by optimality, so reassigning treatment across units does not mimic the design. The paper instead permutes across **time**, using only periods that played no part in fitting.

## Main Content

### Blank periods and the null

Let $\mathcal B\subseteq\{1,\dots,T_0\}\setminus\mathcal E$ be blank periods, not used to compute $w^*,v^*$; without loss of generality $\mathcal B=\{1,\dots,T_0\}\setminus\mathcal E$ and $T_B=T_0-T_E$.

> [!definition] Definition: null hypothesis of no effect (Abadie Zhao 2021, Eq. 17)
> For $t=T_0+1,\dots,T$ and $j=1,\dots,J$,
> $$
> Y^I_{jt}=\delta_t+\theta_t'Z_j+\lambda_t'\mu_j+\xi_{jt},
> $$
> where $\xi_{jt}$ has the same distribution as $\epsilon_{jt}$. Under the null, $Y^I$ has the same distribution as $Y^N$, though realised values may differ.

^def-abadie-zhao-null

Define $\hat u_t=\hat\tau_t$ for experimental periods and, for $t\in\mathcal B$, the placebo effect $\hat u_t=\sum_jw^*_jY_{jt}-\sum_jv^*_jY_{jt}$.

### The test

Let $\Pi$ be the set of all $(T-T_0)$-element subsets of $\mathcal B\cup\{T_0+1,\dots,T\}$, so

$$
|\Pi|=\frac{(T-T_E)!}{(T-T_0)!\,(T_0-T_E)!}.
$$

For $\pi\in\Pi$ with $\pi(i)$ its $i$-th smallest element, $\hat e_\pi=(\hat u_{\pi(1)},\dots,\hat u_{\pi(T-T_0)})$; the observed vector is $\hat e=(\hat u_{T_0+1},\dots,\hat u_T)$. The default statistic is

$$
S(e)=\frac1{T-T_0}\sum_{t=1}^{T-T_0}|e_t|, \tag{18}
$$

with $L_p$ norms (as in Chernozhukov, Wüthrich and Zhu 2021) or one-sided versions using only positive or negative parts as alternatives.

> [!definition] Definition: blank-period permutation p-value (Abadie Zhao 2021, Eq. 19)
> $$
> \hat p=\frac1{|\Pi|}\sum_{\pi\in\Pi}\mathbb 1\{S(\hat e_\pi)\ge S(\hat e)\}.
> $$
> When $|\Pi|$ is large, random draws from $\Pi$ approximate $\hat p$.

^def-abadie-zhao-pvalue

> [!theorem] Theorem: exactness of the blank-period test (Abadie Zhao 2021, Theorem 2)
> Suppose Assumptions 1, 2(ii) and 3(i) hold, and $\{\lambda_t\}$ over $\mathcal B\cup\{T_0+1,\dots,T\}$ are exchangeable random variables independent of $\epsilon$ and $\xi$. Under the null (17), for any $\alpha\in[0,1]$,
> $$
> \alpha-\frac1{|\Pi|}\le\Pr(\hat p\le\alpha)\le\alpha,
> $$
> with probability over $\{\xi,\epsilon,\lambda\}$.

^thm-abadie-zhao-exact-test

Untreated outcomes may be non-stationary through $\delta_t+\theta_t'Z_j$, in contrast to Doudchenko et al. (2021), which needs i.i.d. data over time. Relaxations given in the paper:

- If Assumption 2(ii) fails, the result still holds when, for each $j$, the $\epsilon$ and $\xi$ sequences are exchangeable.
- If Assumption 3(i) fails, it still holds when $\{(\theta_t,\lambda_t)\}$ are exchangeable and independent of $\epsilon,\xi$.
- Exchangeable factors is a strong condition. **Theorem OA.1** (Online Appendix) treats fixed $\lambda_t$: under Assumptions 1-3, continuously distributed $\epsilon$ with density bounded by $\kappa$, and the null, there is an event $C$ on which $\alpha-2z_2-1/|\Pi|\le\Pr(\hat p\le\alpha)\le\alpha+2z_2$, with $\Pr(C)\ge1-2J\exp\!\big(-\tfrac{z_1^2\underline\zeta^2}{8\bar\sigma^2\bar\lambda^4F^2}T_E\big)-\tfrac{z_1}{z_2}4e\sqrt{2J(\min\{T-T_0,T_0-T_E\})^3}\,\kappa$ for arbitrary $z_1,z_2>0$. The authors note this is tight only for large $T_E$ and some parameter values.

**Proof route (App. A.2).** For experimental periods $u_t=\sum_jw^*_j\xi_{jt}-\sum_jv^*_j\epsilon_{jt}$, with the blank-period analogue; under the null and the assumptions $\{u_t\}$ are exchangeable, and $\hat u_t=\theta_t'\sum_j(w^*_j-v^*_j)Z_j+\lambda_t'\sum_j(w^*_j-v^*_j)\mu_j+u_t$. The paper then concludes that the result follows from Theorem D.1 of Chernozhukov, Wüthrich and Zhu (2021). The ATT version, Theorem OA.6 (exact under Assumption 5(i), exchangeable $\lambda$ and exchangeable $\epsilon,\xi$ sequences), follows from the same theorem.

**How it differs from earlier permutation methods.** It is related to but distinct from Abadie, Diamond and Hainmueller (2010), Chernozhukov, Wüthrich and Zhu (2019, 2021), Firpo and Possebom (2018) and Lei and Candès (2021). Like Chernozhukov, Wüthrich and Zhu (2021) it rearranges estimated effects across time; unlike them, who permute over all periods including pre-intervention ones, it permutes only blank and experimental periods, none of which were used to fit the weights. Combined with the factor model and a finite-sample analysis this gives a new procedure similar to split conformal prediction (Lei et al. 2018; Vovk, Gammerman and Shafer 2005).

### Confidence intervals

> [!definition] Definition: blank-period conformal interval (Abadie Zhao 2021, Eqs. 20-21)
> $$
> \hat q_{1-\alpha}=\inf\Big\{z\in\mathbb R:\frac1{T_0-T_E}\sum_{t\in\mathcal B}\mathbb 1\Big\{\Big|\sum_jw^*_jY_{jt}-\sum_jv^*_jY_{jt}\Big|\le z\Big\}\ge1-\alpha\Big\},
> $$
> the empirical $(1-\alpha)$-quantile of absolute blank-period placebo effects, and
> $$
> \hat C_{1-\alpha}(Y_{1t},\dots,Y_{Jt})=\big[\hat\tau_t-\hat q_{1-\alpha},\ \hat\tau_t+\hat q_{1-\alpha}\big].
> $$

^def-abadie-zhao-interval

> [!theorem] Theorem: approximate pointwise coverage (Abadie Zhao 2021, Theorem 3)
> Under Assumptions 1-3, if $\epsilon_{jt}$ is continuously distributed with density bounded by $\kappa<\infty$ and $\xi_{jt}$ has the same distribution as $\epsilon_{jt}$ in experimental periods, then for any $\alpha\in(0,1)$ and experimental period $t$, as $T_0-T_E\to\infty$ and $T_E\to\infty$,
> $$
> \Big|\Pr\big(\tau_t\in\hat C_{1-\alpha}\big)-(1-\alpha)\Big|=O\Big(\Big(\frac{\log(T_0-T_E)}{T_0-T_E}\Big)^{1/2}+\Big(\frac{\log T_E}{T_E}\Big)^{1/2}\Big)\to0.
> $$

^thm-abadie-zhao-coverage

The paper describes this as holding if the treatment does not change the distribution of the idiosyncratic noises. Theorem A.2 gives the explicit finite-sample version:

$$
\Big|\Pr\big(\tau_t\in\hat C_{1-\alpha}\big)-(1-\alpha)\Big|\le\sqrt{\frac{\log(2/z_B)}{2(T_0-T_E)}}+\kappa\sqrt{\frac{8eJ\bar\sigma^2\bar\lambda^2\bar\eta^2F^2}{\underline\zeta^2T_E}\log\frac{2J}{z_E}}+2\kappa\sqrt{\frac{8eJ\bar\sigma^2\bar\lambda^4F^2}{\underline\zeta^2T_E}\log\frac{2J}{z_E}}+z_B+3z_E
$$

for arbitrary $z_B,z_E>0$; setting $z_B=(T_0-T_E)^{-1/2}$ and $z_E=T_E^{-1/2}$ gives Theorem 3. The first term is a Dvoretzky-Kiefer-Wolfowitz-type bound on the blank-period empirical distribution (Lemma A.1 and conditions A.7-A.8 in App. A.3).

## Examples

> [!example] Example: the smallest attainable p-value (vault arithmetic)
> In the paper's simulation, $T=30$, $T_0=25$ and $T_E=20$, so there are 5 blank and 5 experimental periods and $|\Pi|=\binom{10}{5}=252$. If the observed experimental gaps are the most extreme arrangement, $\hat p=1/252\approx0.004$, which is exactly the p-value reported for the single simulated experiment in Sec. 5.1. A test at 1% is therefore possible only with at least $\binom{T-T_E}{T-T_0}\ge100$ arrangements; with 5 experimental weeks that needs at least 5 blank weeks (for 4 blank weeks, $\binom{9}{5}=126$ still works, but 3 gives only 56). In the Walmart illustration ($T=143$, $T_0=128$, $T_E=100$), $|\Pi|=\binom{43}{15}\approx1.5\times10^{11}$, so random sampling from $\Pi$ is the practical route.

> [!example] Example: reading the interval
> With 28 blank weeks (as in the Walmart illustration) and $\alpha=0.05$, $\hat q_{0.95}$ is the smallest value that at least $0.95\times28=26.6$, so 27, of the 28 absolute placebo gaps do not exceed: the 27th smallest. Every experimental week's interval has the same half-width, set by how well the synthetic units tracked each other in held-out weeks.

## Connections

- Placebo-in-space and RMSPE-ratio inference for observational synthetic controls, which this replaces: [[Synthetic Control Inference and Diagnostics]].
- The conformal synthetic control test whose Theorem D.1 the proof uses: [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]], with the theorem itself in [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]].
- Exchangeability-based exactness in general: [[Permutation Tests and Exact Inference]], [[Fisher Randomization Test and the Sharp Null]], [[Sharp vs Weak Null Hypotheses]].
- The quantile-of-held-out-residuals construction: [[Split Conformal Prediction and the Coverage Guarantee]], [[Conformal Inference for Counterfactuals and ITEs]].
- Placebo-based variance for synthetic DiD in marketing panels: [[SDID Inference - Bootstrap, Jackknife and Placebo]].

## See Also

- [[Abadie Zhao 2021 - Factor Model and Bias Bounds]] — the model and assumptions the theorems use.
- [[Abadie Zhao 2021 - Walmart Illustration and Simulations]] — test size and power in simulations.
