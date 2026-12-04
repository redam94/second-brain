---
title: "Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/theorem
  - doc/paper
source: "[[raw/2611.32708 Hong Gao Liu 2026 - Contrastive Proxy Forests.md]]"
source_location: "Sec. 5.2, Thms. 3-4, Props. 1-2 (pp. 4-5); App. A proofs (pp. 12-15); App. B Lemma 1, incomplete-proxy example and outcome-only factors (pp. 16-17); App. H.4-H.6, H.10, H.13 (pp. 33-39, 44)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Hong Gao Liu 2026 - Contrastive Proxy Forests"
doc_type: paper
status: ingested
depends_on:
  - "[[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]]"
  - "[[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]]"
  - "[[Ringlein et al 2025 - Completeness Conditions in Practice]]"
  - "[[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]"
used_by:
  - "[[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]]"
  - "[[Hong Gao Liu 2026 - MIMIC-IV and NHANES Trial Benchmarks]]"
aliases:
  - completeness inheritance for learned proxies
  - PCA destroys completeness under style
  - canonical functions as posterior means
  - label-free efficiency of CCA proxies
---

# Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA

> [!summary]
> Learning cannot create completeness, but it can keep it. In a **linear factor model** (F), the top $k$ $X$-conditional canonical variates are an invertible transform of the linear posterior mean of the latent, whatever the style covariance, and for proximal 2SLS the CCA compression minimizes the asymptotic variance for every outcome coefficient: **the best label-free compression is as good as the best compression that uses labels**, with a second-order cost $O_p((\lambda+m^{-1/2})^2)$ from the ridge and the pool size (Theorem 3). **Without linearity**, the nonlinear canonical functions of the two modalities are posterior means of functions of $L$ and are untouched by style (Theorem 4). CPF proxies are exactly complete with $d\ge k$ under (F) with nowhere-vanishing noise characteristic functions, or with $d\ge K-1$ when $L$ takes $K$ values (Proposition 1). **PCA** proxies are uncorrelated with the latent once style variance exceeds the largest signal eigenvalue (Proposition 2).

## Overview

Completeness is the requirement whose failure biases a proximal estimate. The paper's numerical illustration (below) shows incomplete proxies converge to exactly the omitted-variable limit of regressing $Y$ on $(A,U_1)$. The definitions are in [[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]]; the algorithm in [[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]].

## Main Content

### The linear factor model

> [!definition] Definition: linear factor model (F) (Hong, Gao, Liu 2026, Sec. 5 and App. H.1)
> With $\bar L=L-E[L\mid X]$ and dictionary residuals $R_z,R_w$ on $(1,X)$,
> $$
> R_z=\Lambda_z\bar L+\varepsilon_z,\qquad R_w=\Lambda_w\bar L+\varepsilon_w,
> $$
> where each loading matrix has column rank $k=\dim L$, $\Sigma_L=\mathrm{Var}\,\bar L\succ0$, and $\varepsilon_z$, $\varepsilon_w$, $(\bar L,X)$ are mutually independent. The noises carry the style and have arbitrary positive-definite covariances $\Psi_z,\Psi_w$. Then $\Sigma_{zz}=\Lambda_z\Sigma_L\Lambda_z^\top+\Psi_z$, $\Sigma_{ww}=\Lambda_w\Sigma_L\Lambda_w^\top+\Psi_w$ and $C=\Lambda_z\Sigma_L\Lambda_w^\top$.

^def-linear-factor-model

### Information and efficiency

> [!theorem] Theorem 3: information in the linear factor model (Hong, Gao, Liu 2026, Sec. 5.2)
> Assume (F). (a) The top $k$ canonical variates are an invertible transformation of the linear posterior mean $E_{\text{lin}}[\bar L\mid R_z]$, whatever the style covariance. (b) For proximal 2SLS, CCA minimizes the asymptotic variance for every outcome coefficient, so the best label-free compression is as good as the best compression using labels. (c) The cost of the ridge and of a finite pool of size $m$ is second order: $V-V^*=O_p\big((\lambda+m^{-1/2})^2\big)$.

^thm-linear-efficiency

