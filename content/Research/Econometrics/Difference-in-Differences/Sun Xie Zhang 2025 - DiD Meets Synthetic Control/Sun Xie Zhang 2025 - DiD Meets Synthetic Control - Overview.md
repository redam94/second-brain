---
title: "Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/synthetic-control
  - type/overview
  - doc/paper
source: "[[raw/2503.11375 Sun Xie Zhang 2025 - DiD Meets Synthetic Control.md]]"
source_location: "Whole paper, arXiv:2503.11375v3, main text pp. 1-48 (Secs. 1-8); appendices not viewed"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Sun Xie Zhang 2025 - DiD Meets Synthetic Control"
doc_type: paper
status: ingested
depends_on:
  - "[[Synthetic Control]]"
  - "[[Doubly-Robust Estimands for ATT(g,t)]]"
  - "[[Baker et al 2025 - Covariates and Conditional Parallel Trends]]"
used_by:
  - "[[Sun Xie Zhang 2025 - Parallel Trends and Group-Level Synthetic Control]]"
aliases:
  - "Difference-in-Differences Meets Synthetic Control: Doubly Robust Identification and Estimation"
  - DiD-SC
  - Difference-in-Differences Synthetic Control method
  - Sun Xie Zhang 2025
---

# Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview

> [!summary]
> Sun, Xie and Zhang propose **DiD-SC**, an estimator of the ATT for short micro panels in which individuals belong to groups (households in states) and a whole group is treated. A single moment function identifies the ATT if **either** conditional parallel trends **or** a group-level synthetic control condition holds, and the analyst need not choose in advance. The synthetic control weights may depend on covariates and are identified from many individuals per group, so they need only as many pre-periods as control groups, not a long panel. Estimation uses cross-fitting; the moment is Neyman orthogonal under parallel trends but not under synthetic control, so the asymptotic variances differ, and a multiplier bootstrap covers both cases. Applied to Alaska's 2003 minimum-wage rise, it finds no significant effect on family income; in simulations it stays nearly unbiased where doubly robust DiD, synthetic control or synthetic DiD break down.

## Overview

**Research question.** DiD relies on parallel trends; synthetic control drops that assumption but is built for long panels of aggregate units. Microdata such as the CPS, ACS, PSID or NLS have many individuals per state but few periods. Can one get synthetic-control-style protection against failed parallel trends in that setting, keep DiD's validity when parallel trends does hold, and use individual-level covariates flexibly?

**Answer in five parts.**

1. **Two non-nested assumptions.** Conditional parallel trends between the last pre-period and the treated period, for every control group; or a synthetic control condition: the treated group's conditional mean outcome is a fixed, covariate-dependent weighted average of the control groups' in every period ([[Sun Xie Zhang 2025 - Parallel Trends and Group-Level Synthetic Control]]).
2. **One doubly robust moment.** Apply a "synthetic control contrast" to the DiD forecast error; its mean is the ATT under either assumption (Theorem 1) ([[Sun Xie Zhang 2025 - Doubly Robust DiD-SC Moment]]).
3. **Asymmetric asymptotics.** The same cross-fitted estimator is $\sqrt n$-normal under both, but under parallel trends nuisance errors do not matter to first order, while under synthetic control the estimated weights and propensity ratios add variance terms; a multiplier bootstrap is valid either way ([[Sun Xie Zhang 2025 - Estimation, Asymmetric Asymptotics and Bootstrap]]).
4. **Extensions.** Repeated cross-sections under time invariance, and staggered adoption with a fixed donor pool per cohort ([[Sun Xie Zhang 2025 - Repeated Cross-Sections and Staggered Adoption]]).
5. **Evidence.** Alaska application and calibrated simulations, including comparisons with DRDiD, SC and SDID ([[Sun Xie Zhang 2025 - Alaska Minimum Wage and Simulations]]).

## Main Content

### Headline numbers

