---
title: "Index: Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning"
tags:
  - type/index
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
parent: "[[Research/Econometrics/Identification Strategies/Proximal Causal Inference/_Index|Proximal Causal Inference]]"
date_updated: 2026-12-03
concept_count: 5
---

# Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning

> [!abstract] Routing Summary
> This folder captures Tchetgen Tchetgen, Ying, Cui, Shi & Miao (arXiv 2009.10982, v1 2020), *An Introduction to Proximal Causal Learning*: the foundational statement of proximal causal inference. It holds the core definitions the other papers in [[Research/Econometrics/Identification Strategies/Proximal Causal Inference/_Index|Proximal Causal Inference]] build on: treatment-inducing and outcome-inducing confounding proxies, the outcome confounding bridge function, the completeness conditions and the proximal g-formula; their time-varying extension; proximal g-computation, proximal two-stage least squares and proximal recursive least squares; and two medical applications. It contains 6 notes plus this index.
> - Need the paper on one page, headline numbers or the marketing reading? → [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]
> - Need what $Z$ and $W$ are, assumptions (7)-(11), the negative control connection, Table A.1 or the linear toy model? → [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]
> - Need the bridge equation (12), completeness (13)-(16), the proximal g-formula (15) or the binary closed form (17)? → [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]
> - Need time-varying treatments, the nested bridges (23)-(24) or Result 1? → [[Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments]]
> - Need to estimate: proximal g-computation, P2SLS with IV software, recursive least squares, robustness, binary outcomes? → [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]
> - Need the RHC (SUPPORT) and methotrexate results or the proxy allocation rule? → [[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Proxy types and conditions | [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]] | definition | [[Potential Outcomes Framework]], [[Conditional Independence Assumption]] | $Y\perp\!\!\!\perp Z\mid A,U,X$; $W\perp\!\!\!\perp(A,Z)\mid U,X$ |
| Bridge and proximal g-formula | [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]] | theorem | proxy-types note | $E(Y\mid a,z,x)=\sum_wh f(w\mid a,x,z)\Rightarrow\beta(a)=\sum_{w,x}h f(w,x)$ |
| Longitudinal identification | [[Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments]] | theorem | bridge note, [[Time-Varying Treatments and G-computation]] | $\beta(\bar a)=E\{h_0(W(0),\bar a,X(0))\}$ |
| Estimation | [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]] | method | bridge and longitudinal notes, [[Instrumental Variables]] | regress $Y$ on $A,X,\widehat W$ with $\widehat W$ from $W\sim(1,Z,A,X)$ |
| Applications | [[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]] | application | estimation note | RHC -1.80 vs OLS -1.25; MTX -0.37 vs IPW -0.23 |

## Notes

- [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] — CONTAINS: research question, contributions, headline-numbers table, section-to-note map, Sec. 7 discussion and announced doubly robust work, relevance to marketing measurement.
- [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]] — CONTAINS: consistency, NUC, positivity and g-formula (3)-(6), Figure 1, Def. proxy types with (10)-(11), assumptions (7)-(9), Remarks 1-3 (negative controls, invalid IVs, testability), Table A.1, Def. proximal control variable from the linear model (1)-(2), HIV examples, worked substitution example.
- [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]] — CONTAINS: Def. bridge equation (12), Def. completeness (13), (14), (16), Theorem proximal g-formula (15), non-uniqueness, binary closed form (17) with sign check, ill-posedness, linear bridge, reduction to the g-formula, Remark 4, worked binary example.
- [[Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments]] — CONTAINS: longitudinal consistency, SRA (18), positivity, longitudinal g-formula, proxy conditions (19)-(20), completeness (21)-(22), Def. nested bridges (23)-(24), Theorem Result 1, general-$J$ result and proof idea, two-step recipe.
- [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]] — CONTAINS: proximal g-computation (25), Def. P2SLS (26)-(27) and the IV-software recipe, Remark 5 test for confounding, parametric longitudinal g-computation, proximal recursive least squares (28)-(31) and its $J$-period form, Theorem robustness to proxy-model misspecification (32)-(33), RGMM, binary-outcome closed forms, `ivreg` example.
- [[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]] — CONTAINS: SUPPORT data, Def. proxy allocation algorithm, Table A.2 in full, methotrexate cohort and covariates, IPW comparison, proximal estimates and bridge coefficients, Table A.3, worked comparison.

## Sources
- [[raw/2009.10982 Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning.md]] — arXiv:2009.10982v1 (23 Sep 2020), 26 PDF pages, read in full. Sole source.

## See Also
- [[Instrumental Variables]] — the 2SLS machinery that P2SLS reuses.
- [[Time-Varying Treatments and G-computation]] — the standard g-formula that the proximal g-formula generalises.
- [[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]] — the sensitivity-analysis alternative for unmeasured confounding.
- [[Activity Bias in Advertising]] — a marketing setting where pre-period activity could serve as an outcome-inducing proxy.
