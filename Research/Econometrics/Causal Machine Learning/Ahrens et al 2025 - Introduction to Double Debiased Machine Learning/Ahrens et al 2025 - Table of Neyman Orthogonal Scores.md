---
title: "Ahrens et al 2025 - Table of Neyman Orthogonal Scores"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/semiparametric-inference
  - topic/treatment-effects
  - type/reference
  - doc/paper
source: "[[raw/2504.08324 Ahrens et al 2025 - Introduction to Double Debiased Machine Learning.md]]"
source_location: "Sec. 2.1, Examples 1-4, eqs. (3)-(12), pp. 10-12; Sec. 2.3.1, Example 2 continued and Table 1, pp. 17-19; Sec. 4.2, eq. (20), p. 27; App. A, pp. 43-44; App. C, pp. 47-51"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Ahrens et al 2025 - Introduction to Double Debiased Machine Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]]"
  - "[[Neyman Orthogonality]]"
  - "[[DML Estimators for ATE and the Interactive Model]]"
  - "[[Regularization Bias and the Partially Linear Model]]"
  - "[[Instrumental Variables]]"
used_by:
  - "[[Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers]]"
  - "[[Ahrens et al 2025 - Hospital Admission and Split Variability]]"
  - "[[Ahrens et al 2025 - Many-Instrument and ATE Simulations]]"
aliases:
  - catalogue of DML orthogonal scores
  - orthogonal scores for PLR, PLIV, ATE, ATT and LATE
---

# Ahrens et al 2025 - Table of Neyman Orthogonal Scores

> [!summary]
> Table 1 of the tutorial lists orthogonal scores for six targets: a linear-regression coefficient, the partially linear regression (PLR) coefficient, a linear IV coefficient, the ATE, the partially linear IV (PLIV) coefficient and the average structural derivative. Appendix C adds weighted average potential outcomes, the ATT, LATE, a "flexible" PLIV with optimal instruments and a first-differenced fixed-effects model. For each, the paper also shows the tempting non-orthogonal score (naive PLR, IPW, regression adjustment) and checks orthogonality by a directional derivative. The common pattern: an orthogonal score residualises both outcome and treatment (or instrument) on controls, or adds an augmentation term weighted by a Riesz representer.

## Overview

Use this note as a lookup for plugging a score into [[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm|Algorithm 1]]. The PLR and interactive-model scores also appear, with the theory, in [[Regularization Bias and the Partially Linear Model]] and [[DML Estimators for ATE and the Interactive Model]]; the rows below that are new to the vault are the linear-regression, linear-IV, PLIV, average structural derivative, weighted potential outcome and fixed-effects scores, and the explicit adjustment terms for the ATT and LATE.

## Main Content

### Table 1 (p. 19)

| Target | Model / estimand | Nuisances | Orthogonal score $m(W;\theta,\eta)$ |
|---|---|---|---|
| (i) linear regression coefficient | $Y=\theta D+X'\beta+\varepsilon$, $\mathbb E[D\varepsilon]=0$, $\mathbb E[X\varepsilon]=0$ | best linear predictor coefficients $\eta_{Y0},\eta_{D0}$ of $Y$ and $D$ on $X$ | $[(Y-X'\eta_Y)-\theta(D-X'\eta_D)](D-X'\eta_D)$ |
| (ii) PLR | $Y=\theta D+g_0(X)+\varepsilon$, $\mathbb E[D\varepsilon]=\mathbb E[\varepsilon\mid X]=0$ | $\ell_0=\mathbb E[Y\mid X]$, $r_0=\mathbb E[D\mid X]$ | $[(Y-\ell(X))-\theta(D-r(X))](D-r(X))$ |
| (iii) linear IV, no controls | $Y=\theta D+\varepsilon$, $\mathbb E[\varepsilon\mid Z]=0$ | $r_0(Z)=\mathbb E[D\mid Z]$ | $(Y-\theta D)\,r(Z)$ |
| (iv) ATE | $\mathbb E\big[\mathbb E[Y\mid D=1,X]-\mathbb E[Y\mid D=0,X]\big]$ | $\ell_0(D,X)=\mathbb E[Y\mid D,X]$, $\alpha_0=\frac{D}{r_0(X)}-\frac{1-D}{1-r_0(X)}$ | $\alpha(D,X)(Y-\ell(D,X))+\ell(1,X)-\ell(0,X)-\theta$ |
| (v) PLIV | $Y=\theta D+g_0(X)+\varepsilon$, $\mathbb E[Z\varepsilon]=\mathbb E[\varepsilon\mid X]=0$, scalar $Z$ | $\ell_0=\mathbb E[Y\mid X]$, $r_0=\mathbb E[D\mid X]$, $h_0=\mathbb E[Z\mid X]$ | $[(Y-\ell(X))-\theta(D-r(X))](Z-h(X))$ |
| (vi) average structural derivative | $\mathbb E\big[\partial_d\,\mathbb E[Y\mid D=d,X]\big|_{d=D}\big]$ | $\ell_0(D,X)=\mathbb E[Y\mid D,X]$, $\alpha_0(D,X)=-\partial_d\log f_0(d\mid X)\big|_{d=D}$ | $\partial_d\ell(d,X)\big|_{d=D}+\alpha(D,X)(Y-\ell(D,X))-\theta$ |

