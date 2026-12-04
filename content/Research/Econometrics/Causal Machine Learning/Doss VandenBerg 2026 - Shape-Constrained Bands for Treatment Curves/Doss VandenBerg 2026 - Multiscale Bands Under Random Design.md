---
title: "Doss VandenBerg 2026 - Multiscale Bands Under Random Design"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/dose-response
  - type/theorem
  - doc/paper
source: "[[raw/2611.33440 Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves.md]]"
source_location: "Sec. 3.1, eq. (1), pp. 6-7; Sec. 3.2, eqs. (2)-(5), Lemmas 3.1-3.3, Theorems 3.1-3.2, Remarks 3.1-3.3, pp. 7-11"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves"
doc_type: paper
status: ingested
depends_on:
  - "[[Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview]]"
used_by:
  - "[[Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands]]"
  - "[[Doss VandenBerg 2026 - Adaptivity of Band Widths]]"
  - "[[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]]"
aliases:
  - Dumbgen multiscale confidence bands
  - multiscale variation term
  - honest shape-constrained confidence bands
---

# Doss VandenBerg 2026 - Multiscale Bands Under Random Design

> [!summary]
> Dümbgen (2003) bounds a monotone or convex curve from below and above by kernel estimates whose bias has a known sign, corrected by a multiscale statistic $T$ that is a.s. finite (Dümbgen & Spokoiny 2001); taking $\kappa_\alpha$ as its $1-\alpha$ quantile gives simultaneous bands. Doss & VandenBerg carry this over to i.i.d. random design with heteroscedastic noise: the studentised kernel-estimator process, uniform over bandwidths in $[h_{\min},h_{\max}]$, is strongly approximated by a Gaussian process (Lemma 3.1), its standard error is consistent at rate $o_p((\log n)^{-1/2})$ (Lemma 3.2), the finite-sample multiscale term converges to an a.s. finite limit (Lemma 3.3, Theorem 3.1), and the resulting bands cover with probability at least $1-\alpha+o(1)$ (Theorem 3.2), uniformly over the shape class (Remark 3.3).

## Overview

This section is non-causal and of independent interest: it is regression $Y_i=\phi(X_i)+\sigma(X_i)\epsilon_i$ with a shape-constrained $\phi$. The causal bands later apply the same construction to pseudo-outcomes.

## Main Content

### The white-noise construction (Sec. 3.1)

Observe $R(t)=\sqrt N\int_0^t\phi(x)\,dx+W(t)$ with $W$ Brownian motion. For a kernel $\psi$ of bounded variation with support $[-\psi_{\mathrm{lb}},\psi_{\mathrm{ub}}]$ and $\langle1,\psi\rangle>0$, set $\psi_{h,t}(x)=\psi((x-t)/h)$ and

$$
\hat\phi^\psi(h,t)=\frac{\int_0^1\psi_{h,t}(x)\,dR(x)}{\sqrt N h\langle1,\psi\rangle}.
$$

> [!definition] Definition: Multiscale variation term and penalty (Dümbgen & Spokoiny 2001; Doss & VandenBerg 2026, Sec. 3.1)
> $$
> T(\pm\psi)=\sup_{(h,t)\in V}\Big(\pm\frac{\hat\phi^\psi(h,t)-\mathbb E[\hat\phi^\psi(h,t)]}{\operatorname{se}(\hat\phi^\psi(h,t))}-\Gamma\big((\psi_{\mathrm{lb}}+\psi_{\mathrm{ub}})h\big)\Big),\qquad \Gamma(u)=\sqrt{2\log(e/u)},
> $$
> with $V=\{(h,t):h>0,\ t\in[\psi_{\mathrm{lb}}h,1-\psi_{\mathrm{ub}}h]\}$. Theorem 2.1 of Dümbgen & Spokoiny (2001) gives $T(\pm\psi)<\infty$ almost surely.

^def-doss-multiscale-term

The penalty $\Gamma$ is what makes the supremum over all scales finite: small windows are noisier and more numerous, so they are allowed a larger standardised deviation before they count.

If kernels $\psi^{(\ell)},\psi^{(u)}$ have $\mathbb E[\hat\phi^{(\ell)}_h(t)]\le\phi(t)\le\mathbb E[\hat\phi^{(u)}_h(t)]$ for all $(h,t)$ (a signed bias that the shape constraint makes available), then for all $t$

