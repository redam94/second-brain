---
title: "Hung Chen 2026 - Outcome and Surrogate Bridge Identification"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/theorem
  - doc/paper
source: "[[raw/2601.17712 Hung Chen 2026 - Proximal Surrogate Index.md]]"
source_location: "Sec. 4.1 Assumptions 7-8, Theorem 1, Eqs. (13)-(14), Remark 2, pp. 8-9; Sec. 4.2 Assumptions 9-10, Theorem 2, Eqs. (15)-(16), Remarks 3-4, pp. 9-10; App. A.1, pp. 20-21; App. B.1-B.2, pp. 36-37"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Hung Chen 2026 - Proximal Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]]"
  - "[[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]"
  - "[[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]]"
  - "[[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]]"
used_by:
  - "[[Hung Chen 2026 - Multiply Robust Estimation and Efficiency]]"
  - "[[Hung Chen 2026 - Job Corps Application]]"
aliases:
  - proximal surrogate index
  - outcome bridge for surrogates
  - surrogate bridge function
---

# Hung Chen 2026 - Outcome and Surrogate Bridge Identification

> [!summary]
> The **outcome bridge** $h_0(W,S,X)$ solves $\mathbb E[Y\mid Z,S,X,G=\mathrm O]=\mathbb E[h_0(W,S,X)\mid Z,S,X,G=\mathrm O]$ in the observational sample. Under completeness in $Z$, it matches $\mathbb E[Y\mid U,S,X]$ after averaging over $W$ given $U$, it transports to the experiment, and $\mathbb E[Y(a)\mid X,G=\mathrm E]=\mathbb E[h_0(W,S,X)\mid A=a,X,G=\mathrm E]$ (Theorem 1). $h_0$ is the **proximal surrogate index**: impute it in the experiment and compare arms. The **surrogate bridge** $q_{a,0}(Z,S,X)$ solves a dual equation whose right side is a density ratio from the observational to the experimental arm-$a$ distribution; then $\mathbb E[Y(a)\mid G=\mathrm E]=\mathbb E[q_{a,0}(Z,S,X)\,Y\mid G=\mathrm O]$ (Theorem 2). With no confounder, $h_0$ is the surrogate index $\mu(s,x,\mathrm O)$ and $q_{a,0}$ is the surrogate score weight of Athey et al.

## Overview

This is the identification core of the paper (Sec. 4.1-4.2). It applies the proximal bridge idea of [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]] to the surrogate-to-outcome link, with $S$ in the place of the treatment, and adds a transport step to carry the bridge from the observational sample to the experiment. The structural assumptions used are in [[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]].

## Main Content

### Outcome bridge (Sec. 4.1)

> [!definition] Assumptions 7-8: outcome bridge and completeness in $Z$ (Hung Chen 2026)
> **Assumption 7.** There is a square-integrable $h_0:\mathcal W\times\mathcal S\times\mathcal X\to\mathbb R$ with
> $$
> \mathbb E[Y\mid Z,S,X,G=\mathrm O]=\mathbb E[h_0(W,S,X)\mid Z,S,X,G=\mathrm O]. \tag{13}
> $$
> **Assumption 8.** For any square-integrable $g$, if $\mathbb E[g(U)\mid Z=z,S=s,X=x]=0$ for all $(z,s,x)$, then $g(U)=0$ almost surely.

^def-hc-outcome-bridge

Equation (13) is a Fredholm integral equation of the first kind: it involves only observed variables in O, so $h_0$ is estimable there. Completeness in $Z$ says $Z$ varies enough to detect any variation in $U$; it is the same kind of condition used in nonparametric IV and in proximal inference.

