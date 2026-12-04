---
title: "Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/event-study
  - type/method
  - doc/paper
source: "[[raw/2107.02637 Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment.md]]"
source_location: "Sec. 4, Eqs. (4.1)-(4.8), pp. 18-21; Sec. 5.2 and 5.4, Eq. (5.2), pp. 23-25; App. B, Algorithms 1-2, Eqs. (B.1)-(B.9), pp. 37-38; App. C, Assumptions 1-MP to SPT-MP, Theorem C.1, Remark C.1, pp. 38-42"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment"
doc_type: paper
status: ingested
depends_on:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]]"
  - "[[Aggregating Group-Time Effects]]"
used_by:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application]]"
aliases:
  - binarized DiD
  - CCK sieve estimator for continuous DiD
  - ATT(g,t,d)
---

# Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies

> [!summary]
> Because identification reduces to the regression $\mathbb E[\Delta Y|D=d]$ among treated units minus the untreated mean change, estimation is a standard regression problem. Discrete doses: a saturated regression of $\Delta Y$ on dose dummies (4.1). Continuous doses: a parametric model such as a quadratic (4.2) or the data-driven B-spline sieve of Chen, Christensen and Kankanala (4.4)-(4.5), which gives minimax sup-norm rates and honest uniform bands. Summaries: a **binarized DiD** (4.6) for $ATT^{glob}$ (or $ATT^{loc}$), and a plug-in dose-weighted average of $\widehat{ACRT}(d)$ for $ACRT^{glob}$ (4.7), which also has a Neyman-orthogonal form (4.8). With staggered adoption, $ATT(g,t,d|g,d)$ is a long-difference DiD from period $g-1$ against never- or not-yet-treated units (Theorem C.1), aggregated into dose-specific, scalar and event-study parameters whose pre-period versions serve as pre-trend checks.

## Overview

Section 4 assumes SPT so that all the causal parameters are available; if one targets only $ATT(d|d)$ and its functionals, the same procedures apply under PT, but derivatives of $\widehat{ATT}(d|d)$ must not be read as $ACRT(d|d)$. The authors' R package is `contdid`.

## Main Content

### Dose-specific functions (Sec. 4.1)

The untreated mean change is estimated by $\mathbb E_n[\Delta Y|D=0]=n_{D=0}^{-1}\sum_{i:D_i=0}\Delta Y_i$; the work is in $\mathbb E[\Delta Y|D=d]$ for $d>0$ and its derivative.

- **Multi-valued discrete dose:**
  $$
  \Delta Y_i=\beta_0+\sum_{j=1}^{J}\mathbf 1\{D_i=d_j\}\beta_j+\varepsilon_i, \tag{4.1}
  $$
  with zero dose omitted; $\hat\beta_j$ estimates $ATT(d_j)$ and $(\hat\beta_j-\hat\beta_{j-1})/(d_j-d_{j-1})$ estimates $ACRT(d_j)$, with standard inference.
- **Parametric continuous dose.** With $\Delta\tilde Y_i=\Delta Y_i-\mathbb E_n[\Delta Y|D=0]$, run among $D_i>0$
  $$
  \Delta\tilde Y_i=\beta_0+\beta_1D_i+\beta_2D_i^2+\epsilon_i, \tag{4.2}
  $$
  so $\widehat{ATT}_{par}(d)=\hat\beta_0+\hat\beta_1d+\hat\beta_2d^2$ and $\widehat{ACRT}_{par}(d)=\hat\beta_1+2\hat\beta_2d$. The risk is misspecification, whose consequences Theorem 3.4 shows for the linear case.
- **Nonparametric continuous dose.** Estimate $\Delta\tilde Y_i=ATT(D_i)+\epsilon_i$ (4.3). The application uses Chen, Christensen and Kankanala (2025): choose a sieve dimension $\hat K$ by a data-driven rule, regress $\Delta\tilde Y$ on cubic B-spline transformations $\psi^{\hat K}(D)$ among $D_i>0$ (4.4), and form
  $$
  \widehat{ATT}_{cck}(d)=\psi^{\hat K}(d)'\hat\beta_{\hat K},\qquad\widehat{ACRT}_{cck}(d)=\big(\partial\psi^{\hat K}(d)\big)'\hat\beta_{\hat K}. \tag{4.5}
  $$
  These converge at the minimax sup-norm rate and give uniform confidence bands that are asymptotically narrower than undersmoothing-based bands and contract at, or within a $\log\log n$ factor of, the minimax rate. Because the rates are slower than $\sqrt n$, estimating $\mathbb E[\Delta Y|D=0]$ adds no estimation effect.