$$
\phi(t)\ge\sup_{h\in H_t^{(\ell)}}\Big(\hat\phi^{(\ell)}(h,t)-\big(\Gamma((\psi^{(\ell)}_{\mathrm{lb}}+\psi^{(\ell)}_{\mathrm{ub}})h)+T(\psi^{(\ell)})\big)\operatorname{se}(\hat\phi^{(\ell)}(h,t))\Big)
$$

and symmetrically for the upper bound (eq. (1)). Replacing $T$ by $\kappa_\alpha$, the $1-\alpha$ quantile of $\max(T(\psi^{(\ell)}),T(-\psi^{(u)}))$, gives bands with coverage at least $1-\alpha$. **Each $t$ takes the best bandwidth for itself**: the lower band is a supremum over $h$, the upper an infimum, which is the source of adaptivity.

### Random design and heteroscedasticity (Sec. 3.2)

$(X_i,Y_i)$ i.i.d., $X$ with density $\omega$ on $[b,c]$ bounded in $[\omega_{\min},\omega_{\max}]\subset(0,\infty)$, $Y_i=\phi(X_i)+\sigma(X_i)\epsilon_i$ with $\mathbb E[\epsilon\mid X]=0$, $\operatorname{Var}(\epsilon\mid X)=1$ and $\sigma\in[\sigma_{\min},\sigma_{\max}]\subset(0,\infty)$.

> [!definition] Definition: Reweighted Nadaraya-Watson and local linear estimators (Doss & VandenBerg 2026, Sec. 3.2)
> Nadaraya-Watson ($j=0$), with a reweighting function $f\in[f_{\min},f_{\max}]$ of bounded variation:
> $$
> \hat B^\psi_{n,0}(h,t)=\frac{1}{nh}\sum_i\frac{\psi_{h,t}(X_i)}{f(X_i)},\qquad\hat\phi^\psi_{n,0}(h,t)=\hat B^\psi_{n,0}(h,t)^{-1}\frac{1}{nh}\sum_i\frac{\psi_{h,t}(X_i)}{f(X_i)}Y_i.
> $$
> Local linear ($j=1$), with $\mathbf e_1=[1\ 0]^T$:
> $$
> \hat B^\psi_{n,1}(h,t)=\frac{1}{nh}\sum_i\psi_{h,t}(X_i)\begin{bmatrix}1&\frac{X_i-t}{h}\\\frac{X_i-t}{h}&\big(\frac{X_i-t}{h}\big)^2\end{bmatrix},\qquad\hat\phi^\psi_{n,1}(h,t)=\mathbf e_1^T\hat B^\psi_{n,1}(h,t)^{-1}\frac{1}{nh}\sum_i\psi_{h,t}(X_i)\begin{bmatrix}1\\\frac{X_i-t}{h}\end{bmatrix}Y_i.
> $$
> Here $\psi\ge0$ and $f=1$ gives the ordinary Nadaraya-Watson estimator. Bandwidths range over $V_n(\psi)=\{(h,t):h\in[h_{\min},h_{\max}],\ t\in[b+\psi_{\mathrm{lb}}h,c-\psi_{\mathrm{ub}}h]\}$ (eq. (2)), with $h_{\min}\to0$ and $h_{\max}$ fixed.

^def-doss-nw-ll-estimators

The finite-sample multiscale term is

$$
\hat T_{n,j}(\pm\psi)=\sup_{(h,t)\in V_n}\Big(\pm\frac{\hat\phi^\psi_{n,j,h,t}-\mathbb E[\hat\phi^\psi_{n,j,h,t}\mid X_1,\dots,X_n]}{\widehat{\operatorname{se}}(\hat\phi_{n,j,h,t})}-\Gamma\Big(\frac{(\psi_{\mathrm{lb},j}+\psi_{\mathrm{ub},j})h}{c-b}\Big)\Big),
$$

centred at the *conditional* mean given the design, so the bias condition that matters is a conditional one.

