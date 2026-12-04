---
title: "Ringlein et al 2025 - PCI Estimators Compared"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/method
  - doc/paper
source: "[[raw/2512.24413 Ringlein et al 2025 - Demystifying Proximal Causal Inference.md]]"
source_location: "Sec. 4.1-4.6, Remarks 12-15, pp. 11-15; Sec. 5.1-5.2, pp. 15-16; Appendix II.I-II.IV, pp. 25-28"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Ringlein et al 2025 - Demystifying Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]]"
  - "[[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]"
  - "[[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]]"
used_by: []
aliases:
  - proximal doubly robust estimator
  - PCI estimating equations
  - parametric treatment bridge estimation
---

# Ringlein et al 2025 - PCI Estimators Compared

> [!summary]
> Identification in PCI is nonparametric, but solving the bridge integral equations without structure is unstable, so most practice imposes a parametric bridge. The review lines up the options. A **parametric outcome bridge** is fit from the conditional moment $E[Y-h(W,A,X;\eta)\mid Z,A,X]=0$ turned into estimating equations or GMM; with a linear $h$ and a linear first stage this is **exactly** two-stage least squares on the proxies. A **parametric treatment bridge** is fit from an analogous moment conditional on $(W,X)$. The **doubly robust** estimator of Cui et al. combines both and is consistent if either bridge is correctly specified, and efficient when both are. **Nonparametric** kernel, minimax and sieve methods relax the forms at the cost of tuning and larger samples. Liu et al.'s two-stage GLMs target a regression coefficient rather than the ATE and lack the doubly robust protection. A final group of methods handles invalid or incomplete proxies.

## Overview

Section 4 treats the ATE for a binary point treatment; Section 5 covers the regression-based extension and methods for violated assumptions; Appendix II gives the algebra. The authors' framing is a ladder of trade-offs: simpler and more assumption-heavy at the bottom, more flexible and more demanding at the top. They also note that general, accessible software is scarce, the main exception being two-stage regression (the R package `pci2s`).

## Main Content

### Parametric outcome bridge

> [!definition] Definition: parametric outcome bridge (Ringlein et al 2025, A.12)
> The outcome bridge has a known form $h(W,A,X;\eta)$ with finite-dimensional $\eta$. This is stronger than existence of some bridge (A.8). The most common choice is linear,
> $$
> h(W,A,X;\eta)=\eta_0+\eta_wW+\eta_aA+\eta_xX=[1\;W\;A\;X]\,\eta,
> $$
> under which $\tau_h=\eta_a$. In general $\hat\tau_h=\mathbb P_n[h(W,1,X;\hat\eta)-h(W,0,X;\hat\eta)]$.

^def-ringlein-parametric-outcome-bridge

**Estimating equations.** The bridge equation gives the conditional moment $E[Y-h(W,A,X;\eta)\mid Z,A,X]=0$. Multiplying by any function $k(Z,A,X)$ of dimension at least $\dim\eta$ gives an unconditional moment; with $k=(1,Z,A,X)^\top$,

$$
\mathbb P_n\big[(Y-h(W,A,X;\eta))(1,Z,A,X)^\top\big]=0. \tag{10}
$$

For linear $h$ this is four equations in four unknowns, solved directly when the $4\times4$ matrix $\mathbb P_n[(1,Z,A,X)^\top(1,W,A,X)]$ is invertible. Following Miao et al., the effect itself can be added as an extra estimating function, the "proximal g-computation step",

$$
f_h(D_i,\theta)=\begin{pmatrix}(Y_i-h(W_i,A_i,X_i;\eta))\,k(Z_i,A_i,X_i)\\ \tau-\{h(W_i,1,X_i;\eta)-h(W_i,0,X_i;\eta)\}\end{pmatrix},\qquad \theta=(\eta,\tau),
$$

so that the M-estimation sandwich gives a standard error for $\hat\tau$ directly; with more equations than unknowns one uses GMM, $\hat\theta=\arg\min G_n(\theta)^\top\Omega\,G_n(\theta)$. The optimal instrument (Newey and McFadden) is

$$
k_{\text{opt}}(Z,A,X)=E[-\nabla_\eta h(W,A,X;\eta)\mid Z,A,X]^\top\;E[(Y-h(W,A,X;\eta))^2\mid Z,A,X]^{-1},
$$

which matches the efficient influence function Cui et al. derive. Using it needs assumptions about $P(Y,W\mid Z,A,X)$ beyond the parametric $h$, and Cui et al. note the gains may be modest and use (10) in their own work (Remark 13).

**Why this is not a regression (Remark 12).** Ordinary least squares solves $\mathbb P_n[(Y-\mu(\tilde X;\beta))\tilde X^\top]=0$ with the regressors as their own instruments. Here $h$ depends on $W$ while the moment conditions on $Z$, the same shape as instrumental variables.

### Two-stage regression as a special case

With linear $h$, substituting into the bridge equation gives

$$
E[Y\mid Z,A,X]=\eta_0+\eta_aA+\eta_xX+\eta_wE[W\mid A,Z,X], \tag{11}
$$

