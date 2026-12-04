---
title: "Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview"
tags:
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
  - type/overview
  - doc/paper
source: "[[raw/1908.02922 Chen Au 2019 - Trimmed Match for Paired Geo Experiments.md]]"
source_location: "Whole paper, arXiv:1908.02922v3, 20 PDF pages (Sections 1-9 pp. 1-17, Appendix A pp. 17-18)"
date_ingested: 2026-12-03
folder: "Market Response Models/Geo-Experiment Methodology/Chen Au 2019 - Trimmed Match for Paired Geo Experiments"
doc_type: paper
status: ingested
depends_on:
  - "[[Geo-Experiment Methodology - Overview]]"
  - "[[Randomization Inference - Overview]]"
used_by:
  - "[[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]]"
  - "[[Chen et al 2023 - Supergeo Design - Overview]]"
aliases:
  - "Robust Causal Inference for Incremental Return on Ad Spend with Randomized Paired Geo Experiments"
  - Chen Au 2019
  - Chen and Au 2022
  - Trimmed Match paper
---

# Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview

> [!summary]
> Chen & Au (Google; arXiv 2019, Annals of Applied Statistics 2022) show that in a randomized matched-pair geo experiment, if each geo's "uninfluenced response" $R_g-\theta_gS_g$ is unaffected by any assignment and all geos share one iROAS, the paired residuals $Y_i-\theta^*X_i$ are independent and symmetric about zero, even when ad budgets create interference between geos. They estimate iROAS with **Trimmed Match**: set the trimmed mean of those residuals to zero, which drops the worst-matched pairs, choose the trim rate by minimising a 50% interval's width, and build intervals from a studentized trimmed mean. In simulations and three real tests it is the most robust of the estimators compared.

## Overview

**Research question.** Geo experiments estimate the incremental return on ad spend (iROAS): incremental response divided by incremental spend. They often have few, very heterogeneous geos with heavy-tailed spend and response, and advertisers' budget caps let platforms move spend between geos, so one geo's outcome depends on others' assignments. How can iROAS be estimated reliably without fragile model assumptions?

**Answer.** Three contributions:
1. A framework in which a relaxed SUTVA (Assumption 0) and a constant iROAS (Assumption 1) make inference a one-dimensional location problem, with the same statistic Rosenbaum used for instrumental variables.
2. The robust, distribution-free, interpretable Trimmed Match estimator, a data-driven trim rate, and an $O(n^2\log n)$ algorithm.
3. Simulations and real case studies showing it can be more efficient than the empirical, sign-test and rank-test estimators.

## Main Content

### Headline numbers

| Setting | Result |
|---|---|
| Simulation, log-normal geo sizes, $r=0.5$ ($n=50$, $\theta_0=10$) | RMSE 20.09 (empirical), 224.89 (sign), 111.33 (rank), 114.92 (fixed 10% trim), 1.96 (Trimmed Match, $\hat\lambda$) |
| Simulation, half-Cauchy geo sizes, $r=0.5$ | RMSE 10.26 (empirical) vs 5.20 (Trimmed Match, $\hat\lambda$); empirical power 0 |
| Coverage of nominal 90% intervals, Trimmed Match with $\hat\lambda$ | 86-92% across the nine scenarios |
| Real case A ($\hat\lambda=0.22$) | empirical 2.79 [-1.26, 5.69] vs Trimmed Match 1.00 [0.25, 1.74] (rescaled) |
| Real case B | rank-test interval almost 74% wider than Trimmed Match |
| Symmetry check of residuals | Wilcoxon p-values 0.66, 0.55, 0.85 |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1 (pp. 1-3) | iROAS definitions (1.1)-(1.3), two sources of interference, contributions | [[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]] |
| Sec. 2 (pp. 3-4) | GBR and TBR, their assumptions and weaknesses | [[Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives]] |
| Sec. 3, Table 1 (pp. 4-7) | Lemma 1, Assumption 0, Proposition 1, Assumption 1, paired design, Proposition 2, Eq. (3.3) | [[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]] |
| Sec. 4 (pp. 7-8) | Rosenbaum's statistic, sign and signed-rank estimators, Proposition 3, Eq. (4.1) | [[Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives]] |
| Sec. 5 (pp. 8-10) | Trimmed Match point estimate (5.1)-(5.5), interpretation, studentized interval (5.6)-(5.7) | [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]] |
| Sec. 6 (p. 10) | data-driven trim rate | [[Chen Au 2019 - Trim Rate Selection and Simulation Study]] |
| Sec. 7, Tables 2-3, Fig. 1 (pp. 10-14) | simulation design and results, violation of Assumption 1 | [[Chen Au 2019 - Trim Rate Selection and Simulation Study]] |
| Sec. 8, Table 4, Figs. 2-4 (pp. 14-16) | three real case studies, symmetry check | [[Chen Au 2019 - Case Studies and Discussion]] |
| Sec. 9 (pp. 16-17) | summary and open questions | [[Chen Au 2019 - Case Studies and Discussion]] |
| Appendix A (pp. 17-18) | Lemma 2, Algorithm 1, interval computation, Theorem 1 (existence) | [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]] |
| Acknowledgements, References (pp. 19-20) | bibliography | not captured |