**Standard error.** $\hat\sigma$ comes from a least-squares fit under the shape constraint followed by Nadaraya-Watson smoothing of squared residuals; the standard errors are the weighted least-squares sandwich formulas, e.g. $\widehat{\operatorname{se}}(\hat\phi^\psi_{n,0})^2=\hat B^\psi_{n,0}(h,t)^{-2}(nh)^{-2}\sum_i\psi_{h,t}(X_i)^2\hat\sigma(X_i)^2/f(X_i)^2$.

> [!theorem] Lemma 3.1: Gaussian strong approximation (Doss & VandenBerg 2026)
> If $\sup_{x\in(b,c)}\mathbb E[\exp(|Y|)\mid X=x]<\infty$ and $h_{\min}^{-1}=o\big(n^{2/3}/\log(n)^{20/3}\big)$, there are mean-zero Gaussian processes $Z^\psi_{n,j}(h,t)$ with a.s. continuous paths such that
> $$
> \sup_{(h,t)\in V_n}\big|R^\psi_{n,j}(h,t)-Z^\psi_{n,j}(h,t)\big|=o_p(1),\qquad R^\psi_{n,j}(h,t)=\sqrt{nh}\big(\hat\phi^\psi_{n,j}(h,t)-\mathbb E[\hat\phi^\psi_{n,j}(h,t)\mid X_1,\dots,X_n]\big),
> $$
> and the $Z^\psi_{n,j}$ share a covariance not depending on $n$ (proof extends Corollary 4 of Cattaneo & Yu 2025 to classes uniform in $h$).

^thm-doss-strong-approximation

Remark 3.1: in simulations with light-tailed outcomes, using bandwidths smaller than this condition allows typically did not cost coverage.

> [!theorem] Lemma 3.2 and Lemma 3.3: Standard error and finiteness (Doss & VandenBerg 2026)
> If in addition $\|\hat\sigma_{n,j}-\sigma\|_{[b,c]}=o_p((\log n)^{-1/2})$, then $\sup_{V_n}\big|\sqrt{nh}\,\widehat{\operatorname{se}}(\hat\phi^\psi_{n,j}(h,t))-\sigma_{h,t,j}\big|=o_p(\log^{-1/2}n)$, where $\sigma^2_{h,t,j}$ is the variance of the limiting process. The Gaussian-process multiscale term
> $$
> T_j(\pm\psi)=\sup_{(h,t)\in V}\Big(\pm\frac{Z^\psi_j(h,t)}{\sigma_{h,t,j}}-\Gamma\Big(\frac{(\psi_{\mathrm{lb}}+\psi_{\mathrm{ub}})h}{c-b}\Big)\Big)\qquad(3)
> $$
> with $V=\{(h,t):0<h<h_{\max},\ t\in[b+\psi_{\mathrm{lb}}h,c-\psi_{\mathrm{ub}}h]\}$ is almost surely finite (via Theorems 2.1 and 6.1 of Dümbgen & Spokoiny 2001).

^thm-doss-se-finiteness

> [!theorem] Theorem 3.1: Convergence of the multiscale term (Doss & VandenBerg 2026)
> Under Lemmas 3.1-3.2 and $h_{\min}=o(1)$, $\hat T_{n,j}(\pm\psi)$ converges in distribution to $T_j(\pm\psi)$.

^thm-doss-multiscale-convergence

**Proof idea.** The sets $V_n$ increase to $V$, so the GP version over $V_n$ increases to $T_j$, which is a.s. finite; the difference between the studentised estimator process and the GP is $o_p(1)$ because the GP is of order $\log^{1/2}(1/h_{\min})=O(\log^{1/2}n)$ and the standard-error error is $o_p(\log^{-1/2}n)$.

### The bands

With kernels satisfying the conditional bias condition

$$
\mathbb E[\hat\phi^{(\ell)}_{n,j}(h,t)\mid X_{1:n}]\le\phi(t)\le\mathbb E[\hat\phi^{(u)}_{n,j}(h,t)\mid X_{1:n}]\quad\text{for all }(h,t)\in V_n,\qquad(4)
$$

and $\kappa_\alpha$ the $1-\alpha$ quantile of $\max(T_j(\psi^{(\ell)}_j),T_j(-\psi^{(u)}_j))$, the proposed bands are

