---
title: "Power Analysis and Sample Size"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/power-analysis
  - type/concept
  - doc/paper
source: "https://pmc.ncbi.nlm.nih.gov/articles/PMC3409926/"
date_ingested: 2026-04-08
folder: "Research Methodology/Experimental Design"
aliases:
  - "Sample size calculation"
  - "Statistical power"
  - "Type II error"
doc_type: paper
source_location: "PMC3409926 (review article)"
depends_on:
  - "[[The Experimental Ideal]]"
  - "[[Garden of Forking Paths]]"
  - "[[Researcher Degrees of Freedom]]"
used_by:
  - "[[Multiple Testing Corrections]]"
  - "[[Survival Analysis]]"
  - "[[Activity Bias in Advertising]]"
  - "[[Pre-Trend Testing and Its Pitfalls]]"
  - "[[The Peeking Problem and Optional Stopping]]"
  - "[[Online Experimentation - Overview]]"
  - "[[CUPED and Regression-Adjusted Variance Reduction]]"
  - "[[Q - Budget Allocation Under Power Laws from Chinchilla to Media Mix]]"
  - "[[The Unfavorable Economics of Ad Experiments - Power and Signal-to-Noise]]"
  - "[[Riley et al 2020 - Sample Size for Prediction Models - Overview]]"
  - "[[Ioannidis 2005 - Six Corollaries and the Proteus Phenomenon]]"
  - "[[Morris et al 2019 - Estimates Data Checks, n_sim Choice and Analysis Remarks]]"
  - "[[Lewis Rao 2015 - Table III Power and Experiment Size Multipliers]]"
  - "[[IntHout 2014 - Simulation Results and Error Rates]]"
  - "[[Wasserman Zhou 2010 - Differential Privacy as a Hypothesis-Testing Constraint]]"
  - "[[Dong Roth Su 2022 - Trade-off Functions and f-DP]]"
  - "[[Dwork 2006 - Calibrating Noise to Sensitivity - Overview]]"
  - "[[Lewis Rao 2015 - Impact-to-SD Ratio Derivation and Calibrated Campaign]]"
  - "[[Lewis Rao 2015 - Unfavorable Economics of Ad Measurement - Overview]]"
  - "[[Ioannidis 2005 - PPV of Research Findings and the 2x2 Framework]]"
  - "[[Ioannidis 2005 - Why Most Published Findings Are False - Overview]]"
  - "[[Riley 2020 - Precision Criteria for Overall Risk, MAPE and Residual SD]]"
  - "[[Type S and Type M Errors]]"
  - "[[Power Analysis and Sample Size - Synthesis]]"
---

# Power Analysis and Sample Size

> [!summary]
> Power analysis determines the minimum sample size needed to detect a meaningful effect. Under-powered studies risk missing real effects (Type II error); over-powered studies waste resources. Power depends on significance level ($\alpha$), desired power ($1-\beta$), and expected effect size.

## Core Concepts

| Term | Definition | Typical Value |
|------|-----------|---------------|
| **Type I error ($\alpha$)** | False positive — rejecting a true null | 0.05 or 0.01 |
| **Type II error ($\beta$)** | False negative — failing to reject a false null | 0.20 |
| **Power ($1-\beta$)** | Probability of detecting a real effect | 0.80 or 0.90 |
| **Effect size** | Magnitude of the difference you want to detect | From prior studies or pilot data |

> [!note] Beyond Type I and Type II
> In under-powered studies the more practically dangerous errors are [[Type S and Type M Errors|Type S (sign) and Type M (magnitude) errors]] — getting the direction of an effect wrong, or dramatically over-estimating its size. These are not controlled by conventional power analysis and are exacerbated when sample sizes are small.

## Key Normal Deviates

| $\alpha$ (two-tailed) | $Z_{\alpha/2}$ | Power | $Z_{1-\beta}$ |
|----------------------|--------------|-------|-------------|
| 0.05 | 1.96 | 80% | 0.84 |
| 0.01 | 2.58 | 90% | 1.28 |

## Sample Size Formulas