**Proof idea.** (a) The column space of $C$ equals that of $\Lambda_z$, so $K_\lambda$ has exactly $k$ nonzero singular values and the top-$k$ directions span the columns of $(\Sigma_{zz}+\lambda I)^{-1}\Lambda_z$. At $\lambda=0$ the linear posterior mean is $\Sigma_L\Lambda_z^\top\Sigma_{zz}^{-1}R_z$, spanned by the same directions. (b) In the linear proximal model $Y=c_0+\tau A+\beta^\top\bar L+\gamma^\top X+e$ with instruments $(1,A,X,P_z^\top D_z)$ and regressors $(1,A,X,P_w^\top D_w)$, the asymptotic variance factorizes into an outcome-side factor and a treatment-side factor (Lemma H.6):
$$
V(P_z,P_w)=\big(\sigma_e^2+\theta_{P_w}^\top\Psi_w\theta_{P_w}\big)\Big(\tfrac{1}{s_A}+\alpha^\top H(P_z)^{-1}\alpha\Big).
$$
The treatment factor is minimized when the columns of $P_z$ contain those of $\Sigma_{zz}^{-1}\Lambda_z$; the outcome factor reaches its minimum $\sigma_e^2+\beta^\top(\Lambda_w^\top\Psi_w^{-1}\Lambda_w)^{-1}\beta$ in the column space of $\Psi_w^{-1}\Lambda_w=\Sigma_{ww}^{-1}\Lambda_w$ (Woodbury). Both minimizers are CCA directions and neither depends on $(\tau,\beta)$; since the optimal compression does not involve the outcome coefficients, knowing the labels could not improve on it. (c) The excess is quadratic in the subspace distance; the ridge moves directions by $O(\lambda)$ and the pool by $O_p(m^{-1/2})$ (Wedin 1972).

**Corollary H.1.** (i) If $d_z<k$ the 2SLS rank condition fails, so $d\ge k$ is necessary. (ii) In the regime of Proposition 2, PCA proxies give $V(\text{PCA})=\infty$, while $V^*$ does not depend on the style magnitude: PCA can be arbitrarily inefficient. (iii) With $d>k$, the extra outcome-side directions are pure noise and the linear bridge is not unique, but a regularized bridge gives them zero weight asymptotically; extra treatment-side directions are harmless.

> [!theorem] Theorem 4: without linearity (Hong, Gao, Liu 2026, Sec. 5.2 and App. H.5)
> Assume (P). Let $f_j,g_j,\sigma_j$ be the nonlinear canonical functions and correlations of $(M_z,M_w)$ given $X$, the singular system of the operator $g\mapsto E[g(M_w)\mid M_z,X]$. (a) Each is a posterior mean of the confounder: $f_j(M_z)=E[\phi_j(L)\mid M_z,X]$ and $g_j(M_w)=E[\psi_j(L)\mid M_w,X]$. Style, any variable independent of content and the other modality jointly, changes neither $f_j$ nor $\sigma_j$, whatever its size or form. (b) If the operator is Hilbert-Schmidt, the contrastive loss with nonlinear heads is minimized by the top-$d$ canonical functions; under (A1)-(A2) CPF's CCA without ridge converges to them as the dictionaries grow.

^thm-nonlinear-canonical

The key step is that (P) makes $M_w\perp\!\!\!\perp M_z\mid L$, so the cross-modal operator factors as $T=S_zS_w^*$ through the latent. The full version in App. H.5 adds: (e) sufficiency, the leading canonical functions of $M_w$ are sufficient for $L$ in $M_w$; (f) completeness of every proxy built on them when the raw modalities are complete; (g) with $K$ states, $r=K-1$ and the first $K-1$ canonical functions are an invertible affine function of the posterior probabilities. With $K$ states, $L^2$-completeness of a modality is the rank condition for categorical proxies of Miao et al. (2018).

### When learned proxies are exactly complete

> [!theorem] Proposition 1: completeness of learned proxies (Hong, Gao, Liu 2026, Sec. 5.2)
> Let $S=s(M)$ be a proxy given by a map fixed by the pool.
> (a) Learning cannot create completeness: if $S$ is complete for $L$, so is $M$.
> (b) Sufficient summaries lose nothing: if $L\perp\!\!\!\perp M\mid S,A,X$, then $S$ is complete if and only if $M$ is.
> (c) CPF proxies are complete in two cases. (i) Under (F) with $d\ge k$ and noise whose characteristic function vanishes nowhere, $\tilde W$ is complete for every ridge and style covariance; $\tilde Z$ also, when $M_z\perp\!\!\!\perp A\mid L,X$. Neither is complete if $d<k$. (ii) If $L$ takes $K$ values and both modalities are complete, the top $d\ge K-1$ canonical functions are complete, and CPF's CCA converges to them by Theorem 4(b).
> (d) Finite rank means a discrete confounder: if both modalities are complete and the cross-modal operator has finite rank $r$, $L$ takes at most $r+1$ values.

^prop-completeness-inheritance

For a continuous confounder, finitely many canonical functions are complete "when they are sufficient, as in case (i), and in general the information they carry approaches that of the raw records as d grows" (martingale convergence of the increasing $\sigma$-fields they generate).

**Why $d<k$ fails (proof of (c)(i)).** If $\tilde W$ depends on $\bar L$ only through $\Lambda_{\tilde W}\bar L$ of rank below $k$, one can construct $g(L)=h(L)-E[h(L)\mid\Lambda_{\tilde W}\bar L,A,X]\ne0$ with $E[g(L)\mid\tilde W,A,X]=0$. This is the same mechanism as the dimension count in [[Ringlein et al 2025 - Completeness Conditions in Practice]].

