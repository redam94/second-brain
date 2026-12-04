---
title: "Sun Xie Zhang 2025 - Doubly Robust DiD-SC Moment"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/synthetic-control
  - type/theorem
  - doc/paper
source: "[[raw/2503.11375 Sun Xie Zhang 2025 - DiD Meets Synthetic Control.md]]"
source_location: "Secs. 2.3-2.4, Eqs. (2)-(5), Theorem 1, pp. 10-15"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Sun Xie Zhang 2025 - DiD Meets Synthetic Control"
doc_type: paper
status: ingested
depends_on:
  - "[[Sun Xie Zhang 2025 - Parallel Trends and Group-Level Synthetic Control]]"
  - "[[Doubly-Robust Estimands for ATT(g,t)]]"
  - "[[SDID Estimator - Unit and Time Weights]]"
used_by:
  - "[[Sun Xie Zhang 2025 - Estimation, Asymmetric Asymptotics and Bootstrap]]"
  - "[[Sun Xie Zhang 2025 - Repeated Cross-Sections and Staggered Adoption]]"
aliases:
  - synthetic control contrast
  - DiD forecast error moment
  - doubly robust identification DiD and SC
---

# Sun Xie Zhang 2025 - Doubly Robust DiD-SC Moment

> [!summary]
> The DiD-SC moment multiplies a **synthetic control contrast** (treated indicator minus odds-weighted, synthetic-control-weighted donor indicators) by the **DiD forecast error** (the observed change minus the controls' average change at the same covariates). Read one way, it is the standard conditional DiD moment plus a synthetic control term with mean zero under parallel trends; read the other way, it is the synthetic control moment minus a DiD-forecast term with mean zero under synthetic control. So its mean is the ATT under either assumption (Theorem 1). Under parallel trends it is also doubly robust in the classical sense (outcome model or propensity model), and the weights do not matter; under synthetic control both the propensity ratios and the weights must be right. Without covariates its sample mean is a first-difference comparison of the treated group with a weighted donor average, the special case of synthetic DiD or augmented SC in which only the last pre-period gets time weight.

## Overview

Section 2.3 builds the moment, Section 2.4 compares the no-covariate case with existing panel estimators.

## Main Content

### The moment function (Eqs. 2-3)

Let $\Delta Y=Y_{\mathcal T}-Y_{\mathcal T-1}$, $m_\Delta(X)=\mathbb E[\Delta Y\mid G\ne1,X]$ (the controls' average change) and $\pi_1=P(G=1)$.

> [!definition] Definition: synthetic control contrast and DiD-SC moment (Sun Xie Zhang 2025, Eqs. 2-3)
> $$
> \Lambda(\mathcal G,X)\equiv\frac{1}{\pi_1}\Big(\mathcal G_1-\sum_{g=2}^{N_G+1}w_g(X)\frac{p_1(X)}{p_g(X)}\mathcal G_g\Big),
> $$
> $$
> \phi(S;m_\Delta,p,w;\pi_1)=\Lambda(\mathcal G,X)\big[\Delta Y-m_\Delta(X)\big]=\Lambda(\mathcal G,X)Y_{\mathcal T}-\Lambda(\mathcal G,X)\big[Y_{\mathcal T-1}+m_\Delta(X)\big].
> $$
> $Y_{\mathcal T-1}+m_\Delta(X)$ is the **DiD forecast** of a unit's untreated outcome at $\mathcal T$: its last level moved by the controls' average change.

^def-sxz-moment

**Two readings.** Under PT alone the natural moment is $\mathcal G_1(\Delta Y-m_\Delta(X))/\pi_1$; $\phi$ adds a synthetic control term that has mean zero because $\mathbb E[\mathcal G_g(\Delta Y-m_\Delta(X))\mid X]=0$ for each control group. Under SC alone the natural moment is $\Lambda(\mathcal G,X)Y_{\mathcal T}$; $\phi$ subtracts the contrast applied to the DiD forecast, which has mean zero because the forecast uses only pre-treatment outcomes and covariates, and SC equates the treated mean with the weighted donor mean for all such quantities.

**No covariates.** $m_\Delta$, $w_g$ and $p_g$ become constants, and the two readings collapse to the familiar formulas: $\mathbb E[\Delta Y\mid G=1]-\mathbb E[\Delta Y\mid G\ne1]$ for DiD, and $\mathbb E[Y_{\mathcal T}\mid G=1]-\sum_g w_g\mathbb E[Y_{\mathcal T}\mid G=g]$ for synthetic control.

> [!theorem] Theorem: doubly robust identification (Sun Xie Zhang 2025, Theorem 1)
> Under Assumptions NA, PDS and O:
> (i) if PT holds, $\theta=\mathbb E[\phi(S;m_\Delta,\tilde p,\tilde w;\pi_1)]=\mathbb E[\phi(S;\tilde m_\Delta,p,\tilde w;\pi_1)]=\mathbb E[\phi(S;m_\Delta,p,\tilde w;\pi_1)]$ for any weights $\tilde w$ summing to one, any positive $\tilde p$ and any $\tilde m_\Delta$;
> (ii) if SC holds, $\theta=\mathbb E[\phi(S;\tilde m_\Delta,p,w;\pi_1)]$ for any $\tilde m_\Delta$, where $w$ are the weights in Eq. (1).

^thm-sxz-dr-identification

### Two kinds of double robustness

1. **Across identifying assumptions** (the paper's main contribution): one estimator is valid under PT or SC, so there is no need to commit ex ante.
2. **Across nuisance models**: under PT, $\phi$ stays unbiased if either $m_\Delta$ or $p$ is right, as in Sant'Anna and Zhao's (2020) doubly robust DiD, and $w$ is irrelevant because any control group or mix of them is a valid comparison. Under SC, both $p$ and $w$ must be right, while $m_\Delta$ may be wrong.

Theorem 1 also underlies Neyman orthogonality under PT: the two conditional moment equalities $\mathbb E[\mathcal G_g(\Delta Y-m_\Delta(X))\mid X]=0$ (from PT) and $\mathbb E[\mathcal G_1-\sum_g w_g(p_1/p_g)\mathcal G_g\mid X]=0$ (from the weights summing to one) make the first-order derivatives in the nuisances vanish.

**An alternative moment.** With group-specific outcome models $m_{g,\Delta}(x)=\mathbb E[\Delta Y\mid G=g,X=x]$ one can write $\phi^\#=\pi_1^{-1}\sum_g w_g(X)\big(\mathcal G_1-\frac{p_1}{p_g}\mathcal G_g\big)(\Delta Y-m_{g,\Delta}(X))$, doubly robust between outcome and propensity models under both assumptions. The authors prefer $\phi$: $\phi^\#$ still needs correct weights under SC, so it is not orthogonal in all nuisances, and it adds $N_G$ outcome functions to estimate.

### Relation to SDID, augmented SC and regressions (Sec. 2.4)

Without covariates, with $np_g$ individuals in group $g$, the sample mean of $\phi$ is

$$
\bar Y_{1,\mathcal T}-\bar Y_{1,\mathcal T-1}-\sum_{g=2}^{N_G+1}w_g\big(\bar Y_{g,\mathcal T}-\bar Y_{g,\mathcal T-1}\big)\qquad\text{(Eq. 4)}.
$$

Following Shen, Ding, Sekhon and Yu (2023), synthetic DiD (Arkhangelsky et al. 2021) on group means can be written as $\bar Y_{1,\mathcal T}-\sum_gw_g\bar Y_{g,\mathcal T}-\sum_{t<\mathcal T}\alpha_t\bar Y_{1,t}+\sum_g\sum_{t<\mathcal T}w_g\alpha_t\bar Y_{g,t}$ (Eq. 5), with time weights $\alpha_t$ from a horizontal regression; augmented SC (Ben-Michael et al. 2021) has the same form. Setting $\alpha_t=\mathbf 1\{t=\mathcal T-1\}$ gives Eq. (4). DiD-SC thus combines a first difference with a vertical (cross-unit) regression: it keeps "similar units behave similarly" but replaces reliance on the whole pre-period history by trends between only the last pre-period and the treated period, and it brings in individual-level covariates.

## Examples

> [!example] Worked example: the no-covariate formula on a geo test (illustration, not from the paper)
> Test region sales per customer rise from 100 to 108. Two holdouts rise from 90 to 95 and from 120 to 123, and pre-period fitting gives weights $0.6$ and $0.4$. Eq. (4) gives $(108-100)-[0.6(95-90)+0.4(123-120)]=8-4.2=3.8$. Plain DiD against the pooled holdouts (equal sizes) would subtract $(5+3)/2=4$, giving $4.0$; synthetic control in levels would compare $108$ with $0.6\cdot95+0.4\cdot123=106.2$, giving $1.8$, because the weighted level in the last pre-period ($0.6\cdot90+0.4\cdot120=102$) did not match the test region's 100.

## Connections

- [[Doubly-Robust Estimands for ATT(g,t)]], [[Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD]] — the doubly robust DiD moment that $\phi$ contains.
- [[SDID Estimator - Unit and Time Weights]], [[SDID vs DiD vs Synthetic Control]] — unit and time weights; DiD-SC puts all time weight on the last pre-period.
- [[Synthetic Control Extensions]] — augmented and other synthetic control variants.
- [[Q - The Common Structure of Doubly-Robust Estimators]] — doubly robust estimators across settings.

## See Also

- [[Sun Xie Zhang 2025 - Estimation, Asymmetric Asymptotics and Bootstrap]] — estimating $\phi$'s nuisances and the resulting variances.
