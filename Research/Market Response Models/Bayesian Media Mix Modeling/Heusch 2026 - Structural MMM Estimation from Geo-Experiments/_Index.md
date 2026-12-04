---
title: "Index: Heusch 2026 - Structural MMM Estimation from Geo-Experiments"
tags:
  - type/index
  - source/ingested
  - topic/market-response
parent: "[[../_Index|Bayesian Media Mix Modeling]]"
date_updated: 2026-12-03
concept_count: 4
---

# Heusch 2026 - Structural MMM Estimation from Geo-Experiments

> [!abstract] Routing Summary
> This folder captures Heusch (arXiv 2608.21128, 2026), *Structural Estimation of Marketing Mix Model Parameters from Geo-Experiments*: differencing control and treatment outcomes of a geo-test cancels every common factor and leaves an equation in one channel's adstock decay, saturation and effectiveness, which is fitted by Bayesian inference to the full weekly series and pooled across tests by stacking rows. On synthetic data with endogenous budgets it recovers the true ROAS (4.14x against 4.20x) where observational MMMs give 10.66x and 8.45x. It contains 4 notes plus the overview and this index.
> - Need the paper on one page, headline numbers, the section-to-note map or the marketing reading? → [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]]
> - Need the differencing equation, the normalized adstock or logistic saturation formulas, why the observational MMM is not identified, or the DiD/IV/potential-outcomes readings? → [[Heusch 2026 - Differencing Equation and Identification]]
> - Need the wide-format data layout, pooling, country-level scaling, the priors (Table I), the likelihood or the sampler settings? → [[Heusch 2026 - Data Preparation and Bayesian Model]]
> - Need the synthetic retailer, the four PLA tests, Tables II-IV, the $\lambda$-$\beta$ ridge or the prior sensitivity? → [[Heusch 2026 - Synthetic Geo-Test Results]]
> - Need the comparison with Meridian, Robyn and pymc-marketing, the three integration routes or the limitations? → [[Heusch 2026 - Calibration Methods and MMM Integration]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Geo-test differencing equation | [[Heusch 2026 - Differencing Equation and Identification]] | theorem | [[Carryover (Adstock) Functional Forms]], [[Shape (Saturation) Effects]] | $\mu_t$ cancels; no conditional independence needed |
| Structural geo-test likelihood | [[Heusch 2026 - Data Preparation and Bayesian Model]] | method | differencing note | shared $(\alpha,\lambda,\beta)$, $\Delta y_t\sim\mathcal{N}(\mu_t,\sigma)$, pooling by stacking |
| Synthetic recovery and the $\lambda$-$\beta$ ridge | [[Heusch 2026 - Synthetic Geo-Test Results]] | example | model note | ROAS 4.14x [3.77, 4.51] vs true 4.20x; MMM 10.66x |
| Calibration routes and limits | [[Heusch 2026 - Calibration Methods and MMM Integration]] | note | results note | priors, joint likelihood or two-stage; curve known only over tested spend |

## Notes

- [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]] — CONTAINS: research question, answer, headline-numbers table, Source Map, relevance to marketing measurement.
- [[Heusch 2026 - Differencing Equation and Identification]] — CONTAINS: Sec. III geo-test phases and standard ROAS, Def. normalized adstock, Def. logistic saturation, Thm. differencing equation, App. A full MMM and conditional-independence failure, App. A.D econometric lenses, gap-closing worked example.
- [[Heusch 2026 - Data Preparation and Bayesian Model]] — CONTAINS: Sec. IV.A data steps and scaling, Table I priors, Def. structural likelihood, App. B plate notation and computation, prior worked example.
- [[Heusch 2026 - Synthetic Geo-Test Results]] — CONTAINS: Sec. V synthetic retailer and true values, four-test design, Tables II-IV in full, Thm. ridge identification, Figs. 4-6, scale and bias checks.
- [[Heusch 2026 - Calibration Methods and MMM Integration]] — CONTAINS: Sec. II and VI.A literature, Sec. VI.B Meridian/Robyn/pymc-marketing comparison table, Sec. VI.C integration routes, Sec. VI.D limitations, Sec. VII conclusion.

## Sources
- [[raw/2608.21128 Heusch 2026 - Structural MMM Estimation from Geo-Experiments.md]] — arXiv:2608.21128v2 (7 Sep 2026), 12 PDF pages incl. Appendices A-C. Sole source.

## See Also
- [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]] — using geo-holdout results to choose among MMM specifications.
- [[Bayesian Media Mix Modeling - Overview]] — the parent folder's MMM framework.
- [[Geo-Experiment Methodology - Overview]] — where the geo-tests come from.
