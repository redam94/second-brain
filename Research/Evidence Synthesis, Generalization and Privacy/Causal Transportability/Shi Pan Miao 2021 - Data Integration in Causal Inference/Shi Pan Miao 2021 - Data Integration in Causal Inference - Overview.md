---
title: "Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/overview
  - doc/paper
source: "[[raw/2110.01106 Shi Pan Miao 2021 - Data Integration in Causal Inference.md]]"
source_location: "Whole paper, arXiv:2110.01106v1, 37 pages: main text pp. 1-20 (Secs. 1-6), Table 1 p. 36, Table 2 p. 37; references pp. 21-28 and 35 read, pp. 29-34 not read"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Shi Pan Miao 2021 - Data Integration in Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Potential Outcomes Framework]]"
  - "[[Degtiar Rose 2023 - Generalizability and Transportability Review - Overview]]"
  - "[[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]]"
used_by:
  - "[[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]]"
aliases:
  - Shi Pan Miao 2021
  - data integration review (Shi, Pan and Miao)
---

# Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview

> [!summary]
> Shi, Pan & Miao (arXiv 2021) review causal inference methods that combine several datasets gathered under different designs from possibly different populations. They organise the field by **what each dataset is missing**. When at least one dataset has every variable, the problems are generalizing or transporting a trial to a target population (outcome regression, IPW and doubly robust AIPW, including when covariates are measured on only a subsample of the target), correcting a confounded observational study with trial or validation data, and borrowing external or historical controls. When no dataset has every variable, the problems are data combination or data fusion: moment-restriction models identified by a shared variable, statistical matching, regression with split covariates, and two-sample IV and Mendelian randomization from summary statistics. Brief sections cover distributed analysis under privacy limits, Bayesian borrowing and causal discovery from several environments. Their closing point: almost every method leans on some exchangeability or homogeneity across sources, so sensitivity analysis to its failure should be routine.

## Overview

**What the paper asks.** Randomized trials are internally valid but small and drawn from narrow eligibility criteria; observational data are large and representative but confounded; some datasets hold only some variables, sometimes because of privacy. How can such sources be combined to identify and estimate a causal effect for a target population, and under what assumptions? The review aims to be more systematic than earlier reviews focused on trial-plus-observational data (Colnet et al. 2020; Degtiar & Rose 2021, see [[Degtiar Rose 2023 - Generalizability and Transportability Review - Overview]]) or on survey data combination (Ridder & Moffitt 2007; Yang & Kim 2020).

**Type of paper.** A review: there are no new theorems, simulations or data analyses. Its own contributions are the organising framework (one selection indicator $S$ for all settings, Assumptions 1-5), Table 1, which lays out outcome-regression, IPW and AIPW identifying formulas for generalizability and transportability under three data-availability scenarios with identifiability footnotes, and Table 2, which lists the missing-data pattern of each setting.

## Main Content

### The organising idea: missing-data patterns (Table 2, p. 37)

| Setting (section) | $S=1$ sample observes | $S=0$ sample observes | Note |
|---|---|---|---|
| Generalize/transport a trial (3.1) | $Y, A, X$ | $X$ only | [[Shi Pan Miao 2021 - Generalizability and Transportability Estimators]] |
| Correct observational bias (3.2) | $Y, A, X_1$, and $U$ in some papers | $Y, A, X_1$; $U$ unobserved | [[Shi Pan Miao 2021 - Bias Correction and External Controls]] |
| External controls (3.3) | $Y, X$ with one arm | $Y, X$ with the other arm | [[Shi Pan Miao 2021 - Bias Correction and External Controls]] |
| General data combination (4.1) | $Y, Z$ | $Z, X$ | [[Shi Pan Miao 2021 - Data Combination Without Complete Data]] |
| Two-sample IV (4.2) | instrument and one of treatment/outcome | instrument and the other | [[Shi Pan Miao 2021 - Two-Sample IV and Mendelian Randomization]] |
| Shared treatment (4.3) | $Y, A$ | $A, X$ | [[Shi Pan Miao 2021 - Data Combination Without Complete Data]] |

### Main messages

1. **The ATE is population-specific.** $\tau$, $\tau_1$ and $\tau_0$ (the effect in the whole target, the study sample and the non-study sample) differ when selection modifies the effect; a trial estimates $\tau_1$. See [[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]].
2. **Three estimator families recur everywhere**: outcome regression (g-formula, standardization), inverse probability weighting by the product of treatment and participation probabilities, and AIPW built from the efficient influence function, which is doubly robust. In a trial the treatment probability is known, so AIPW is consistent if either the participation model or the outcome model is right.
3. **What can be identified depends on what was measured.** If covariates for the target are available only on a subsample whose sampling fraction is unknown, the effect in the combined population $\tau$ is not identifiable, but the effect in the external population $\tau_0$ still is (Table 1).
4. **Without complete data, identification needs a shared variable plus an assumption** (selection exchangeability given the shared variable, a separable moment, or conditional independence of the unshared variables), and doubly robust estimators exist for moment-restriction problems.
5. **Two-sample IV** recovers the IV estimand from two samples; two-sample 2SLS is more efficient than the ratio estimator because it adjusts for differences in instrument distribution; newer methods handle samples with different instrument distributions, invalid or weak instruments.

