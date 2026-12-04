---
title: "Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - topic/conformal-prediction
  - type/theorem
  - doc/paper
source: "[[raw/1712.09089 Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls.md]]"
source_location: "Sec. 3, Assumptions 2-5, Remark 2, Theorems 1-2, pp. 17-22; Appendix E opening, p. 47; Appendix F end, p. 53"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]]"
  - "[[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]]"
used_by:
  - "[[Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets]]"
aliases:
  - CSC conformal test validity
  - estimator stability condition
  - Chernozhukov Wuthrich Zhu Theorem 1
---

# Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability

> [!summary]
> Outside the exchangeable case, the permutation test is approximately valid with an explicit, non-asymptotic bound on its size error along two routes. **Theorem 1 (consistency):** if the proxy estimator is consistent pointwise and in prediction norm under the null and the errors are iid (for all permutations) or stationary and strongly mixing (for moving blocks), the size error is bounded by a constant times $(T_*/T_0)^{1/4}\log T$ plus terms in the estimation error; the data themselves may trend. **Theorem 2 (stability):** if the model is wrong and the estimator inconsistent, the moving-block test is still approximately valid when the data under the null are stationary and $\beta$-mixing and the estimator barely changes when $O(\log T_0)$ observations are swapped out. The paper notes that unrestricted non-stationarity and misspecification cannot both be allowed in general.

## Overview

Section 3 provides finite-sample bounds on size accuracy that make the test exact as $T_0\to\infty$; because they are non-asymptotic, they hold uniformly over rich classes of data-generating processes. Section 3.1 assumes consistent estimation and allows non-stationary data, asking only that $\{u_t\}$ be stationary and weakly dependent. Section 3.2 allows misspecification and inconsistent estimators but asks the data to be stationary and weakly dependent and the estimator to be stable.

## Main Content

### Route 1: consistent proxy estimation

**Assumption 2 (regularity of the shock process).** The density of $S(u)$ exists and is bounded, and $\{u_t\}_{t=1}^T$ is either (2.1) iid, or (2.2) stationary and strongly mixing with the sum of mixing coefficients bounded by $M$. Condition 2.1 goes with $\Pi_{\text{all}}$; 2.2, which covers ARMA and GARCH processes and could be weakened to ergodicity, requires moving blocks $\Pi_{\to}$.

**Remark 2 (heteroscedasticity).** Conditional heteroscedasticity in $u_t$ is allowed; unconditional heteroscedasticity is allowed in the data $\{Z_t\}$ but not in $\{u_t\}$. If it is suspected, one can filter the residuals to standardized ones, adding a modelling layer so that the "fundamental" shocks are stationary under the null.

**Assumption 3 (consistency under the null).** There are sequences $\delta_T,\gamma_T\to0$ such that with probability at least $1-\gamma_T$: (1) $\|\hat P^N-P^N\|_2^2/T\le\delta_T^2$; (2) $|\hat P^N_t-P^N_t|\le\delta_T$ for $T_0+1\le t\le T$. Section 4 gives primitive conditions ([[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]]).

> [!theorem] Theorem: approximate validity under consistent estimation (Chernozhukov Wuthrich Zhu 2017, Theorem 1)
> Let $T_*$ be fixed. Suppose Assumptions 1 and 3 hold, Assumption 2.1 holds if $\Pi=\Pi_{\text{all}}$ and 2.2 if $\Pi=\Pi_{\to}$, and the density of $S(u)$ is bounded by $D$ under the null. Then
> $$
> \big|\Pr(\hat p\le\alpha)-\alpha\big|\le C\big(\tilde\delta_T+\delta_T+\sqrt{\delta_T}+\gamma_T\big),\qquad \tilde\delta_T=(T_*/T_0)^{1/4}\log T,
> $$
> where $C$ depends on $T_*$, $M$ and $D$ but not on $T$.

^thm-cwz-validity-consistency

On power, the paper notes that a better model for $P^N_t$ lowers the shock variance and so raises power.

### Route 2: estimator stability under misspecification

Classical misspecification means the estimator converges to a pseudo-true value (White 1996); if $\hat P^N$ is consistent for a pseudo-true $P^*$ and $\{Y^N_{1t}-P^*_t\}$ is stationary and weakly dependent, Route 1 already applies. Pseudo-true consistency is verifiable in low dimensions but elusive in high dimensions, so Route 2 asks only for **stability**. The basic idea: if the estimator were non-random or independent of the data, stationarity and weak dependence would make the moving-block p-value approximately uniform by a uniform law of large numbers for dependent data. The key insight is that stable estimators are approximately independent of any few observations.

