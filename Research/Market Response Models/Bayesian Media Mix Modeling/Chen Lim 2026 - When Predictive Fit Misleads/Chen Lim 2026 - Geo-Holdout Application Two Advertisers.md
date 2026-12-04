---
title: "Chen Lim 2026 - Geo-Holdout Application Two Advertisers"
tags:
  - source/ingested
  - topic/market-response
  - topic/model-validation
  - type/application
  - doc/paper
source: "[[raw/2611.06111 Chen Lim 2026 - When Predictive Fit Misleads.md]]"
source_location: "Sec. 6.1-6.4, Tables 3-4, pp. 14-16"
date_ingested: 2026-12-03
folder: "Market Response Models/Bayesian Media Mix Modeling/Chen Lim 2026 - When Predictive Fit Misleads"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Lim 2026 - RoAS-Focused Evaluation Framework]]"
  - "[[Geo-Experiment Methodology - Overview]]"
used_by:
  - "[[Chen Lim 2026 - Discussion and Practitioner Workflow]]"
aliases:
  - Chen Lim geo-holdout application
---

# Chen Lim 2026 - Geo-Holdout Application Two Advertisers

> [!summary]
> On weekly national data from two advertisers (156 weeks; 10 and 6 paid channels) with 16 and 8 completed geo-holdout experiments, four saturation specifications fit almost equally well (in-sample $R^2$ 0.979-0.986 and 0.752-0.774) but give channel RoAS that differ by up to an order of magnitude. In both datasets the highest-$R^2$ model is not the one closest to the experiments: its RoAS-MAPE is 115.2% against 84.6% (Dataset 1) and 297.9% against 58.9% (Dataset 2). Even the closest specification misses the experiments badly, revealing a misspecification all candidates share.

## Overview

Section 6 runs the framework where the true RoAS is unknown and geo-holdout experiments supply the external check. The data come from the input of a production MMM pipeline, used with permission; client and brand identities are withheld and channels have generic names.

## Main Content

### Data (Sec. 6.1)

- Weekly **national** data, 156 weeks of conversions (the outcome the experiments measure), weekly spend for every paid channel in the production model (10 channels in Dataset 1, 6 in Dataset 2), and that model's non-media controls and event indicators (3 and 5).
- Benchmarks come from completed geo-holdout experiments in which a channel was turned off in test regions for 5 to 12 weeks: 16 experiments on four channels in Dataset 1 and 8 experiments on two channels in Dataset 2. Experiments on the same channel are pooled with inverse-variance weights. Pooled coefficients of variation are 0.11-0.19 (Dataset 1) and 0.05-0.07 (Dataset 2), the precise end of the simulation range.
- RoAS is in incremental conversions per \$1,000 of spend.

### Specifications and estimation (Sec. 6.2)

Model 1 = Hill C, Model 2 = Hill S, Model 3 = Weibull C, Model 4 = Weibull S, sharing geometric adstock, channels and controls, fitted by the constrained MLE of [[Chen Lim 2026 - MMM Specification and Constrained Estimation]] with a single location, nonnegative media coefficients and 20 random starts; each channel's spend is rescaled to a mean of 5,000 and RoAS converted back. Because history is short and the goal is RoAS, not forecasting, the models are estimated on the full sample, so fit is in-sample $R^2$ on the conversions scale.

**Estimand alignment.** For each experiment the model RoAS is computed over that experiment's test weeks (Eq. 5 with the channel set to zero in those weeks only), then pooled across a channel's experiments with the same weights as the experimental estimates.

### Table 3: RoAS by specification and benchmarks

Dataset 1 (156 weeks, 10 channels, 16 experiments):

| Model | Saturation | In-sample $R^2$ | Search 1 | Social | Online video | Display 2 |
|---|---|---|---|---|---|---|
| Model 1 | Hill C | 0.979 | 1.9 | 4.6 | 0.0 | 32.8 |
| Model 2 | Hill S | 0.985 | 1.1 | 0.1 | 0.0 | 59.2 |
| Model 3 | Weibull C | 0.983 | 2.4 | 0.8 | 0.0 | 35.9 |
| Model 4 | Weibull S | **0.986** | 0.5 | 0.1 | 0.0 | 32.9 |
| Benchmark (SE) | | | 2.6 (0.4) | 0.9 (0.1) | 11.8 (1.2) | 11.4 (2.2) |
| Range across models | | | 0.5-2.4 | 0.1-4.6 | 0.0-0.0 | 32.8-59.2 |

Dataset 2 (156 weeks, 6 channels, 8 experiments):

| Model | Saturation | In-sample $R^2$ | Search 2 | Social |
|---|---|---|---|---|
| Model 1 | Hill C | 0.752 | 17.6 | 3.0 |
| Model 2 | Hill S | **0.774** | 0.9 | 34.3 |
| Model 3 | Weibull C | 0.753 | 18.7 | 11.9 |
| Model 4 | Weibull S | 0.770 | 0.1 | 6.7 |
| Benchmark (SE) | | | 8.1 (0.4) | 5.7 (0.4) |
| Range across models | | | 0.1-18.7 | 3.0-34.3 |

