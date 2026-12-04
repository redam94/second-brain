---
title: "Chen Lim 2026 - When Predictive Fit Misleads - Overview"
tags:
  - source/ingested
  - topic/market-response
  - topic/model-validation
  - type/overview
  - doc/paper
source: "[[raw/2611.06111 Chen Lim 2026 - When Predictive Fit Misleads.md]]"
source_location: "Whole paper, arXiv:2611.06111v2, 34 PDF pages (main text pp. 1-17, Appendices A-C pp. 21-32)"
date_ingested: 2026-12-03
folder: "Market Response Models/Bayesian Media Mix Modeling/Chen Lim 2026 - When Predictive Fit Misleads"
doc_type: paper
status: ingested
depends_on:
  - "[[Bayesian Media Mix Modeling - Overview]]"
  - "[[ROAS, mROAS, and Optimal Media Mix]]"
used_by:
  - "[[Chen Lim 2026 - Motivating Example Fit vs RoAS]]"
aliases:
  - "When Predictive Fit Misleads: Selecting Marketing Mix Models Using Experimental RoAS Benchmarks"
  - Chen Lim 2026
  - selecting MMMs with experimental RoAS benchmarks
---

# Chen Lim 2026 - When Predictive Fit Misleads - Overview

> [!summary]
> Chen & Lim (Measured Inc.; arXiv 2026) show that choosing among marketing mix model specifications by out-of-sample $R^2$, MAPE or RMSE can pick a model with clearly worse channel RoAS than a near-identically fitting alternative. In simulations with known RoAS the highest-$R^2$ model is also the RoAS-best in 75.6% of datasets when the candidate set contains the true adstock and saturation and noise is low, but in only about half at high noise and about a third under a wrong carryover. Selecting against precise experimental RoAS benchmarks fixes much of this; imprecise ones should not override a clear fit difference. Two advertisers with geo-holdout experiments show the same pattern.

## Overview

**Research question.** An analyst usually has several reasonable MMM specifications that fit sales about equally well but give different channel RoAS. Which one's RoAS can be trusted for budget decisions? Industry tools and recent comparisons judge MMMs mostly on predictive fit or posterior predictive checks, which tell whether a model follows sales, not whether its RoAS is right.

**Answer.** Three contributions:
1. A Monte Carlo study with stress tests (spend collinearity, noise, adstock shape) showing when the ranking by fit and the ranking by RoAS accuracy diverge.
2. A proposal to choose among plausible specifications by distance to experimental RoAS estimates (Algorithm 1), with evidence on when this beats fit-based selection and how precise the experiments must be.
3. Without experiments, a recommendation to report RoAS spread across specifications, and evidence that consensus summaries (closeness to the median RoAS vector) belong in reporting, not in selection.

## Main Content

### Headline numbers

| Setting | Result |
|---|---|
| Motivating example | Weibull C has out-of-sample $R^2$ 0.99480 vs 0.99477 for the true Hill C, but RoAS-MAE 0.614 vs 0.419 (ratio 1.47) |
| Monte Carlo, adstock-included | $R^2$ pick is RoAS-best in 75.6% (70.6-80.0%); when it misses, by a median $R^2$ margin of 0.00006, at 1.15 times the RoAS-MAE |
| Monte Carlo, adstock-omitted | agreement 32.8%; shared bias (mean RoAS-MAE 7.55 vs 0.42) that no selection removes |
| Noise $\sigma=0.2$ | agreement 0.52; 10%-CV benchmark cuts RoAS-MAE by 20% vs $R^2$ |
| Delayed-adstock DGP | agreement 35.0%; benchmarks cut RoAS-MAE by 21%, 15%, 7% at 10%, 25%, 50% CV |
| Baseline design | noisy benchmarks do worse than $R^2$ (1.09, 1.69, 2.93 times) |
| Application, Dataset 1 | $R^2$ pick RoAS-MAPE 115.2% vs 84.6% for the benchmark pick |
| Application, Dataset 2 | $R^2$ pick RoAS-MAPE 297.9% vs 58.9% for the benchmark pick |

### Source Map

