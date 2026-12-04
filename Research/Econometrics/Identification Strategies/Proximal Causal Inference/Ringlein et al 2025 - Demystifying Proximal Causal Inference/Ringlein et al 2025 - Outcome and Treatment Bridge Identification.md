---
title: "Ringlein et al 2025 - Outcome and Treatment Bridge Identification"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/theorem
  - doc/paper
source: "[[raw/2512.24413 Ringlein et al 2025 - Demystifying Proximal Causal Inference.md]]"
source_location: "Secs. 3.2, 3.3, 3.5, Assumptions 8-11 and 8*, 10*, Eqs. (1)-(8), Figure 3, Remarks 7-9, pp. 6-11; Appendix I.IV, pp. 24-25"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Ringlein et al 2025 - Demystifying Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles]]"
  - "[[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]"
used_by:
  - "[[Ringlein et al 2025 - Completeness Conditions in Practice]]"
  - "[[Ringlein et al 2025 - PCI Estimators Compared]]"
  - "[[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]]"
aliases:
  - treatment bridge function
  - treatment confounding bridge
  - proximal IPW identification
---

# Ringlein et al 2025 - Outcome and Treatment Bridge Identification

> [!summary]
> PCI has two main nonparametric identification paths. The **outcome bridge** $h(W,A,X)$ (Miao et al.; Tchetgen Tchetgen et al.) is a function of the outcome proxy whose conditional mean given $(U,A,X)$ equals $E[Y\mid U,A,X]$, a "noisy version" of the unobservable outcome regression, so $E[Y(a)]=E[h(W,a,X)]$, the **proximal g-formula**. The **treatment bridge** $q(Z,A,X)$ (Cui et al.) is a function of the treatment proxy whose conditional mean given $(U,A,X)$ equals $1/P(A=a\mid U,X)$, a noisy inverse propensity score, so $E[Y(a)]=E[I(A=a)Yq(Z,a,X)]$, a proximal IPW. Each bridge is defined by an observable integral equation; a completeness condition ($Z$ complete for $U$ for $h$, $W$ complete for $U$ for $q$) promotes it to the $U$-level property that identification needs, and a second completeness condition between the proxies, with regularity conditions, guarantees that a bridge exists.

## Overview

Sections 3.2-3.3 explain the bridge functions intuitively before stating the formal results, and Figure 3 lines the two paths up side by side. The outcome-bridge path is treated more formally in [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]; this note adds the intuition, the treatment-bridge path and the comparison.

## Main Content

### The outcome bridge: intuition

The outcome bridge is a function $h(W,A,X)$ satisfying, for $a=0,1$,

$$
E[Y\mid U,A=a,X]=E[h(W,a,X)\mid U,A=a,X], \qquad (1)
$$

an integral equation $E[Y\mid U,A=a,X]=\int_w h(w,a,X)f(W=w\mid U,a,X)\,dw$. Following Miao et al. (2024), Eq. (1) says that, for fixed $(a,x)$, the effect of $U$ on $Y$ equals the effect of $U$ on a transformation of $W$; hence the name. It requires $W$ to be $U$-relevant: if $W\perp\!\!\!\perp U\mid A,X$, the right side could not vary with $U$. If $U$ were observed, $E[Y(a)]=E\{E[Y\mid U,X,A=a]\}$; $h(W,a,X)$ can stand in for $E[Y\mid U,X,A=a]$ because its value varies with the noise in $W$ but averages out correctly. Since $W\perp\!\!\!\perp A\mid U,X$, the right side of (1) equals $E[h(W,a,X)\mid U,X]$, and so $E[Y(a)]=E[h(W,a,X)]$. Because $U$ is unobserved, (1) cannot be solved directly; its observable counterpart replaces $U$ by $Z$:

$$
E[Y\mid Z,A,X]=E[h(W,A,X)\mid Z,A,X]. \qquad (2)
$$

### The outcome bridge: identification (Miao et al. 2018; Tchetgen Tchetgen et al. 2024)