### Table 4: agreement with benchmark RoAS

Errors are against the pooled benchmark RoAS of the tested channels with equal channel weights.

| Specification | RoAS-MAPE | RoAS-MAE | RoAS-RMSE | In-sample $R^2$ |
|---|---|---|---|---|
| D1 Model 1 (Hill C) | 180.0% | 9.36 | 12.32 | 0.979 |
| D1 Model 2 (Hill S) | 167.0% | 15.48 | 24.63 | 0.985 |
| D1 Model 3 (Weibull C) | 84.6% | 9.16 | 13.58 | 0.983 |
| D1 Model 4 (Weibull S) | 115.2% | 9.04 | 12.29 | **0.986** |
| D2 Model 1 (Hill C) | 81.8% | 6.07 | 6.98 | 0.752 |
| D2 Model 2 (Hill S) | 297.9% | 17.94 | 20.91 | **0.774** |
| D2 Model 3 (Weibull C) | 120.0% | 8.39 | 8.66 | 0.753 |
| D2 Model 4 (Weibull S) | 58.9% | 4.55 | 5.71 | 0.770 |

| Criterion | Dataset 1 pick | Dataset 2 pick |
|---|---|---|
| Best by $R^2$ | Model 4 (RoAS-MAPE 115.2%) | Model 2 (RoAS-MAPE 297.9%) |
| Best by benchmark RoAS-MAPE | Model 3 (84.6%) | Model 4 (58.9%) |
| Median-consensus selection | Model 3 (84.6%) | Model 4 (58.9%) |

The median-consensus rule picks the specification closest (mean absolute distance, each channel scaled by its mean absolute RoAS across specifications) to the componentwise median RoAS vector; ties go to the lowest model number.

### Results (Sec. 6.4)

- **Fit does not separate the candidates, RoAS does.** Display 2 RoAS ranges from 32.8 to 59.2 in Dataset 1 and Social from 3.0 to 34.3 in Dataset 2.
- **Dataset 1.** Model 4 has the highest $R^2$ (0.986) and a RoAS-MAPE of 115.2%, against 84.6% for Model 3: 1.36 times the benchmark discrepancy. By RoAS-MAE, which weights high-RoAS channels more, the two are close (ratio 0.99).
- **Dataset 2.** Model 2 has the highest $R^2$ (0.774) and a RoAS-MAPE of 297.9%, 5.06 times that of Model 4 (58.9%), whose $R^2$ is almost the same (0.770); the RoAS-MAE ratio is 3.95.
- **Median heuristic.** It picks the experiment-closest model in Dataset 1 under both midpoint and upper median and in Dataset 2 under the midpoint median, but dropping one of the three non-selected candidates changes its choice in 1 case in each dataset.
- **Shared misspecification.** Even the benchmark-closest specification misses the experiments by a RoAS-MAPE of 84.6% and 58.9%. In Dataset 1 every candidate gives Online video zero RoAS, and all four overstate Display 2 RoAS by 186% to 418%: the pattern of Finding 2 ([[Chen Lim 2026 - Replicated Simulation Findings]]), plausibly in how conversions are split among channels whose spend moves together. No choice among saturation forms fixes it; the comparison with the experiments is what reveals it.
- **Weak curvature information.** Shape parameters lie at a bound in 8 to 13 of the 30 in Dataset 1 and in 1 to 10 of the 18 in Dataset 2, depending on the candidate, so sales data alone pin down curvature only loosely.

In both datasets, calibrating against the experiments changes which specification would be used for budget decisions.

## Examples

> [!example] Example: Why MAPE and MAE disagree in Dataset 1
> Model 4 vs Model 3 on the four tested channels (benchmarks 2.6, 0.9, 11.8, 11.4). Absolute errors, Model 4: $2.1, 0.8, 11.8, 21.5$; Model 3: $0.2, 0.1, 11.8, 24.5$. MAE: Model 4 $\approx 9.05$, Model 3 $\approx 9.15$, nearly equal, because Display 2 and Online video dominate. Percentage errors, Model 4: $81\%, 89\%, 100\%, 189\%$, mean $\approx115\%$; Model 3: $8\%, 11\%, 100\%, 215\%$, mean $\approx84\%$. MAPE rewards Model 3 for getting the two small-RoAS channels nearly right. Which loss to use is a decision about which channels matter, which is why the paper leaves room for precision- or business-value-weighted losses.

## Connections

- Geo-holdout experiments as the benchmark source: [[Geo-Experiment Methodology - Overview]], [[Time-Based Regression Estimator for Geo Experiments]], [[Geo-Experiment Design and Power Analysis]].
- Collinear channels splitting credit: [[Chan Perry 2017 - MMM Data Limitations (156 Rows, Correlated Channels, Narrow Spend Range)]].
- Extending experiment results across markets and periods before using them as benchmarks: [[Pearl 2014 - Marketing Application Transporting Geo and Lift Results]].

## See Also

- [[Chen Lim 2026 - Discussion and Practitioner Workflow]] — what the paper recommends after this result.