> [!theorem] Lemma 1: completeness without Gaussianity (Hong, Gao, Liu 2026, App. B and H.10)
> Let $\tilde W=\Lambda\bar L+c(X)+\xi$ with $\mathrm{rank}\,\Lambda=k$ and $\xi\perp\!\!\!\perp(L,A)\mid X$. If, for a left inverse $G$ of $\Lambda$, the characteristic function of $G\xi$ given $X$ is nonzero on a dense subset of $\mathbb R^k$ for almost every $x$, then $\tilde W$ is complete for $L$ whatever the distributions of $L$ and $\xi$. The condition cannot be dropped: with Fejér noise, whose characteristic function is $(1-|t|)_+$, $W=L+\xi$ gives $E[\cos3L\mid W]=0$ although $\cos3L\ne0$.

^lem-completeness-non-gaussian

### Generic compression can destroy completeness

> [!theorem] Proposition 2: PCA under style (Hong, Gao, Liu 2026, Sec. 5.2 and App. H.6)
> Assume (F). If the style spans at least $d$ dimensions orthogonal to the signal, with variance above the largest eigenvalue of the shared signal, then PCA-$d$ proxies are uncorrelated with $\bar L$ and completeness fails. Linear autoencoders span the same subspace (Baldi and Hornik 1989). CCA directions do not depend on the magnitude of style.

^prop-pca-fails

The full version takes $\Psi_z=\sigma^2I+\sigma_s^2\Pi_S$ with style subspace $S$ orthogonal to the loadings and $\dim S\ge d$: (i) canonical correlations and directions do not depend on $\sigma_s$; (ii) if $\sigma_s^2>\lambda_{\max}(\Lambda_z\Sigma_L\Lambda_z^\top)$, every top-$d$ principal subspace lies in $S$, so $\mathrm{Cov}(\bar L,Z_{\text{PCA}}\mid X)=0$ and, when $\varepsilon_z\perp\!\!\!\perp A\mid L,X$, $Z_{\text{PCA}}$ is not complete unless $L$ is a function of $(A,X)$; (iii) any linear autoencoder with at most $\dim S$ code units has the same span.

### Incomplete proxies bias the estimate

Take independent $U_1,U_2$ and $Y=\tau A+b_1^\top U_1+b_2^\top U_2+\varepsilon$. Completeness here is a rank condition: the proxies' loadings on $U=(U_1,U_2)$ must have full column rank. If both proxies load on $U_1$ only, completeness fails and proximal 2SLS converges to $\tau+b_2^\top\mathrm{Cov}(U_2,A)/\mathrm{Var}(A\mid U_1)$, the limit of regressing $Y$ on $(A,U_1)$: an omitted-variable bias. The paper's simulation with $n=2\times10^6$ and $\tau=1$:

| Estimator | Estimate of $\tau=1$ |
|---|---|
| Proximal 2SLS, proxies load on $U_1$ only | 1.747 |
| Formula above | 1.746 |
| Regression of $Y$ on $(A,U_1)$ | 1.747 |
| Proximal 2SLS, proxies load on $U_1$ and $U_2$ | 1.001 |

PCA proxies in the extreme case of Proposition 2 carry no part of $\bar L$ at all.

### Valid but not always efficient

If a factor $Q$ affects the outcome but enters only the outcome-side modality, (P) still holds with respect to $L$ and CPF is valid (Theorem 2, Lemma 1 and consistency apply). But the outcome coefficients of $Q$ are not in the unlabeled distribution, so no label-free rule is efficient for every law: CPF is efficient exactly when the covariance between the outcome and the outcome-side noise lies in the column space of $\Lambda_w$, and any label-free rule is inefficient in at least one of two laws with the same observable distribution (Proposition H.1).

## Examples

> [!example] Worked example (computed here from Proposition 2, not from the paper): when PCA flips to style
> Let one confounder load on a notes dictionary with signal eigenvalue $\lambda_{\max}(\Lambda_z\Sigma_L\Lambda_z^\top)=2$, isotropic noise $\sigma^2=1$, and a style subspace of dimension 3 orthogonal to the loading. With style variance $\sigma_s^2=1$ the leading eigenvalue is $2+1=3$ on the signal direction against $1+1=2$ on each style direction, so PCA-1 finds the confounder. With $\sigma_s^2=3$ every style direction has eigenvalue $1+3=4>3$, so PCA-1, PCA-2 and PCA-3 are all style and carry no information about $\bar L$. The canonical directions are the same in both cases.

## Connections

- The completeness definitions extend [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]; the counting of proxies against latent dimension matches [[Ringlein et al 2025 - Completeness Conditions in Practice]].
- The efficiency result is stated for proximal 2SLS ([[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]) and does not cover the forest estimators directly.
- The incomplete-proxy limit is an instance of [[Omitted Variables Bias]].

## See Also

- [[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]]
- [[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]] — the style sweep that tests Proposition 2.
