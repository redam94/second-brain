---
title: "Index: Chen Lim 2026 - When Predictive Fit Misleads"
tags:
  - type/index
  - source/ingested
  - topic/market-response
parent: "[[../_Index|Bayesian Media Mix Modeling]]"
date_updated: 2026-12-03
concept_count: 6
---

# Chen Lim 2026 - When Predictive Fit Misleads

> [!abstract] Routing Summary
> This folder captures Chen & Lim (arXiv 2611.06111, 2026), *When Predictive Fit Misleads: Selecting Marketing Mix Models Using Experimental RoAS Benchmarks*: a motivating example where a misspecified MMM wins on out-of-sample $R^2$ by a fifth-decimal margin but recovers RoAS 1.47 times worse, the Hill/Weibull C/S candidate family and its constrained estimator, a RoAS-MAE selection rule against experimental benchmarks, five simulation findings on when fit and RoAS rankings diverge, and an application to two advertisers with geo-holdout experiments. It contains 6 notes plus this index.
> - Need the paper on one page, headline numbers, the section-to-note map or the marketing reading? → [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]]
> - Need the worked fit-vs-RoAS example (Table 1, Table A.2) or the windowed RoAS definition (Eq. 5)? → [[Chen Lim 2026 - Motivating Example Fit vs RoAS]]
> - Need the Hill and Weibull saturation formulas, C- vs S-shape, inflection points or the profiled constrained MLE? → [[Chen Lim 2026 - MMM Specification and Constrained Estimation]]
> - Need RoAS-MAE, Algorithm 1, the six-step workflow, or why median-consensus selection fails? → [[Chen Lim 2026 - RoAS-Focused Evaluation Framework]]
> - Need agreement rates, Table 2, the noisy-benchmark results or Findings 1-5? → [[Chen Lim 2026 - Replicated Simulation Findings]]
> - Need the real-data RoAS tables (Tables 3-4) or the shared-misspecification evidence? → [[Chen Lim 2026 - Geo-Holdout Application Two Advertisers]]
> - Need limitations, next steps or the practitioner highlights? → [[Chen Lim 2026 - Discussion and Practitioner Workflow]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Windowed channel RoAS | [[Chen Lim 2026 - Motivating Example Fit vs RoAS]] | example | [[Shape (Saturation) Effects]] | $R^2$ 0.99480 vs 0.99477, RoAS-MAE 0.614 vs 0.419 |
| Hill and Weibull C/S saturation | [[Chen Lim 2026 - MMM Specification and Constrained Estimation]] | method | [[Carryover (Adstock) Functional Forms]] | concave for $0<O\le1$, sigmoidal for $O>1$; profiled L-BFGS-B |
| RoAS-MAE selection | [[Chen Lim 2026 - RoAS-Focused Evaluation Framework]] | method | specification note | Algorithm 1; report spread without benchmarks |
| Fit vs RoAS agreement | [[Chen Lim 2026 - Replicated Simulation Findings]] | theorem | framework | 75.6% agreement baseline; 35.0% under wrong carryover |
| Geo-holdout calibration | [[Chen Lim 2026 - Geo-Holdout Application Two Advertisers]] | application | [[Geo-Experiment Methodology - Overview]] | RoAS-MAPE 115.2% vs 84.6%; 297.9% vs 58.9% |
| Workflow and limits | [[Chen Lim 2026 - Discussion and Practitioner Workflow]] | note | application | choose by experiments, report spread otherwise |

## Notes

- [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]] — CONTAINS: research question, three contributions, headline-numbers table, Source Map, relevance to marketing measurement.
- [[Chen Lim 2026 - Motivating Example Fit vs RoAS]] — CONTAINS: Sec. 3 DGP (Eq. 1), Def. windowed RoAS (Eq. 5), Table 1 with channel RoAS, Table A.2 generating parameters, MAE worked example.
- [[Chen Lim 2026 - MMM Specification and Constrained Estimation]] — CONTAINS: Sec. 4.1-4.3 sales model (Eq. 6), Def. geometric adstock, Def. Hill/Weibull saturation, inflection points, curvature caveat, App. B likelihood, constraints, bounds, profiling, starts.
- [[Chen Lim 2026 - RoAS-Focused Evaluation Framework]] — CONTAINS: Def. RoAS-MAE (Eq. 10), Algorithm 1, Scenario 2 sensitivity reporting, Sec. 5.4 median-consensus results, six-step workflow, selection example.
- [[Chen Lim 2026 - Replicated Simulation Findings]] — CONTAINS: Sec. 5.1 design, noisy-benchmark model, Table 2 in full, Findings 1-5, App. C diagnostics (Tables C.2-C.4), Sec. 5.3 discussion.
- [[Chen Lim 2026 - Geo-Holdout Application Two Advertisers]] — CONTAINS: Sec. 6 data and estimand alignment, Tables 3 and 4 in full, results, shared misspecification, MAE vs MAPE example.
- [[Chen Lim 2026 - Discussion and Practitioner Workflow]] — CONTAINS: Sec. 2 literature, practitioner highlights, Sec. 7-8 implications and limitations, vault reading for MMM teams.

## Sources
- [[raw/2611.06111 Chen Lim 2026 - When Predictive Fit Misleads.md]] — arXiv:2611.06111v2 (29 Nov 2026), 34 PDF pages incl. Appendices A-C. Sole source.

## See Also
- [[Bayesian Media Mix Modeling - Overview]], [[MMM Model Selection and Application]] — the parent folder's MMM and BIC-selection notes.
- [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]] — industry critique of MMM causal validity.
- [[Geo-Experiment Methodology - Overview]] — where the benchmarks come from.
- [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]] — fitting an MMM channel's parameters directly to geo-test time series.