$f_0$ is the conditional density of $D$ given $X$.

### Notes on the examples

**Example 1, linear regression (eqs. (3)-(5)).** With many controls entering linearly, the best-linear-predictor coefficients satisfy $\mathbb E[X(A-X'\eta_{A0})]=0_p$ for $A\in\{Y,D\}$ (eq. (4)). The score is the Frisch-Waugh-Lovell partialling-out score; with low-dimensional $X$ it reproduces OLS. Appendix A checks orthogonality: the derivative with respect to $\eta_Y$ is $-\mathbb E[X(D-X'\eta_{D0})]=0_p$, and with respect to $\eta_D$ it is $2\theta_0\mathbb E[X(D-X'\eta_{D0})]-\mathbb E[X(Y-X'\eta_{Y0})]=0_p$, both by (4).

**Example 2, PLR (eqs. (6)-(8)).** Footnote 6 notes the PLR coefficient can be read as the best partially linear approximation to the CEF. The naive score $m_{\text{naive}}=(Y-g(X)-\theta D)D$ has directional derivative $\mathbb E[-\Delta g(X)D]\neq0$; the Robinson (1988) score has derivative $\mathbb E[-\Delta\ell(D-r_0)-\Delta r(Y-\ell_0)+2\theta_0\Delta r(D-r_0)]=0$ (p. 18).

**Example 3, linear IV (eq. (9)).** The nuisance is the optimal instrument under homoskedasticity, $\eta_0(Z)=\mathbb E[D\mid Z]$ (footnote 7). Appendix A: the directional derivative is $\mathbb E[(Y-\theta_0D)\Delta\eta(Z)]=0$ because $\mathbb E[\varepsilon\mid Z]=0$. Footnote 20 notes this is stronger than orthogonality: under conditional mean independence the linear IV moment is globally insensitive to the instrument function.

**Example 4, ATE (eqs. (10)-(12)).** Identification needs overlap $0<\Pr(D=1\mid X)<1$ and unconfoundedness ([[Common Support and Overlap]], [[Conditional Independence Assumption]]). Two scores:

$$
m_{\text{IPW}}=\alpha(D,X)Y-\theta,\qquad m_{\text{AIPW}}=\alpha(D,X)(Y-\ell(D,X))+\ell(1,X)-\ell(0,X)-\theta .
$$

Appendix A: for IPW the directional derivative is $\mathbb E[\ell_0(D,X)\Delta\alpha(D,X)]\neq0$; for AIPW, $\mathbb E[m_{\text{AIPW}}(\theta_0,\eta_0+\lambda\Delta\eta)]=-\lambda^2\mathbb E[\Delta\alpha\,\Delta\ell]$, so the derivative at zero vanishes and nuisance errors enter only as a product. The paper's verdict: IPW "should not be used together with generic machine learners" (p. 12). Section 4.2 adds the regression-adjustment score $m_{\text{RA}}=\ell(1,X)-\ell(0,X)-\theta$ (eq. (20)), also not orthogonal.

> [!theorem] Orthogonality of the AIPW score (App. A, p. 44)
> Perturbing the nuisances in directions $(\Delta\ell,\Delta\alpha)$,
> $$
> \mathbb E\big[m_{\text{AIPW}}(W;\theta_0,(\ell_0,\alpha_0)+\lambda(\Delta\ell,\Delta\alpha))\big]=-\lambda^2\,\mathbb E[\Delta\alpha(D,X)\,\Delta\ell(D,X)],
> $$
> so the first derivative at $\lambda=0$ is zero and the bias from nuisance error is second order (a product of the two errors).

^thm-aipw-second-order

### Appendix C scores

Appendix C states each target with a non-orthogonal identifying moment and the adjustment factors $\alpha_0^{(h)}$ that, via the construction in [[Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers]], make it orthogonal.

