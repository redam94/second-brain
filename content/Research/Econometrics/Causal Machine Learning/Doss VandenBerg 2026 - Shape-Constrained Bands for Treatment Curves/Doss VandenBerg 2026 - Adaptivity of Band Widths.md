---
title: "Doss VandenBerg 2026 - Adaptivity of Band Widths"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/dose-response
  - type/theorem
  - doc/paper
source: "[[raw/2611.33440 Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves.md]]"
source_location: "Sec. 3.4, eq. (8), Lemma 3.5, Theorems 3.4-3.8, pp. 14-16"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves"
doc_type: paper
status: ingested
depends_on:
  - "[[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]]"
  - "[[Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands]]"
used_by:
  - "[[Doss VandenBerg 2026 - Simulations and Nurse Staffing Application]]"
aliases:
  - adaptive confidence band width
  - local flatness adaptation
---

# Doss VandenBerg 2026 - Adaptivity of Band Widths

> [!summary]
> With $h_{\min}=Cn^{-r}$, $r\in(0,2/3)$, and $\rho_n=\log n/n$, a bias-variance bound (Lemma 3.5) shows that the band width at $t$ is at most the best trade-off, over $h$, between how much $\phi$ moves within a window of width $h$ and $\sqrt{\log n}\,(nh)^{-1/2}$. Consequences: near a point where a monotone curve behaves like $|a|^{\beta_0}$ the width is $O_p(\rho_n^{\beta_0/(2\beta_0+1)})$; near a convex curve whose derivative behaves like $|a|^{\beta_1}$ it is $O_p(\rho_n^{(\beta_1+1)/(2\beta_1+3)})$; where the curve is flat (monotone) or linear (convex) it is $O_p(n^{-1/2})$, locally and uniformly on interior intervals; and for Hölder-$\beta$ curves the uniform width is $O_p(\rho_n^{\beta/(2\beta+1)})$. None of these needs $\beta$ to be known. The rates are optimal up to log factors, which cannot be removed for uniform bands.

## Overview

A band is only useful if it is narrow where the data allow. Section 3.4 shows the bands from [[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]] automatically pick a bandwidth per point that is as good, up to logs, as an oracle that knows the local smoothness. The authors do not prove lower bounds in their setting, relying on the white-noise lower bounds being believed to apply; for pointwise intervals the polylog factors could be removed (Cai, Low & Xia 2013) but for uniform bands they cannot (Dümbgen 2003).

## Main Content

### Assumptions for this section

$$
h_{\min}=Cn^{-r},\quad r\in(0,2/3),\quad C>0;\qquad\rho_n:=\log n/n,\qquad(8)
$$

with $h_{\max}$ constant (this implies the $h_{\min}$ condition of Lemma 3.1). Monotone bands and convex lower bands use nonnegative one-sided kernels on $[0,1]$ or $[-1,0]$; convex upper bands use a nonnegative symmetric kernel on $[-1,1]$, as in [[Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands|Theorem 3.3]]. Notation: $A_n\le O_p(r_n)$ means $\max(0,A_n)=O_p(r_n)$.

> [!theorem] Lemma 3.5: Bias-variance bound for the bands (Doss & VandenBerg 2026)
> Assume $\phi\in\mathcal M_j$ and the conditions of Lemmas 3.1 and 3.2. There is a random $K_n=O_p(1)$, not depending on $(h,t)$, such that with probability tending to one, for all $(h,t)\in V_n$:
> 1. $j=0$:
> $$
> \hat u_0(t)-\phi(t)\le\phi(t+h)-\phi(t)+K_n\Gamma^\circ_{u,0}(h)(nh)^{-1/2},\qquad\phi(t)-\hat\ell_0(t)\le\phi(t)-\phi(t-h)+K_n\Gamma^\circ_{l,0}(h)(nh)^{-1/2}.
> $$
> 2. $j=1$: $\phi(t)-\hat\ell_1(t)\le K_n\big(\Delta_h^2\phi(t)+\Gamma^\circ_{l,1}(h)(nh)^{-1/2}\big)$, and if $(h,t)$ satisfies (7), $\hat u_1(t)-\phi(t)\le\Delta_h^2\phi(t)+K_n\Gamma^\circ_{u,1}(h)(nh)^{-1/2}$,
>
> where $\Delta_h^2\phi(t)=\phi(t+h)-2\phi(t)+\phi(t-h)$. (Proof in Section 10.3, not read.)

^thm-doss-bias-variance-bound

Read it as: width $\lesssim$ (change of $\phi$ across one window) $+$ (noise of one window, inflated by $\Gamma\sim\sqrt{\log n}$). Since each band takes the best $h$ for its $t$, the width is bounded by the minimum over $h$ of the right-hand side.

### Local adaptation

> [!theorem] Theorem 3.4: Local flatness adaptation, monotone (Doss & VandenBerg 2026)
> Under (8) and the kernels above, fix $t\in(b,c)$ and $\phi\in\mathcal M_0$ with $\phi(t+a)=\phi(t)+M\operatorname{sign}(a)|a|^{\beta_0}+o(|a|^{\beta_0})$ as $a\to0$, where $M\in\mathbb R$ and $\beta_0>\frac{1}{2r}-\frac12$. Then
> $$
> \hat u_0(t)-\hat\ell_0(t)\le O_p\big(\rho_n^{\beta_0/(2\beta_0+1)}\big),
> $$
> and if $\phi$ is constant in a neighbourhood of $t$, $\hat u_0(t)-\hat\ell_0(t)\le O_p(n^{-1/2})$. Taking $r$ close to $2/3$ allows any $\beta_0>1/4$.

^thm-doss-local-flatness