### Relevance to marketing measurement

- **Geo tests with few, lumpy markets.** Most real geo tests have tens of DMAs, with a handful (New York, Los Angeles) dwarfing the rest. The plain ratio of group differences can then be dominated by one pair. Trimmed Match, which the paper says has been used for advertiser studies at Google and released as a Python library, is a design-based fix: pair the geos, randomise within pairs, and let the data decide how many badly matched pairs to drop.
- **No pre-period model.** Unlike TBR, CausalImpact or synthetic control, inference rests on the randomization alone. A structural break between pre-period and test (a promotion, a pandemic) does not invalidate it, whereas it would break TBR's stability assumption ([[TBR Design Sensitivity and the Stationarity Assumption]]).
- **Budget-capped campaigns.** Assumption 0 explicitly allows platforms to reallocate a fixed budget across treated geos, provided one arm's per-geo spend is fixed or zero (ads on/off, go-dark, or pre-specified control spend). This covers most incrementality tests an MMM team would commission.
- **Feeding an MMM.** The output is an overall iROAS with an interval, a ratio-of-averages estimand. When used to calibrate or select an MMM, compute the MMM's iROAS for the same geos, weeks and spend contrast (see [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]] and [[Q - Using Experiment Results as Priors in a Bayesian MMM]]).
- **Heterogeneous iROAS.** The constant-iROAS assumption is untestable, but the estimator degrades gracefully when geo-level iROAS differ, and a signed-rank test of residual symmetry gives a rough check.

## Examples

See [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]] for a worked five-pair example of trimming one badly matched pair, and [[Chen Au 2019 - Case Studies and Discussion]] for the real-data Table 4.

## Connections

- Classical geo methodology in the vault: [[Geo-Experiment Methodology - Overview]], [[Geo-Experiment Design and Power Analysis]] (GBR, the source of the matched-pair design), [[Time-Based Regression Estimator for Geo Experiments]].
- Design-based inference foundations: [[Randomization Inference - Overview]], [[Fisher Randomization Test and the Sharp Null]], [[Potential Outcomes Framework]].
- Interference: [[Interference and Marketplace Experiments]].
- Follow-on design work that compares itself with Trimmed Match: [[Chen et al 2023 - Supergeo Design - Overview]].
- Model-based alternatives for the same geo panel: [[Synthetic Control]], [[SDID for Geo Experiments and Marketing Panels]], [[Q - Comparing Geo-Test Estimators from TBR to Synthetic DiD]].
- Structural MMM estimation from geo tests, which cites Trimmed Match: [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]].

## See Also

- [[User-Level vs Geo-Level Experiments - When to Use Which]] — when a geo test is the right tool in the first place.
- [[Instrumental Variables]] — the IV reading of the paired residual statistic.
