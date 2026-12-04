---
title: "Baker et al 2025 - DiD Designs Practitioners Guide - Overview"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/panel-data
  - type/overview
  - doc/paper
source: "[[raw/2503.13323 Baker et al 2025 - DiD Designs Practitioners Guide.md]]"
source_location: "Whole paper, arXiv:2503.13323v3, main text pp. 1-56 (Secs. 1-6); Appendix A pp. 58-68; see raw record for pages not viewed"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Baker et al 2025 - DiD Designs Practitioners Guide"
doc_type: paper
status: ingested
depends_on:
  - "[[Differences-in-Differences]]"
  - "[[Difference-in-Differences with Multiple Time Periods - Overview]]"
used_by:
  - "[[Baker et al 2025 - The 2x2 Building Block, Weights and Inference]]"
aliases:
  - "Difference-in-Differences Designs: A Practitioner's Guide"
  - Baker Callaway Cunningham Goodman-Bacon Sant'Anna 2025
  - DiD practitioner's guide
  - forward-engineering DiD
---

# Baker et al 2025 - DiD Designs Practitioners Guide - Overview

> [!summary]
> Baker, Callaway, Cunningham, Goodman-Bacon and Sant'Anna write a practitioner's guide built on one idea: every DiD design, however elaborate, is assembled from **2×2 building blocks** (two groups, two periods), and a credible analysis is **forward-engineered**: first define the target parameter, then state the parallel-trends, no-anticipation and overlap assumptions that identify it, and only then derive the estimator, instead of starting from a regression and asking what it estimates. They walk this logic through population weights, covariates (regression adjustment, inverse probability weighting, doubly robust), event studies and pre-trends, and staggered adoption, running everything on county adult mortality and the ACA Medicaid expansions. The punchlines: weighting and covariate choices change the target parameter and the answer; pre-trend tests are weak evidence; TWFE regressions are not recommended for staggered designs; and the paper ends with an eight-step checklist.

## Overview

**Research question.** Two-group, two-period DiD is well understood, but practice becomes ad hoc once researchers add population weights, covariates, many periods or staggered timing. How should one organize these extensions so that each estimate answers a stated causal question under a stated assumption?

**Answer.** Treat every extension as a collection of $2\times2$ comparisons, each of which identifies an $ATT$ under its own parallel-trends assumption, and build the estimator from the target parameter forward. In the paper's terms the end point of the walk-through is a design with five treatment groups, 11 years of data, six covariates, three types of parallel-trends assumption and four estimation techniques, all of it reducible to $2\times2$ pieces.

**Running application.** The ACA let states expand Medicaid to adults with incomes up to 138% of the poverty line; after the 2012 Supreme Court ruling, expansion was a state choice, so states expanded in 2014, 2015, 2016, 2019 or later, or not at all. The outcome is crude adult (ages 20-64) mortality per 100,000 in U.S. counties, 2009-2019, from CDC data, with county adult population in 2013 as the weight. The $2\times2$ compares 978 counties in states expanding in 2014 with 1,222 counties in states that had not expanded by 2019.

## Main Content

### Headline numbers (Medicaid application)

| Design and estimator | Estimate (s.e.) |
|---|---|
| $2\times2$, unweighted, four means or regression (Tables 2-3) | 0.1 (3.7) |
| $2\times2$, weighted by 2013 adult population | $-2.6$ (1.5) |
| TWFE with 2013 covariates, unweighted / weighted (Table 5) | $-2.35$ (4.29) / $-2.56$ (1.78) |
| TWFE with time-varying covariates, unweighted / weighted | $-0.49$ (3.83) / $-1.37$ (1.62) |
| Weighted regression adjustment / IPW / doubly robust (Table 7) | $-3.46$ (2.29) / $-3.84$ (3.22) / $-3.76$ (3.59) |
| $2\times T$ event study, average of post-period $ATT(t)$ (Fig. 3) | $-0.70$ (1.95) |
| Static TWFE $\beta^{OLS}$ on the same $2\times T$ data | $-2.53$ |
| Rambachan-Roth robust interval for $ATT(2014)$, violations up to the largest pre-trend | $[-11.1, 5.1]$ |
| Staggered $G\times T$, doubly robust, no covariates, average over event times 0-5 (Fig. 8) | 0.03 (1.91) |
| Same, with covariates (Fig. 9) | $-2.35$ (4.11), 95% CI $[-10.40, 5.70]$ |

