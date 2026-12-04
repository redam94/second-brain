---
title: "Doss VandenBerg 2026 - Setup and Doubly Robust Pseudo-Outcomes"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/dose-response
  - type/definition
  - doc/paper
source: "[[raw/2611.33440 Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves.md]]"
source_location: "Sec. 2, p. 5; Sec. 4.1, Assumptions I, D, S, E, pp. 16-20"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves"
doc_type: paper
status: ingested
depends_on:
  - "[[Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview]]"
  - "[[Potential Outcomes Framework]]"
  - "[[Conditional Independence Assumption]]"
used_by:
  - "[[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]]"
aliases:
  - Kennedy pseudo-outcome
  - continuous treatment effect curve
  - generalized propensity for a continuous treatment
---

# Doss VandenBerg 2026 - Setup and Doubly Robust Pseudo-Outcomes

> [!summary]
> The target is $\theta(a)=\mathbb E[Y^a]$ for a continuous treatment $A$ on $[b,c]$. Under consistency, positivity of the treatment density and ignorability given covariates $\mathbf L$, the pseudo-outcome $\xi(\mathbf Z;\mu,g)=\{Y-\mu(\mathbf L,A)\}/g(A\mid\mathbf L)+\int\mu(\mathbf l,A)\,dP(\mathbf l)$ of Kennedy et al. (2017) satisfies $\mathbb E[\xi\mid A=a]=\theta(a)$ when either the outcome regression $\mu$ or the generalized propensity $g=\pi/\omega$ is correct. Regressing estimated pseudo-outcomes on $A$ therefore turns the causal problem into a one-dimensional regression problem, to which the paper's shape-constrained bands are applied with K-fold cross-fitting.

## Overview

Section 2 states the method in one paragraph; Section 4.1 repeats the notation with the assumptions needed for the theory. This note collects both.

## Main Content

### Data and target

Observations $\mathbf Z_i=(\mathbf L_i,A_i,Y_i)$, $i=1,\dots,n$, i.i.d. with support $\mathcal L\times\mathcal A\times\mathcal Y$, $\mathcal L\subseteq\mathbb R^d$, $\mathcal A,\mathcal Y\subseteq\mathbb R$. $\mathbf L$ holds $d$ potential confounders, $A$ is the treatment dose, $Y$ the outcome, $Y^a$ the potential outcome at dose $a$.

> [!definition] Definition: Nuisance functions and target (Doss & VandenBerg 2026, Sec. 4.1)
> - Outcome regression $\mu_0(\mathbf l,a)=\mathbb E[Y\mid\mathbf L=\mathbf l,A=a]$.
> - Propensity (conditional density) $\pi_0(a\mid\mathbf l)=\frac{\partial}{\partial a}P(A\le a\mid\mathbf L=\mathbf l)$ and marginal treatment density $\omega_0(a)=\frac{\partial}{\partial a}P(A\le a)$.
> - Generalized propensity $g_0(a\mid\mathbf l)=\pi_0(a\mid\mathbf l)/\omega_0(a)$.
> - Target: the treatment (dose-response) curve $\theta(a)=\mathbb E[Y^a]$.

^def-doss-nuisances-target

### Identification

> [!definition] Definition: Assumption I, identification (Doss & VandenBerg 2026, p. 17)
> 1. Consistency: $A=a\Rightarrow Y=Y^a$.
> 2. Positivity: $\pi_0(a\mid\mathbf l)\ge\pi_{\min}>0$ for all $\mathbf l\in\mathcal L$ and $a\in(b,c)$.
> 3. Ignorability: $\mathbb E[Y^a\mid\mathbf L,A]=\mathbb E[Y^a\mid\mathbf L]$.

^def-doss-assumption-i

The paper cites Gill & Robins (2001) for these and notes positivity "can be a fairly strong assumption": every dose must be possible at every covariate value.

### The pseudo-outcome

> [!definition] Definition: Doubly robust pseudo-outcome (Kennedy et al. 2017, as used by Doss & VandenBerg 2026, Sec. 2)
> $$
> \xi(\mathbf Z;\mu,g)=\frac{Y-\mu(\mathbf L,A)}{g(A\mid\mathbf L)}+\int_{\mathcal L}\mu(\mathbf l,A)\,dP(\mathbf l).
> $$
> Double robustness: if either $\mu$ or $g$ is correct, $\mathbb E[\xi(\mathbf Z;\mu,g)\mid A=a]=\theta(a)$.
> The empirical version replaces $P$ by $\mathbb P_n$: $\breve\xi(\mathbf Z;\mu,g)=\{Y-\mu(\mathbf L,A)\}/g(A\mid\mathbf L)+\int\mu(\mathbf l,A)\,d\mathbb P_n(\mathbf l)$.
> The paper distinguishes oracle $\tilde\xi_i=\xi(\mathbf Z_i;\mu_0,g_0)$, partial-oracle $\mathring\xi_i=\xi(\mathbf Z_i;\hat\mu,\hat g)$ and estimated $\hat\xi_i=\breve\xi(\mathbf Z_i;\hat\mu,\hat g)$ pseudo-outcomes.

^def-doss-pseudo-outcome

**Why it works, informally.** The first term is an inverse-weighted residual: if $\mu=\mu_0$ its conditional mean is zero; if $g=g_0$ the weighting by $1/g_0=\omega_0/\pi_0$ converts the conditional distribution of $\mathbf L$ given $A=a$ back to the marginal one, so the residual corrects any error in $\mu$. The second term is the regression-based (g-formula) estimate of $\theta(A)$. Kennedy et al. (2017) showed that a local linear regression of estimated pseudo-outcomes on $A$ is consistent with a nuisance error governed by the *product* of the two nuisance errors.