> [!theorem] Theorem: outcome-bridge identification of the ATE (Ringlein et al 2025, Assumptions 8-9, Eqs. 3-4)
> Under the base PCI assumptions, suppose
> - **(A.8) an outcome bridge exists:** some $h(W,A,X)$ solves $E[Y\mid Z,a,X]=E[h(W,a,X)\mid Z,a,X]$ (2);
> - **(A.9) $Z$ is complete for $U$ given $(A,X)$:** for any $a,x$ and square-integrable $g$, $E[g(U)\mid Z,a,x]=0$ a.s. implies $g(U)=0$ a.s.
>
> Then any such $h$ satisfies (1), and
> $$
> E[Y(a)]=E[h(W,a,X)],\qquad \tau_h=E[h(W,1,X)-h(W,0,X)]. \qquad (3\text{-}4)
> $$
> Existence of $h$ can instead be derived from **(A.8\*) $W$ complete for $Z$ given $(A,X)$**, $E[g(Z)\mid W,A,X]=0\Rightarrow g(Z)=0$, plus regularity conditions, which also give uniqueness. Uniqueness is not needed: every solution of (2) gives the same $E[Y(a)]$.

^thm-ringlein-outcome-bridge-identification

**Proof sketch (Appendix I.IV).** Iterating expectations over $U$ and using A.6, the left side of (2) is $\int_u E[Y\mid A,X,u]f(u\mid A,X,Z)\,du$; using A.7, the right side is $\int_u\int_w h(w,A,X)f(w\mid A,X,u)f(u\mid Z,A,X)\,dw\,du$. Their difference is $\int_u g(u)f(u\mid Z,A,X)\,du=0$ with $g(u)=E[Y\mid A,X,u]-\int_w h(w,A,X)f(w\mid A,X,u)\,dw$, and A.9 forces $g=0$, which is (1). Then $E[Y(a)]=\iint E[Y(a)\mid u,x]f(x,u)$, and A.4, A.1, (1) and A.7 turn this into $E[h(W,a,X)]$; latent positivity (A.5) is what makes $E[Y\mid x,u,a]$ defined everywhere it is needed. A.9 is "the critical step": it promotes the observable equation (2) into the $U$-level property (1).

The estimand $\tau_h$ is the **proximal g-formula**, the analogue of $\tau=E[\mu_1(X)-\mu_0(X)]$, and plugging in an estimate of $h$ is **proximal g-computation**.

### The treatment bridge (Cui et al. 2024)

The treatment bridge $q(Z,A,X)$ satisfies

$$
P(A=a\mid U,X)^{-1}=E[q(Z,a,X)\mid U,A=a,X], \qquad (5)
$$

so it is a noisy version of the unobservable inverse propensity score $1/P(A=a\mid U,X)$, and requires $Z$ to be $U$-relevant. In the propensity-score literature's terms, $q$ is a **valid weighting function**: weighting outcomes by $q(Z,A,X)$ balances both observed and unobserved confounders.

> [!theorem] Theorem: treatment-bridge identification of the ATE (Ringlein et al 2025, Assumptions 10-11, Eqs. 6-8)
> Under the base PCI assumptions, suppose
> - **(A.10) a treatment bridge exists:** for $a=0,1$ some $q(Z,A,X)$ solves $P(A=a\mid W,X)^{-1}=E[q(Z,a,X)\mid W,A=a,X]$ (6);
> - **(A.11) $W$ is complete for $U$ given $(A,X)$:** $E[g(U)\mid W,A,X]=0\Rightarrow g(U)=0$.
>
> Then (5) holds and
> $$
> E[Y(a)]=E[I(A=a)\,Y\,q(Z,a,X)],\qquad \tau_q=E[I(A=1)Yq(Z,1,X)-I(A=0)Yq(Z,0,X)]. \qquad (7\text{-}8)
> $$
> Existence of $q$ follows from **(A.10\*) $Z$ complete for $W$ given $(A,X)$** plus regularity conditions (supplement of Cui et al.). Cui et al. write the estimand compactly as $\tau_q=E[(-1)^{1-A}Yq(Z,A,X)]$.

