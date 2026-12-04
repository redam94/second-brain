---
title: "Index: Liu et al 2024 - Regression-Based Proximal Causal Inference"
tags:
  - type/index
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
parent: "[[Research/Econometrics/Identification Strategies/Proximal Causal Inference/_Index|Proximal Causal Inference]]"
date_updated: 2026-12-03
concept_count: 5
---

# Liu et al 2024 - Regression-Based Proximal Causal Inference

> [!abstract] Routing Summary
> This folder captures Liu, Park, Li & Tchetgen Tchetgen (arXiv 2402.00335, v3 2024), *Regression-Based Proximal Causal Inference*. It turns proximal causal inference into two ordinary GLM fits: a first-stage regression of the outcome-inducing proxy produces a proximal control variable, and a second-stage regression of the outcome on treatment and that variable gives the effect. It covers the linear case (P2SLS) and the proximal control variable, proximal two-stage Poisson regression for counts, proximal two-stage logistic and polytomous regression for categorical outcomes, the table of procedures for every link combination with covariates, sandwich and bootstrap inference and the `pci2s` package, and the binary simulation and right heart catheterization re-analysis. It builds on [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]. It contains 6 notes plus this index.
> - Need the paper on one page, headline numbers or the marketing reading? → [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]]
> - Need the proxy conditions, Result 1, the P2SLS steps or what breaks when $A$ affects $W$? → [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]]
> - Need count outcomes, the location-shift assumption or Result 2? → [[Liu et al 2024 - Proximal Two-Stage Poisson Regression]]
> - Need binary or polytomous outcomes, non-collapsibility, $\beta_w=\alpha_y$ or Results 3-4? → [[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]]
> - Need the recipe for a mixed pair of outcome and proxy types, covariates, standard errors or the `pci2s` functions? → [[Liu et al 2024 - Link Combinations, Inference and Software]]
> - Need the simulation results or the RHC binary-outcome estimates? → [[Liu et al 2024 - Simulation and RHC Application]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Proximal control variable, linear case | [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]] | theorem | [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]], [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]] | $E[Y\mid A,Z]=\beta_0^*+\beta_aA+(\beta_u/\alpha_u)E[W\mid A,Z]$ |
| Count outcomes | [[Liu et al 2024 - Proximal Two-Stage Poisson Regression]] | theorem | linear note, [[Generalized Linear Models]] | $\log E[Y\mid A,Z]=\beta_0^*+\beta_aA+\beta_u^*\log E[W\mid A,Z]$ |
| Binary and polytomous outcomes | [[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]] | theorem | linear and Poisson notes, [[Generalized Linear Models]] | $\operatorname{logit}\Pr(Y=1\mid A,Z,W)=\beta_0^*+\beta_aA+\beta_u^*\operatorname{logit}\Pr(W=1\mid A,Z,Y=1)+\tilde\beta_wW$ |
| All link pairs and inference | [[Liu et al 2024 - Link Combinations, Inference and Software]] | method | the three theorem notes | $\sqrt N(\hat\beta_a-\beta_a)\to N(0,\sigma_a^2)$, sandwich $V=\mathbb A^{-1}\mathbb B\mathbb A^{-\top}$ |
| Simulation and application | [[Liu et al 2024 - Simulation and RHC Application]] | application | logistic and inference notes, [[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]] | coverage 0.94-0.97; RHC log OR $-0.40$ vs $-0.36$ |

## Notes

- [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] — CONTAINS: research question, answer, contributions, headline-numbers table, section-to-note map, assumptions to keep in view, relevance to marketing measurement (binary and count KPIs, user-level ad effects, geo counts, MMM, inference practice).
- [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]] — CONTAINS: set-up and Figure 1 DAGs, Def. proxy conditions (1)-(3), linear models (4)-(7), Theorem Result 1 (8), Def. proximal control variable, four-step P2SLS (9), covariates, exclusion failure (10)-(11) with a misprint noted, bias-removal example.
- [[Liu et al 2024 - Proximal Two-Stage Poisson Regression]] — CONTAINS: Def. log-linear proximal models (12)-(14) with location shift, multiplicative target, Theorem Result 2 (15), MGF proof (32)-(33), procedure, overdispersion, mixed types, store-visits example.
- [[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]] — CONTAINS: non-collapsibility, odds-ratio factorisation (34), Def. logistic proximal models (16)-(18), $\beta_w=\alpha_y$, Theorem Result 3 (19) and proof sketch, procedure, polytomous models (20)-(22), Theorem Result 4 (23), the $Y=1$ vs $Y=0$ reference level, conversion example.
- [[Liu et al 2024 - Link Combinations, Inference and Software]] — CONTAINS: appendix notation, full Figure 2 table of procedures, Def. rules for building the estimator, covariates, stacked estimating functions (100)-(102), Theorem asymptotic normality with sandwich variance, bootstrap, `pci2s` functions, SAS, mixed-type example.
- [[Liu et al 2024 - Simulation and RHC Application]] — CONTAINS: A.8 data-generating process and parameters, estimators, Table 3 in full, Figure 3 reading, RHC data and variable roles (Table 1), first and second stages, binary and continuous estimates, Sec. 4 limitations, odds-ratio arithmetic example.

## Sources
- [[raw/2402.00335 Liu et al 2024 - Regression-Based Proximal Causal Inference.md]] — arXiv:2402.00335v3 (5 Jun 2024), 54 PDF pages; main text and references read in full, Appendix read in part (A.1-A.3, start of A.4.1, A.8, parts of A.9 and A.10; the raw record lists the pages). Sole source.

## See Also
- [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] — the framework and P2SLS.
- [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]] — proximal inference for panel data and synthetic controls.
- [[Generalized Linear Models]] — the model class used in both stages.
- [[Instrumental Variables]] — the two-stage logic that P2SLS mirrors.