### The CCK procedure in DiD (App. B)

- Candidate sieve dimensions $\mathcal K=\{(2^k+3):k\in\mathbb N_+\cup0\}$ for cubic B-splines; $\hat\beta_K$ is OLS of $\Delta Y-\mathbb E_n[\Delta Y|D=0]$ on $\psi^K(D)$ among treated units (B.2).
- **Algorithm 1 (Lepski-type choice of $K$).** Build an index set $\hat{\mathcal K}$ between $0.1(\log\hat K_{max})^2$ and $\hat K_{max}$ (B.3)-(B.4); set $\hat\alpha=\min\{0.5,\sqrt{\log\hat K_{max}/\hat K_{max}}\}$; take the $(1-\hat\alpha)$ quantile $\gamma^*_{1-\hat\alpha}$ of a multiplier-bootstrap sup-t statistic over pairs $(K,K_2)$ (B.5), using about 1,000 draws of iid standard normal multipliers; and set $\hat K$ to the smallest $K$ whose $\sqrt n$-scaled contrasts with all larger $K_2$ are within $1.1\gamma^*_{1-\hat\alpha}$ (B.6).
- **Algorithm 2 (uniform bands).** Bootstrap sup-t statistics for $ATT$ and $ACRT$ over $K\in\hat{\mathcal K}_-$ (B.7), with $\hat A=\log\log\hat K$, give bands
  $$
  C_n(d)=\Big[\widehat{ATT}_{\hat K}(d)\pm\big(z^*_{1-\alpha}+\hat A\gamma^*_{1-\hat\alpha}\big)\tfrac{\hat\sigma_{\hat K}(d)}{\sqrt n}\Big] \tag{B.8}
  $$
  and the analogue $C^{acrt}_n(d)$ (B.9).

### Summary parameters (Sec. 4.2)