| Target (App. C) | Identifying (non-orthogonal) moment | Nuisances $\gamma$ | Adjustment factors $\alpha_0$ |
|---|---|---|---|
| Weighted average potential outcome $\mathbb E[\omega(X)\mathbb E[Y\mid D=d,X]]$ (C.1.1) | $\frac{1\{D=d\}Y\omega(X)}{\gamma(X)}-\theta$ | $\gamma_0=\mathbb E[1\{D=d\}\mid X]$ | $-\frac{\mathbb E[Y\mid D=d,X]\omega(X)}{\mathbb E[1\{D=d\}\mid X]}$ |
| ATT $\mathbb E[\mathbb E[Y\mid D=1,X]-\mathbb E[Y\mid D=0,X]\mid D=1]$ (C.1.2) | $\frac{DY}{\gamma_2}-\frac{\gamma_1(X)(1-D)Y}{\gamma_2(1-\gamma_1(X))}-\frac{D\theta}{\gamma_2}$ | $\gamma_1=\mathbb E[D\mid X]$, $\gamma_2=\mathbb E[D]$ | $\alpha_1=-\frac1{\mathbb E[D]}\Big(\frac{\mathbb E[D\mid X]\mathbb E[Y\mid D=0,X]}{1-\mathbb E[D\mid X]}+\mathbb E[Y\mid D=0,X]\Big)$, $\alpha_2=0$ |
| LATE (C.1.3), binary $Z$ | $\frac{ZY}{g}-\frac{(1-Z)Y}{1-g}-\theta\Big(\frac{ZD}{g}-\frac{(1-Z)D}{1-g}\Big)$ | $g_0=\mathbb E[Z\mid X]$ | $-\frac{\mathbb E[Y\mid Z=1,X]}{g_0}-\frac{\mathbb E[Y\mid Z=0,X]}{1-g_0}+\theta_0\Big(\frac{\mathbb E[D\mid Z=1,X]}{g_0}+\frac{\mathbb E[D\mid Z=0,X]}{1-g_0}\Big)$ |
| PLR / PLIV, vector $D$ (C.2.1) | $Z\big(Y-\gamma_1(X)-\theta'(D-\gamma_2(X))\big)$; $Z=D$ gives PLR | $\gamma_1=\mathbb E[Y\mid X]$, $\gamma_2=\mathbb E[D\mid X]$ | $\alpha_1=-\mathbb E[Z\mid X]$, $\alpha_2=\mathbb E[Z\mid X]\theta'$ |
| Flexible PLIV (C.2.2), $\mathbb E[\varepsilon\mid Z,X]=0$ | $\gamma_3(Z,X)\big(Y-\gamma_1(X)-\theta'(D-\gamma_2(X))\big)$ | adds $\gamma_3=\mathbb E[D\mid Z,X]$ (optimal instrument) | $-\mathbb E[D\mid X]$, $\mathbb E[D\mid X]\theta'$, $0$ |
| Fixed effects, first differences (C.3) | $\sum_t\Delta Z_{it}\big(\Delta Y_{it}-\gamma_{1t}(X_{it},X_{i,t-1})-\theta'(\Delta D_{it}-\gamma_{2t}(\cdot))\big)$ | conditional means of $\Delta Y,\Delta D$ given $(X_{it},X_{i,t-1})$ | $-\mathbb E[\Delta Z\mid\cdot]$, $\mathbb E[\Delta Z\mid\cdot]\theta'$ |

The LATE target is the ratio $\mathbb E[\mathbb E[Y\mid Z=1,X]-\mathbb E[Y\mid Z=0,X]]/\mathbb E[\mathbb E[D\mid Z=1,X]-\mathbb E[D\mid Z=0,X]]$; see [[Local Average Treatment Effects]]. The PLIV relevance condition is that $\mathbb E[\operatorname{Cov}(Z,D\mid X)]$ has full column rank; for the flexible PLIV it is that $\mathbb E[\operatorname{Var}(\mathbb E[D\mid Z,X]\mid X)]$ is positive definite. The fixed-effects model is $Y_{it}=D_{it}'\theta_0+g_0^{(t)}(X_{it})+\iota_i+\varepsilon_{it}$, identified by $\mathbb E[\sum_t\Delta Z_{it}\Delta\varepsilon_{it}]=0$ and $\mathbb E[\Delta\varepsilon_{it}\mid X_{it},X_{i,t-1}]=0$.

The group-time ATT score used in Section 5 is in [[Ahrens et al 2025 - Hospital Admission and Split Variability]].

## Examples

> [!example] Example: reading the IPW derivative
> (An illustration, not from the paper.) With $\theta_0$ an ATE and a propensity fit that is too extreme near the edges, $\Delta\alpha$ is large exactly where $|\ell_0(D,X)|$ may be large. The IPW bias term $\mathbb E[\ell_0\Delta\alpha]$ is a first-order average of those two, so it does not shrink faster than the propensity error. In AIPW the same $\Delta\alpha$ multiplies the outcome error $\Delta\ell$ instead, so a good outcome model neutralises a poor propensity model to first order. This is the mechanism behind the bias gap in Table 3 (IPW 756.4 vs DML 47.3); see [[Ahrens et al 2025 - Many-Instrument and ATE Simulations]].

## Connections

- The interactive-model and LATE scores in the 2018 framing: [[DML Estimators for ATE and the Interactive Model]].
- Why the AIPW score is doubly robust: [[Q - The Common Structure of Doubly-Robust Estimators]], [[Propensity Score and the Balancing Property]].
- IV background: [[Instrumental Variables]], [[Local Average Treatment Effects]].
- Partialling-out in linear models: [[Regression and the CEF]].

## See Also

- [[Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers]] — how the Appendix C adjustments are derived.
- [[Ahrens et al 2025 - Introduction to Double Debiased Machine Learning - Overview]]
