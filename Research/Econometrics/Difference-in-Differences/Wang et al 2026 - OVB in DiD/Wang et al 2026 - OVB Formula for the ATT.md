---
title: "Wang et al 2026 - OVB Formula for the ATT"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/causal-sensitivity
  - type/theorem
  - doc/paper
source: "[[raw/2609.19386 Wang et al 2026 - OVB in DiD.md]]"
source_location: "Sec. 3.2, Theorem 1, pp. 14-16; decomposition example Sec. 2, pp. 9-10"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Wang et al 2026 - OVB in DiD"
doc_type: paper
status: ingested
depends_on:
  - "[[Wang et al 2026 - Long and Short DiD Estimands]]"
  - "[[Cinelli Hazlett 2020 - Partial R2 Parameterization and Bias Formulas]]"
used_by:
  - "[[Wang et al 2026 - Selection Strength via Treatment Odds and Imbalance]]"
  - "[[Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends]]"
  - "[[Wang et al 2026 - DML Inference and Robustness Values for DiD]]"
aliases:
  - OVB formula for DiD
  - alignment trend selection scale decomposition
  - Theorem 1 (Wang et al 2026)
---

# Wang et al 2026 - OVB Formula for the ATT

> [!summary]
> The DiD bias from omitting $U$ is minus a covariance, among control units, between the part of the untreated trend that $U$ explains and the part of the treatment odds that $U$ explains. Writing that covariance as a correlation times two standard deviations gives four factors: **alignment** $\rho_0$, **trend strength** $C_{0\Delta Y}$, **selection strength** $C_{0D}$ and a **scale** $S_0$ that can be estimated from data. The first two are bounded by one, so the analyst can leave them free and still get a finite bound; selection strength is unbounded and must always be restricted. That is why the paper says DiD bias is "mainly governed" by confounding in treatment assignment.

## Overview

The theorem is the DiD counterpart of the partial-$R^2$ OVB formula for regression ([[Cinelli Hazlett 2020 - Partial R2 Parameterization and Bias Formulas]]), and it builds on the general OVB formula of Chernozhukov et al. (2026) for linear functionals of the conditional expectation function. Its distinguishing feature is that every factor is defined **within the untreated group**, the only place where the counterfactual trend is ever observed.

## Main Content

> [!theorem] Theorem: OVB for the ATT in DiD (Wang et al 2026, Theorem 1)
> Under Assumption 1,
> $$
> \theta-\theta_s=-\operatorname{Cov}\Big(g_0-g_{0s},\;\frac{O_{XU}}{O}-\frac{O_X}{O}\,\Big|\,D=0\Big)=-\rho_0\,C_{0\Delta Y}\,C_{0D}\,S_0,
> $$
> where
> $$
> \rho_0:=\operatorname{Cor}\big(g_0-g_{0s},\,O_{XU}-O_X\mid D=0\big),\qquad C^2_{0\Delta Y}:=\eta^2_{\Delta Y\sim U\mid X,D=0},
> $$
> $$
> C^2_{0D}:=\frac{1-R^2_{O_{XU}\sim O_X\mid D=0}}{R^2_{O_{XU}\sim O_X\mid D=0}},\qquad S_0^2:=\sigma^2_{0s}\,\nu^2_{0s},
> $$
> $$
> \sigma^2_{0s}:=\mathbb E\big[\operatorname{Var}(\Delta Y\mid X,D=0)\mid D=0\big],\qquad \nu^2_{0s}:=\mathbb E\big[(O_X/O)^2\mid D=0\big].
> $$
> Here $\eta^2$ is a nonparametric partial $R^2$ and $R^2_{O_{XU}\sim O_X\mid D=0}$ is the (uncentered) share of the long odds' variation among controls explained by the short odds.

^thm-wang-ovb-att

### Reading the four factors

| Factor | Meaning | Range |
|---|---|---|
| Trend $C^2_{0\Delta Y}$ | share of the controls' leftover variation in outcome changes, after $X$, that $U$ explains | $[0,1]$, can be left unrestricted |
| Selection $C^2_{0D}$ | variation in the controls' long treatment odds not explained by $X$, relative to the explained part | $[0,\infty)$, must be restricted |
| Alignment $\rho_0$ | correlation between $U$'s effect on trends and its effect on odds among controls | $[-1,1]$, can be left unrestricted |
| Scale $S_0$ | estimable from data | fixed |

The bias is non-zero only if all three non-identified factors are non-zero: $U$ must move untreated trends, move treatment odds, and do so in a correlated way.

**The scale.** $\sigma^2_{0s}$ is the trend variation among controls left after $X$: the more $X$ explains trends, the less room is left for $U$. $\nu^2_{0s}$ measures how well $X$ separates treated from controls: the stronger the separation, the less identifying variation remains and the more leverage a given $U$ has. The paper notes that $\nu^2_{0s}$ is itself a chi-squared measure of observed-covariate imbalance (see [[Wang et al 2026 - Selection Strength via Treatment Odds and Imbalance]]).

### The same decomposition for observed covariates (Sec. 2)

Treat all observed covariates as the "omitted" variable and the unconditional DiD as the short estimand. In the minimum-wage example (unconditional $-0.0277$, conditional $-0.0366$) the adjustment decomposes exactly:

$$
(-0.0277)-(-0.0366)=0.0089=\underbrace{0.194}_{\text{alignment}}\times\underbrace{0.117}_{\text{trend}}\times\underbrace{2.548}_{\text{selection}}\times\underbrace{0.154}_{\text{scale}}.
$$

The covariates are strongly imbalanced (selection component $2.548^2\approx6.5$, a chi-squared divergence; the paper stresses that this, not the standardized mean difference, is the relevant imbalance measure) but explain only about $0.117^2\approx1.4\%$ of the variation in control-group trends, and their two effects are weakly aligned (0.194). That answers why covariate adjustment barely moved the estimate despite visible imbalance. The authors suggest reporting this decomposition routinely, since each component can be estimated by DML.

## Examples

> [!example] Worked example: why imbalance alone is not bias (illustration, not from the paper)
> In a geo test, treated markets are much larger than holdouts, so a size variable gives a large selection component, say $C_{0D}=2$. If market size explains only 1% of the variation in holdout sales growth ($C_{0\Delta Y}=0.1$) and its link to growth is unrelated to its link to selection ($\rho_0=0.1$), then with scale $S_0=0.05$ the bias from ignoring size is $0.1\times0.1\times2\times0.05=0.001$, a tenth of a point. A small, unglamorous variable that strongly predicts growth and is moderately imbalanced can matter more.

## Connections

- [[Omitted Variables Bias]] — the regression formula this generalizes.
- [[Cinelli Hazlett 2020 - Partial R2 Parameterization and Bias Formulas]] — the regression bias formula in partial-$R^2$ terms that Theorem 1 mirrors.
- [[Covariate Balance Diagnostics]] — balance tables measure observed selection, one input to the decomposition.

## See Also

- [[Wang et al 2026 - Selection Strength via Treatment Odds and Imbalance]] — how to put a number on $C^2_{0D}$.
- [[Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends]] — how to bound the factors.
