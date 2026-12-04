---
title: "Hung Chen 2026 - Multiply Robust Estimation and Efficiency"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/method
  - doc/paper
source: "[[raw/2601.17712 Hung Chen 2026 - Proximal Surrogate Index.md]]"
source_location: "Sec. 4.3 Theorem 3, Eq. (17), Remark 5, p. 10; Sec. 5 Definition 1, Assumptions 11-13, Theorems 4-8, Proposition 1, Remark 6, Eqs. (18)-(19), pp. 10-14; App. A.3 (Case 1), p. 23; App. A.8-A.9, pp. 31-36; App. B.3, p. 38"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Hung Chen 2026 - Proximal Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]]"
  - "[[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]]"
  - "[[DML Estimators for ATE and the Interactive Model]]"
  - "[[Cross-Fitting and Sample Splitting]]"
  - "[[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]"
used_by: []
aliases:
  - multiply robust proximal surrogate estimator
  - proximal surrogate efficient influence function
---

# Hung Chen 2026 - Multiply Robust Estimation and Efficiency

> [!summary]
> The moment $\varphi=\varphi_{\mathrm E}+\varphi_{\mathrm O}$ combines an augmented outcome-bridge term on the experiment with a surrogate-bridge-weighted residual on the observational sample. Its mean equals $\tau_0$ if any of four nuisance sets is correct: $(h,\bar h)$, $(h,e)$, $(q,e)$ or $(q,\bar h=\bar h^{(h)})$ (Theorem 3). Four cross-fitted estimators follow (outcome regression, IPW, surrogate bridge, multiply robust). The multiply robust one is consistent under any of the four cases, and $\sqrt N$-normal when $\delta_e\delta_{\bar h}=o_P(N^{-1/2})$ and $\min\{\delta_q\rho_h,\rho_q\delta_h\}=o_P(N^{-1/2})$, where $\delta$ are strong-metric ($L_2$) errors and $\rho$ weak-metric (projected) errors of the bridges. Under surjectivity of the bridge operators the bridges are unique, the centred moment $\varphi-\mathbf 1_{\{G=\mathrm E\}}\tau_0/\pi_0$ is the efficient influence function, and the estimator attains the bound. With no confounder it reduces to the influence function of Athey et al.

## Overview

This note covers Sec. 4.3 and Sec. 5: the doubly-robust-style identification formula and the estimation and inference theory built on it. It follows the double machine learning template ([[DML Estimators for ATE and the Interactive Model]], [[Cross-Fitting and Sample Splitting]]), with the proximal twist that the bridges solve ill-posed equations.

## Main Content

### The multiply robust moment (Theorem 3)

Let $\eta=(e,h,\bar h,q_0,q_1)$ be working nuisances and $\eta_0=(e_0,h_0,\bar h_0,q_{0,0},q_{1,0})$ the truth.

> [!theorem] Theorem 3: multiply robust identification (Hung Chen 2026)
> If any one of the following holds:
> 1. $h=h_0$ and $\bar h=\bar h_0$;
> 2. $h=h_0$ and $e=e_0$;
> 3. $q_a=q_{a,0}$ for each $a$ and $e=e_0$;
> 4. $q_a=q_{a,0}$ for each $a$ and $\bar h=\bar h^{(h)}$ (the regression of the working $h$ on $(A,X)$ in E),
>
> then $\tau_0=\mathbb E[\varphi(D;\eta)]$ (Eq. 17) with $\varphi=\varphi_{\mathrm E}+\varphi_{\mathrm O}$,
> $$
> \varphi_{\mathrm E}=\frac{\mathbf 1_{\{G=\mathrm E\}}}{\pi_0}\Big(\frac{(A-e(X))\,(h(W,S,X)-\bar h(A,X))}{e(X)(1-e(X))}+\bar h(1,X)-\bar h(0,X)\Big),
> $$
> $$
> \varphi_{\mathrm O}=\frac{\mathbf 1_{\{G=\mathrm O\}}}{1-\pi_0}\big(q_1(Z,S,X)-q_0(Z,S,X)\big)\big(Y-h(W,S,X)\big).
> $$

^thm-hc-multiply-robust

**Why it works (App. A.3, Case 1).** If $h=h_0$, $\varphi_{\mathrm O}$ has mean zero whatever $q$ is, since $\mathbb E[Y-h_0\mid Z,S,X,\mathrm O]=0$ by (13). The experimental term is then an augmented IPW estimator of the effect on the imputed outcome $h_0$: its correction term vanishes if $\bar h=\bar h_0$ (any $e$), and the coefficient on an arbitrary $\bar h$ vanishes if $e=e_0$. Case 2 (bridges $q$ correct) uses $\varphi_{\mathrm O}$ to correct a wrong $h$.

