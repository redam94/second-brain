---
title: "Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview"
tags:
  - source/ingested
  - topic/causal-sensitivity
  - type/overview
  - doc/paper
source: "[[raw/2611.37514 Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion.md]]"
source_location: "Whole paper, arXiv:2611.37514v1, pp. 1-28 (main text pp. 1-16, Appendices A-D pp. 20-28)"
date_ingested: 2026-12-03
folder: "Applied Bayesian Model Families/Causal Sensitivity and Mediation/Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion"
doc_type: paper
status: ingested
depends_on:
  - "[[Gaussian Process Regression]]"
  - "[[Potential Outcomes Framework]]"
  - "[[Sensitivity Analysis in Observational Studies]]"
used_by:
  - "[[Dimitriou 2026 - Setup Assumptions and Confounding Bias]]"
  - "[[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]]"
aliases:
  - Causal-ICM sensitivity analysis
  - Dimitriou Fong Tarp Diaz-Ordaz Lehmann 2026
  - Bayesian Nonparametric Sensitivity Analysis for Unmeasured Confounding in Data Fusion
---

# Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview

> [!summary]
> Dimitriou, Fong, Tarp, Diaz-Ordaz & Lehmann (arXiv 2026) put a two-task Gaussian process prior (**Causal-ICM**) on the trial's causal response surface $\mu_{\mathrm e}$ and the observational outcome regression $\mu_{\mathrm o}$; their prior correlation $\rho\in[0,1]$ is the sensitivity parameter, and every value of $\rho$ returns a closed-form posterior for the ATE instead of a bound. With a trial, $\rho=0$ is the trial-only analysis and $\rho=1$ is full pooling; the observational data shift the trial-only posterior mean by at most order $\rho\sqrt{V}$ and can remove at most a fraction $\rho^2$ of its variance, however large the observational study. In a synthetic PIONEER 6 + claims example the trial's conclusion holds for every $\rho$.

## Overview

**Research question.** How should a large observational study that may suffer unmeasured confounding be combined with a small (or differently sized) randomised trial, when the analyst does not know how far to trust it? Existing sensitivity analyses either report a worst-case interval (the Outcome Sensitivity Model, OSM, of Bonvini et al. 2022), place a prior on the violation without updating it with data, or fix the sensitivity parameter and report a posterior per value. Data fusion methods mostly give point estimates.

**Answer.** Model the two regressions jointly with an Intrinsic Coregionalization Model (ICM) whose coregionalisation matrix is the correlation matrix with off-diagonal $\rho$. Then:
1. The posterior mean and variance of the causal surface split into a trial-only term and an observational contribution (Corollary 3.3).
2. The mean shift from the observational data does not grow with $n_{\mathrm o}$ (Proposition 3.4), and the variance can fall by at most a fraction $\rho^2$ (Proposition 3.5).
3. Without a trial, the method is a Bayesian analogue of the OSM: the posterior variance of the causal surface stays at least $(1-\rho^2)k(x_*,x_*)$ as $n_{\mathrm o}\to\infty$ (Corollary 3.2).
4. With a trial, the arm-specific confounding bias $d(x,a)=\mu_{\mathrm o}(x,a)-\mu_{\mathrm e}(x,a)$ is identified and has a closed-form Gaussian posterior (Proposition 3.6).

The recommended report is the whole curve in $\rho$ from $0$ to $1$ with any **tipping point** $\rho^*$ where the credible interval for the ATE first touches zero.

## Main Content

### Headline numbers

| Setting | Tipping point | Note |
|---|---|---|
| Simulation, OSM (row A) | $\delta^*\approx 0.48$ | interval widens around a fixed point estimate |
| Simulation, observational-only Causal-ICM (row B) | $\rho^*\approx 0.96$ | close to full pooling |
| Simulation, data-fusion Causal-ICM (row C) | $\rho^*\approx 0.86$ | posterior mean falls from about 1.0 at $\rho=1$ to about 0.6 at $\rho=0.80$ |
| PIONEER 6 + claims, full sample | none | ATE moves from about $-0.85$ ($\rho=1$) to $-0.73$ ($\rho=0$); band excludes zero for every $\rho$ |