### Comparing Two Means (t-test)

$$
N_{\text{per group}} = \frac{2(Z_{\alpha/2} + Z_{1-\beta})^2 \sigma^2}{d^2}
$$

where $\sigma$ is the pooled SD and $d$ is the minimum detectable difference.

### Comparing Two Proportions

$$
N = \frac{(Z_{\alpha/2} + Z_{1-\beta})^2 \cdot \bar{p}(1-\bar{p}) \cdot (1+r)}{r \cdot d^2}
$$

where $\bar{p}$ is the average proportion, $d$ is the difference, and $r = n_1/n_2$.

### Survey / Single Proportion

$$
N = \frac{Z_{\alpha/2}^2 \cdot P(1-P)}{E^2}
$$

where $P$ is expected prevalence and $E$ is margin of error.

### Correlation

$$
N = \left(\frac{Z_{\alpha/2} + Z_{1-\beta}}{0.5 \ln\frac{1+r}{1-r}}\right)^2
$$

## Practical Adjustments

- **Attrition**: adjust $N_1 = N / (1 - q)$ where $q$ is expected dropout rate
- **One-tailed tests**: ~20% fewer subjects
- **Non-randomized designs**: add ~20% more subjects
- **Crossover designs**: ~25% of parallel group requirement
- **Categorical outcomes** require larger samples than continuous for equivalent power

> [!tip]
> Always base effect size estimates on prior literature or pilot data. Overly optimistic effect sizes lead to under-powered studies — one of the key contributors to the [[Garden of Forking Paths|replication crisis]].

## Connection to Bayesian Approaches

In Bayesian analysis, the concept of "power" is less central — instead, one can use **posterior predictive simulation** to assess whether the planned sample provides adequate precision for quantities of interest. See [[Fitting and Validating Computation]] for simulation-based approaches.

## See Also

- [[The Experimental Ideal]] — the experimental framework that power analysis serves
- [[Researcher Degrees of Freedom]] — how underpowered studies amplify forking paths
- [[Activity Bias in Advertising]] — a case where more data doesn't help if identification fails
- [[Multiple Testing Corrections]] — multiple outcomes or interim analyses require both power adjustments and multiplicity corrections
- [[Forking Paths and Bayesian Approaches]] — under-powered studies interact with analytic flexibility to inflate false discovery rates
- [[Fitting and Validating Computation]] — simulation-based calibration as a Bayesian alternative to classical power analysis
- [[Hierarchical Models]] — multilevel designs increase effective power via partial pooling; power analysis for hierarchical models differs from flat designs
- [[Multiple Comparisons - Bayesian Perspective]] — Bayesian approach to false discovery control; connects to the sample-size question of how many tests one can afford to run
- [[Neural Scaling Laws]] — design-stage extrapolation of loss vs scale
- [[CUPED and Regression-Adjusted Variance Reduction]] — pre-period covariates shrink the variance in sample-size formulas by (1 - rho^2)
- [[The Unfavorable Economics of Ad Experiments - Power and Signal-to-Noise]] — power arithmetic when the effect is tiny relative to sales variance
- [[Riley et al 2020 - Sample Size for Prediction Models - Overview]] — sample-size planning for prediction models
- [[Ioannidis 2005 - Six Corollaries and the Proteus Phenomenon]] — low power lowers the probability that significant findings are true
- [[Morris et al 2019 - Estimates Data Checks, n_sim Choice and Analysis Remarks]] — binomial-variance inversion for the number of repetitions
- [[Lewis Rao 2015 - Table III Power and Experiment Size Multipliers]] — inverse-square experiment multiplier
- [[IntHout 2014 - Simulation Results and Error Rates]] — false-positive rates of DL with few studies
- [[Wasserman Zhou 2010 - Differential Privacy as a Hypothesis-Testing Constraint]] — privacy caps the power of any test
- [[Dong Roth Su 2022 - Trade-off Functions and f-DP]] — privacy as a type I/II error trade-off
- [[Power Analysis and Sample Size - Synthesis]] — what the vault's sources jointly say about this idea, and where they differ