> [!definition] Definition: binarized DiD estimator (Callaway Goodman-Bacon Sant'Anna 2021, Eq. 4.6)
> With $D_i^{>0}=\mathbf 1\{D_i>0\}$, run
> $$
> \Delta Y_i=\beta_0^{bin}+D_i^{>0}\beta^{bin}+\epsilon_i.
> $$
> Under the assumptions of Corollary 3.1, $\beta^{bin}=ATT^{glob}$; under PT the same estimand is $ATT^{loc}$ (Theorem 3.1). It applies to continuous and multi-valued doses alike.

^def-cgs-binarized-did

- **$ACRT^{glob}$, discrete dose:**
  $$
  \widehat{ACRT}^{glob}=\sum_{j=1}^{J}\frac{\hat\beta_j-\hat\beta_{j-1}}{d_j-d_{j-1}}\,\hat{\mathbb P}(D=d_j\mid D>0), \tag{4.7}
  $$
  with delta-method inference.
- **$ACRT^{glob}$, continuous dose:** the plug-in average $\widehat{ACRT}^{glob}=\mathbb E_n[\widehat{ACRT}(D)\mid D>0]=n_{D>0}^{-1}\sum_{i:D_i>0}\widehat{ACRT}(D_i)$, which is $\sqrt{n_{D>0}}$-consistent and asymptotically normal under regularity conditions (Ai and Chen 2007, Sec. 4.1).
- **Neyman-orthogonal form.** From the efficient influence function of an average derivative (Newey and Stoker 1993, Theorem 3.1),
  $$
  ACRT^{glob}=\mathbb E\left[ACRT(D)-\big(\Delta Y-\mathbb E[\Delta Y|D,D>0]\big)\frac{f'_{D|D>0}(D)}{f_{D|D>0}(D)}\,\middle|\,D>0\right], \tag{4.8}
  $$
  which allows flexible or machine-learning nuisance estimators with valid inference: an opening for double machine learning in DiD that the authors leave for future research.

### Staggered timing (Sec. 5.2, App. C)

Units have a timing group $G_i$ (first treated period, $G=\infty$ if never treated) and a dose $D_i$; potential outcomes are $Y_{i,t}(g,d)$ with $Y_{i,t}(0)=Y_{i,t}(\infty,0)$, and $W_{i,t}=D_i\mathbf 1\{t\ge G_i\}$.

- **Assumptions 1-MP to 3-MP:** iid sampling; support with $\mathbb P(D=0)>0$ and positive dose density in every group, plus continuous differentiability of $\mathbb E[\Delta Y_t|G=g,D=d]$ in $d$ on $(d_L,d_U)$; no anticipation and staggered adoption with a constant dose once treated.
- **PT-MP:** $\mathbb E[\Delta Y_t(0)|G=g,D=d]=\mathbb E[\Delta Y_t(0)|G=\infty,D=0]$ for all treated groups, periods and doses. **SPT-MP:** adds $\mathbb E[Y_t(g,d)-Y_{t-1}(g,d)|G=g,D=l]=\mathbb E[Y_t(g,d)-Y_{t-1}(g,d)|G=g,D=d]$ for all $l,d$, a version stronger than the two-period SPT.

> [!theorem] Theorem: staggered continuous DiD (Callaway Goodman-Bacon Sant'Anna 2021, Theorem C.1)
> Under Assumptions 1-MP, 2-MP(a), 3-MP and PT-MP, for all treated groups $g$, post-treatment periods $t\ge g$ and $d\in\mathcal D_+$,
> $$
> ATT(g,t,d|g,d)=\mathbb E[Y_t-Y_{g-1}\mid G=g,D=d]-\mathbb E[Y_t-Y_{g-1}\mid W_t=0].
> $$
> If in addition 2-MP(b) and SPT-MP hold, for $d\in\mathcal D_+^c$, $ACRT(g,t,d|g,d)=\partial\,\mathbb E[Y_t-Y_{g-1}\mid G=g,D=d]/\partial d$.

^thm-cgs-staggered

The comparison is a **long difference** from $g-1$, the last period group $g$ was untreated, against not-yet-treated units; Sec. 5.2 writes the same result with never-treated units (Eq. 5.2). Under PT-MP alone, the derivative again carries selection bias.

**Aggregations (App. C).** $ATT^{dose}(d|d)$ and $ACRT^{dose}(d|d)$ average over timing groups and post-periods with weights $\omega^{dose}(g,t,d)=\frac{\mathbf 1\{t\ge g\}}{T-g+1}\mathbb P(G=g|D=d,G\le T)$; averaging those over doses gives $ATT^{loc}$ and $ACRT^{loc}$. Event-study versions by exposure length $e$ are $ATT^{es}_{loc}(e)$ and $ACRT^{es}_{loc}(e)$; see also Callaway, Goodman-Bacon and Sant'Anna (2024). Remark C.1: no formal estimation results are given for this setting, but plugging the two-period estimators into each $(g,t)$ cell and averaging works, and for $ATT^{es}_{loc}(e)$ one can binarize the treatment and use the Callaway-Sant'Anna event-study procedure.

### Event studies and pre-trends (Sec. 5.4)

With several pre-periods one can check $\mathbb E[\Delta Y_t|D=d]=\mathbb E[\Delta Y_t|D=0]$ in each pre-period, but that is a multiple dose-response test. A simpler check plots $ATT^{es}_{loc}(e)$ or $ACRT^{es}_{loc}(e)$ for $e<0$; it can miss violations the aggregate does not show. Under **aggregate parallel trends** (violations that average to zero across dose groups), $ATT^{loc}$ is still identified, and only $ATT^{es}_{loc}(e)$, not $ACRT^{es}_{glob}(e)$, is the relevant pre-trend check; whether such offsetting violations should count as evidence for the design is debatable.

## Examples

> [!example] Example: three-cell spend test (vault illustration)
> A geo test assigns markets to holdout (0), base spend ($d_1=1$) and heavy-up ($d_2=2$). Regression (4.1) on market-level pre/post changes gives $\hat\beta_1$ and $\hat\beta_2$, estimates of $ATT(d_1)$ and $ATT(d_2)$ (under SPT, or of $ATT(d_j|d_j)$ under PT). If $\hat\beta_1=3$ and $\hat\beta_2=4$ with 60% of treated markets at $d_1$, Eq. (4.7) with $d_0=0$ gives $\widehat{ACRT}^{glob}=0.6\cdot(3-0)/1+0.4\cdot(4-3)/1=2.2$, and the binarized DiD gives the average level effect directly, here $0.6\cdot3+0.4\cdot4=3.4$.

## Connections

- The binary group-time machinery being extended: [[Group-Time Average Treatment Effects]], [[Doubly-Robust Estimands for ATT(g,t)]], [[Aggregating Group-Time Effects]], [[Simultaneous Inference via Multiplier Bootstrap]].
- The orthogonal moment (4.8) is a Neyman-orthogonal score: [[Neyman Orthogonality]], [[DML Estimators for ATE and the Interactive Model]].
- Event studies and pre-trend checks: [[Event Study Designs and Dynamic Treatment Effects]], [[Pre-Trend Testing and Its Pitfalls]].
- Uniform bands for dose-response curves under shape constraints and unconfoundedness: [[Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview]].

## See Also

- [[Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application]] — these estimators on real data.
- [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]] — the same "binarize, then aggregate" logic in the practitioner guide.