### Source Map

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1 (pp. 1-3) | motivation, Bayesian vs frequentist sensitivity analysis, data-fusion literature, contributions | this note |
| Sec. 2, Fig. 1 (pp. 3-5) | notation, DAGs, Assumptions A1-A7, bias $d(x,a)$ and $D(x)$, ATE and subgroup estimands | [[Dimitriou 2026 - Setup Assumptions and Confounding Bias]] |
| Sec. 3.1 (p. 6) | multi-task GPs, ICM kernel $B\otimes k$ | [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]] |
| Sec. 3.2, Prop. 3.1 (p. 7); App. C.1 (pp. 21-22) | $\rho$-coupled prior, closed-form joint posterior and its proof | [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]] |
| Sec. 3.3, Cor. 3.2 (p. 8); App. C.2 (p. 22) | observational data alone; comparison with the OSM | [[Dimitriou 2026 - Observational-Only Posterior and the OSM]] |
| Sec. 3.4, Cor. 3.3, Props. 3.4-3.5 (pp. 9-10); App. A, C.3-C.4 (pp. 20, 23-25) | data fusion: mean shift and variance reduction, their bounds, integration over a target distribution | [[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]] |
| Sec. 3.5, Prop. 3.6 (pp. 10-11); App. B, C.5 (pp. 20-21, 25-26) | identification and posterior of the confounding bias; tipping-point procedure | [[Dimitriou 2026 - Bias Identification and Tipping Points]] |
| Sec. 4.1, Fig. 2 (pp. 11-13) | simulation: OSM vs observational-only vs data-fusion Causal-ICM | [[Dimitriou 2026 - Simulation and PIONEER 6 Application]] |
| Sec. 4.2, Fig. 3 (pp. 12-15); App. D, Fig. 4 (pp. 27-28) | synthetic PIONEER 6 trial + US claims data, HbA1c subgroups, observational-only analyses | [[Dimitriou 2026 - Simulation and PIONEER 6 Application]] |
| Sec. 5 (pp. 14-16) | discussion, six limitations and extensions | [[Dimitriou 2026 - Discussion Limitations and Marketing Use]] |
| (not in paper) | reading for MMM, geo tests and ad-lift fusion | [[Dimitriou 2026 - Discussion Limitations and Marketing Use]] and the section below |

### Relevance to marketing measurement

The paper's setting is the one a measurement team lives in: a small, clean experiment (a geo holdout, a platform conversion-lift study) next to a large, cheap, confounded record (MMM-style observational spend and sales, attribution logs). The usual choices are to treat the lift test as gospel and ignore the panel, or to pool them as if the panel were randomised. Causal-ICM makes that a dial instead of a switch.

- **A trust dial with a floor.** Proposition 3.5 says that at $\rho=0.5$ at least three quarters of the trial-only variance remains however much observational data is added. That is exactly the protection one wants when an MMM with millions of rows meets a geo test with 40 markets: the MMM can sharpen the answer but cannot overrule the test by sheer volume.
- **Bias becomes a reported quantity.** With the experiment in hand, $d(x,a)$ (the gap between the observational regression and the experimental surface) is identified and gets a posterior (Proposition 3.6). For ad measurement that is a posterior for "how biased is our observational attribution in this segment", a natural input to calibrating the next MMM.
- **Report the curve, not a pooling decision.** The tipping-point table (simulation: $\rho^*\approx 0.86$; semaglutide: none) is the format to copy when presenting a combined lift estimate to stakeholders: show the effect for every degree of trust, and say how much trust is needed before the conclusion flips.
- **Where it does not transfer directly.** The model has one scalar $\rho$ shared across covariates and arms, Gaussian outcomes, and plug-in kernel hyperparameters; marketing panels with adstock, saturation and time series structure would need the GP placed on a different object (for example the incremental response curve), which the paper does not do.

**Worked example.** PyMC Challenges E134, "A trust dial for observational data": [E134_trust_dial_data_fusion](https://redam94.github.io/pymc-challenges/examples/E134_trust_dial_data_fusion.html).

## Examples

See [[Dimitriou 2026 - Simulation and PIONEER 6 Application]] for the simulation design ($n_{\mathrm o}=5000$, $n_{\mathrm e}=50$, true $\tau=0.2$) and the PIONEER 6 tipping-point curves, and [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]] for a scalar worked example of the posterior formulas.

## Connections

- Closest vault sibling: [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]] (Stein shrinkage of stratum estimates toward a confounded study; the shrinkage factor plays the role of $\rho$ but is estimated from the data, not swept).
- Bayesian sensitivity with an unidentified parameter: [[Franks 2019 - Flexible Sensitivity Analysis Without Observable Implications - Overview]], [[Unidentified Parameters - Partial Identification and Bayesian Updating]].
- Frequentist sensitivity summaries the paper contrasts with: [[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]].
- Data fusion and transporting trial results: [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]], [[Dahabreh 2020 - Extending Inferences from a Randomized Trial - Overview]], [[Degtiar Rose 2023 - Generalizability and Transportability Review - Overview]].
- GP machinery: [[Gaussian Process Regression]], [[Research/Bayesian Statistics/Advanced Models/Nonparametric Causal Inference|Bayesian Non-parametric Causal Inference]].

## See Also

- [[Causal Estimands]] — ATE, CATE and subgroup effects as integrals of a response surface.
- [[Imai 2010 - Sensitivity Analysis with Error Correlation Rho]] — another sensitivity analysis indexed by a correlation $\rho$, there between mediator and outcome errors.
