---
title: "Wang et al 2026 - Selection Strength via Treatment Odds and Imbalance"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/causal-sensitivity
  - type/theorem
  - doc/paper
source: "[[raw/2609.19386 Wang et al 2026 - OVB in DiD.md]]"
source_location: "Secs. 3.3-3.4, Lemma 2, Corollaries 1-2, Eqs. (7)-(8), Propositions 1-2, pp. 16-20"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Wang et al 2026 - OVB in DiD"
doc_type: paper
status: ingested
depends_on:
  - "[[Wang et al 2026 - OVB Formula for the ATT]]"
  - "[[Rosenman 2020 - Sensitivity Analysis and Implied Gamma]]"
used_by:
  - "[[Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends]]"
aliases:
  - treatment odds parameterization of selection
  - chi-squared imbalance sensitivity parameter
  - DiD marginal sensitivity model bound
---

# Wang et al 2026 - Selection Strength via Treatment Odds and Imbalance

> [!summary]
> The selection factor $C^2_{0D}$ of the DiD OVB formula can be stated in three equivalent ways: as unexplained variation in the controls' treatment odds (its definition), as the **relative increase in the treated group's average treatment odds** when $U$ is added to $X$, or as the **extra chi-squared imbalance** between treated and controls that $U$ adds. A uniform odds bound of the Tan (2006) marginal sensitivity model type, $\Lambda^{-1}\le O_{XU}/O_X\le\Lambda$, implies the sharp bound $C^2_{0D}\le(\Lambda-1)^2/\Lambda$. Compared with the population-level parameterization of Chernozhukov et al. (2026) and the weighting-based one of Huang and Pimentel (2025), this one gives tighter bounds and does not blow up when $X$ barely predicts treatment.

## Overview

Sensitivity parameters are only useful if analysts can judge them. The paper borrows three familiar languages: explained variance ($R^2$, as in Cohen, Imbens 2003, Oster 2019, Cinelli and Hazlett), odds (as in epidemiology, Ding and VanderWeele 2016) and covariate imbalance (standardized differences and their relatives).

## Main Content

> [!theorem] Theorem: Lemma 2, odds as a likelihood ratio (Wang et al 2026, Lemma 2)
> Under weak overlap,
> (i) $O_{XU}/O=dP_{X,U\mid D=1}/dP_{X,U\mid D=0}$;
> (ii) $\mathbb E[O_{XU}^2\mid X,D=0]=O_X\,\mathbb E[O_{XU}\mid X,D=1]$;
> (iii) $\chi^2\big(P_{X,U\mid D=1}\,\|\,P_{X,U\mid D=0}\big)=\mathbb E[O_{XU}/O\mid D=1]-1$.

^thm-wang-lemma2

> [!theorem] Theorem: Corollary 1, odds and imbalance forms of selection strength (Wang et al 2026, Corollary 1)
> 1. **Odds:**
> $$
> C^2_{0D}=\frac{\mathbb E[O_{XU}\mid D=1]-\mathbb E[O_X\mid D=1]}{\mathbb E[O_X\mid D=1]},\qquad \nu^2_{0s}=\frac{\mathbb E[O_X\mid D=1]}{O}.
> $$
> 2. **Imbalance:**
> $$
> C^2_{0D}=\frac{\chi^2(P_{X,U\mid D=1}\|P_{X,U\mid D=0})-\chi^2(P_{X\mid D=1}\|P_{X\mid D=0})}{\chi^2(P_{X\mid D=1}\|P_{X\mid D=0})+1},\qquad \nu^2_{0s}=\chi^2(P_{X\mid D=1}\|P_{X\mid D=0})+1.
> $$

^thm-wang-corollary1

**Reading the odds form.** $C^2_{0D}$ is the proportional rise in the average treatment odds among the treated once $U$ is accounted for. The paper's example: if $U$ at most doubles that average, $C^2_{0D}\le1$.

**Reading the imbalance form.** $C^2_{0D}$ is the imbalance $U$ adds on top of $X$, scaled by the observed imbalance plus one. The relevant imbalance measure is the chi-squared divergence between the treated and control distributions, not a standardized mean difference. The scale term $\nu^2_{0s}-1$ is the chi-squared imbalance of the observed covariates.

> [!theorem] Theorem: Corollary 2, marginal sensitivity model bound (Wang et al 2026, Corollary 2)
> If $\Lambda^{-1}\le O_{XU}/O_X\le\Lambda$ (Tan 2006), then
> $$
> C^2_{0D}\le\frac{(\Lambda-1)^2}{\Lambda},
> $$
> and the bound is sharp. For example, if $U$ can never double or halve a unit's odds, $C^2_{0D}\le1/2$.