**Reduction (Remark 5, App. B.3).** With $U=\varnothing$, substituting $h^*=\mu(S,X,\mathrm O)$, $\bar h^*(A,X)=\mathbb E[\mu(S,X,\mathrm O)\mid A,X,\mathrm E]$ and the surrogate-score $q^*_a$ makes the first two terms of $\varphi$ match the first two terms of the Athey et al. influence function, and

$$
q^*_1-q^*_0=\frac{P(G=\mathrm O)}{P(G=\mathrm E)}\cdot\frac{P(G=\mathrm E\mid S,X)}{P(G=\mathrm O\mid S,X)}\cdot\frac{P(A=1\mid S,X,\mathrm E)-e(X)}{e(X)(1-e(X))},
$$

the weight of its third term ([[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]]).

### Cross-fitted estimators (Definition 1)

Split the experimental index set $I_{\mathrm E}$ and the observational set $I_{\mathrm O}$ each into $K\ge2$ folds. For fold $k$, fit $\hat\eta_k=(\hat e_k,\hat h_k,\hat{\bar h}_k,\hat q_{0,k},\hat q_{1,k})$ on the other folds, with $\hat{\bar h}_k$ obtained by regressing $\hat h_k(W,S,X)$ on $(A,X)$ in the experimental training folds, and evaluate on fold $k$.

| Estimator | Form (sums over folds $k$ and units $i$ in fold $k$) | Correct nuisances needed |
|---|---|---|
| $\hat\tau_{\text{OB-OR}}$ | $\frac1{N_{\mathrm E}}\sum\big(\hat{\bar h}_k(1,X_i)-\hat{\bar h}_k(0,X_i)\big)$ over E | $h$, $\bar h$ |
| $\hat\tau_{\text{OB-IPW}}$ | $\frac1{N_{\mathrm E}}\sum\big(A_i\hat h_k/\hat e_k-(1-A_i)\hat h_k/(1-\hat e_k)\big)$ over E | $h$, $e$ |
| $\hat\tau_{\text{SB}}$ | $\frac1{N_{\mathrm O}}\sum\big(\hat q_{1,k}-\hat q_{0,k}\big)(Z_i,S_i,X_i)\,Y_i$ over O | $q$ (Theorem 4 as printed also lists $e$) |
| $\hat\tau_{\text{MR}}$ | sample analogue of $\mathbb E[\varphi]$: AIPW term and $\hat{\bar h}$ contrast over E, plus $(\hat q_{1,k}-\hat q_{0,k})(Y_i-\hat h_k)$ over O | any of the four sets |

### Rates and the two metrics

Define the operators $T:L_2(W,S,X)\to L_2(Z,S,X)$, $(Th)=\mathbb E[h(W,S,X)\mid Z,S,X,G=\mathrm O]$, and its adjoint $(T^*q)=\mathbb E[q(Z,S,X)\mid W,S,X,G=\mathrm O]$. The bridge equations are $Th_0=\mathbb E[Y\mid Z,S,X,\mathrm O]$ and $T^*q_{a,0}=$ the density ratio in (15).

> [!definition] Assumption 11: convergence rates (Hung Chen 2026)
> For limits $\tilde h,\tilde q_a,\tilde e$ (not necessarily the truth): $\|\hat h_k-\tilde h\|=O_P(\delta_h)$, $\|T(\hat h_k-\tilde h)\|=O_P(\rho_h)$, $\|\hat{\bar h}_k-\tilde{\bar h}^{(\hat h_k)}\|=O_P(\delta_{\bar h})$, $\|\hat q_{a,k}-\tilde q_a\|=O_P(\delta_q)$, $\|T^*(\hat q_{a,k}-\tilde q_a)\|=O_P(\rho_q)$, $\|\hat e_k-\tilde e\|=O_P(\delta_e)$, all tending to zero, with $g\mapsto\bar h^{(g)}$ Lipschitz in $L_2$.

^def-hc-rates

