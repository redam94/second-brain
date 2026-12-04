---
title: "Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/dose-response
  - type/theorem
  - doc/paper
source: "[[raw/2611.33440 Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves.md]]"
source_location: "Sec. 3.3, eq. (6), Remarks 3.4-3.5, Lemma 3.4, Proposition 3.1 with condition (7), Theorem 3.3, pp. 12-13"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves"
doc_type: paper
status: ingested
depends_on:
  - "[[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]]"
used_by:
  - "[[Doss VandenBerg 2026 - Adaptivity of Band Widths]]"
  - "[[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]]"
aliases:
  - one-sided kernels for monotone bands
  - local linear bias under convexity
---

# Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands

> [!summary]
> The bands need estimators whose conditional bias has a known sign at every $(h,t)$. For a nondecreasing curve, Nadaraya-Watson with a kernel supported only to the left of $t$ underestimates and one supported only to the right overestimates, whatever the design and reweighting (Dümbgen's linear kernels, eq. (6)). For a convex curve Nadaraya-Watson can be biased in either direction under random design, so the paper switches to local linear regression: with any nonnegative one-sided kernel its conditional bias is nonpositive (Lemma 3.4), giving the lower band. No kernel guarantees a nonnegative bias for every convex curve, but a design-only condition (Proposition 3.1) can be checked at each $(h,t)$, and with a symmetric kernel it holds everywhere with probability tending to one (Theorem 3.3). In practice: Epanechnikov for the convex upper band, the maximum of the two one-sided bands for the convex lower band.

## Overview

Condition (4) of [[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]] asks for $\mathbb E[\hat\phi^{(\ell)}\mid X_{1:n}]\le\phi(t)\le\mathbb E[\hat\phi^{(u)}\mid X_{1:n}]$ for all $(h,t)\in V_n$. This note collects which kernels deliver it.

## Main Content

### Monotone curves: one-sided Nadaraya-Watson

> [!definition] Definition: Dümbgen's one-sided linear kernels (Doss & VandenBerg 2026, eq. (6))
> $$
> \psi^{(\ell)}(x)=\begin{cases}1+x & x\in[-1,0]\\0&\text{else}\end{cases}\qquad\text{and}\qquad\psi^{(u)}(x)=\begin{cases}1-x&x\in[0,1]\\0&\text{else.}\end{cases}
> $$

^def-doss-one-sided-kernels

For $\phi\in\mathcal M_0$ a Nadaraya-Watson estimator with a kernel on nonpositive (nonnegative) arguments averages $\phi$ over points at or to the left (right) of $t$, so its conditional mean is at most (at least) $\phi(t)$. Remark 3.4: this holds for any reweighting $f$; $f=\omega$ reproduces Dümbgen's unconditional bias exactly; in the simulations $f=\hat\omega_n$, a kernel density estimate.

### Convex curves: why Nadaraya-Watson fails

Remark 3.5: Dümbgen's kernels have the right *unconditional* bias for convex $\phi$ under the white-noise model, but under random design the *conditional* bias given $X_{1:n}$ "will often be in the wrong direction", and the conditional bias need not converge to the unconditional one faster than the bands shrink, so the problem does not vanish asymptotically. Dümbgen's Section 8 kernels for non-uniform designs change with every $(h,t)$ and design, so they do not solve the problem either.

> [!theorem] Lemma 3.4: Local linear lower bias for convex curves (Doss & VandenBerg 2026)
> Let $\phi\in\mathcal M_1$ and $\psi$ a nonnegative one-sided kernel. Then for all $(h,t)\in V$, $\mathbb E[\hat\phi^\psi_{n,1}(h,t)\mid X_1,\dots,X_n]\le\phi(t)$.

^thm-doss-ll-lower-bias

**Proof (p. 12-13).** Take support $[0,1]$ and weights $W_i=\psi_{h,t}(X_i)\ge0$. Let $\Phi(x)$ be the conditional mean of the weighted least-squares line evaluated at $x$ and $e(x)=\phi(x)-\Phi(x)$. The normal equations give $\sum_iW_ie(X_i)=0$ and $\sum_iW_iX_ie(X_i)=0$. So $e$ is zero or changes sign on the support of $\psi_{h,t}$; being convex, it has at most two roots. If it had exactly one root $r$, then $(X_i-r)$ and $e(X_i)$ would share signs and $\sum_iW_i(X_i-r)e(X_i)\ne0$, contradicting $\sum_iW_iX_ie(X_i)-r\sum_iW_ie(X_i)=0$. Hence $e$ has two roots inside the support, it is nonpositive between them and nonnegative outside; $t$ is on the edge of the one-sided support, so $e(t)\ge0$, i.e. $\phi(t)\ge\mathbb E[\hat\phi_{n,1}\mid X_{1:n}]$.

The intuition: a straight line fitted to a convex function lies above it in the middle and below it at the ends, and a one-sided window puts $t$ at an end.

**Practice for the lower band.** Use local linear estimates with *both* kernels in (6) and take the pointwise maximum of the two lower bands, which "takes advantage of the adaptive properties from either side".

### Convex curves: the upper band

With $\bar X_{h,t}=\sum_j\psi_{h,t}(X_j)X_j/\sum_j\psi_{h,t}(X_j)$ and $X_{\max,h,t},X_{\min,h,t}$ the largest and smallest $X_i$ with $\psi_{h,t}(X_i)>0$:

> [!theorem] Proposition 3.1: Checkable condition for the upper band (Doss & VandenBerg 2026)
> For a local linear estimator, $\mathbb E[\hat\phi^\psi_{n,1}(h,t)\mid X_{1:n}]\ge\phi(t)$ for **all** convex $\phi$ if and only if
> $$
> \begin{cases}\bar X_{h,t}+\dfrac{\sum_j\psi_{h,t}(X_j)(X_j-\bar X_{h,t})^2}{(\bar X_{h,t}-t)\sum_j\psi_{h,t}(X_j)}>X_{\max,h,t} & \text{if }\bar X_{h,t}>t,\\[2ex]\bar X_{h,t}-\dfrac{\sum_j\psi_{h,t}(X_j)(X_j-\bar X_{h,t})^2}{(t-\bar X_{h,t})\sum_j\psi_{h,t}(X_j)}<X_{\min,h,t}&\text{if }\bar X_{h,t}<t.\end{cases}\qquad(7)
> $$
> Equivalently, the local linear equivalent kernel weights $W_i(h,t)$ are all nonnegative.

^thm-doss-upper-band-condition

Because (7) depends only on the design, it is checked for every $(h,t)$ while building the upper band, and only pairs that pass enter the infimum.

> [!theorem] Theorem 3.3: Symmetric kernels pass (7) with high probability (Doss & VandenBerg 2026)
> Let $\psi\ge0$ be symmetric with support $[-1,1]$, $a_n>0$ with $na_n/\log n\to\infty$, and $\omega$ continuous on $[b,c]$. Then there is $h^\circ_{\max}>0$, depending on $\psi$ and $\omega$ but not $n$, such that the probability that (7) holds simultaneously for all $(h,t)$ with $a_n\le h\le h^\circ_{\max}$ and $t\in[b+h,c-h]$ tends to 1.

^thm-doss-symmetric-kernel

In practice the upper band uses the **Epanechnikov kernel**, nonnegative and symmetric with well-known optimality properties.

### Summary of choices

| Shape | Lower band | Upper band |
|---|---|---|
| nondecreasing ($\mathcal M_0$) | NW, kernel $\psi^{(\ell)}$ on $[-1,0]$ | NW, kernel $\psi^{(u)}$ on $[0,1]$ |
| convex ($\mathcal M_1$) | local linear, max over both one-sided kernels | local linear, Epanechnikov, $(h,t)$ filtered by (7) |
| nonincreasing / concave | apply the above to $-\phi$ | apply the above to $-\phi$ |

## Examples

> [!example] Example: A straight-line fit to a convex function on a one-sided window
> Take $\phi(x)=x^2$, $t=0$, design points $X=\{0,0.5,1\}$ with equal weights (a one-sided window to the right of $t$). The least-squares line through $(0,0),(0.5,0.25),(1,1)$ has slope $1$ and intercept $-1/12$ (mean of $X$ is $0.5$, mean of $\phi$ is $5/12$, $\sum(X-\bar X)(\phi-\bar\phi)=0.5$ and $\sum(X-\bar X)^2=0.5$). At $t=0$ the fitted value is $-1/12<0=\phi(0)$: a nonpositive bias, as Lemma 3.4 says. A Nadaraya-Watson average on the same window would give $5/12>0$, the wrong sign for a lower band.

## Connections

- Local linear regression's boundary behaviour is why it is preferred in the causal pseudo-outcome literature generally (Kennedy et al. 2017); here the reason is the sign of the bias, not the boundary.
- The concave case is the saturation case for media response curves: [[Shape (Saturation) Effects]].

## See Also

- [[Doss VandenBerg 2026 - Adaptivity of Band Widths]] — Lemma 3.5 uses these kernels to bound the band width.
