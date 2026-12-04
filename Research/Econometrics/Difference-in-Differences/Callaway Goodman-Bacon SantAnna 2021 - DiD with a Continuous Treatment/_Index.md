---
title: "Index: Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment"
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

# Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment

> [!abstract] Routing Summary
> This folder captures Callaway, Goodman-Bacon & Sant'Anna (arXiv 2107.02637, v8 Dec 2025), *Difference-in-Differences with a Continuous Treatment*: level effects $ATT(d|d)$, $ATT(d)$ versus causal responses $ACRT$; why parallel trends identifies the first but comparisons across doses add selection bias; strong parallel trends; four decompositions of the TWFE coefficient; forward-engineered estimators (saturated, parametric, CCK sieve, binarized DiD, dose-weighted aggregates); staggered timing and event studies; and the Medicare PPS reanalysis. It contains 7 notes plus this index.
> - Need the paper on one page, headline numbers or the marketing reading (heavy-up and spend-level geo tests)? → [[Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview]]
> - Need the potential outcomes, $ATT(d|d)$ vs $ATT(d)$, $ACRT$, loc/glob summaries or Assumptions 1-4? → [[Callaway Goodman-Bacon SantAnna 2021 - Continuous DiD Setup and Causal Parameters]]
> - Need Assumption PT, Theorem 3.1, the selection-bias Theorem 3.2 or the no-untreated-units case? → [[Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses]]
> - Need strong parallel trends, Theorem 3.3, Corollary 3.1 or ways to relax SPT? → [[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]]
> - Need what TWFE estimates with a dose, Table 1 weights, Theorem 3.4 or the weighted Wald form (3.1)? → [[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]]
> - Need how to estimate (4.1)-(4.8), the CCK algorithms, staggered Theorem C.1 or event-study aggregations? → [[Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies]]
> - Need the Medicare PPS numbers, Figures 4-10 or the interpretation? → [[Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Dose-specific causal parameters | [[Callaway Goodman-Bacon SantAnna 2021 - Continuous DiD Setup and Causal Parameters]] | definition | [[Group-Time Average Treatment Effects]] | level effect $Y_t(d)-Y_t(0)$ vs causal response $Y_t'(d)$; $ATT^{loc}$, $ACRT^{glob}$ |
| PT and selection bias | [[Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses]] | theorem | setup note | $ATT(d\mid d)=\mathbb E[\Delta Y\mid D=d]-\mathbb E[\Delta Y\mid D=0]$; dose contrasts add $ATT(l\mid h)-ATT(l\mid l)$ |
| Strong parallel trends | [[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]] | theorem | PT note | SPT ⇔ $ATT(d\mid d)=ATT(d)$ given PT; slope of $\mathbb E[\Delta Y\mid D=d]$ is $ACRT(d)$ |
| TWFE decompositions | [[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]] | theorem | PT and SPT notes | four decompositions, weights summing to 0 or with negative mass, untreated-share dependence |
| Estimation | [[Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies]] | method | SPT note, [[Aggregating Group-Time Effects]] | binarized DiD = $ATT^{glob}$; CCK sieve bands; Theorem C.1 long differences |
| Application | [[Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application]] | application | estimators and TWFE notes | $ATT^{loc}$ 0.80 vs TWFE 1.14; $ACRT^{glob}$ $-0.08$ |

## Notes

- [[Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview]] — CONTAINS: research question, four-part answer, headline-numbers table, section-to-note map, related literature (Fricke, de Chaisemartin-D'Haultfoeuille, Yitzhaki), relevance to marketing measurement.
- [[Callaway Goodman-Bacon SantAnna 2021 - Continuous DiD Setup and Causal Parameters]] — CONTAINS: Def. level effect and causal response, Def. $ATT(d|d')$, $ATT(d)$, $ACRT(d|d')$, $ACRT(d)$ (continuous and discrete), Figure 2, Def. $ATT^{loc}$, $ATT^{glob}$, $ACRT^{loc}$, $ACRT^{glob}$, Assumptions 1-4, worked GRP example.
- [[Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses]] — CONTAINS: Def. Assumption PT, Theorem 3.1, Theorem 3.2 (a)-(c), Figure 3 reading, proof idea (A.2)-(A.4), Remark 3.1, worked selection-bias example.
- [[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]] — CONTAINS: Def. Assumption SPT, homogeneity reading, Theorem 3.3 (a)-(d), untestability, Corollary 3.1, Sec. 5.1 relaxations (sign restriction, sub-region SPT (5.1), conditional SPT), randomized-dose example.
- [[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]] — CONTAINS: Eq. (1.1), three common readings, Table 1 weights, Theorem 3.4 (a)-(d), weighted Wald (3.1), Remark 3.2, Sec. 5.3, randomized-dose remark, rescaling and untreated-share examples.
- [[Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies]] — CONTAINS: Eqs. (4.1)-(4.5), App. B Algorithms 1-2 and (B.1)-(B.9), Def. binarized DiD (4.6), (4.7), plug-in $ACRT^{glob}$, orthogonal moment (4.8), Assumptions 1-MP to SPT-MP, Theorem C.1, aggregations, Remark C.1, Sec. 5.4 pre-trends and aggregate parallel trends, three-cell spend example.
- [[Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application]] — CONTAINS: Sec. 2 setting and Figure 1, production model and (6.1), results table (Figs. 4-10), parametric vs nonparametric, why TWFE matches $ATT^{loc}$ and not $ACRT^{glob}$, event studies, policy and economic interpretation.

## Sources
- [[raw/2107.02637 Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment.md]] — arXiv:2107.02637v8 (31 Dec 2025), 43 PDF pages; main text read in full, Appendices B-C read, pp. 34 and 36 not viewed, Supplementary Appendix not available. Sole source.

## See Also
- [[Difference-in-Differences with Multiple Time Periods - Overview]] — the binary staggered framework this paper extends.
- [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]] — practitioner guide by the same authors.
- [[Wang et al 2026 - OVB in DiD - Overview]] — sensitivity analysis for violations of conditional parallel trends.
- [[Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview]] — dose-response bands under unconfoundedness.