The substantive conclusion is that the data do not show Medicaid expansion reducing adult mortality in the six years after expansion; with covariates the authors are reasonably confident the effect lies between a reduction of 11 and an increase of 6 deaths per 100,000.

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Secs. 1-2 (pp. 1-6) | motivation, forward engineering, Medicaid data, Table 1 | this overview |
| Sec. 3 (pp. 6-15) | potential outcomes, Assumption NA, weighted $ATT$, Assumption PT, four means vs regression, Tables 2-3, inference frameworks | [[Baker et al 2025 - The 2x2 Building Block, Weights and Inference]] |
| Secs. 4.1-4.3 (pp. 15-22) | covariate balance and normalized differences, Assumptions CPT and SO, identification (4.2), TWFE with covariates and its pitfalls, Table 5 | [[Baker et al 2025 - Covariates and Conditional Parallel Trends]] |
| Secs. 4.4-4.5 (pp. 22-30) | regression adjustment (4.5), IPW (4.6)-(4.9), doubly robust (4.10)-(4.11), Tables 6-7, Figure 1, heterogeneity by partitions | [[Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD]] |
| Sec. 5.1 (pp. 30-38) | $2\times T$ event studies, Assumption PT-ES, three lessons about pre-trends, Rambachan-Roth bounds, uniform bands, $\beta^{OLS}$ vs $ATT_{avg}$, covariates | [[Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs]] |
| Secs. 5.2-5.3 (pp. 38-54) | $ATT(g,t)$, Assumptions PT-GT-Nev, PT-GT-NYT, PT-GT-all, estimators (5.9)-(5.12), aggregation (5.13)-(5.14), covariates, why TWFE fails | [[Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE]] |
| Sec. 6 (pp. 54-56), App. A (pp. 58-68) | eight-step checklist; on/off treatments, continuous doses, triple differences, distributional DiD, repeated cross-sections | [[Baker et al 2025 - Forward-Engineering Checklist and Extensions]] |

### Where the guide sits in the literature

- It is written by authors of several of the methods it surveys: group-time ATTs and doubly robust DiD (Callaway and Sant'Anna 2021; Sant'Anna and Zhao 2020), the Goodman-Bacon (2021) decomposition, and the continuous-treatment paper (Callaway, Goodman-Bacon and Sant'Anna).
- It cites Currie, Kleven and Zwiers (2020) for the reach of DiD: almost 25% of NBER empirical working papers and 17% of empirical articles in five leading general-interest journals in 2018 mention it.
- "Forward engineering" follows Mogstad and Torgovitsky (2024): start from the parameter and the assumptions rather than reverse-engineering a meaning for a regression coefficient.
- Topics deliberately left out include fuzzy or instrumented DiD, nonlinear DiD, few clusters, multiple treatments, methods built for parallel-trends violations (for example synthetic DiD and related work) and designs with as-good-as-random timing.

## Relevance to marketing measurement

- **A geo holdout test is a $2\times2$ (or $2\times T$) DiD.** Test markets versus holdout markets, pre versus post: the guide's building block. Its advice transfers directly: write down which $ATT$ you want (the lift in the markets that ran the campaign), which parallel-trends assumption makes holdout markets a valid counterfactual, and estimate that. See [[Geo-Experiment Design and Power Analysis]].
- **Weighting is a choice of estimand, not a variance trick.** Weighting counties by population moved the $2\times2$ from 0.1 to $-2.6$. In a geo test, a DMA-population-weighted lift and an average-market lift answer different questions (lift per person versus lift per market); pick the one that feeds the decision, for example the population-weighted lift if it will be scaled to a national budget in an MMM.
- **Covariate imbalance between test and control markets is a parallel-trends warning.** The normalized-difference balance table and the regression-adjustment, IPW and doubly robust estimators are the natural tools when test markets were not randomized (a regional launch, a retailer's chosen stores). Avoid controlling for post-period variables the campaign could move ("bad controls").
- **Staggered rollouts.** A campaign or product that launches market by market is a staggered design; a TWFE regression with a single "on" dummy can put negative weight on some markets' effects. Estimate market-cohort effects $ATT(g,t)$ against never-launched or not-yet-launched markets and aggregate them. See [[SDID for Geo Experiments and Marketing Panels]] for a geo-panel estimator that also reweights pre-periods.
- **Pre-period fit is weak evidence.** A flat pre-period in a geo test is low-powered evidence for parallel trends; a sensitivity analysis that asks how large a trend violation would overturn the lift (as in [[Honest DiD - Sensitivity to Parallel Trends Violations]]) is more informative before the lift is used as an MMM prior ([[Q - Using Experiment Results as Priors in a Bayesian MMM]]).

## Examples

Each note has a worked example; the main ones are a two-region population-weighting example in [[Baker et al 2025 - The 2x2 Building Block, Weights and Inference]] and a three-market staggered-launch example of negative TWFE weights in [[Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE]].

## Connections

- The multi-period framework the guide builds on: [[Difference-in-Differences with Multiple Time Periods - Overview]], [[Group-Time Average Treatment Effects]], [[Identifying Assumptions for Staggered DiD]], [[Doubly-Robust Estimands for ATT(g,t)]], [[Aggregating Group-Time Effects]], [[Simultaneous Inference via Multiplier Bootstrap]].
- Textbook DiD: [[Differences-in-Differences]], [[Differences-in-Differences - Synthesis]].
- Pre-trends and sensitivity: [[Pre-Trend Testing and Its Pitfalls]], [[Honest DiD - Sensitivity to Parallel Trends Violations]], [[Event Study Designs and Dynamic Treatment Effects]].
- Covariates and propensity scores: [[Covariate Balance Diagnostics]], [[Common Support and Overlap]], [[Propensity Score Matching - Overview]].
- Continuous doses, which the appendix summarizes: [[Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview]].
- Omitted-variable sensitivity for conditional parallel trends: [[Wang et al 2026 - OVB in DiD - Overview]].
- Combining DiD with synthetic-control weights, one of the topics the guide leaves out: [[Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview]], [[SDID vs DiD vs Synthetic Control]].

## See Also

- [[Q - Comparing Geo-Test Estimators from TBR to Synthetic DiD]] — geo-test estimators side by side.
- [[Neyman Orthogonality]] — the property behind doubly robust and "rate double robust" DiD estimators.
