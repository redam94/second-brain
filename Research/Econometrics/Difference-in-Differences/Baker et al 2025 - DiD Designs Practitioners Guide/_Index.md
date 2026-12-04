---
title: "Index: Baker et al 2025 - DiD Designs Practitioners Guide"
tags:
  - type/index
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
parent: "[[Research/Econometrics/Difference-in-Differences/_Index|Difference-in-Differences]]"
date_updated: 2026-12-03
concept_count: 6
---

# Baker et al 2025 - DiD Designs Practitioners Guide

> [!abstract] Routing Summary
> This folder captures Baker, Callaway, Cunningham, Goodman-Bacon & Sant'Anna (arXiv 2503.13323, v3 Jun 2025), *Difference-in-Differences Designs: A Practitioner's Guide*: DiD organized as $2\times2$ building blocks and "forward engineering" (target parameter, then assumptions, then estimator); population weights as part of the estimand; covariates, conditional parallel trends and why TWFE with covariates misleads; regression adjustment, IPW and doubly robust DiD; $2\times T$ event studies and three lessons about pre-trends; staggered adoption with never-treated, not-yet-treated and all-period parallel trends, aggregation and TWFE's negative weights; an eight-step checklist and appendix extensions; all run on county mortality and the ACA Medicaid expansions. It contains 7 notes plus this index.
> - Need the paper on one page, the headline Medicaid numbers or the marketing reading (geo tests, staggered launches)? → [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]]
> - Need Assumptions NA and PT, the weighted $ATT(2)$, four means vs regression, Tables 2-3 or inference frameworks? → [[Baker et al 2025 - The 2x2 Building Block, Weights and Inference]]
> - Need balance checks, normalized differences, Assumptions CPT and SO, identification (4.2) or why TWFE with covariates fails? → [[Baker et al 2025 - Covariates and Conditional Parallel Trends]]
> - Need the RA, IPW or doubly robust DiD formulas, overlap and trimming, Tables 6-7 or heterogeneity by partitions? → [[Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD]]
> - Need Assumption PT-ES, how to read pre-trends, Rambachan-Roth bounds, uniform bands or static TWFE vs $ATT_{avg}$? → [[Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs]]
> - Need $ATT(g,t)$, never-treated vs not-yet-treated comparisons, aggregation weights or the TWFE negative-weight example? → [[Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE]]
> - Need the eight-step checklist, on/off treatments, continuous doses, triple differences, distributional DiD or repeated cross-sections? → [[Baker et al 2025 - Forward-Engineering Checklist and Extensions]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| $2\times2$ building block | [[Baker et al 2025 - The 2x2 Building Block, Weights and Inference]] | theorem | [[Differences-in-Differences]] | NA + PT give four-means $ATT(2)$; weights change the estimand (0.1 vs $-2.6$) |
| Covariates and CPT | [[Baker et al 2025 - Covariates and Conditional Parallel Trends]] | theorem | 2x2 note, [[Covariate Balance Diagnostics]] | (4.2) compares paths at equal $X$; TWFE with covariates needs homogeneous effects |
| RA, IPW, DR DiD | [[Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD]] | method | covariates note, [[Doubly-Robust Estimands for ATT(g,t)]] | DR consistent if either model is right; weighted estimates $-3.46$, $-3.84$, $-3.76$ |
| Event studies and pre-trends | [[Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs]] | theorem | 2x2 note, [[Event Study Designs and Dynamic Treatment Effects]] | PT-ES untestable; RR robust interval $[-11.1, 5.1]$; $\beta^{OLS}=-2.53$ vs $ATT_{avg}=-0.70$ |
| Staggered adoption and TWFE | [[Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE]] | theorem | event-study note, [[Group-Time Average Treatment Effects]] | three PT assumptions, (5.13) aggregation, $\beta^{twfe}=ATT(2,2)+w_1ATT(1,1)-w_1ATT(1,2)$ |
| Checklist and extensions | [[Baker et al 2025 - Forward-Engineering Checklist and Extensions]] | method | staggered note | eight steps; DDD is not two DiDs; stationarity in repeated cross-sections |

## Notes

- [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]] — CONTAINS: research question, forward-engineering answer, Medicaid setting, headline-numbers table, section-to-note map, place in the literature, relevance to marketing measurement.
- [[Baker et al 2025 - The 2x2 Building Block, Weights and Inference]] — CONTAINS: Def. Assumption NA, Def. weighted $ATT(2)$ (3.2), Def. Assumption PT (3.3), Theorem four-means (3.4)-(3.5), functional-form remark, Table 2, regression equivalence (3.7) and Table 3, inference frameworks, weighting example.
- [[Baker et al 2025 - Covariates and Conditional Parallel Trends]] — CONTAINS: normalized differences and Table 4, covariates vs mechanisms, Def. Assumption CPT (4.1), Def. Assumption SO, Theorem (4.2), TWFE regressions (4.3)-(4.4), bad controls, Caetano-Callaway weighting, Table 5, urban-market example.
- [[Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD]] — CONTAINS: RA estimator (4.5), Theorem IPW (4.6)-(4.7), sample IPW, overlap and trimming, Theorem DR (4.10), Table 7, recommendation, heterogeneity by partitions, geo-launch IPW example.
- [[Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs]] — CONTAINS: Def. PT-ES (5.1), Theorem (5.2), Figure 3 numbers, three lessons about pre-trends, Rambachan-Roth application, unit-specific trends, event-study regression (5.3), uniform bands, Theorem static TWFE (5.4), covariates and Figure 4, geo pre-period example.
- [[Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE]] — CONTAINS: cohorts and Figure 5, Def. $ATT(g,t)$, Def. PT-GT-Nev/NYT/all, Theorem (5.5)-(5.7), choosing comparisons, estimators (5.9)-(5.12), Figure 6, Def. aggregation (5.13)-(5.14), Figures 8-9, CPT-GT-NYT and SO-GT, Theorem TWFE negative weight (5.16)-(5.17), staggered-launch example.
- [[Baker et al 2025 - Forward-Engineering Checklist and Extensions]] — CONTAINS: Def. eight steps, regression remark, Appendix A.1 on/off, A.2 continuous doses, A.3 triple differences, A.4 distributional DiD, A.5 repeated cross-sections and stationarity, regional-test checklist example.

## Sources
- [[raw/2503.13323 Baker et al 2025 - DiD Designs Practitioners Guide.md]] — arXiv:2503.13323v3 (17 Jun 2025), 76 PDF pages; main text read in full, Appendix A read to p. 68, pp. 69-76 (end of A.5 and references) not viewed. Sole source.

## See Also
- [[Difference-in-Differences with Multiple Time Periods - Overview]] — the group-time framework the guide builds on.
- [[Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview]] — continuous-dose DiD by three of the same authors.
- [[Wang et al 2026 - OVB in DiD - Overview]] — omitted-variable sensitivity analysis for conditional parallel trends.
- [[Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview]] — combining DiD with synthetic-control weighting.
