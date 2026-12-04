---
title: "Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/semiparametric-inference
  - type/method
  - doc/paper
source: "[[raw/2504.08324 Ahrens et al 2025 - Introduction to Double Debiased Machine Learning.md]]"
source_location: "App. B, eqs. (25)-(28), pp. 44-46; Remark 4, eq. (29), pp. 46-47; Remark 5, p. 47; App. C (adjustment factors), pp. 47-51"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Ahrens et al 2025 - Introduction to Double Debiased Machine Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]]"
  - "[[Neyman Orthogonality]]"
used_by: []
aliases:
  - partialling-out construction of orthogonal scores
  - calibrated Riesz representer
  - adjustment factor for nuisance estimation
---

# Ahrens et al 2025 - Constructing Orthogonal Scores via Riesz Representers

> [!summary]
> Appendix B gives a recipe for turning any identifying moment $m$ whose nuisances are conditional expectations $\gamma^{(h)}_0(B^{(h)})=\mathbb E[A^{(h)}\mid B^{(h)}]$ into an orthogonal score: add, for each nuisance, the term $\alpha^{(h)}(B^{(h)})\,(A^{(h)}-\gamma^{(h)}(B^{(h)}))$, where the **adjustment factor** $\alpha^{(h)}_0(B)=\mathbb E[m_h\mid B]$ is the conditional expectation of the moment's derivative with respect to that nuisance. The adjustment factor is the Riesz representer of the first-order bias functional (Remark 4), which is what automatic DML estimates directly. Applied to the IPW moment for the ATE, the recipe returns the AIPW score. Remark 5 adds a calibration step that rescales an estimated Riesz representer so a population identity holds in sample.

## Overview

[[Neyman Orthogonality]] already records the general influence-function construction from Chernozhukov et al. (2018). This note records the tutorial's hands-on version of it, which a user can apply line by line to a new target, and the two remarks that point to newer work (auto-DML, calibration).

## Main Content

### Setting

The starting point is an identifying moment $m(W;\theta,\eta)$ that may not be orthogonal. Its nuisance collects $H$ conditional expectation functions,
$$
\eta_0=(\gamma^{(h)}_0)_{h=1}^H,\qquad \gamma^{(h)}_0(B^{(h)})=\mathbb E[A^{(h)}\mid B^{(h)}],
$$
where $A^{(h)}$ and $B^{(h)}$ are components of $W$. In the IPW moment for the ATE, for example, $H=1$ with $A=D$, $B=X$ and $\gamma^{(1)}=\mathbb E[D\mid X]$. The aim is a new score $\psi$ that identifies the same $\theta_0$ and is Neyman orthogonal.

### The construction

Write $m_h(W;\theta,\eta)$ for the derivative of $m$ with respect to the value of $\gamma^{(h)}$, so that (eq. (25))
$$
\frac{\partial}{\partial\lambda}m\big(W;\theta_0,\dots,\gamma^{(h)}_0+\lambda\Delta\gamma^{(h)},\dots\big)\Big|_{\lambda=0}=m_h(W;\theta_0,\eta_0)\,\Delta\gamma^{(h)}(B^{(h)}).
$$

> [!definition] Adjustment factor (eq. (26))
> $$
> \alpha^{(h)}_0(B^{(h)})=\mathbb E\big[m_h(W;\theta_0,\gamma_0)\mid B^{(h)}\big].
> $$
> It satisfies the orthogonality condition (eq. (27)) $\mathbb E\big[\alpha^{(h)}_0(B^{(h)})\,(A^{(h)}-\gamma^{(h)}_0(B^{(h)}))\big]=0$, the conditional-expectation analogue of the best-linear-predictor condition (4) used for linear regression.

^def-adjustment-factor

> [!theorem] Orthogonalised score (eq. (28))
> $$
> \psi(W;\theta,\eta)=m\big(W;\theta,(\gamma^{(h)})_{h}\big)+\sum_{h=1}^H\alpha^{(h)}(B^{(h)})\big(A^{(h)}-\gamma^{(h)}(B^{(h)})\big),\qquad \eta=(\gamma^{(h)},\alpha^{(h)})_{h},
> $$
> identifies $\theta_0$ and is Neyman orthogonal with respect to both the $\gamma$'s and the $\alpha$'s. The proof (p. 46) is the chain rule plus (26) and the law of iterated expectations: an error in $\gamma^{(h)}$ moves $m$ by $m_h\Delta\gamma$, and the correction term moves by $-\alpha^{(h)}\Delta\gamma$, which cancels it in expectation; an error in $\alpha^{(h)}$ multiplies $A^{(h)}-\gamma^{(h)}_0$, which has conditional mean zero.