which suggests: (1) regress $W$ on $(Z,A,X)$ to get $\hat W$; (2) regress $Y$ on $(\hat W,A,X)$; read off $\hat\eta_a$. The same form follows from linear structural models conditional on $U$, $E[Y\mid A,Z,X,U]=\gamma_0+\gamma_aA+\gamma_uU+\gamma_xX$ and $E[W\mid A,Z,X,U]=\omega_0+\omega_uU+\omega_xX$ with $\omega_u\ne0$, which give $\eta_a=\gamma_a$ and $\eta_w=\gamma_u/\omega_u$ (Appendix II.III).

> [!theorem] Theorem: two-stage linear regression equals the estimating equations (Ringlein et al 2025, Appendix II.III)
> If the first stage is the linear regression $E[W\mid A,Z,X;\theta]=\theta_0+\theta_aA+\theta_xX+\theta_zZ$ fit by least squares, the second-stage least-squares estimate of $\eta$ is exactly the solution of (10) with $k=(1,Z,A,X)^\top$. Reason: $W-\hat W$ is orthogonal to $(1,Z,A,X)$, hence to $(1,\hat W,A,X)$, which is a fixed linear transformation $\Theta$ of $(1,Z,A,X)$; the two sets of equations are linear combinations of each other.

^thm-ringlein-two-stage-equivalence

The argument as printed runs from (10) to the two-stage equations; for the converse, $\Theta$ must be invertible, which in practice means $\hat\theta_z\ne0$. That condition is the reviewer's reading of the algebra, not a statement in the paper, and it is the sample analogue of $Z$ being relevant.

For a nonlinear bridge the general two-stage procedure (Appendix II.II) needs a model $f(W\mid Z,A,X;\theta)$: fit $\theta$, then fit $\eta$ by regressing $Y$ on $\int h(w,a,x;\eta)f(w\mid Z,A,X;\hat\theta)\,dw$. A logistic bridge for binary $Y$ needs a particular distribution for $W$ to keep a logit form; otherwise Monte Carlo approximation is required, whose properties the authors describe as not well documented.

### Parametric treatment bridge

> [!definition] Definition: parametric treatment bridge (Ringlein et al 2025, A.13)
> The treatment bridge has a known form $q(Z,A,X;\varphi)$ with finite-dimensional $\varphi$. Cui et al. use
> $$
> q(Z,A,X;\varphi)=1+\exp\big[(-1)^{1-A}(1,Z,A,X)\varphi\big],
> $$
> which corresponds to a logistic $P(A=a\mid W,X)$ when $f(Z\mid W,A,X)$ is normal. The estimator is $\hat\tau_q=\mathbb P_n[AYq(Z,1,X;\hat\varphi)-(1-A)Yq(Z,0,X;\hat\varphi)]$.

^def-ringlein-parametric-treatment-bridge

From $E[q(Z,a,X)\mid W,A=a,X]=P(A=a\mid W,X)^{-1}$ one gets $E[I(A=a)q(Z,a,X)\mid W,X]=1$ for each $a$; stacking, using $(-1)^{1-A}q=Aq-(1-A)q$, and multiplying by $k(W,X)=(1,W,X)^\top$ gives the estimating equations

$$
\mathbb P_n\big[(-1)^{1-A}q(Z,A,X;\varphi)(1,W,A,X)^\top-(0,0,1,0)^\top\big]=0, \tag{13}
$$

solved directly or by GMM (Appendix II.IV). The roles mirror the outcome bridge: $q$ is a function of $Z$, and the moment conditions on $W$.

### The doubly robust estimator

> [!theorem] Theorem: proximal doubly robust ATE (Ringlein et al 2025, Sec. 4.3, after Cui et al.)
> With $\hat\eta$ from (10) and $\hat\varphi$ from (13),
> $$
> \hat\tau_{dr}=\mathbb P_n\Big[(-1)^{1-A}q(Z,A,X;\hat\varphi)\big(Y-h(W,A,X;\hat\eta)\big)+h(W,1,X;\hat\eta)-h(W,0,X;\hat\eta)\Big].
> $$
> Under regularity conditions it is consistent and asymptotically normal if at least one of $h$ or $q$ is correctly specified. This implicitly requires the identification assumptions that give existence of the corresponding bridge. When both are correct, the bridges are unique (implied by A.8\* and A.10\*) and the estimator attains the semiparametric efficiency bound. Standard errors come from the variance of the efficient influence function.

^thm-ringlein-proximal-doubly-robust

The structure is the familiar augmented form: an outcome-model prediction plus a weighted residual, where the weight is the treatment bridge rather than an inverse propensity. Remark 15 adds that Cui et al. also give an ATT version, which needs only $E[Y(0)\mid A=1]$ and so somewhat weaker conditions.

### Choosing the parametric forms (Sec. 4.4)