### Distributional assumptions

> [!definition] Definition: Assumption D, distribution (Doss & VandenBerg 2026, p. 17)
> 1. $A$ is supported on a bounded interval $[b,c]$ (implied by positivity).
> 2. $g_0$ and $\mu_0$ are uniformly bounded.
> 3. $\theta\in\mathcal M_i\cap\mathcal L^2[b,c]$ for $i=0$ (nondecreasing) or $i=1$ (convex).
> 4. $\tau(\mathbf l,a)=\mathbb V(Y\mid\mathbf L=\mathbf l,A=a)$ lies in $[\tau_{\min},\tau_{\max}]$ with $0<\tau_{\min}\le\tau_{\max}<\infty$.
> 5. Subexponential tails: $\sup_{a\in(b,c)}\mathbb P[\exp(|Y|)\mid A=a]<\infty$.

^def-doss-assumption-d

### Cross-fitting the pseudo-outcomes

To avoid the entropy conditions of Kennedy et al. (2017) and Doss et al. (2024), the sample is split into $K$ folds. For observation $i$ in fold $v$,

$$
\hat\xi_{i,v}=\frac{Y_{i,v}-\hat\mu_{-v}(\mathbf L_{i,v},A_{i,v})}{\hat g_{-v}(\mathbf L_{i,v},A_{i,v})}+\frac{1}{n_v}\sum_{k=1}^{n_v}\hat\mu_{-v}(\mathbf L_{k,v},A_{i,v}),
$$

with $\hat\mu_{-v},\hat g_{-v}$ fitted on the other folds. The marginalising average uses the covariates **of the same fold**. Using the out-of-fold covariates instead may give tighter bands but loses the coverage guarantee, because it creates dependence *between* folds; the authors saw coverage loss on flat (monotone) or linear (convex) regions in simulations when they did this.

> [!definition] Definition: Assumption S, sample splitting (Doss & VandenBerg 2026, p. 18)
> The split is asymptotically even: $\frac{1}{K^2}\sum_{v=1}^K\frac{n}{n_v}=1+o\big((\log n)^{-1/2}\big)$.

^def-doss-assumption-s

> [!definition] Definition: Assumption E, nuisance estimation (Doss & VandenBerg 2026, p. 19)
> For each fold $v$, with $\|u\|_B=\sup_{x\in B}|u(x)|$:
> $$
> \|\hat g_{-v}-g_0\|_{\mathcal Z}=O_p(r_g(n)),\qquad\|\hat\mu_{-v}-\mu_0\|_{\mathcal Z}=O_p(r_\mu(n)),
> $$
> $$
> \|\hat\sigma_v^2-\sigma^2\|_{\mathcal A}=o_p\big((\log n)^{-1/2}\big),\qquad\|\hat\eta_v-\eta_0\|_{\mathcal A^2}=o_p\big((\log n)^{-1/2}\big),
> $$
> and $r_\mu(n)r_g(n)=o\big((nh_{\max})^{-1/2}\big)$, $r_g(n)=o(1/\sqrt{\log n})$, $r_\mu(n)=o(1/\sqrt{\log n})$.

^def-doss-assumption-e

Here $\sigma_0(a)^2=\mathbb V(\xi\mid A=a)=\mathbb P[\tau(\mathbf L,A)/g_0(A\mid\mathbf L)^2\mid A=a]$ and $\eta_0(a_1,a_2)=\operatorname{Cov}(\mu_0(\mathbf L,a_1),\mu_0(\mathbf L,a_2))$; see [[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]] for why $\eta_0$ is needed.

**Remark 4.1, on double robustness.** Because $h_{\max}$ is normally a constant, the product condition is effectively $o(n^{-1/2})$, which in practice forces *both* nuisances to be consistent; the bands are rate doubly robust, not model doubly robust. Letting $h_{\max}\to0$ slowly would allow one nuisance to be misspecified in theory, but the authors call that "a theoretical trick rather than useful guidance for practice".

## Examples

> [!example] Example: The pseudo-outcome with one misspecified nuisance
> Take a single covariate $L\in\{0,1\}$ with $P(L=1)=0.5$, true $\mu_0(l,a)=a+2l$, so $\theta(a)=a+1$. Suppose the analyst uses the wrong regression $\mu(l,a)=a$ (ignoring $L$) but the correct $g_0$. Then $\int\mu(l,A)\,dP(l)=A$, and the residual term is $\{Y-A\}/g_0(A\mid L)$ with conditional mean $2L/g_0(A\mid L)$ given $(L,A)$. Averaging over $L\mid A=a$ with density proportional to $\pi_0(a\mid l)P(l)$ gives $\mathbb E[2L/g_0(A\mid L)\mid A=a]=\sum_l 2l\,\frac{\pi_0(a\mid l)P(l)}{\omega_0(a)}\cdot\frac{\omega_0(a)}{\pi_0(a\mid l)}=2\,\mathbb E[L]=1$. So $\mathbb E[\xi\mid A=a]=a+1=\theta(a)$: the weighted residual repairs the omitted confounder.

## Connections

- The binary-treatment analogue is the AIPW score in [[DML Estimators for ATE and the Interactive Model]]; the product-rate condition is the one in [[Neyman Orthogonality]].
- Positivity for continuous doses is the density version of [[Common Support and Overlap]]; the paper drops units with $\hat g<0.1$ in practice ([[Doss VandenBerg 2026 - Simulations and Nurse Staffing Application]]).

## See Also

- [[Cross-Fitting and Sample Splitting]]
- [[Frequentist Causal Estimation]]
