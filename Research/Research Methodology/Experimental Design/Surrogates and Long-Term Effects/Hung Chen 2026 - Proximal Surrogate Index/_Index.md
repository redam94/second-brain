---
title: "Index: Hung Chen 2026 - Proximal Surrogate Index"
tags:
  - type/index
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
parent: "[[Research/Research Methodology/Experimental Design/Surrogates and Long-Term Effects/_Index|Surrogates and Long-Term Effects]]"
date_updated: 2026-12-03
concept_count: 6
---

# Hung Chen 2026 - Proximal Surrogate Index

> [!abstract] Routing Summary
> This folder captures Hung & Chen (arXiv 2601.17712v1, 2026), *The Proximal Surrogate Index: Long-Term Treatment Effects under Unobserved Confounding*: the two-sample surrogate setting of Athey, Chetty, Imbens and Kang with an unobserved confounder of surrogates and long-term outcome, handled by proximal causal inference. An outcome-aligned proxy $W$ (both samples) and a surrogate-aligned proxy $Z$ (observational sample) identify the effect through an outcome bridge (the proximal surrogate index) or a new surrogate bridge; a multiply robust moment gives cross-fitted estimators, rate conditions and the efficiency bound; a Job Corps split-sample check shows the standard index at less than half the experimental effect and the proximal index close to it. It builds on the surrogate definitions in the Athey Chetty Imbens Kang 2016 folder and on the Tchetgen Tchetgen 2020 proximal notes. It contains 6 notes plus this index.
> - Need the paper on one page, headline numbers, notation against Athey et al. or the marketing reading? → [[Hung Chen 2026 - Proximal Surrogate Index - Overview]]
> - Need Fig. 1's three failure modes or Table 2 comparing surrogacy, front-door, IV and mediation? → [[Hung Chen 2026 - Confounded Surrogates and the Front-Door View]]
> - Need Table 1, Assumptions 1-6 (no direct effect, unconfoundedness given $U$, the proxies, transportability) or the SWIG? → [[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]]
> - Need the outcome and surrogate bridges, completeness, Theorems 1-2 or the reduction to the surrogate index and score? → [[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]]
> - Need Theorem 3, the four cross-fitted estimators, the strong and weak rate conditions, the variance estimator or the efficient influence function? → [[Hung Chen 2026 - Multiply Robust Estimation and Efficiency]]
> - Need the Job Corps data, Tables 3-4 or the Surrogacy diagnostic? → [[Hung Chen 2026 - Job Corps Application]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Failure modes of the index | [[Hung Chen 2026 - Confounded Surrogates and the Front-Door View]] | concept | [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]], [[DAGs and Causal Identification]] | $U\to A,Y$ breaks Comparability; $U\to S,Y$ breaks Surrogacy; direct effect unidentified |
| Structural assumptions | [[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]] | definition | front-door note, [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]], [[Pearl 2014 - S-Admissibility and the Graphical Criterion]] | $Z\perp\!\!\!\perp Y\mid(S,X,U,G)$; $W\perp\!\!\!\perp(A,S,Z)\mid(X,U,G)$; $Y\perp\!\!\!\perp G\mid(S,X,U)$ |
| Bridge identification | [[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]] | theorem | assumptions note, [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]], [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]] | $\mathbb E[Y(a)\mid X,\mathrm E]=\mathbb E[h_0(W,S,X)\mid A=a,X,\mathrm E]$; $\mathbb E[Y(a)\mid\mathrm E]=\mathbb E[q_{a,0}Y\mid\mathrm O]$ |
| Estimation and efficiency | [[Hung Chen 2026 - Multiply Robust Estimation and Efficiency]] | method | bridge note, [[DML Estimators for ATE and the Interactive Model]], [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]] | four robustness cases; $\min\{\delta_q\rho_h,\rho_q\delta_h\}=o_P(N^{-1/2})$; EIF |
| Job Corps check | [[Hung Chen 2026 - Job Corps Application]] | application | bridge note, [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] | earnings: RCT 15.30, index 7.05, proximal 16.43 |

## Notes

- [[Hung Chen 2026 - Proximal Surrogate Index - Overview]] — CONTAINS: research question, headline-results table, map of the cluster, notation table against Athey et al., relevance to long-term value from short tests, CRM proxies and investment-type treatments, illustrative loyalty example, limitations.
- [[Hung Chen 2026 - Confounded Surrogates and the Front-Door View]] — CONTAINS: Eq. (2) standard identification, Fig. 1 three panels, Table 2 design comparison, the two-step front-door strategy, illustrative sign-of-bias example.
- [[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]] — CONTAINS: Table 1, Def. Assumption 1 and estimand, Defs. Assumptions 2, 3-4, 5 and 6, Remark 1, proxy examples, mapping to Tchetgen Tchetgen proxy types, SWIG description, illustrative subscription example.
- [[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]] — CONTAINS: Defs. Assumptions 7-8 and 9-10, Theorems 1-2, proof outline of Theorem 1, reduction table to the surrogate index and surrogate score, illustrative linear bridge example.
- [[Hung Chen 2026 - Multiply Robust Estimation and Efficiency]] — CONTAINS: Theorem 3 and Eq. (17), why it works, reduction to the Athey et al. influence function, estimator table (Definition 1), operators $T$ and $T^*$, Def. Assumption 11, Theorems 4-6 and Remark 6, Theorems 7-8 and the EIF, illustrative robustness example.
- [[Hung Chen 2026 - Job Corps Application]] — CONTAINS: variables table, four methods, Table 3, own ratios and intervals, explanation of the bias, Table 4 diagnostic, illustrative pre-check example.

## Sources
- [[raw/2601.17712 Hung Chen 2026 - Proximal Surrogate Index.md]] — arXiv:2601.17712v1 (25 Jan 2026), 38 PDF pages; main text pp. 1-16 read in full, Appendix A partly (A.1, A.3 Case 1, A.8-A.9), Appendix B in full. Sole source.

## See Also
- [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]] — the method generalised here.
- [[Zhang et al 2023 - Surrogate Index at Netflix - Overview]] — the sibling folder on the standard index at scale.
- [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] — the proximal framework used.
