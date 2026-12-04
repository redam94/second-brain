---
title: "Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/theorem
  - doc/paper
source: "[[raw/2009.10982 Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning.md]]"
source_location: "Sec. 3, Eqs. (12)-(17), Remark 4, pp. 7-10"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]"
used_by:
  - "[[Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments]]"
  - "[[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]"
  - "[[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]]"
  - "[[Shi et al 2021 - Nonparametric Confounding Bridge for SC]]"
  - "[[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]]"
  - "[[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]]"
  - "[[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]]"
aliases:
  - outcome confounding bridge function
  - proximal g-formula
  - proximal completeness conditions
---

# Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula

> [!summary]
> The **outcome confounding bridge** $h(a,x,w)$ is any solution of $E(Y\mid a,z,x)=\sum_w h(a,x,w)f(w\mid a,x,z)$, a Fredholm integral equation of the first kind. If $Z$ and $W$ satisfy the proxy conditions and a **completeness** condition (the proxies vary enough relative to $U$; for categorical variables, $Z$ and $W$ each have at least as many categories as $U$), the mean potential outcome is identified by the **proximal g-formula** $\beta(a)=\sum_{w,x}h(a,x,w)f(w,x)$, without ever modelling $U$. The bridge need not be unique, the equation can be ill-posed, it has a closed form when $A$, $W$, $Z$ are binary, and it collapses to Robins' g-formula when $(X,W)$ already gives exchangeability.

## Overview

This is the point-treatment identification result. The paper summarises it from Miao, Geng and Tchetgen Tchetgen (2018, Biometrika) and refers there for the full mathematical conditions; the new material is the intuition, the binary closed form and the link to the standard g-formula.

## Main Content

### The bridge equation

> [!definition] Definition: outcome confounding bridge function (Tchetgen Tchetgen et al 2020, Eq. 12)
> An outcome confounding bridge function is any $h(a,x,w)$ solving
> $$
> E(Y\mid a,z,x)=\sum_w h(a,x,w)\,f(w\mid a,x,z)\quad\text{for all } a,z,x, \qquad (12)
> $$
> where the sum is an integral for continuous $w$. Equation (12) involves only observed quantities; it is an inverse problem, a Fredholm integral equation of the first kind.

^def-outcome-confounding-bridge

### Completeness

> [!definition] Definition: completeness conditions for proximal identification (Tchetgen Tchetgen et al 2020, Eqs. 13, 14, 16)
> For any function $v$,
> $$
> E\{v(U)\mid z,a,x\}=0\ \text{for all } z,a,x \iff v(U)=0. \qquad (13)
> $$
> Existence of a solution to (12) also requires
> $$
> E\{v(Z)\mid w,a,x\}=0\ \text{for all } w,a,x \iff v(Z)=0, \qquad (16)
> $$
> which cannot hold unless $W$ is $U$-relevant. For categorical $U$, $Z$, $W$ with $d_u$, $d_z$, $d_w$ categories, completeness requires
> $$
> \min(d_z,d_w)\ge d_u. \qquad (14)
> $$

^def-proximal-completeness

Condition (13) relates the range of $U$ to that of $Z$: the proxies must vary enough relative to the variability of $U$. Condition (14) says proximal learning can handle unmeasured confounding in the categorical case as long as $U$ has no more categories than either proxy, which the authors present as a rationale for measuring a rich set of baseline characteristics. In the categorical case, Shi et al. (2020) show that (14) plus a rank condition on a matrix built from the distribution of $W$ given $(Z,A,X)$ suffices for (12) to have a solution.

### The proximal g-formula

> [!theorem] Theorem: proximal g-formula (Tchetgen Tchetgen et al 2020, Eq. 15, after Miao, Geng and Tchetgen Tchetgen 2018)
> Under the proxy conditions $Y\perp\!\!\!\perp Z\mid A,U,X$ and $W\perp\!\!\!\perp(A,Z)\mid U,X$, the completeness condition (13), and existence of a bridge $h$ solving (12),
> $$
> \beta(a)=E(Y_a)=\sum_{w,x}h(a,x,w)\,f(w,x). \qquad (15)
> $$
> Any solution of (12) gives the same value of $\beta(a)$. Moreover $E(Y_a\mid u,x)=\sum_w h(a,x,w)f(w\mid u,x)$.

^thm-proximal-g-formula

**Why it works.** Under latent exchangeability given $(U,X)$, $\beta(a)=\sum_{u,x}E(Y\mid a,u,x)f(u,x)$. The bridge satisfies $E(Y_a\mid u,x)=\sum_wh(a,x,w)f(w\mid u,x)$, so averaging over $(u,x)$ replaces the unknown distribution of $U$ by the observed distribution of $W$. The paper stresses this as the remarkable feature: $U$ is accounted for without measuring it or estimating its distribution, provided the imperfect proxies are rich enough for the inverse problem to have a solution in a model-free framework.

### Closed form for binary proxies

For binary $A$, $W$, $Z$, the paper prints the unique solution to (12) as

$$
h(a,x,w)=E(Y\mid a,z,x)-g(a,x)\,[w-\Pr(W=1\mid a,z,x)], \qquad (17)
$$