^thm-orthogonalised-score

The price is extra nuisances: each $\alpha^{(h)}$ must be estimated too.

### Worked case: IPW to AIPW (p. 46)

The IPW moment is $m=\frac{DY}{\gamma(X)}-\frac{(1-D)Y}{1-\gamma(X)}-\theta$ with $\gamma_0=\mathbb E[D\mid X]$. Then
$$
m_1=-\frac{DY}{\gamma^2}-\frac{(1-D)Y}{(1-\gamma)^2},\qquad \alpha^{(1)}_0(X)=-\frac{\mathbb E[Y\mid D=1,X]}{\gamma_0(X)}-\frac{\mathbb E[Y\mid D=0,X]}{1-\gamma_0(X)} ,
$$
and the orthogonalised score
$$
\psi=\frac{DY}{\gamma(X)}-\frac{(1-D)Y}{1-\gamma(X)}-\theta+\alpha^{(1)}(X)\big(D-\gamma(X)\big)
$$
reduces algebraically to the AIPW score of [[Ahrens et al 2025 - Table of Neyman Orthogonal Scores|Table 1, row (iv)]]. The Appendix C adjustment factors for the weighted potential outcome, ATT, LATE, PLIV and fixed-effects targets are produced the same way.

### Remark 4: adjustment factors are Riesz representers

Define the first-order bias functional (eq. (29))
$$
\phi^{(h)}(f)=\mathbb E\big[m_h(W;\theta_0,\eta_0)\,f(B^{(h)})\big].
$$
It is linear in $f$, so by the Riesz representation theorem there is a unique $\alpha^{(h)}_0$ with $\phi^{(h)}(f)=\mathbb E[\alpha^{(h)}_0(B^{(h)})f(B^{(h)})]$ for all $f$; that $\alpha^{(h)}_0$ is the adjustment factor (26). This is the key to **automatic DML** (Chernozhukov et al. 2021; Chernozhukov, Newey & Singh 2022a,b; Hirshberg & Wager 2021): instead of deriving $\alpha$ analytically and plugging in estimates of its ingredients (for the ATE, inverting an estimated propensity), one estimates the Riesz representer directly by minimising a loss built from $\phi$.

> [!definition] Calibrated Riesz representer (Remark 5)
> In the population $\mathbb E[m_h\,\alpha_0^{(h)}]=\mathbb E[(\alpha_0^{(h)})^2]$, but an estimate $\hat\alpha$ need not satisfy this in sample. Rescale it:
> $$
> \hat\alpha_{\text{cal}}=\hat\iota\,\hat\alpha,\qquad \hat\iota=\frac{\mathbb E_n[\hat m_h\,\hat\alpha]}{\mathbb E_n[\hat\alpha^2]}.
> $$
> The paper links this to calibrated DML (van der Laan, Luedtke & Carone 2025).

^def-calibrated-riesz

## Examples

> [!example] Example: a new target in three lines
> (Illustration of the recipe, not from the paper.) Suppose the target is the mean outcome under treatment, $\theta_0=\mathbb E[\mathbb E[Y\mid D=1,X]]$, identified by $m=\frac{DY}{\gamma(X)}-\theta$ with $\gamma_0=\mathbb E[D\mid X]$. Then $m_1=-DY/\gamma^2$, so $\alpha_0(X)=\mathbb E[-DY/\gamma_0^2\mid X]=-\mathbb E[Y\mid D=1,X]/\gamma_0(X)$, and $\psi=\frac{DY}{\gamma}-\theta-\frac{\mathbb E[Y\mid D=1,X]}{\gamma}(D-\gamma)=\frac{D(Y-\mathbb E[Y\mid D=1,X])}{\gamma}+\mathbb E[Y\mid D=1,X]-\theta$, the familiar augmented estimator. This is the $\omega\equiv1$, $d=1$ case of Appendix C.1.1.

## Connections

- The general influence-function adjustment and its theorem: [[Neyman Orthogonality]].
- Riesz representers elsewhere in the vault (kernel mean embeddings): [[Kernel Quadrature and Kernel Means]].
- Doubly robust estimators as the common output of this recipe: [[Q - The Common Structure of Doubly-Robust Estimators]].

## See Also

- [[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]]
- [[Ahrens et al 2025 - Implementation Guidance and Caveats]] — calibration of nuisance estimates as a caveat and research direction.
