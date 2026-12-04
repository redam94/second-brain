---
title: "Index: Ringlein et al 2025 - Demystifying Proximal Causal Inference"
tags:
  - type/index
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
parent: "[[Research/Econometrics/Identification Strategies/Proximal Causal Inference/_Index|Proximal Causal Inference]]"
date_updated: 2026-12-03
concept_count: 5
---

# Ringlein et al 2025 - Demystifying Proximal Causal Inference

> [!abstract] Routing Summary
> This folder captures Ringlein, Nguyen, Zandi, Stuart & Parikh (arXiv 2512.24413, v2 2026), *Demystifying Proximal Causal Inference*, a tutorial review of PCI for applied researchers. It covers the base assumptions in plain language, the outcome-bridge and treatment-bridge identification paths side by side, a practical reading of completeness as relative dimensionality and component-wise relevance, a comparison of estimators (parametric estimating equations, two-stage regression, the doubly robust estimator, nonparametric methods, two-stage GLMs, methods for invalid proxies), and guidance on choosing and checking proxies with a conceptual antidepressant example. It builds on [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]. It contains 6 notes plus this index.
> - Need the paper on one page, its main messages or the marketing reading? → [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]]
> - Need latent unconfoundedness, the proxy independence assumptions, U-relevance, disconnected proxies or the IV comparison? → [[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles]]
> - Need the outcome bridge, the treatment bridge or which completeness condition goes with which path? → [[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]]
> - Need to judge whether proxies are rich enough, or a case where completeness fails? → [[Ringlein et al 2025 - Completeness Conditions in Practice]]
> - Need the estimating equations, the two-stage equivalence, the doubly robust formula or nonparametric options? → [[Ringlein et al 2025 - PCI Estimators Compared]]
> - Need help picking $Z$ and $W$, the association checks or the antidepressant example? → [[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Base PCI assumptions | [[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles]] | definition | [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]], [[Potential Outcomes Framework]] | $Y(a)\perp A\mid U,X$; $Z\perp Y\mid U,A,X$; $W\perp(A,Z)\mid U,X$ |
| Two identification paths | [[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]] | theorem | base assumptions note, [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]] | $E[Y(a)]=E[h(W,a,X)]=E[I(A=a)Y\,q(Z,a,X)]$ |
| Completeness in practice | [[Ringlein et al 2025 - Completeness Conditions in Practice]] | concept | identification and base notes | $\dim(Z)<\dim(U)$ breaks completeness: $E[\theta_2U_1-\theta_1U_2\mid Z]=0$ |
| Estimators | [[Ringlein et al 2025 - PCI Estimators Compared]] | method | identification note, [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]], [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]] | $\hat\tau_{dr}=\mathbb P_n[(-1)^{1-A}q(Y-h)+h(W,1,X)-h(W,0,X)]$ |
| Proxy selection | [[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]] | application | base and completeness notes | narrow $U$ breaks independence, broad $U$ breaks completeness |

## Notes

- [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]] — CONTAINS: research question, answer, contributions, headline-points table, section-to-note map, assumptions to keep in view, relevance to marketing measurement (ad-lift without holdouts, proxy counts, MMM demand, geo tests, doubly robust default).
- [[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles]] — CONTAINS: standard estimators under unconfoundedness, Def. base PCI assumptions (Table 1), remarks on defining $U$, U-relevance, disconnected proxies, IV comparison, Def. proxies as non-differential measurements, the assumptions as parameter restrictions.
- [[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]] — CONTAINS: outcome bridge intuition, Theorem outcome-bridge identification, Theorem treatment-bridge identification, Figure 3 side-by-side table, Remarks 7-9, variations, illustrative example.
- [[Ringlein et al 2025 - Completeness Conditions in Practice]] — CONTAINS: the four completeness conditions and their roles, Def. completeness as correlation, Def. practical completeness checks, categorical rank condition and binary look-up table, Remark 10 on the dimension of $U$, two-dimensional normal failure, Remark 16 on weak proxies, ad-intent example.
- [[Ringlein et al 2025 - PCI Estimators Compared]] — CONTAINS: Def. parametric outcome bridge, estimating equations (10), M-estimation and GMM, optimal instrument, Remark 12, two-stage regression (11), Theorem two-stage equivalence, Def. parametric treatment bridge and (13), Theorem proximal doubly robust estimator, choosing forms, nonparametric methods table, two-stage GLMs, invalid proxies, trade-off table, loyalty-email example.
- [[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]] — CONTAINS: proxies from measurement error, negative controls and temporal order, completeness criteria, association-check table, DANCE and other algorithms, antidepressant example and Researcher 1 vs 2 table, Sec. 7 discussion, paid-social proxy audit example.

## Sources
- [[raw/2512.24413 Ringlein et al 2025 - Demystifying Proximal Causal Inference.md]] — arXiv:2512.24413v2 (15 Mar 2026), 33 PDF pages, read in full. Sole source.

## See Also
- [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] — the framework paper.
- [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] — two-stage GLMs, discussed in Sec. 5.1.
- [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]] — PCI for panel data.
- [[Instrumental Variables]] — the comparison the review draws throughout.