$$
g(a,x)=\frac{E(Y\mid a,z=1,x)-E(Y\mid a,z=0,x)}{\Pr(W=1\mid a,z=1,x)-\Pr(W=1\mid a,z=0,x)},
$$

and notes that although the right side appears to depend on $z$, it does not. For $h$ to be finite, $\Pr(W=1\mid a,z=1,x)-\Pr(W=1\mid a,z=0,x)\neq0$: $W$ must be associated with $Z$ given $(A,X)$, which holds to the extent that $W$ and $Z$ are strong proxies of $U$. The paper then gives the closed form

$$
\beta(a)=E_X\{E(Y\mid a,Z,X)-g(a,X)[\Pr(W=1\mid a,X)-\Pr(W=1\mid a,Z,X)]\}.
$$

$g(a,x)$ has the form of a Wald ratio: the $Z$-contrast in $Y$ divided by the $Z$-contrast in $W$, i.e. the slope $h(a,x,1)-h(a,x,0)$.

> [!warning] Sign as printed
> Substituting a binary $h$ into (12) gives $E(Y\mid a,z,x)=h(a,x,0)+\{h(a,x,1)-h(a,x,0)\}\Pr(W=1\mid a,z,x)$, so $h(a,x,w)=E(Y\mid a,z,x)+g(a,x)[w-\Pr(W=1\mid a,z,x)]$, with a **plus** sign, is the version that does not depend on $z$ (see the worked check under Examples). The minus sign in (17) and in the closed form for $\beta(a)$ above is reproduced as printed in v1; read it as a sign slip. This check is the note's own algebra, not a statement in the paper.

Shi et al. (2020) generalise the closed form to categorical variables for the additive effect of a binary treatment.

### Ill-posedness and the parametric route

Unlike the g-formula, the proximal g-formula is generally not in closed form; (12) must be solved numerically, which can be computationally intensive and unstable because the problem can be ill-posed: a small error in estimating the left side of (12) can produce a large error in the solution. Ill-posedness is usually handled by regularisation. The paper's alternative is to model $h$ directly (proximal g-computation, see [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]). In the linear model of [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]], there is $\eta=(\eta_0,\eta_a,\eta_x',\eta_W)$ with $h(A,X,W;\eta)=\eta_0+\eta_aA+\eta_x'X+\eta_WW$ and $E\{Y-h(A,X,W;\eta)\mid A,Z,X\}=0$, so (12) holds and $\beta_a=\eta_a=E\{h(1,X,W;\eta)-h(0,X,W;\eta)\}$.

### Relation to the standard g-formula

If $L=(X,W)$ already gives exchangeability (no $Z$ needed), then $h(a,x,w)=E(Y\mid a,x,w)$ solves (12) and (15) becomes $\beta(a)=\sum_{w,x}E(Y\mid a,x,w)f(w,x)$, the standard g-formula. In the paper's words, "exchangeability may be viewed as a form of regularization of equation (12) which automatically yields a unique stable solution to the integral equation."

### Remark 4: an alternative set of conditions

Miao, Shi and Tchetgen Tchetgen (2018) instead assume a priori that a bridge exists with $E(Y_a\mid u,x)=\sum_wh(a,x,w)f(w\mid u,x)$, and replace the untestable completeness (13) by the testable condition $E\{v(w)\mid z,a,x\}=0$ for all $z,a,x$ only if $v(w)=0$; they then show $h$ must solve (12).

## Examples

> [!example] Binary bridge with numbers (illustrative, not from the paper)
> Fix $a$ and $x$. Suppose $E(Y\mid a,z=1,x)=0.50$, $E(Y\mid a,z=0,x)=0.40$, $\Pr(W=1\mid a,z=1,x)=0.70$ and $\Pr(W=1\mid a,z=0,x)=0.45$. Then $g(a,x)=0.10/0.25=0.4$, the slope of $h$ in $w$.
>
> With the plus sign, $h(a,x,w)=E(Y\mid a,z,x)+0.4\,[w-\Pr(W=1\mid a,z,x)]$. Using $z=1$: $h(a,x,1)=0.50+0.4(0.30)=0.62$ and $h(a,x,0)=0.50-0.4(0.70)=0.22$. Using $z=0$: $h(a,x,1)=0.40+0.4(0.55)=0.62$ and $h(a,x,0)=0.40-0.4(0.45)=0.22$. The two agree, as they must. With the printed minus sign the $z=1$ and $z=0$ versions would give $0.38$ and $0.18$ for $h(a,x,1)$, which do not agree.
>
> If in the population $\Pr(W=1\mid x)=0.6$ at this $x$, the bridge averages to $0.22+0.4(0.6)=0.46$: the confounding-adjusted mean $E(Y_a\mid x)$ under the proxy assumptions, which differs from both conditional means $0.50$ and $0.40$.

## Connections

- The time-varying extension, where two nested bridge functions are needed: [[Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments]].
- The g-formula that (15) generalises: [[Time-Varying Treatments and G-computation]].
- The Wald-ratio form of $g(a,x)$ echoes the IV estimand in [[Instrumental Variables]].
- Regression-based estimators of the bridge: [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]].

## See Also

- [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] — the paper on one page.
