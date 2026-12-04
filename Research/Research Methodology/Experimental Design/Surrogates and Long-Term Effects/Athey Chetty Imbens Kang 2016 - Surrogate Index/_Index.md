---
title: "Index: Athey Chetty Imbens Kang 2016 - Surrogate Index"
tags:
  - type/index
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
parent: "[[Research/Research Methodology/Experimental Design/Surrogates and Long-Term Effects/_Index|Surrogates and Long-Term Effects]]"
date_updated: 2026-12-03
concept_count: 7
---

# Athey Chetty Imbens Kang 2016 - Surrogate Index

> [!abstract] Routing Summary
> This folder captures Athey, Chetty, Imbens & Kang (arXiv 1603.09326, 2016; v5 2024), *Estimating Treatment Effects using Multiple Surrogates: The Role of the Surrogate Score and the Surrogate Index* (PDF title *The Surrogate Index: Combining Short-Term Proxies to Estimate Long-Term Treatment Effects More Rapidly and Precisely*): an experiment with treatment and short-term surrogates, an observational sample with surrogates and the long-term outcome; Unconfoundedness, Surrogacy and Comparability; the surrogate index and surrogate score; identification, efficiency bounds, bias formulas and sharp bounds; four estimators; and the GAIN job training validation. It holds the core surrogate definitions that the other folders under Surrogates and Long-Term Effects build on. It contains 7 notes plus this index.
> - Need the paper on one page, headline numbers or the marketing reading? → [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]]
> - Need the definitions of surrogacy, comparability, the surrogate index, surrogate score or sampling score, or Propositions 1-2? → [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]]
> - Need how surrogacy relates to mediation, IV, DAGs or missing at random (Propositions 3-4)? → [[Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data]]
> - Need Theorem 1, the influence function, the efficiency bounds or the value of assuming surrogacy (Theorems 2-3)? → [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]]
> - Need the bias when surrogacy or comparability fails, or sharp bounds (Theorem 4, Lemmas 1-2)? → [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]]
> - Need the index, score, influence-function or double matching estimator? → [[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]]
> - Need the GAIN data, Tables 4-7, the surrogacy and comparability tests or the bounds in practice? → [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Surrogacy, Comparability, index, score | [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]] | definition | [[Potential Outcomes Framework]], [[Propensity Score and the Balancing Property]] | $\mu(s,w,x,\mathrm E)=\mu(s,x,\mathrm O)$ under Surrogacy and Comparability; $W\perp\!\!\!\perp Y\mid\rho(S,X)$ |
| Mediation, IV, missing data | [[Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data]] | concept | definitions note, [[Imai 2010 - Potential Outcomes Mediation Effects and Sequential Ignorability]] | no direct effect + no S-Y confounding imply Surrogacy; $P\perp\!\!\!\perp Y\perp\!\!\!\perp W\mid S,X$ implies both and is untestable |
| Identification and efficiency | [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]] | theorem | definitions note, [[DML Estimators for ATE and the Interactive Model]] | $\tau=\tau^*=\tau^{\mathrm E}=\tau^{\mathrm O}=\tau^{\mathrm{O,E}}$; gain $\Delta=\mathbb E[\sigma^2\rho(S,X)(1-\rho(S,X))/(\rho(X)^2(1-\rho(X))^2)]$ |
| Bias and bounds | [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]] | theorem | identification note, [[Unidentified Parameters - Partial Identification and Bayesian Updating]] | surrogacy bias weighted by $\rho(S,X)(1-\rho(S,X))$, comparability bias by $\rho(S,X)-\rho(X)$ |
| Four estimators | [[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]] | method | identification note | linear case $\hat\tau=\hat\gamma_S^\top(\bar S_1-\bar S_0)$; index, score and IF estimators efficient |
| GAIN validation | [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] | application | estimators note | six quarters: 0.064 (0.006) vs benchmark 0.064 (0.012), naive 0.117 |

## Notes

- [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]] — CONTAINS: question, contributions, headline-numbers table, section-to-note map, related literatures, relevance to MMM, geo tests and ad-lift, limitations.
- [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]] — CONTAINS: Table 1 data structure, Def. Assumption 1, estimand (2.1), Table 2 notation, Def. Assumptions 2-4, Remarks 1-2, Defs. 1-3, Propositions 1-2 with proof idea, Figs. 1.a-1.d on multiple surrogates, linear-index example.
- [[Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data]] — CONTAINS: Table 3, Figs. 2.A-2.C, natural direct and indirect effects, Def. Assumptions 5-7, Proposition 3, Def. Assumption 8 (augmented MAR, Eq. 3.2), Proposition 4, Table 8 covariate imbalance, illustrative promotion example.
- [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]] — CONTAINS: Eqs. 4.1-4.5, Remark 4 (corrected influence function), Theorem 1, Remarks 5-6 (double robustness), Theorem 2, Remark 7 (comparison with Hahn 1998), Theorem 3, Remarks 8-9, illustrative variance example.
- [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]] — CONTAINS: Theorem 4, Remarks 10-13, Lemma 1 with $\Delta^{\mathrm L}_S,\Delta^{\mathrm U}_S$, Lemma 2, Tables 9-10 (bounds by quarter), illustrative bound arithmetic.
- [[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]] — CONTAINS: Eqs. 6.1-6.5, linear index, normalised weights, GAIN nuisance specifications (7.1-7.3), estimator comparison table, illustrative linear-index ad example.
- [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] — CONTAINS: GAIN design and samples, Tables 4-5 (selected rows), Tables 6-7 surrogacy and comparability tests, bounds at six quarters, value of surrogacy (0.33), Sec. 8 conclusions and the library of surrogate indices.

## Sources
- [[raw/1603.09326 Athey Chetty Imbens Kang 2016 - Surrogate Index.md]] — arXiv:1603.09326v5 (22 Aug 2024), 75 PDF pages; main text (pp. 1-41) and online appendices A, B and part of C read; most proof pages not read. Sole source.

## See Also
- [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]] — the companion paper where the observational sample records treatment.
- [[Online Experimentation - Overview]] — short experiments that need long-term readouts.
- [[Delayed and Censored Feedback - Overview]] — conversions that arrive after the test window.
- [[Carryover (Adstock) Functional Forms]] — effects that decay or build after exposure.
- [[Zhang et al 2023 - Surrogate Index at Netflix - Overview]] and [[Hung Chen 2026 - Proximal Surrogate Index - Overview]] — the sibling folders.
