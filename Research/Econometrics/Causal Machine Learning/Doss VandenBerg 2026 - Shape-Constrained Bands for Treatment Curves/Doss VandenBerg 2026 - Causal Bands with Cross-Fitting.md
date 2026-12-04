---
title: "Doss VandenBerg 2026 - Causal Bands with Cross-Fitting"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/treatment-effects
  - topic/dose-response
  - type/method
  - doc/paper
source: "[[raw/2611.33440 Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves.md]]"
source_location: "Sec. 4.1, pp. 18-20 (fold estimator, eta0, standard errors); Sec. 4.2, Lemmas 4.1-4.4, Makarov bounds, Theorem 4.1, Remark 4.2, pp. 20-23"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves"
doc_type: paper
status: ingested
depends_on:
  - "[[Doss VandenBerg 2026 - Setup and Doubly Robust Pseudo-Outcomes]]"
  - "[[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]]"
  - "[[Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands]]"
  - "[[Cross-Fitting and Sample Splitting]]"
used_by:
  - "[[Doss VandenBerg 2026 - Simulations and Nurse Staffing Application]]"
aliases:
  - causal shape-constrained confidence bands
  - Makarov-bound critical value
---

# Doss VandenBerg 2026 - Causal Bands with Cross-Fitting

> [!summary]
> Running the random-design bands on cross-fitted pseudo-outcomes is not plug-and-play: within a fold the pseudo-outcomes share the term $\frac1{n_v}\sum_k\hat\mu_{-v}(\mathbf L_{k,v},A_{i,v})$, so they are dependent, and the standard error must include the covariance $\eta_0(a_1,a_2)=\operatorname{Cov}(\mu_0(\mathbf L,a_1),\mu_0(\mathbf L,a_2))$. The multiscale term splits into an oracle part and an estimation part; each converges to an a.s. finite Gaussian-process functional (Lemmas 4.1-4.4), but their joint limit is not established, so the critical value $\hat\kappa_\alpha$ is built from the two marginal limits with Makarov bounds. Theorem 4.1: under identification, distribution, even-splitting and nuisance-rate assumptions (product rate $o((nh_{\max})^{-1/2})$), $P(\hat\ell_j\le\theta\le\hat u_j)\ge1-\alpha+o(1)$ for monotone or convex $\theta$.

## Overview

Section 4 reuses the construction of [[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]] with the treatment $A$ as the design variable and the pseudo-outcomes of [[Doss VandenBerg 2026 - Setup and Doubly Robust Pseudo-Outcomes]] as responses. Three things change: the estimator is averaged over folds, the variance has an extra covariance piece, and the critical value is bounded rather than computed from a joint limit.

## Main Content

### Fold-averaged estimator

$\hat m^\psi_{n,j,v}(h,t)$ is the density-reweighted Nadaraya-Watson ($j=0$) or local linear ($j=1$) estimator with kernel $\psi$ applied to fold $v$ (responses $\hat\xi_{1,v},\dots,\hat\xi_{n_v,v}$, design $A_{1,v},\dots,A_{n_v,v}$), and

$$
\hat m^\psi_{n,j}(h,t)=\frac1K\sum_{v=1}^K\hat m^\psi_{n,j,v}(h,t).
$$

If a fold fails the estimator's conditions at some $(h,t)$ (no points under the kernel, or failing (7) of [[Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands|Proposition 3.1]]), the average is taken over the folds that pass.

### Variance with within-fold dependence

> [!definition] Definition: Pseudo-outcome covariance and fold standard error (Doss & VandenBerg 2026, Sec. 4.1)
> - Conditional variance of the pseudo-outcome: $\sigma_0(a)^2=\mathbb V(\xi\mid A=a)=\mathbb P\big[\tau(\mathbf L,A)/g_0(A\mid\mathbf L)^2\mid A=a\big]$, estimated on each fold by regressing $\hat\xi$ on $A$ under the shape constraint and modelling squared residuals.
> - Within-fold covariance nuisance $\eta_0(a_1,a_2)=\operatorname{Cov}(\mu_0(\mathbf L,a_1),\mu_0(\mathbf L,a_2))$, estimated by plug-in $\hat\eta_{n,v}$ using the fold's $\mathbf L$ and $\hat\mu_{-v}$ (a rougher estimate is acceptable for speed if uniformly consistent).
> - Estimated covariance of the fold's pseudo-outcomes: $\hat\Sigma_{n,v}=\operatorname{diag}\big(\hat\sigma_v(A_{1,v}),\dots,\hat\sigma_v(A_{n_v,v})\big)+\big[\tfrac1{n_v}\hat\eta_{n,v}(A_{i,v},A_{k,v})\big]_{i,k}$.
> - Fold standard error from generalized least squares, e.g. for $j=0$: $\widehat{\operatorname{se}}(\hat m^\psi_{n,0})^2=\hat B^\psi_{n,0}(h,t)^{-2}(nh)^{-2}\sum_i\sum_k\frac{\psi_{h,t}(A_i)}{f(A_i)}\frac{\psi_{h,t}(A_k)}{f(A_k)}\hat\Sigma_{ik}$, with the analogous sandwich for $j=1$.
> - Combined: $\widehat{\operatorname{se}}(\hat m^\psi_{n,j}(h,t))=\frac1K\sqrt{\sum_{v=1}^K\widehat{\operatorname{se}}(\hat m^\psi_{n,j,v}(h,t))^2}$, treating folds as independent (justified by Lemma 4.3).