$$
\hat\ell_j(t)=\sup_{h\in H^{(\ell)}_t}\Big(\hat\phi^{(\ell)}_{n,j}(h,t)-\big(\Gamma^\circ_{l,j}(h)+\kappa_\alpha\big)\widehat{\operatorname{se}}(\hat\phi^{(\ell)}_{n,j}(h,t))\Big),\qquad
\hat u_j(t)=\inf_{h\in H^{(u)}_t}\Big(\hat\phi^{(u)}_{n,j}(h,t)+\big(\Gamma^\circ_{u,j}(h)+\kappa_\alpha\big)\widehat{\operatorname{se}}(\hat\phi^{(u)}_{n,j}(h,t))\Big),
$$

where $H^\psi_t=\{h\in[h_{\min},\min(h_{\max},(t-b)/\psi_{\mathrm{lb}},(c-t)/\psi_{\mathrm{ub}})]\}$ and $\Gamma^\circ_{u,j}(h)=\Gamma\big((\psi^{(u)}_{\mathrm{lb},j}+\psi^{(u)}_{\mathrm{ub},j})h/(c-b)\big)$. Remark 3.2: $\kappa_\alpha$ can be bootstrapped; in simulations it appeared not to depend on nuisance parameters.

> [!theorem] Theorem 3.2: Coverage of the random-design bands (Doss & VandenBerg 2026)
> For $\phi\in\mathcal M_j$ ($\mathcal M_0$ nondecreasing, $\mathcal M_1$ convex), under Lemmas 3.1-3.2 and kernels satisfying (4),
> $$
> P\big(\hat\ell_j\le\phi\le\hat u_j\big)\ge1-\alpha+o(1).
> $$

^thm-doss-random-design-coverage

Coverage is conservative when $\phi$ is non-constant ($j=0$) or non-linear ($j=1$), because the signed bias pushes the bands outward; the authors call that "the necessary cost of the construction".

> [!theorem] Remark 3.3: Honesty (Doss & VandenBerg 2026)
> Let $\mathcal F\subseteq\mathcal M_j$ be a class over which $\sup_{\phi\in\mathcal F}P_\phi\big(\sqrt{\log n}\,\|\hat\sigma_{n,j}-\sigma\|_{[b,c]}>\varepsilon\big)\to0$ for each $\varepsilon>0$, and impose the moment condition of Lemma 3.1 on $Y-\phi(X)$. Then
> $$
> \liminf_{n\to\infty}\inf_{\phi\in\mathcal F}P_\phi\big(\hat\ell_j\le\phi\le\hat u_j\big)\ge1-\alpha.
> $$
> With $\sigma$ known, $\mathcal F=\mathcal M_j$.

^thm-doss-honesty

The reason: $\hat\phi-\mathbb E[\hat\phi\mid X_{1:n}]$ is a weighted sum of $\sigma(X_i)\epsilon_i$ with weights depending only on the design, so $\phi$ enters $\hat T_{n,j}$ only through $\hat\sigma$. Honesty matters because without it, at every sample size there may be a function in the class for which coverage fails.

## Examples

> [!example] Example: How big is the multiscale penalty?
> $\Gamma(u)=\sqrt{2\log(e/u)}$ at relative window widths $u=(\psi_{\mathrm{lb}}+\psi_{\mathrm{ub}})h/(c-b)$: $u=1$ gives $\sqrt2\approx1.41$; $u=0.5$ gives $1.84$; $u=0.1$ gives $2.57$; $u=0.01$ gives $3.35$; $u=0.001$ gives $3.98$. A window covering 1% of the treatment range must clear about $3.35+\kappa_\alpha$ standard errors, one covering the whole range only $1.41+\kappa_\alpha$. Because the penalty grows only like $\sqrt{\log(1/u)}$, the price of searching over hundreds of bandwidths is modest, which is why the bands can be adaptive without a Bonferroni-sized cost.

## Connections

- The quantile of a supremum of a Gaussian process is also how uniform bands are built in [[Simultaneous Inference via Multiplier Bootstrap]]; here a scale penalty is added before taking the supremum.
- The causal version replaces $Y$ by pseudo-outcomes and needs extra covariance terms: [[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]].

## See Also

- [[Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands]] — which kernels satisfy (4).
- [[Doss VandenBerg 2026 - Adaptivity of Band Widths]] — how fast $\hat u_j-\hat\ell_j$ shrinks.