> [!theorem] Theorem 1: identification via the outcome bridge (Hung Chen 2026)
> 1. Under Assumptions 5, 7 and 8: $\mathbb E[Y\mid U,S,X,G=\mathrm O]=\mathbb E[h_0(W,S,X)\mid U,X,G=\mathrm O]$.
> 2. If $h_0$ solves (13), under Assumptions 3, 4 and 6: $\mathbb E[Y\mid U,S,X,G=\mathrm E]=\mathbb E[h_0(W,S,X)\mid U,X,G=\mathrm E]$, so the same $h_0$ works in the experiment.
> 3. Under Assumptions 2-8:
> $$
> \mathbb E[Y(a)\mid X,G=\mathrm E]=\mathbb E[h_0(W,S,X)\mid A=a,X,G=\mathrm E]. \tag{14}
> $$
> Hence, with $\bar h^{(h)}(A,X)=\mathbb E[h(W,S,X)\mid A,X,G=\mathrm E]$ and $\bar h_0=\bar h^{(h_0)}$,
> $$
> \tau_0=\mathbb E[\bar h_0(1,X)-\bar h_0(0,X)\mid G=\mathrm E]=\mathbb E\Big[\frac{A\,h_0(W,S,X)}{e_0(X)}-\frac{(1-A)\,h_0(W,S,X)}{1-e_0(X)}\;\Big|\;G=\mathrm E\Big].
> $$

^thm-hc-outcome-bridge

**Proof outline (App. A.1).**

- *Part 1.* Iterate expectations over $U$ on both sides of (13), using $Z\perp\!\!\!\perp Y\mid(S,X,U,G)$ on the left and $W\perp\!\!\!\perp(S,Z)\mid(X,U,G)$ on the right; both become functions of $U$ averaged over $U\mid Z,S,X$. Completeness in $Z$ then equates the two functions of $U$.
- *Part 2.* Swap $G=\mathrm O$ for $G=\mathrm E$ on the left by $Y\perp\!\!\!\perp G\mid(S,X,U)$ and on the right by $W\perp\!\!\!\perp G\mid(X,U)$.
- *Part 3.* No direct effect and experimental unconfoundedness give $A\perp\!\!\!\perp Y(s)\mid(X,U,G=\mathrm E)$; with $S\perp\!\!\!\perp Y(s)\mid(A,X,U,G=\mathrm E)$ and the contraction property, $A\perp\!\!\!\perp Y\mid(S,X,U,G=\mathrm E)$ (Eq. 20), Surrogacy given $U$. Integrating over $U\mid S,A,X$ and $S\mid A,X$ in the experiment, and replacing $\mathbb E[Y\mid U,S,X,\mathrm E]$ by Part 2, gives (14) (Eqs. 21-33).

**Use.** Learn $h$ in O, impute $h(W,S,X)$ for every experimental unit, then use outcome regression or inverse propensity weighting on the imputed values.

### Surrogate bridge (Sec. 4.2)

> [!definition] Assumptions 9-10: surrogate bridge and completeness in $W$ (Hung Chen 2026)
> **Assumption 9.** For each $a$, there is a square-integrable $q_{a,0}:\mathcal Z\times\mathcal S\times\mathcal X\to\mathbb R$ with
> $$
> \mathbb E[q_{a,0}(Z,S,X)\mid W,S,X,G=\mathrm O]=\frac{f(W,S\mid A=a,X,G=\mathrm E)\,f(X\mid G=\mathrm E)}{f(W,S,X\mid G=\mathrm O)}. \tag{15}
> $$
> **Assumption 10.** For any square-integrable $g$, if $\mathbb E[g(U)\mid W=w,S=s,X=x]=0$ for all $(w,s,x)$, then $g(U)=0$ almost surely.

^def-hc-surrogate-bridge

