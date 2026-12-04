---
title: "Index: Yang et al 2025 - Cross-Validated Causal Inference"
tags:
  - type/index
  - source/ingested
  - topic/causal-transportability
parent: "[[../_Index|Causal Transportability]]"
date_updated: 2026-12-03
concept_count: 5
---

# Yang et al 2025 - Cross-Validated Causal Inference

> [!abstract] Routing Summary
> This folder captures Yang, Lin, Athey, Jordan & Imbens (arXiv 2511.00727, 2025, revised 2026), *Cross-Validated Causal Inference: a Modern Method to Combine Experimental and Observational Data*: a weighted empirical-risk estimator that pulls a full outcome model's treatment coefficient toward the experimental estimate while fitting the observational data, with the weight chosen by cross-validation on experimental folds only and no assumptions on the observational data; simulations against pre-test, soft-threshold, error-prone, precision-weighting and pooling rules; the LaLonde / Dehejia-Wahba case study; and finite-sample, robustness and minimax results. It contains 5 notes plus this index.
> - Need the paper on one page, the headline numbers, the section-to-note map or the marketing reading? → [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]]
> - Need the assumptions, the no-covariate, linear and general ERM forms, Eqs. 1-11, the experimental estimators or the closed-form weight? → [[Yang et al 2025 - CVCI Procedure and ERM Formulation]]
> - Need the baselines' formulas, the bias designs, Fig. 3's summaries or the no-covariate and linear sweeps? → [[Yang et al 2025 - Simulation Comparisons]]
> - Need the NSW, PSID and CPS data, Tables 1-5 or the reproduction findings? → [[Yang et al 2025 - LaLonde Case Study]]
> - Need Proposition 6.1, Assumptions (LinATE) and (OBS), Theorem 6.2, Corollary 6.3, Theorem 6.4 or the proof structure? → [[Yang et al 2025 - Finite-Sample and Robustness Guarantees]]
> - Need how the paper positions itself against shrinkage, pooling and error-prone estimators, or its stated extensions? → [[Yang et al 2025 - Related Work and Discussion]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Weighted ERM with CV-chosen weight | [[Yang et al 2025 - CVCI Procedure and ERM Formulation]] | method | overview, [[Potential Outcomes Framework]] | $\min_\theta(1-\lambda)(\beta(\theta)-\hat\tau^{\mathrm{exp}})^2+\lambda L^{\mathrm{obs}}(\theta)$; $\hat\lambda$ by experimental-fold CV |
| Simulation comparisons | [[Yang et al 2025 - Simulation Comparisons]] | note | procedure | MSE -10% to -35% at 0.8 SE bias, x1.2-1.8 at 2 SE; less biased in 93% of cells |
| LaLonde case study | [[Yang et al 2025 - LaLonde Case Study]] | application | procedure | experiment 1794; CVCI 1761 / 1511 / 1282; observational-only -15205 |
| Robustness guarantees | [[Yang et al 2025 - Finite-Sample and Robustness Guarantees]] | theorem | procedure | $O(1/N^{\mathrm{exp}})$ whatever the bias; beats both means if $\lvert\epsilon\rvert\le0.14s$ ($K=5$) |
| Positioning and extensions | [[Yang et al 2025 - Related Work and Discussion]] | concept | simulations, case study, theory | causal CV objective; no bias model, strata or covariate similarity |

## Notes

- [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]] — CONTAINS: research question, CVCI in brief, headline-numbers table, Source Map, relevance to marketing measurement.
- [[Yang et al 2025 - CVCI Procedure and ERM Formulation]] — CONTAINS: Def. experimental assumptions and estimand, observational no-assumption statement, Eqs. 1-3, closed-form weight $w(d)$, Def. weighted ERM (Eqs. 7, 9), linear system Eq. 8, experimental estimators table (Eqs. 5-6), Lemma F.1, Def. weight selection (Eqs. 10-11), implementation details, worked weight example.
- [[Yang et al 2025 - Simulation Comparisons]] — CONTAINS: baseline formulas table, bias designs table, Fig. 3 summaries, Fig. 2 run-level shares, Figs. 4 and 8-9 no-covariate sweeps, Figs. 5 and 10-13 linear sweeps, small-weight example.
- [[Yang et al 2025 - LaLonde Case Study]] — CONTAINS: NSW selection and Table 2, control groups, covariate columns, Table 1A, Table 3 summary, Fig. 1 preview, Sec. 5.2 findings, App. E.2 reproduction findings, Table 1B and Table 5 RMSE decomposition, bias-variance example.
- [[Yang et al 2025 - Finite-Sample and Robustness Guarantees]] — CONTAINS: Prop. 6.1 with proof idea, Def. Assumptions (LinATE) and (OBS), Z-estimation sufficient condition, Eq. 12, Thm. 6.2, Cor. 6.3, proof structure (Lemmas G.1-G.4), Thm. 6.4 with two-point argument, geo-test example.
- [[Yang et al 2025 - Related Work and Discussion]] — CONTAINS: causal vs predictive cross-validation, related-work table, Sec. 8 quotes, AI-use statement, limits, CVCI vs shrinkage example.

## Sources
- [[raw/2511.00727 Yang et al 2025 - Cross-Validated Causal Inference.md]] — arXiv:2511.00727v2 (1 Dec 2026), 61 PDF pages incl. Appendices A-G. Sole source.

## See Also
- [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]] — using an experiment to correct selection in observational data for a long-run outcome the experiment does not observe.
- [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]], [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]] — other experiment-plus-observational combinations.
- [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]], [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]] — experiments as the yardstick for marketing models.
