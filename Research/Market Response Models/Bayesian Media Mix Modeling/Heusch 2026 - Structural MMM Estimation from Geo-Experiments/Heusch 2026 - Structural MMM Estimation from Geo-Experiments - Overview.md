---
title: "Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview"
tags:
  - source/ingested
  - topic/market-response
  - topic/model-validation
  - type/overview
  - doc/paper
source: "[[raw/2608.21128 Heusch 2026 - Structural MMM Estimation from Geo-Experiments.md]]"
source_location: "Whole paper, arXiv:2608.21128v2, 12 PDF pages (Sec. I-VII pp. 1-9, Appendices A-C pp. 10-12)"
date_ingested: 2026-12-03
folder: "Market Response Models/Bayesian Media Mix Modeling/Heusch 2026 - Structural MMM Estimation from Geo-Experiments"
doc_type: paper
status: ingested
depends_on:
  - "[[Bayesian Media Mix Modeling - Overview]]"
  - "[[Geo-Experiment Methodology - Overview]]"
used_by:
  - "[[Heusch 2026 - Differencing Equation and Identification]]"
aliases:
  - "Structural Estimation of Marketing Mix Model Parameters from Geo-Experiments"
  - Heusch 2026
  - structural MMM estimation from geo-experiment time series
---

# Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview

> [!summary]
> Heusch (arXiv 2026) proposes to estimate one channel's MMM parameters (adstock decay $\alpha$, saturation $\lambda$, effectiveness $\beta$) directly from the weekly time series of geo-experiments instead of reducing each test to a single ROAS number. Because treatment and control regions share everything except the tested channel's spend, the difference of their outcomes cancels baseline demand, other channels, controls and unobserved confounders, leaving an equation in the three parameters and observed spends only. On a synthetic retailer with endogenous budgets, an observational MMM overstates the true ROAS of 4.20x at 10.66x (8.45x even with the true confounders as controls), while two pooled geo-tests give 4.31x and four give 4.14x, with every true parameter inside its 90% interval.

## Overview

**Research question.** Geo-experiments give causal identification by randomization, and firms run them routinely, but "it has not been clear how to best marry geo-experiments and MMMs", especially with several tests of the same channel. Standard practice turns each test into one ROAS point estimate (total incremental revenue over total incremental spend) and uses it to calibrate the MMM, which throws away how the treatment effect builds up and decays: the variation that carries information on adstock and saturation.

**Answer.** Treat treatment and control as "parallel universes" that differ only in the tested channel's spend, difference their outcomes week by week, and fit the MMM's own adstock and saturation transformations to that difference by Bayesian inference. Several tests are pooled by stacking their rows. The paper argues this turns "experiments for measurement" into "experiments for structural estimation."

## Main Content

### Headline numbers (synthetic data, PLA channel)

| Setting | Result |
|---|---|
| True ROAS | 4.20x ($\alpha=0.20$, scaled $\lambda=1.71$, scaled $\beta=0.18$) |
| Observational MMM, realistic controls | 10.66x, 90% CI [6.99, 14.42], excludes truth; $\alpha$ 0.50 |
| Observational MMM, oracle controls (true confounders) | 8.45x, 90% CI [6.97, 9.82], excludes truth |
| Structural, 2 geo-tests | 4.31x, 90% CI [3.87, 4.74] |
| Structural, 4 geo-tests | 4.14x, 90% CI [3.77, 4.51]; $\alpha$ 0.19 [0.09, 0.28] |
| Prior sensitivity (4 tests) | ROAS 4.07x to 4.14x across three prior sets |
| Realistic MMM under other priors | 11.67x: "the endogeneity bias is likelihood-driven, not prior-driven" |

### Source Map

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. I (p. 1) | question, contribution, outline | this note |
| Sec. II (p. 2) | related work: Jin 2017, Dew et al. 2024, Gordon et al. 2019 and 2023, geo estimators, Meridian/Robyn/pymc-marketing calibration | [[Heusch 2026 - Calibration Methods and MMM Integration]] |
| Sec. III, Figs. 1-2 (pp. 2-4); App. A (pp. 10-11) | geo-test phases, normalized geometric adstock, logistic saturation, what each phase reveals, the differencing equation, the identification argument, DiD/IV/potential-outcomes readings | [[Heusch 2026 - Differencing Equation and Identification]] |
| Sec. IV, Table I (pp. 4-5); App. B, Fig. 7 (p. 11) | wide-format data, pooling, scaling, priors, likelihood, plate diagram, sampler settings | [[Heusch 2026 - Data Preparation and Bayesian Model]] |
| Sec. V, Tables II-III, Figs. 4-6 (pp. 5-7); App. C, Table IV (p. 12) | synthetic retailer, four PLA geo-tests, ROAS and parameter recovery, the $\lambda$-$\beta$ ridge, prior sensitivity | [[Heusch 2026 - Synthetic Geo-Test Results]] |
| Sec. VI-VII (pp. 7-9) | link to Gordon et al., comparison with Meridian, Robyn and pymc-marketing, three integration routes, limitations, conclusion | [[Heusch 2026 - Calibration Methods and MMM Integration]] |
| References (p. 9) | 13 works, including the companion dataset paper (arXiv:2608.21130) | not captured |

### Relevance to marketing measurement

- **A geo-test holds more than its ROAS.** The weeks when the treatment goes dark and when spend resumes show how fast the effect fades (adstock), and tests run at different spend levels trace the saturation curve. Using only the aggregate ROAS discards this.
- **Pooling tests is mechanical.** A January test and a June test on the same channel are just more rows of the same equation, so evidence accumulates without ad-hoc weighting.
- **Endogenous budgets break observational MMMs even with perfect controls.** In the synthetic study the oracle MMM, given the true promotion state, price, seasonality, product-quality drift and market sentiment, still roughly doubles the ROAS, because bidding responds to realised performance and the true baseline is multiplicative while controls enter linearly.
- **The curve is known only where tests probed it.** Over the tested spend range (adstocked EUR 43K to 194K a week) the response curve is tight; beyond it the posterior fans out, so a large budget expansion leans on the assumed saturation form.
- **Test design matters.** Short tests (two weeks) may not move adstock enough to pin down decay, and saturation needs tests at different spend levels.
- **The method is for one channel at a time.** Its estimates feed a full MMM as priors, as an extra likelihood term, or by residualizing sales.

## Examples

See [[Heusch 2026 - Differencing Equation and Identification]] for a worked calculation of how fast the treatment-control gap closes under $\alpha=0.2$, and [[Heusch 2026 - Synthetic Geo-Test Results]] for the half-saturation and scaling checks and the bias ratios.

## Connections

- Sister paper on using experiments to *choose* among MMM specifications rather than to *estimate* one: [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]]. Chen & Lim compare candidate MMMs' RoAS with geo-holdout results; Heusch fits the MMM's channel parameters to the geo time series itself.
- MMM building blocks used here: [[Carryover (Adstock) Functional Forms]], [[Shape (Saturation) Effects]], [[Bayesian Media Mix Modeling - Overview]].
- Geo-experiment design and analysis: [[Geo-Experiment Methodology - Overview]], [[Time-Based Regression Estimator for Geo Experiments]], [[Geo-Experiment Design and Power Analysis]].
- Why observational ad measurement fails: [[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]], [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]].
- Combining experimental and observational evidence more generally: [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]].

## See Also

- [[Q - Using Experiment Results as Priors in a Bayesian MMM]] — the prior route that the paper lists as one integration option.
- [[Heusch 2026 - Calibration Methods and MMM Integration]] — limitations and how the estimates enter a full MMM.
