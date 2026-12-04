---
title: "Index: Sun Xie Zhang 2025 - DiD Meets Synthetic Control"
tags:
  - type/index
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/synthetic-control
parent: "[[Research/Econometrics/Difference-in-Differences/_Index|Difference-in-Differences]]"
date_updated: 2026-12-03
concept_count: 5
---

# Sun Xie Zhang 2025 - DiD Meets Synthetic Control

> [!abstract] Routing Summary
> This folder captures Sun, Xie & Zhang (arXiv 2503.11375, v3 Sep 2026), *Difference-in-Differences Meets Synthetic Control: Doubly Robust Identification and Estimation*: the DiD-SC method for short micro panels with group-level treatment; conditional parallel trends versus a group-level synthetic control condition with covariate-dependent weights; one moment (a synthetic control contrast applied to the DiD forecast error) that identifies the ATT under either; asymptotics that differ because the moment is orthogonal only under parallel trends; a multiplier bootstrap valid under both; repeated cross-sections and staggered adoption; the Alaska 2003 minimum wage and calibrated simulations against DRDiD, SC and SDID. It contains 6 notes plus this index.
> - Need the paper on one page, headline numbers or the marketing reading (geo tests with few holdout regions, customer-level data)? → [[Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview]]
> - Need the setup, Assumptions NA, PDS, O, PT or SC, the factor-model motivation or why $\mathcal T\ge N_G$ suffices? → [[Sun Xie Zhang 2025 - Parallel Trends and Group-Level Synthetic Control]]
> - Need the moment $\phi=\Lambda(\mathcal G,X)[\Delta Y-m_\Delta(X)]$, Theorem 1, the two kinds of double robustness or the link to SDID and augmented SC? → [[Sun Xie Zhang 2025 - Doubly Robust DiD-SC Moment]]
> - Need cross-fitting, the weight formula $(M'M)^{-1}M'm_1$, $V_{PT}$ vs $V_{pool}$ vs $V_{SC}$, the condition-number diagnostic or the bootstrap? → [[Sun Xie Zhang 2025 - Estimation, Asymmetric Asymptotics and Bootstrap]]
> - Need repeated cross-sections under time invariance or staggered adoption with a fixed donor pool? → [[Sun Xie Zhang 2025 - Repeated Cross-Sections and Staggered Adoption]]
> - Need Table 1 for Alaska, the simulation tables or the comparisons with DRDiD, SC and SDID? → [[Sun Xie Zhang 2025 - Alaska Minimum Wage and Simulations]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| PT and group-level SC | [[Sun Xie Zhang 2025 - Parallel Trends and Group-Level Synthetic Control]] | definition | overview, [[Synthetic Control Requirements]] | two non-nested assumptions; SC needs only $\mathcal T\ge N_G$ |
| Doubly robust moment | [[Sun Xie Zhang 2025 - Doubly Robust DiD-SC Moment]] | theorem | assumptions note, [[Doubly-Robust Estimands for ATT(g,t)]] | $\mathbb E[\phi]=\theta$ under PT or SC; no-covariate form is SDID with last-period time weight |
| Estimation and inference | [[Sun Xie Zhang 2025 - Estimation, Asymmetric Asymptotics and Bootstrap]] | theorem | moment note, [[Neyman Orthogonality]] | $V_{PT}$ needs product rate only; $V_{SC}=E[\psi_{SC}^2]$ with $o_p(n^{-1/4})$ rates; bootstrap valid under both |
| RCS and staggered | [[Sun Xie Zhang 2025 - Repeated Cross-Sections and Staggered Adoption]] | method | moment and estimation notes, [[Group-Time Average Treatment Effects]] | time invariance; fixed donor pool $\mathcal D_{g,\bar e}$; Corollaries 5, 8, 9 |
| Application and simulations | [[Sun Xie Zhang 2025 - Alaska Minimum Wage and Simulations]] | example | estimation and extensions notes | all nine Alaska CIs include zero; DiD-SC coverage 0.952-0.956 where DRDiD falls to 0.51 |

## Notes

- [[Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview]] — CONTAINS: research question, five-part answer, headline-numbers table, section-to-note map, place in the literature, relevance to marketing measurement.
- [[Sun Xie Zhang 2025 - Parallel Trends and Group-Level Synthetic Control]] — CONTAINS: Def. setup and sampling assumptions, Def. Assumption PT, Def. Assumption SC (1), why each form, short panels, factor-model motivation, other identification routes, example of when each holds.
- [[Sun Xie Zhang 2025 - Doubly Robust DiD-SC Moment]] — CONTAINS: Def. SC contrast and moment (2)-(3), two readings, no-covariate reduction, Theorem 1, two kinds of double robustness, orthogonality conditions, alternative moment $\phi^\#$, Eqs. (4)-(5) and the SDID/ASC link, geo-test example.
- [[Sun Xie Zhang 2025 - Estimation, Asymmetric Asymptotics and Bootstrap]] — CONTAINS: estimator (6), Def. donor-difference matrix and weights (10)-(12), propensity ratios (9), Theorem 2 and $V_{PT}$ vs $V_{pool}$, Theorem 3 and $\psi_{SC}$, local sample size, condition number, Theorem 4 bootstrap, symmetric CI, condition-number example.
- [[Sun Xie Zhang 2025 - Repeated Cross-Sections and Staggered Adoption]] — CONTAINS: Def. Assumption TI, moment $\phi_{rc}$, Corollary 5, Theorems 6-7, Corollary 8, Def. fixed donor pool, PT-stg and SC-stg, Corollary 9, staggered-launch example.
- [[Sun Xie Zhang 2025 - Alaska Minimum Wage and Simulations]] — CONTAINS: Alaska data and donors, time-invariance checks, Table 1, computation time, DGPs, Tables 2-7, permutation floor, small geo-test example.

## Sources
- [[raw/2503.11375 Sun Xie Zhang 2025 - DiD Meets Synthetic Control.md]] — arXiv:2503.11375v3 (28 Sep 2026), 77 PDF pages; main text pp. 1-48 read (intro via the HTML version, pp. 5-49 in the PDF); footnotes 1-4 and pp. 50-77 (rest of references, appendices) not viewed. Sole source.

## See Also
- [[Synthetic Difference-in-Differences - Overview]] — unit and time weights on aggregate panels.
- [[Abadie 2021 - Overview]] — the synthetic control method's feasibility and data requirements.
- [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]] — the DiD guide whose staggered framework Sec. 5 follows.
- [[Wang et al 2026 - OVB in DiD - Overview]] — sensitivity analysis when conditional parallel trends may fail.
- [[Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview]] — DiD with continuous doses.