| Quantity | Value |
|---|---|
| Alaska application | 1998-2003 CPS, four donor states (Virginia, New Hampshire, Maryland, Utah); minimum wage \$5.65 to \$7.15 in 2003 |
| Subgroup ATTs on equivalized family income (multiples of the poverty line) | from $-1.015$ to $1.200$, all 95% CIs include zero |
| 95% quantile of the donor-matrix condition number $\kappa$ | 13.07 |
| Simulation, $n=4000$, synthetic control only (DGP1) | bias 0.0021, coverage 0.964 |
| Simulation, PT violated at $a=2$, $n=4000$: DRDiD vs DiD-SC coverage | 0.510 vs 0.956 |
| Covariate-dependent weights, $a=1.5$, $n=4000$: bias of SC, SDID, DiD-SC | 0.0223, 0.0235, $-0.0014$ |
| Run time | 0.22 s median per subgroup point estimate; 224.2 s for nine subgroups with 500 bootstrap draws on eight workers |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Sec. 1 (pp. 1-5) | motivation, related literature | this overview |
| Secs. 2.1-2.2 (pp. 5-10) | setup, Assumptions NA, PDS, O, PT, SC, factor-model motivation | [[Sun Xie Zhang 2025 - Parallel Trends and Group-Level Synthetic Control]] |
| Secs. 2.3-2.4 (pp. 10-15) | moment (2)-(3), Theorem 1, two kinds of double robustness, $\phi^\#$, link to SDID and augmented SC | [[Sun Xie Zhang 2025 - Doubly Robust DiD-SC Moment]] |
| Sec. 3 (pp. 15-26) | cross-fitting, Theorems 2-4, $V_{PT}$ vs $V_{pool}$, weight estimation (9)-(12), condition number, multiplier bootstrap | [[Sun Xie Zhang 2025 - Estimation, Asymmetric Asymptotics and Bootstrap]] |
| Secs. 4-5 (pp. 26-35) | repeated cross-sections, Corollaries 5 and 8, Theorems 6-7, staggered design, Corollary 9 | [[Sun Xie Zhang 2025 - Repeated Cross-Sections and Staggered Adoption]] |
| Secs. 6-7 (pp. 35-48) | Alaska data, Table 1, simulations Tables 2-7 | [[Sun Xie Zhang 2025 - Alaska Minimum Wage and Simulations]] |

### Place in the literature (as the paper describes it)

- **Semiparametric DiD** (Heckman et al. 1997; Abadie 2005; Sant'Anna and Zhao 2020; Callaway and Sant'Anna 2021): under parallel trends DiD-SC is a weighted average of doubly robust DiD estimators across control groups and is compatible with DML; the new element is validity when parallel trends fails but the synthetic control structure holds.
- **Synthetic control with microdata**: Robbins et al. (2017) and Chen (2020) use factor models; Gunsilius (2023) and Chen and Feng (2023) match whole distributions; DiD-SC matches means, lets weights depend on covariates and needs only a short panel.
- **Causal panel methods** (matrix completion, synthetic DiD, augmented SC, doubly robust panel methods of Arkhangelsky and Imbens 2022) work with aggregate data and need many control units or many pre-periods. DiD-SC instead lets the number of individuals per group grow, with the number of groups and periods fixed, and handles covariates nonparametrically.

## Relevance to marketing measurement

- **Geo tests with customer-level data.** A brand that launches in one region and holds out a few others often has many customers per region but only a handful of pre-periods. DiD-SC fits that shape: customers are the units, regions are the groups, and the synthetic region weights can vary with customer traits (tenure, basket size).
- **Insurance against a bad holdout choice.** If the holdout regions do trend like the test region, DiD-SC behaves like a doubly robust DiD; if they do not but a weighted mix of them tracks the test region, it still recovers the lift. This is the same worry that drives [[SDID for Geo Experiments and Marketing Panels]], handled with fewer periods.
- **Few donors is fine, many can hurt.** The method needs at least as many pre-periods as donor groups, and the authors deliberately used four donor states because larger pools made weights unstable; check the condition number of the donor-difference matrix before trusting the weights.
- **Inference with few regions.** With four donors, permutation inference for synthetic control can reach $p=0.2$ at best; DiD-SC's bootstrap over individuals gives usable intervals, provided each region has enough customers near each covariate value.

## Connections

- [[Synthetic Control]], [[Synthetic Control Requirements]], [[Synthetic Control Inference and Diagnostics]], [[Abadie 2021 - Overview]] — classical synthetic control and its data requirements.
- [[Synthetic Difference-in-Differences - Overview]], [[SDID Estimator - Unit and Time Weights]], [[SDID vs DiD vs Synthetic Control]] — the aggregate-level hybrid that Sec. 2.4 compares with.
- [[Generalized Synthetic Control Method]] — the factor-model route to synthetic control.
- [[Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD]] — the doubly robust DiD that DiD-SC reduces to under parallel trends.
- [[Wang et al 2026 - OVB in DiD - Overview]] — a sensitivity-analysis answer to the same fragility of parallel trends.

## See Also

- [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]] — choosing treated and control units with synthetic control weights at the design stage.
- [[Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview]] — another extension of the DiD building block, to doses.