- **Theorem 4 (consistency).** Each estimator is consistent when its limits equal the truth for the nuisances it needs; $\hat\tau_{\text{MR}}$ is consistent under any of the four cases.
- **Assumption 12 (product rates).** $\delta_e\,\delta_{\bar h}=o_P(N^{-1/2})$ (Eq. 18) and $\min\{\delta_q\rho_h,\;\rho_q\delta_h\}=o_P(N^{-1/2})$ (Eq. 19).
- **Remark 6.** (18) is the usual DML product condition. (19) is the proximal one: $\delta$ measures distance from the true bridge (strong metric), $\rho$ measures how far the bridge equation is violated (weak metric). Because the equations are ill-posed, Tikhonov or sieve estimators typically converge slowly in the strong metric and fast in the weak one. (19) needs only one strong-times-weak product to be small, which is strictly weaker than $\delta_h\delta_q=o_P(N^{-1/2})$; the paper follows Imbens et al. (2025) here.
- **Theorem 5 (asymptotic normality).** If all limits are the truth and Assumption 12 holds, $\sqrt N(\hat\tau_{\text{MR}}-\tau_0)\to N(0,V)$. The theorem text does not write $V$ out; the plug-in estimator below is its sample analogue.
- **Theorem 6 (variance).**
$$
\hat V=\frac{N}{N_{\mathrm E}^2}\sum_{\mathrm E}\Big(\tfrac{(A-\hat e)(\hat h-\hat{\bar h}(A,X))}{\hat e(1-\hat e)}+\hat{\bar h}(1,X)-\hat{\bar h}(0,X)-\hat\tau_{\text{MR}}\Big)^2+\frac{N}{N_{\mathrm O}^2}\sum_{\mathrm O}\big((\hat q_1-\hat q_0)(Y-\hat h)\big)^2
$$
is consistent, and $\hat\tau_{\text{MR}}\pm\Phi^{-1}(1-\alpha/2)\sqrt{\hat V/N}$ has asymptotic coverage $1-\alpha$.

### Efficiency (Sec. 5.2.3)

> [!theorem] Theorem 7 and Theorem 8: efficient influence function and efficiency (Hung Chen 2026)
> Take the model whose only restriction is that an outcome bridge exists (Assumption 7), and assume $T$ and $T^*$ are surjective (Assumption 13), which makes $h_0$ and $q_{a,0}$ unique (Proposition 1). At a submodel where Assumption 9 also holds, the efficient influence function is
> $$
> \mathrm{IF}(D)=\frac{\mathbf 1_{\{G=\mathrm E\}}}{\pi_0}\Big(\frac{(A-e_0)(h_0-\bar h_0(A,X))}{e_0(1-e_0)}+\bar h_0(1,X)-\bar h_0(0,X)-\tau_0\Big)+\frac{\mathbf 1_{\{G=\mathrm O\}}}{1-\pi_0}(q_{1,0}-q_{0,0})(Y-h_0),
> $$
> with bound $V_{\text{eff}}=\mathbb E[\mathrm{IF}(D)^2]$ (Theorem 7). Under the conditions of Theorem 5 and Assumption 13, $\sqrt N(\hat\tau_{\text{MR}}-\tau_0)\to N(0,V_{\text{eff}})$ (Theorem 8).

^thm-hc-efficiency

The proof (App. A.8) factorises the observed-data density into an O part $f(Z,S\mid X,\mathrm O)f(Y,W\mid Z,S,X,\mathrm O)$, an E part $f(A\mid X,\mathrm E)f(W,S\mid A,X,\mathrm E)$ and $f(X,G)$, splits the tangent space into five orthogonal pieces, derives the pathwise derivative, and checks that $\mathrm{IF}$ lies in the tangent space; surjectivity of $T$ is what puts the O term there.

## Examples

> [!example] Example: what each robustness case buys in practice (illustrative, not from the paper)
> **Randomised experiment.** In E the propensity $e_0(X)$ is known by design, so cases 2 and 3 are available: the multiply robust estimator is consistent if either the outcome bridge $h$ or the surrogate bridges $q$ are right.
>
> **Hard part.** Both bridges are solutions of ill-posed equations in O. A linear $h$ with a valid instrument $Z$ is easy (two-stage least squares); flexible $q$ is hard, because its target is a density ratio across samples and arms.
>
> **Implication.** Analysts who trust a simple $h$ can use $\hat\tau_{\text{OB-OR}}$ or $\hat\tau_{\text{OB-IPW}}$; the multiply robust version is insurance if $h$ is misspecified and $q$ can be fitted.

## Connections

- The identification results being combined: [[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]].
- The non-proximal estimators these generalise: [[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]].
- DML machinery: [[DML Estimators for ATE and the Interactive Model]], [[Cross-Fitting and Sample Splitting]].
- Linear proximal estimation: [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]; estimator comparisons in the one-sample case: [[Ringlein et al 2025 - PCI Estimators Compared]].

## See Also

- [[Hung Chen 2026 - Job Corps Application]] — which uses the linear $\hat\tau_{\text{OB-OR}}$, not the multiply robust estimator.