Notation: write $S(Z,\beta)=\phi(Z_{T_0+1},\dots,Z_{T_0+T_*};\beta)$. Let $\{\tilde Z_t\}$ be iid draws from the distribution of $Z_1$, independent of $Z$, and for $H\subseteq\{1,\dots,T\}$ let $Z_H$ replace $Z_t$ by $\tilde Z_t$ for $t\in H$. Split time into $R$ blocks of length $m=\lfloor T_0/R\rfloor$, enlarge each by $k$ periods (with $T_*<k<m$) to sets $\tilde H_1,\dots,\tilde H_R$ of size at most $3m$, and take $R\asymp T_0/\log T_0$ so that each set has about $\log T_0$ points.

**Assumption 4 (estimator stability).** With $\Pi=\Pi_{\to}$, there is a non-decreasing $\rho_T(\cdot)$ such that, with probability at least $1-\gamma_{1,T}$, $\max_\pi|S(Z^\pi,\hat\beta(Z))-S(Z^\pi,\hat\beta(Z_H))|\le\rho_T(|H|)$ for every $H\in\{\tilde H_1,\dots,\tilde H_R\}$, and likewise for an independent copy of $Z$. It strengthens the perturb-one sensitivity condition of Lei et al. (2018, Assumption A.3), holds when $\hat\beta$ converges to a pseudo-true value, and more generally needs only that swapping $O(\log T_0)$ of the $T_0+T_*$ points changes the estimator little, which accommodates high-dimensional CSC methods.

**Assumption 5 (regularity of the data).** The data under the null $\{Z_t\}$ are stationary and $\beta$-mixing with coefficients at most $D_1\exp(-D_2i^{D_3})$, and for each $j$ the density of the statistic's distribution under $\hat\beta(Z_{\tilde H_j})$ is bounded by $\xi_T$ with probability at least $1-\gamma_{2,T}$. Markov chains, GARCH and stochastic volatility models satisfy the mixing condition with $D_3=1$ (Carrasco and Chen 2002); the density bound says the residual distribution does not collapse, for example $\xi_T=O(1)$ when outcomes and controls are jointly Gaussian with conditional variance bounded below.

> [!theorem] Theorem: approximate validity under estimator stability (Chernozhukov Wuthrich Zhu 2017, Theorem 2)
> Let $\Pi=\Pi_{\to}$ and suppose Assumptions 4 and 5 hold. Under the null there is $C_1>0$ depending only on $D_1,D_2,D_3$ such that for any $R$ with $k<\lfloor T_0/R\rfloor$ and $R<T_0/2$,
> $$
> \big|\Pr(\hat p\le\alpha)-\alpha\big|\le C_1\sqrt{\xi_T\,\rho_T(T_0/R+2k)}+C_1\Big(\frac{R\,[\log(T_0/R)]^{1/D_3}}{T_0}\Big)^{1/4}+C_1e^{-(k-T_*+1)^{1/D_3}}+C_1\sqrt{\gamma_{1,T}}+C_1\sqrt{\gamma_{2,T}}.
> $$

^thm-cwz-validity-stability

The paper also states a stronger result that bounds the expected deviation of the rejection probability conditional on the estimator fitted to perturbed data, so the p-value is nearly uniform conditional on $\hat\beta(Z)$; under exchangeability it would be exactly uniform. The bound vanishes with $k\asymp T_0/R\asymp\log T_0$. $R$ is a device of the proof and plays no role in computing the test.

**Limits.** Allowing both unrestricted non-stationarity and misspecification is not possible in general. With non-stationary data one needs correct specification and consistency, or enough structure on the non-stationarity to pre-process the data to stationarity. Appendix E notes that stability is easy to establish for low-dimensional estimators, must be checked case by case in high dimensions, is verified there for the constrained Lasso, and that the authors know of no other work establishing it for high-dimensional estimators. Appendix F (only its closing page was read) uses Ridge regression to show an estimator that is stable without being consistent.

## Examples

> [!example] Example: how slowly the Theorem 1 term shrinks (vault arithmetic)
> Ignoring the unknown constant $C$, take $T_*=1$. At $T_0=100$, $\tilde\delta_T=(1/100)^{1/4}\log101\approx0.32\times4.6\approx1.5$; at $T_0=10{,}000$, $(10^{-4})^{1/4}\log10{,}001=0.1\times9.2\approx0.92$. In the application ($T_*=6$, $T_0=19$, $T=25$) it is $(6/19)^{1/4}\log25\approx0.75\times3.2\approx2.4$. The bound is a statement about rates; for samples of the size used in practice, the reassurance comes from the exact result under exchangeability and from the simulations, not from the numerical value of the bound.

## Connections

- The exact case these results approximate: Theorem D.1 in [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]].
- Exchangeability and its time-series substitutes in the vault: [[Q - Exchangeability and What Replaces It When It Fails]], [[Marginal vs Conditional Coverage]].
- Abadie and Zhao's test uses held-out periods instead of stability arguments: [[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]].

## See Also

- [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]] — primitive conditions for Assumption 3.
- [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]] — the paper on one page.
