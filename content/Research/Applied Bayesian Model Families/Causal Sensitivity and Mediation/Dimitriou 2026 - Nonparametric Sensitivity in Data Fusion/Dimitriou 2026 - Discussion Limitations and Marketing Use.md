---
title: "Dimitriou 2026 - Discussion Limitations and Marketing Use"
tags:
  - source/ingested
  - topic/causal-sensitivity
  - type/note
  - doc/paper
source: "[[raw/2611.37514 Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion.md]]"
source_location: "Sec. 5, pp. 14-16; marketing reading is the vault's own"
date_ingested: 2026-12-03
folder: "Applied Bayesian Model Families/Causal Sensitivity and Mediation/Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion"
doc_type: paper
status: ingested
depends_on:
  - "[[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]]"
  - "[[Dimitriou 2026 - Bias Identification and Tipping Points]]"
  - "[[Dimitriou 2026 - Simulation and PIONEER 6 Application]]"
used_by: []
aliases:
  - Causal-ICM limitations
---

# Dimitriou 2026 - Discussion Limitations and Marketing Use

> [!summary]
> The authors list six limitations: one scalar $\rho$ shared across covariates and arms; reliance on A6, so the "bias" also absorbs genuine between-study differences; a $\rho$ whose outcome-scale meaning depends on the kernel variance; plug-in hyperparameters; Gaussian continuous outcomes only; and sensitivity placed on outcome regressions rather than treatment assignment. For marketing measurement, Causal-ICM is a principled way to fuse a lift test or geo experiment with a large observational panel, provided the analyst reports the full $\rho$-curve and remembers that the trial's population, not the panel's, is the target.

## Overview

Section 5 summarises the contribution (a joint prior that turns the confounding bias into a quantity with a posterior, with full pooling and trial-only analysis as endpoints) and recommends reporting the whole curve in $\rho$ with any tipping point instead of deciding whether to pool. It then lists the extensions below.

## Main Content

### Limitations and extensions stated by the authors

1. **Scalar $\rho$.** One correlation is shared across covariate values and treatment arms. Allowing $\rho(x)$ or arm-specific correlations would let the degree of borrowing vary across covariate space.
2. **Bias vs transport.** Interpreting the gap between observational and trial regressions as confounding relies on A6. If A6 fails, the gap also absorbs differences between the studies' causal response surfaces, which the model cannot separate from confounding. A transportability component as in Lanners et al. (2025) could separate the two.
3. **Meaning of $\rho$.** The induced prior on the bias gives $\rho$ an outcome-scale interpretation, but that depends on the kernel variance; calibrating $\rho$ against the identified bias $D(x)$ is an alternative.
4. **Plug-in hyperparameters.** Kernel and noise hyperparameters are fixed, so credible bands are conditional on them as well as on $\rho$; a fully Bayesian treatment would propagate their uncertainty.
5. **Outcome type.** Closed forms need continuous outcomes with Gaussian noise; binary and survival outcomes need other likelihoods and posterior approximations.
6. **Treatment-side sensitivity.** The same idea could be placed on treatment assignment: a Bayesian counterpart of Tan's (2006) Marginal Sensitivity Model would replace the bound $\Lambda$ on the odds ratio between propensity scores with and without $U$ by a prior on that ratio; with trial data $\Lambda$ may be partially identified and constrained by data.

### Relevance to marketing measurement (vault reading)

**The use case.** A brand runs a geo holdout or a platform conversion-lift study on one channel: clean but small, often a few dozen geos or one flight. It also has two years of observational data: weekly spend and sales by DMA, or user-level exposure logs. The MMM or attribution model fit on that panel gives a much tighter number, and it rarely matches the test. Causal-ICM gives a defensible middle path:

- **Map the objects.** $\mu_{\mathrm e}$ is the response surface identified by the experiment (outcome given covariates and treatment in the test geos or the randomised users); $\mu_{\mathrm o}$ is the same regression fitted to the observational panel. $\rho$ is "how much do I believe the panel's conditional contrasts are causal". The bias posterior of Proposition 3.6 is a posterior for the attribution bias in each segment.
- **Why the floor matters.** The observational panel is typically orders of magnitude larger than the test. Under plain pooling it swamps the experiment; under Causal-ICM it can remove at most a fraction $\rho^2$ of the test's posterior variance and shift the mean by order $\rho$ times the test's posterior SD ([[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]]).
- **What to report.** The lift (or iROAS) curve against $\rho$, the test-only point at $\rho=0$, and the tipping point $\rho^*$ if any. "The positive lift survives unless you trust the MMM panel more than $\rho=0.86$" is the kind of sentence that lets a stakeholder argue about the right thing.
- **Cautions.** (i) The target is the trial population: geo tests in a few markets need a transport step (limitation 2; see [[Pearl 2014 - Marketing Application Transporting Geo and Lift Results]] and [[Degtiar 2023 - Marketing Application Transporting Experiment Results]]). (ii) Marketing outcomes are time series with carryover and saturation; the paper's i.i.d. Gaussian outcome model would need the GP placed on, for example, the incremental response per geo-period. (iii) The semaglutide subgroup with 3 treated claims patients is a warning about thin treatment arms in the observational data, the usual situation for a newly launched channel.

**Worked example.** PyMC Challenges E134, "A trust dial for observational data": [E134_trust_dial_data_fusion](https://redam94.github.io/pymc-challenges/examples/E134_trust_dial_data_fusion.html).

## Examples

> [!example] Example: A geo test meets an MMM panel
> A geo holdout on paid social gives an iROAS posterior centred at 1.1 with SD 0.4. The MMM panel's observational contrast for the same channel implies 2.5 with SD 0.1. Pooling would report about 2.4. Under Causal-ICM at $\rho=0.5$ the fused SD cannot fall below $0.4\sqrt{0.75}\approx0.35$, and the shift toward 2.5 is of order $0.5\times0.4=0.2$ times a factor that grows with how far the panel sits from the test's prediction; the analyst reports the curve from 1.1 at $\rho=0$ upward, and the $\rho$ at which the lower credible bound crosses 1.0 (break-even). Numbers are illustrative.

## Connections

- [[Rosenman 2020 - Hierarchical Bias Model Sketch for Few Holdouts]] — a hierarchical Bayesian bias model for many campaigns with a few holdouts; Causal-ICM is the response-surface, single-study-pair analogue with a swept trust parameter.
- [[Franks 2019 - Discussion Limits and Bayesian Sketch]] — a Bayesian sensitivity sketch with priors on unidentified selection parameters.
- [[Bareinboim 2016 - Transportability and Data Fusion]] — when combining is licensed at all.

## See Also

- [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]]
- [[Unidentified Parameters - Keeping the Answer on the Question]]