**Proof.** For small $\delta$, $\phi(t+\delta)-\phi(t-\delta)\le4M\delta^{\beta_0}$. Take $h_n=\rho_n^{1/(2\beta_0+1)}$, which exceeds $h_{\min}$ for large $n$ because of the restriction on $\beta_0$. Lemma 3.5 gives width $\le4M\rho_n^{\beta_0/(2\beta_0+1)}+O_p(1)\sqrt{\log n}(nh_n)^{-1/2}=O_p(\rho_n^{\beta_0/(2\beta_0+1)})$. If $\phi$ is constant on $[t-\eta,t+\eta]$, take $h=\eta$: no bias term, and the width is $O_p(1)\Gamma(\eta)(n\eta)^{-1/2}=O_p(n^{-1/2})$.

> [!theorem] Theorem 3.5: Local linearity adaptation, convex (Doss & VandenBerg 2026)
> Under (8), the kernels above and $\omega$ continuous on $[b,c]$, for $\phi\in\mathcal M_1$ with $\phi'(t+a)=\phi'(t)+M\operatorname{sign}(a)|a|^{\beta_1}+o(|a|^{\beta_1})$ at a fixed $t$, $M\ge0$ and $\beta_1>\max\big(0,\frac{1}{2r}-\frac32\big)$:
> $$
> \hat u_1(t)-\hat\ell_1(t)\le O_p\big(\rho_n^{(\beta_1+1)/(2\beta_1+3)}\big),
> $$
> and if $\phi$ is linear on a neighbourhood of $t$, the width is $O_p(n^{-1/2})$. (Proof analogous, using Lemma 3.5(ii) and Theorem 3.3.)

^thm-doss-local-linearity

### Global adaptation

> [!theorem] Theorems 3.6 and 3.7: Global flatness and linearity (Doss & VandenBerg 2026)
> If $\phi$ is constant on $[b,c]$ (monotone bands), or $\omega$ is continuous and $\phi$ is linear on $[b,c]$ (convex bands), then for any $\delta>0$ and $h_{\min}<\delta$ for large $n$,
> $$
> \sup_{t\in[b+\delta,c-\delta]}\big(\hat u_j(t)-\hat\ell_j(t)\big)\le O_p(n^{-1/2}).
> $$

^thm-doss-global-flat-linear

These use the uniformity of Lemma 3.5 in $t$ and $h$ with a fixed bandwidth $h<\delta$; in the convex case Theorem 3.3 supplies condition (7) for all $(h,t)$ at once.

> [!definition] Definition: Hölder classes (Doss & VandenBerg 2026, pp. 15-16)
> For $M>0$ and $\beta\in(0,1]$, $\mathcal H_{\beta,M}=\{g:|g(x)-g(y)|\le M|x-y|^\beta\ \forall x,y\}$; for $\beta\in(1,2]$, $\mathcal H_{\beta,M}=\{g\in C^1:g'\in\mathcal H_{\beta-1,M}\}$.

^def-doss-holder-class

> [!theorem] Theorem 3.8: Global adaptation to Hölder smoothness (Doss & VandenBerg 2026)
> Assume (8), the kernels above and, for $j=1$, $\omega$ continuous on $[b,c]$. Let $\delta>0$. For $\phi\in\mathcal M_j\cap\mathcal H_{\beta,M}$ with $\beta\in\big(\frac{1}{2r}-\frac12,1\big]$ and $j=0$, or $\beta\in\big(\max(1,\frac{1}{2r}-\frac12),2\big]$ and $j=1$,
> $$
> \sup_{t\in(b+\delta,c-\delta)}\big(\hat u_j(t)-\hat\ell_j(t)\big)\le O_p\big(\rho_n^{\beta/(2\beta+1)}\big).
> $$

^thm-doss-holder-adaptation

**Proof.** With $h_n=\rho_n^{1/(2\beta+1)}$, $\phi(t+h)-\phi(t-h)\le Ch^\beta$ ($j=0$) or $\Delta_h^2\phi(t)\le Ch^\beta$ ($j=1$) on $[b+h,c-h]$; by Theorem 3.3, (7) holds for all $(h_n,t)$ with probability tending to one, and Lemma 3.5 gives $O_p(1)(h_n^\beta+\sqrt{\log n}(nh_n)^{-1/2})=O_p(\rho_n^{\beta/(2\beta+1)})$.

## Examples

> [!example] Example: What the rates mean at the simulation sample sizes
> With $\rho_n=\log n/n$ (natural log), ignoring constants:
>
> | $n$ | $\rho_n$ | $\beta=1$: $\rho_n^{1/3}$ | $\beta=2$: $\rho_n^{2/5}$ | flat/linear: $n^{-1/2}$ |
> |---|---|---|---|---|
> | 1000 | 0.0069 | 0.190 | 0.137 | 0.032 |
> | 2000 | 0.0038 | 0.156 | 0.108 | 0.022 |
> | 10000 | 0.00092 | 0.097 | 0.061 | 0.010 |
>
> Flat or linear stretches shrink several times faster than curved ones. This is the qualitative pattern of Figures 1-2: band length is smallest where $\theta_2$ is flat and $\theta_3$ is linear ([[Doss VandenBerg 2026 - Simulations and Nurse Staffing Application]]).

## Connections

- In MMM terms, the saturated part of a concave response curve is the (near-)linear region of $-\theta$, where Theorem 3.5 gives the fastest rate: [[Shape (Saturation) Effects]].
- Adaptive bandwidth choice by taking a supremum over a grid of $h$, rather than plug-in or cross-validated bandwidths, is a different philosophy from the fixed-$h$ local linear estimator of Kennedy et al. (2017).

## See Also

- [[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]] — the causal bands inherit this construction; the paper does not restate the rates for them.