^thm-ringlein-treatment-bridge-identification

$\tau_q$ parallels the IPW estimand $E[AY/e(X)-(1-A)Y/(1-e(X))]$, with $q(Z,1,X)$ in the place of $e(U,X)^{-1}$.

### Side by side (Figure 3 and Section 3.5)

| | Outcome bridge path | Treatment bridge path |
|---|---|---|
| Sources | Miao et al. 2018; Tchetgen Tchetgen et al. 2024 | Cui et al. 2024 |
| Bridge | $h(W,A,X)$, noisy $E[Y\mid U,A,X]$ | $q(Z,A,X)$, noisy $P(A=a\mid U,X)^{-1}$ |
| Observable equation | $E[Y\mid Z,A,X]=E[h(W,a,X)\mid Z,A,X]$ | $P(A=a\mid W,X)^{-1}=E[q(Z,a,X)\mid W,a,X]$ |
| Completeness for identification | $Z$ complete for $U$ (A.9) | $W$ complete for $U$ (A.11) |
| Completeness for existence (with regularity) | $W$ complete for $Z$ (A.8\*) | $Z$ complete for $W$ (A.10\*) |
| Identified mean | $E[h(W,a,X)]$ | $E[I(A=a)Yq(Z,a,X)]$ |
| Analogue under unconfoundedness | outcome regression | IPW |

### Variations and difficulties

- **Remark 7: the other direction.** Miao et al. (2024) start by assuming a bridge that satisfies the $U$-level equation (1), derive (2) by integrating over $f(U\mid Z,A,X)$ with A.6-A.7, and use completeness of $Z$ for $W$ to make the bridge unique. So the original approach goes (2) to (1), the alternative (1) to (2). The original needs no uniqueness for identification (non-uniqueness is then a problem for estimation and inference) and starts from an equation that can be estimated; the alternative gives more direct intuition about the bridge's role. Cui et al. note a similar alternative path for $q$.
- **Remark 8: ill-posedness.** Equations (1) and (2) are Fredholm integral equations of the first kind, which are not part of standard statistics curricula. They are often ill-posed: a solution may not exist, may not be unique, or may not change smoothly with the data.
- **Remark 9: parametric shortcuts.** If $E[Y\mid Z,A,X]$ and $f(w\mid Z,A,X)$ were known, a factorization such as a singular value decomposition could recover $h$, but usually without closed form. So practice assumes a form, for example $h(W,A,X)=\eta_wW+\eta_aA+\eta_xX$, and estimates it directly; misspecifying that form can bias the result. The same holds for $q$.

## Examples

> [!example] A bridge in a two-proxy linear world (illustrative, not from the paper)
> Let $U$ be scalar, $E[Y\mid U,A,X]=1+2A+3U$ and $W=0.5U+e_W$ with $E[e_W\mid U,A,X]=0$. Then $h(W,A,X)=1+2A+6W$ satisfies (1), since $E[6W\mid U]=3U$. For a given unit $h$ is noisy, because $6e_W$ is added to the right answer, but its average over units with the same $U$ is exactly $1+2A+3U$. The proximal g-formula gives $\tau_h=E[h(W,1,X)-h(W,0,X)]=2$. Fitting this $h$ by regressing $Y$ on $W$ directly would fail because $e_W$ is correlated with $W$; equation (2) uses $Z$, which is correlated with $U$ but not with $e_W$, to find the coefficient 6.

## Connections

- The assumptions the bridges build on: [[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles]].
- The outcome bridge in the founding paper, with categorical completeness: [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]].
- What completeness means in practice: [[Ringlein et al 2025 - Completeness Conditions in Practice]].
- How each identification result becomes an estimator, and the doubly robust estimator that uses both bridges: [[Ringlein et al 2025 - PCI Estimators Compared]].
- A bridge function in synthetic control: [[Shi et al 2021 - Nonparametric Confounding Bridge for SC]].

## See Also

- [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]] — the paper on one page.
- [[Q - The Common Structure of Doubly-Robust Estimators]] — the outcome-model and weighting structure the two bridges mirror.