^thm-wang-msm-bound

The paper notes that worst-case odds restrictions like this are sufficient for a bound on $C^2_{0D}$ but not necessary: a restriction on the average odds (the odds form above) is enough.

### Comparison with other parameterizations (Sec. 3.4)

**Chernozhukov et al. (2026).** Their general result for the ATT (Eq. 7) is $\theta-\theta_s=\rho\,C_{\Delta Y}\,C_D\,S$ with $C^2_{\Delta Y}:=\eta^2_{\Delta Y\sim U\mid X,D}$, $C^2_D:=(\mathbb E[O_{XU}]-\mathbb E[O_X])/\mathbb E[O_X]$ and $S^2:=\mathbb E[\operatorname{Var}(\Delta Y\mid X,D)]\,\mathbb E[O_X]/P(D=1)^2$, all over the whole population. That asks for judgments about how $U$ explains trends among the **treated** too, which never enter DiD identification. Proposition 1 shows

$$
\rho^2C^2_{\Delta Y}=\frac{P(D=0)\,\sigma^2_{0s}}{\mathbb E[\operatorname{Var}(\Delta Y\mid X,D)]}\,\rho_0^2C^2_{0\Delta Y}\le\frac{P(D=0)\,\sigma^2_{0s}}{\mathbb E[\operatorname{Var}(\Delta Y\mid X,D)]}<1,
$$

so the population trend and alignment parameters cannot vary freely, and setting both to one gives a looser bound $C_DS$ than the bound $C_{0D}S_0$ of Theorem 1.

**Huang and Pimentel (2025).** Their representation (Eq. 8) is $\theta-\theta_s=-\rho_{w0}C_{w0D}S_{w0}$ with $C^2_{w0D}:=(\mathbb E[O_{XU}]-\mathbb E[O_X])/(\mathbb E[O_X]-O)$. Two differences:

1. If $X$ does not predict treatment, as in a plain $2\times2$ DiD without covariates, $\mathbb E[O_X]-O=0$ and $C_{w0D}$ has a zero denominator; if $X$ predicts treatment weakly, it can be arbitrarily large.
2. Trend and alignment are bundled in $\rho_{w0}$, which they bound by $\bar\rho_{w0}:=\sqrt{1-\operatorname{Cor}^2(O_X,\Delta Y\mid D=0)}$. Proposition 2 shows $\lvert\rho_{w0}\rvert\le\sqrt{\sigma^2_{0s}/\operatorname{Var}(\Delta Y\mid D=0)}\le\bar\rho_{w0}$, with equality only in special cases, so that bound is larger than needed.

Under the marginal sensitivity model all three selection parameters have sharp bounds (with $p=P(D=1)$): $C^2_D\le\frac{\mathbb E[O_X]-p}{\mathbb E[O_X]}\frac{(\Lambda-1)^2}{\Lambda}$, $C^2_{0D}\le\frac{(\Lambda-1)^2}{\Lambda}$ and $C^2_{w0D}\le\frac{\mathbb E[O_X]-p}{\mathbb E[O_X]-O}\frac{(\Lambda-1)^2}{\Lambda}$. Only the bound on $C^2_{0D}$ does not depend on the observed assignment; the bound on $C^2_{w0D}$ diverges as the observed imbalance vanishes.

## Examples

> [!example] Worked example: translating a planner's hunch (illustration, not from the paper)
> A media planner says: "Whatever we didn't measure, it can't have more than made stores 50% more likely to get the display on average." In the odds form that is $C^2_{0D}\le0.5$. A stricter, store-by-store version, "no store's odds of getting the display were changed by more than a factor 1.5 either way", is $\Lambda=1.5$, which caps $C^2_{0D}$ at $0.5^2/1.5\approx0.17$.

## Connections

- [[Rosenman 2020 - Sensitivity Analysis and Implied Gamma]] — an odds-ratio sensitivity parameter of the Rosenbaum type.
- [[Propensity Score and the Balancing Property]], [[Covariate Balance Diagnostics]] — the odds and imbalance being parameterized.
- [[Cinelli Hazlett 2020 - Partial R2 Parameterization and Bias Formulas]] — the $R^2$ language used for the definition.

## See Also

- [[Wang et al 2026 - OVB Formula for the ATT]] — where $C_{0D}$ enters.
- [[Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends]] — calibrating $C^2_{0D}$ to observed covariates.