### Source Map

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1 (pp. 1-2) | motivation, earlier reviews, roadmap | this note |
| Sec. 2 (pp. 3-5) | notation, $\tau,\tau_1,\tau_0$, confounding, selection and collider biases, Assumptions 1-5 | [[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]] |
| Sec. 3 intro, 3.1.1-3.1.3 (pp. 6-10); Table 1 (p. 36) | generalizability vs transportability, scenarios S1, S2.1, S2.2, OR, IPW, AIPW | [[Shi Pan Miao 2021 - Generalizability and Transportability Estimators]] |
| Secs. 3.1.4, 3.2, 3.3 (pp. 10-12) | other doubly robust and sensitivity methods; correcting observational bias; external controls | [[Shi Pan Miao 2021 - Bias Correction and External Controls]] |
| Secs. 4.1, 4.3 (pp. 12-18); Table 2 (p. 37) | moment restrictions with data combination, statistical matching, regression with data fusion, shared treatment, summary-level fusion | [[Shi Pan Miao 2021 - Data Combination Without Complete Data]] |
| Sec. 4.2 (pp. 16-17) | two-sample IV, TS2SLS, Mendelian randomization | [[Shi Pan Miao 2021 - Two-Sample IV and Mendelian Randomization]] |
| Secs. 5-6 (pp. 18-20) | distributed data, Bayesian methods, causal discovery, discussion | [[Shi Pan Miao 2021 - Distributed, Bayesian and Causal Discovery Settings]] |
| References (pp. 21-35) | 134 references | pp. 21-28 and 35 read |
| (not in paper) | reading for MMM, geo tests and ad lift | the section below |

### Relevance to marketing measurement

The paper is written for clinical research, but its settings map closely onto measurement problems.

- **Lift tests and the full customer base.** A holdout or conversion-lift test is a trial on the users or geos that were eligible and reached ($S=1$); the business wants the effect on the whole base or on next quarter's audience. That is generalizability or transportability, and Table 1's estimators apply when covariates are known for the target. When covariates for the target come only from a panel or survey subsample whose sampling rate is unknown, Table 1 says the effect for the external population is still identifiable but the effect for "test plus non-test" is not. See also [[Pearl 2014 - Marketing Application Transporting Geo and Lift Results]] and [[Degtiar 2023 - Marketing Application Transporting Experiment Results]].
- **Calibrating MMM or observational attribution with experiments.** Section 3.2 is the statistical version of "calibrate the model with lift tests": use the small unconfounded source to correct the bias of the large confounded one, either by modelling the bias function or by combining an error-prone and a corrected estimator optimally. The vault's specific methods are [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]], [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]], [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]] and [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]].
- **Synthetic or historical controls for single-arm launches.** A campaign launched everywhere at once has no concurrent control; Section 3.3's external-control methods (outcome regression on historical controls, then standardization) are the clinical analogue of building a counterfactual from earlier periods or other brands.
- **Data that cannot be joined.** Clean-room and privacy-limited settings often leave exposure in one dataset and outcomes in another, linked only by shared attributes. Sections 4.1 and 5.1 describe what can be identified then (shared-variable exchangeability, conditional independence) and how to analyse distributed data with only summary statistics passed to a centre (propensity or prognostic scores, cell counts, distributed regression, meta-analysis).

## Examples

> [!example] Example: generalizing versus transporting a geo test
> (Illustration, not from the paper.) A retailer runs a geo test in 40 of its 200 markets. If the 200 markets are the target and covariates are known for all of them, the goal is $\tau$ (generalizability): weight the 40 test markets by the inverse probability of having been chosen given covariates. If the target is instead a new country where only a market-research sample of covariates exists, the goal is $\tau_0$ (transportability): weight test markets by the inverse odds of selection and the sample's covariate distribution. Table 1 says the second target remains identifiable even if the market-research sample's size relative to the new country is unknown.

## Connections

- Graphical and do-calculus treatments of the same problems: [[Pearl Bareinboim 2014 - External Validity and Transportability - Overview]], [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]].
- Statistical reviews and estimators for trial-to-target inference: [[Degtiar Rose 2023 - Generalizability and Transportability Review - Overview]], [[Dahabreh 2020 - Extending Inferences from a Randomized Trial - Overview]].
- Combining experimental and observational estimates: [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]], [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]], [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]], [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]].
- Doubly robust estimation and influence functions: [[Q - The Common Structure of Doubly-Robust Estimators]], [[DML Estimators for ATE and the Interactive Model]].

## See Also

- [[Potential Outcomes Framework]]
- [[Allcott 2015 - Site Selection Bias in Program Evaluation - Overview]] — empirical evidence that test sites are selected on effect size.