> [!theorem] Theorem 2: identification via the surrogate bridge (Hung Chen 2026)
> 1. Under Assumptions 5, 9 and 10: $\mathbb E[q_{a,0}(Z,S,X)\mid U,S,X,G=\mathrm O]=\dfrac{f(U,S\mid A=a,X,G=\mathrm E)\,f(X\mid G=\mathrm E)}{f(U,S,X\mid G=\mathrm O)}$.
> 2. Under Assumptions 2-6, 9 and 10:
> $$
> \mathbb E[Y(a)\mid G=\mathrm E]=\mathbb E[q_{a,0}(Z,S,X)\,Y\mid G=\mathrm O], \tag{16}
> $$
> so $\tau_0=\mathbb E[q_{1,0}Y\mid G=\mathrm O]-\mathbb E[q_{0,0}Y\mid G=\mathrm O]$.

^thm-hc-surrogate-bridge

$q_{a,0}$ reweights the observational sample so that its joint distribution of $(U,S,X)$ looks like the experimental arm $a$; the observed outcomes are then averaged with those weights. The paper states this bridge form is new to the literature (Remark 3).

### Reduction to the surrogate index (Remarks 2 and 4; App. B.1-B.2)

With no unobserved confounder ($U=\varnothing$), the proxy conditions become $Z\perp\!\!\!\perp Y\mid S,X$ and $W\perp\!\!\!\perp(A,S,Z)\mid X$, and:

| Object | General | When $U=\varnothing$ |
|---|---|---|
| Outcome bridge | $h_0(W,S,X)$ solving (13) | $h_0(w,s,x)=\mathbb E[Y\mid S=s,X=x,G=\mathrm O]=\mu(s,x,\mathrm O)$, the surrogate index (by completeness) |
| Eq. (14) | proximal g-formula in E | the IPW form of the surrogate index estimand |
| Surrogate bridge | $q_{a,0}(Z,S,X)$ solving (15) | $q_{a,0}(S,X)=\dfrac{f(S\mid A=a,X,\mathrm E)f(X\mid\mathrm E)}{f(S,X\mid\mathrm O)}=\dfrac{P(A=a\mid S,X,\mathrm E)}{P(A=a\mid X,\mathrm E)}\cdot\dfrac{P(G=\mathrm E\mid S,X)}{P(G=\mathrm O\mid S,X)}\cdot\dfrac{P(G=\mathrm O)}{P(G=\mathrm E)}$ |

The last expression is the surrogate score times the sampling-score odds, exactly the weight in the surrogate score representation of [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]] (in those notes, $\rho(s,x)$ and $\varphi(s,x)$ with treatment written $W$).

## Examples

> [!example] Example: a linear outcome bridge (illustrative, not from the paper)
> **Setup.** Suppose $Y=\beta_S S+\gamma U+\varepsilon$ in O and $W=U+\nu$, with $\varepsilon$ and $\nu$ mean-zero noise independent of $(U,S,Z)$, and $Z$ correlated with $U$ but excluded from $Y$; no covariates.
>
> **Bridge.** Try $h(W,S)=b_0+b_SS+b_WW$. Equation (13) requires $\mathbb E[Y-h(W,S)\mid Z,S]=0$, which is a linear IV moment with $Z$ as instrument for the endogenous regressor $W$. Its solution is $b_S=\beta_S$, $b_W=\gamma$: the bridge recovers the causal slope of $S$.
>
> **Contrast.** Regressing $Y$ on $(S,W)$ by least squares gives a biased $b_S$, because $W$ is a noisy measure of $U$ (errors in variables). Adding $W$ and $Z$ as covariates is not the same as solving the bridge; this is why "Naive (2)" fails in [[Hung Chen 2026 - Job Corps Application]].

## Connections

- The point-treatment bridge and proximal g-formula: [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]; its two-stage linear version: [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]].
- Outcome versus treatment bridges in the one-sample case: [[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]]; completeness in practice: [[Ringlein et al 2025 - Completeness Conditions in Practice]].
- The surrogate index and score these reduce to: [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]].
- Combining the two bridges: [[Hung Chen 2026 - Multiply Robust Estimation and Efficiency]].

## See Also

- [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]] — Proposition 2's equality of outcome regressions across samples, which Theorem 1 Part 2 parallels with $U$ in the conditioning set.