| Paper section | Content | Note |
|---|---|---|
| Abstract, Highlights, Sec. 1 (pp. 1-2) | question, three contributions, outline | this note |
| Sec. 2 (pp. 2-3) | related literature, Robyn and Meridian calibration, Ebbes et al. on holdout prediction under endogeneity | [[Chen Lim 2026 - Discussion and Practitioner Workflow]] |
| Sec. 3, Eqs. 1-5, Table 1, Fig. 1 (pp. 3-6); App. A (pp. 21-22) | motivating example, RoAS over an evaluation window | [[Chen Lim 2026 - Motivating Example Fit vs RoAS]] |
| Sec. 4.1-4.3, Eqs. 6-9, Fig. 2 (pp. 6-8); App. B (pp. 23-26) | sales model, geometric adstock, Hill and Weibull C/S saturation, constrained profiled MLE | [[Chen Lim 2026 - MMM Specification and Constrained Estimation]] |
| Sec. 4.4-4.5, Eq. 10, Algorithm 1 (pp. 8-9); Sec. 5.4 (pp. 13-14) | RoAS-MAE selection, no-benchmark sensitivity reporting, six-step workflow, median-consensus diagnostic | [[Chen Lim 2026 - RoAS-Focused Evaluation Framework]] |
| Sec. 5.1-5.3, Table 2 (pp. 10-13); App. C (pp. 27-32) | simulation design, Findings 1-5, estimation diagnostics, cell-level tables | [[Chen Lim 2026 - Replicated Simulation Findings]] |
| Sec. 6, Tables 3-4 (pp. 14-16) | two advertisers with geo-holdout experiments | [[Chen Lim 2026 - Geo-Holdout Application Two Advertisers]] |
| Sec. 7-8 (pp. 16-17) | managerial implications, limitations, next steps | [[Chen Lim 2026 - Discussion and Practitioner Workflow]] |
| References (pp. 18-20) | bibliography | not captured |

### Relevance to marketing measurement

- **Stop treating fit as validation.** A team that picks its MMM by holdout $R^2$ or MAPE (or by a posterior predictive check) has, by this paper's evidence, roughly a one-in-four chance of picking a worse-RoAS specification even in the easy case, and much worse odds when sales are noisy or carryover is misspecified. The misses come with negligible fit differences, so nothing in the fit report flags them.
- **Use lift tests to choose, not only to check.** Geo-holdout or conversion-lift results become the model-selection target: compute each candidate's RoAS for exactly the test's channel, regions and weeks (Eq. 5 over the test window), and rank by distance to the experiments. This is a cheap complement to using experiments as priors in a Bayesian MMM.
- **Respect experimental precision.** A test with a 50% coefficient of variation should not override a clear fit difference; one near 10% is worth using even among near-equal fits. This gives a target precision when planning geo tests that are meant to calibrate an MMM.
- **A large gap for every candidate is a structural signal.** In the application all four candidates overstate one channel by 186% to 418% and zero out another: swapping saturation curves cannot fix a shared carryover or attribution error.
- **When there is no experiment, report the spread** (median, IQR, range across specifications) and say which channel conclusions are stable.

## Examples

See [[Chen Lim 2026 - Motivating Example Fit vs RoAS]] for the fifth-decimal $R^2$ example with full channel tables, and [[Chen Lim 2026 - Geo-Holdout Application Two Advertisers]] for the real-data RoAS tables and a worked MAE-versus-MAPE comparison.

## Connections

- Bayesian MMM foundations the candidates build on: [[Bayesian Media Mix Modeling - Overview]], [[Carryover (Adstock) Functional Forms]], [[Shape (Saturation) Effects]].
- Fit-based MMM selection in the vault: [[MMM Model Selection and Application]] (BIC over adstock and shape forms).
- Industry critique of MMM causal validity: [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]].
- Experiments that supply benchmarks: [[Geo-Experiment Methodology - Overview]], [[Time-Based Regression Estimator for Geo Experiments]].
- Sister paper that fits an MMM channel's adstock, saturation and effectiveness directly to the weekly geo-test series instead of using experiments to choose among specifications: [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]].
- Combining an experiment with an observational model more generally: [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]], [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]].

## See Also

- [[Q - Using Experiment Results as Priors in a Bayesian MMM]] — the prior-calibration route the paper contrasts with selection.
- [[Unidentified Parameters - Keeping the Answer on the Question]] — why predictive criteria should not arbitrate causal decompositions.