^def-doss-causal-se

### Decomposing the multiscale term

$$
\hat T_{n,j}(\pm\psi)=\sup_{(h,t)\in V_n}\Big(\pm\frac{\hat m^\psi_{n,j,h,t}-\mathbb P[\tilde m^\psi_{n,j,h,t}\mid\mathbf A]}{\widehat{\operatorname{se}}(\hat m^\psi_{n,j,h,t})}-\Gamma\Big(\frac{(\psi_{\mathrm{lb}}+\psi_{\mathrm{ub}})h}{c-b}\Big)\Big),
$$

where $\tilde m$ uses the oracle pseudo-outcomes. By the triangle inequality $\hat T_{n,j}\le\tilde T_{n,j}+\mathring{\tilde T}_{n,j}$: an oracle term (oracle estimator minus its conditional mean, penalised) and an estimation term (estimated minus oracle estimator, unpenalised). The relevant processes are $\tilde R_{n,j}=\sqrt{nh}(\tilde m-\mathbb P[\tilde m\mid\mathbf A])$ and $\hat R_{n,j}=\sqrt{nh}(\hat m-\tilde m)$.

> [!theorem] Lemmas 4.1-4.4: Limits of the two pieces (Doss & VandenBerg 2026)
> 1. (Lemma 4.1) Under Assumptions I, D, S and $h_{\min}^{-1}=o\big(n^{2/3}/\log(n)^{20/3}\big)$, $\tilde R^\psi_{n,j}$ is uniformly within $o_p(1)$ of mean-zero Gaussian processes $X^\psi_{n,j}$ with a.s. continuous paths and an $n$-free covariance (the non-causal covariance).
> 2. (Lemma 4.2) Under I, D, S, E and the same $h_{\min}$ rate, $\hat R^\psi_{n,j}$ is uniformly within $o_p(1)$ of mean-zero Gaussian processes $Y^\psi_{n,j}$; the proof splits $\hat m-\tilde m$ into estimated-minus-partial-oracle (strongly approximated) and partial-oracle-minus-oracle (asymptotically negligible).
> 3. (Lemma 4.3) Under I, D, S, E and $h_{\min}^{-1}=o(\rho_n^{-1/2})$, $\sup_{V_n}\big|\sqrt{nh}\,\widehat{\operatorname{se}}(\hat m_{n,j}(h,t))-\sigma_{h,t,j}\big|=o_p((\log n)^{-1/2})$, where $\sigma^2_{h,t,j}$ adds the $\eta_0$ double-integral term to the $\sigma_0^2$ term.
> 4. (Lemma 4.4) The unpenalised Gaussian-process term $\mathring{\tilde T}_{\infty,j}(\pm\psi)=\sup_{V}\big(\pm Y^\psi_j(h,t)/\sigma_{h,t,j}\big)$ is a.s. finite (Dudley entropy integral); the penalised oracle term $\tilde T_{\infty,j}$ is a.s. finite by Lemma 3.3.

^thm-doss-causal-lemmas

As in Theorem 3.1, $\tilde T_{n,j}\to\tilde T_{\infty,j}$ and $\mathring{\tilde T}_{n,j}\to\mathring{\tilde T}_{\infty,j}$ in distribution. That does not give the distribution of the sum.

### Critical value by Makarov bounds

> [!definition] Definition: Makarov critical value (Doss & VandenBerg 2026, p. 23)
> Let $F_1$ and $F_2$ be the CDFs of $\max\{\tilde T_{\infty,j}(\psi^{(\ell)}),\tilde T_{\infty,j}(-\psi^{(u)})\}$ and $\max\{\mathring{\tilde T}_{\infty,j}(\psi^{(\ell)}),\mathring{\tilde T}_{\infty,j}(-\psi^{(u)})\}$. Set
> $$
> \hat\kappa_\alpha=\inf_{q+p\le\alpha}\big\{F_1^{-1}(1-q)+F_2^{-1}(1-p)\big\}.
> $$
> Then $P\big(\max\{\hat T_{n,j}(\psi^{(\ell)}),\hat T_{n,j}(-\psi^{(u)})\}\le\hat\kappa_\alpha\big)\ge1-\alpha+o(1)$ whatever the dependence between the two pieces (Makarov 1982).