- Besides linear $h$: $\operatorname{logit}h=[1\;W\;A\;X]\eta$ for binary $Y$, $\log h=[1\;W\;A\;X]\eta$ for counts. A linear $q$ can serve as an approximation even with binary treatment. Interactions (Cui et al. use $A\times Z$ and $Z\times X$ in $q$) and splines are options.
- A reasonable start is to pick forms of $h$ and $q$ that match plausible forms for $E[Y\mid Z,A,X]$ and $P(A=a\mid W,X)^{-1}$.
- **Caveat.** Once $h$ is nonlinear, its form depends also on $f(W\mid Z,A,X)$, that is on how the proxies relate through $U$. This is why worked examples use normal proxies, linear structural models or fully categorical data. A small change to Cui et al.'s simulation design (normal $(Z,W,U)$ given $X$ but a logistic treatment model that depends on $U$ and $Z$, natural when proxies are pre-treatment) already leaves $h$ and $q$ without simple closed forms.
- Miao et al. suggest a sensitivity check: re-estimate with nonparametric or richer parametric models and compare.

### Nonparametric estimation (Sec. 4.5)

With all variables categorical, nonparametric estimation is a saturated model (the $2\times2$ look-up example in [[Ringlein et al 2025 - Completeness Conditions in Practice]]), but cells multiply quickly. Richer function spaces:

| Method | Idea | Notes from the review |
|---|---|---|
| Mastouri et al. | kernel method of moments and kernel two-stage | parallels (10) and (11) |
| Ghassami et al. | minimax estimation in RKHS with regularisation | regularisation handles ill-posedness; kernels and tuning by cross-validation; a form of double robustness tied to nuisance convergence rates |
| Kallus et al. | similar flexible framework | kernels or neural networks |
| Zhang et al. | sieve estimators | allows non-unique bridges |

### Regression-based PCI and invalid proxies (Sec. 5)

- **Two-stage GLMs (Liu et al.).** Two GLM fits; the estimand is the coefficient on $A$ in an assumed model for $Y$ given $U$. For continuous $Y$ it equals the ATE and the procedure coincides with two-stage linear regression, but the identification arguments differ. For binary $Y$ it is a **conditional log odds ratio** given $(U,X)$, multiplicative and conditional, not the marginal ATE. Bridges are not used for identification, the justification is case by case, and the estimators lack the doubly robust protection. The advantage is software (`pci2s`). Details in [[Liu et al 2024 - Link Combinations, Inference and Software]].
- **Many invalid proxies.** Yu et al.: if at least a known fraction of $Z$ is valid, a semiparametric influence-function estimator in the spirit of Cui et al. Rakshit et al.: up to half of $Z$ and half of $W$ invalid, handled by adaptive LASSO within linear structural models.
- **Only one proxy type, or invalid proxies.** Informative bounds (Ghassami et al.) or a different estimand.
- **Bias formulas.** Cobzaru et al.: analytic bias when completeness fails, in a linear structural model with $A\times U$ interactions and no direct $W\to Y$. Huang and McCartan: bias of PCI and IV two-stage estimators compared with regression adjustment under unconfoundedness, when assumptions hold only approximately.

### Summary of trade-offs (Sec. 4.6)

| Approach | Needs | Buys |
|---|---|---|
| Parametric outcome or treatment bridge | correct form of one bridge | simple estimating equations, sandwich SEs |
| Two-stage linear regression | linear $h$ (and linear first stage) | easiest to explain and run; software exists |
| Doubly robust | one of two forms correct | robustness to one misspecification; efficiency if both correct |
| Nonparametric | large samples, tuning, cross-fitting | no parametric bridge forms; convergence-rate conditions |
| Two-stage GLMs | parametric models given $U$ | binary and count outcomes; different estimand |

## Examples

> [!example] Why the second stage cannot reuse $W$ (illustrative, not from the paper)
> An analyst at a retailer wants the effect of a loyalty email ($A$) on next-month spend ($Y$). Unmeasured "engagement" drives both. They have a pre-period count of app opens that the email system never sees ($W$) and post-campaign survey interest in the brand that spending cannot change ($Z$, by assumption). The first instinct is to regress $Y$ on $A$, $W$ and $X$. That plugs a noisy measurement of engagement into the regression and leaves the attenuated part of the confounding in $\hat\beta_a$, the classic errors-in-variables story. The proximal fix is to fit $W$ on $(Z,A,X)$ first and use $\hat W$ in the second stage, which is the same as solving (10). If the analyst also has a credible model for who receives the email given $W$, the doubly robust estimator adds a weighted residual term, and the estimate survives if either the spend model or the bridge weights are wrong, though not both.

## Connections

- Identification behind each estimator: [[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]].
- Proximal 2SLS and the binary-outcome closed forms in the founding paper: [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]].
- The two-stage GLM family in detail: [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]] and [[Liu et al 2024 - Link Combinations, Inference and Software]].
- GMM with proxies in panel data: [[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]].
- The shared augmented structure of doubly robust estimators: [[Q - The Common Structure of Doubly-Robust Estimators]].
- GMM and the instrument analogy: [[GMM Estimation and Instruments for Price Endogeneity]], [[Instrumental Variables]].

## See Also

- [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]] — the paper on one page.
- [[Ringlein et al 2025 - Completeness Conditions in Practice]] — when the bridges exist at all.