^def-doss-makarov-critical-value

The bands are those of the non-causal case with $\hat m$ and $\hat\kappa_\alpha$:

$$
\hat\ell_j(t)=\sup_{h\in H^{(\ell)}_t}\Big(\hat m^{(\ell)}_{n,j}(h,t)-\big(\Gamma((\psi^{(\ell)}_{\mathrm{lb},j}+\psi^{(\ell)}_{\mathrm{ub},j})h)+\hat\kappa_\alpha\big)\widehat{\operatorname{se}}(\hat m^{(\ell)}_{n,j}(h,t))\Big),
$$

$$
\hat u_j(t)=\inf_{h\in H^{(u)}_t}\Big(\hat m^{(u)}_{n,j}(h,t)+\big(\Gamma((\psi^{(u)}_{\mathrm{lb},j}+\psi^{(u)}_{\mathrm{ub},j})h)+\hat\kappa_\alpha\big)\widehat{\operatorname{se}}(\hat m^{(u)}_{n,j}(h,t))\Big).
$$

> [!theorem] Theorem 4.1: Coverage of the causal bands (Doss & VandenBerg 2026)
> Under Assumptions I, D, S and E, with $\theta\in\mathcal M_j$, $h_{\min}^{-1}=o(\rho_n^{-1/2})$ and kernels $\psi^{(\ell)},\psi^{(u)}$ satisfying (4),
> $$
> P\big(\hat\ell_j\le\theta\le\hat u_j\big)\ge1-\alpha+o(1).
> $$

^thm-doss-causal-coverage

It follows from the Makarov statement and the signed bias (4).

**Remark 4.2.** The authors expect $X_{n,j}$ and $Y_{n,j}$ to be asymptotically jointly Gaussian and independent, which would allow a single Gaussian critical value. The strong-approximation results of Cattaneo & Yu (2025) cover local-polynomial forms, and the sum $X_{n,j}+Y_{n,j}$ is not of that form; extending them is left to future work. Critical values from the joint-Gaussian assumption gave asymptotically valid coverage in all their simulations and "may be reasonable in practice", but the reported simulations use Makarov bounds. Coverage is conservative either way, because the bias-bounding construction is.

### Practical recipe, as described in the paper

1. Split into $K$ folds; on each, fit $\hat\mu_{-v},\hat g_{-v}$ on the other folds (Super Learner in the application; parametric fits in the simulations).
2. Form $\hat\xi_{i,v}$ with the within-fold covariate average; drop units with $\hat g<0.1$.
3. Estimate $\hat\sigma_v$ (shape-constrained fit plus smoothed squared residuals) and $\hat\eta_{n,v}$.
4. For each $(h,t)$ on a grid of treatment values and an exponential grid of bandwidths, compute fold estimates, average them, and compute $\widehat{\operatorname{se}}$.
5. Simulate the two Gaussian multiscale maxima to obtain $F_1,F_2$ and $\hat\kappa_\alpha$.
6. Take the sup/inf over $h$ at each $t$.

In the application the authors use the DML2 variant instead: splitting is used to build pseudo-outcomes and their covariance, but not in the band construction, which they found more stable across partitions at a computational cost ([[Cross-Fitting and Sample Splitting]] describes DML1 vs DML2).

## Examples

> [!example] Example: How conservative is a Makarov bound?
> Suppose, for illustration, both maxima were standard normal and independent. The Makarov value minimises $\Phi^{-1}(1-q)+\Phi^{-1}(1-p)$ over $q+p\le0.05$; by symmetry $q=p=0.025$ gives $1.96+1.96=3.92$. The exact 95% quantile of the sum of two independent standard normals is $1.645\sqrt2\approx2.33$. The bound guards against any dependence at the price of a larger critical value, one reason the simulated coverage (0.99 to 0.997) exceeds the nominal 0.95.

## Connections

- Cross-fitting and the product-rate condition: [[Cross-Fitting and Sample Splitting]], [[Neyman Orthogonality]].
- A sup-of-Gaussian-process critical value without a multiscale penalty: [[Simultaneous Inference via Multiplier Bootstrap]].
- Doubly robust structure across the vault: [[Q - The Common Structure of Doubly-Robust Estimators]].

## See Also

- [[Doss VandenBerg 2026 - Simulations and Nurse Staffing Application]]
