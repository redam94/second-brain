---
title: "Index: Tian et al 2026 - Cross-World Correlation Bounds"
tags:
  - type/index
  - source/ingested
  - topic/causal-inference
  - topic/bayesian-statistics
parent: "[[Research/Bayesian Statistics/Causal Inference/Sensitivity and Complex Mechanisms/_Index|Sensitivity Analysis and Complex Mechanisms]]"
date_updated: 2026-12-03
concept_count: 4
---

# Tian et al 2026 - Cross-World Correlation Bounds

> [!abstract] Routing Summary
> This folder captures Tian, Liu, Liu & Wu (arXiv 2611.32615v1, Nov 2026), *Partial Identification under Imperfect Compliance via Cross-World Correlation Restriction*. For a randomized experiment with a binary instrument, treatment and outcome, it uses the correlation $\rho$ between a unit's two potential treatment statuses as a sensitivity parameter. Each feasible $\rho$ fixes the four compliance-strata shares, and monotonicity is the top of the feasible range. It covers the strata mapping, closed-form sharp ATE bounds and when they beat Balke-Pearl, sharp LATE bounds with point-identification conditions and the Wald breakdown point, and four empirical applications. It builds on [[Instrumental Variables and Principal Stratification]] and [[Unidentified Parameters - Partial Identification and Bayesian Updating]]. It contains 5 notes plus this index.
> - Need the paper on one page, the headline numbers or the marketing reading (leaky ad holdouts)? → [[Tian et al 2026 - Cross-World Correlation Bounds - Overview]]
> - Need the assumptions, the strata shares as functions of $\rho$, the feasible range, or why monotonicity is $\rho=U_\rho$? → [[Tian et al 2026 - Cross-World Correlation and Principal Strata]]
> - Need sharp ATE bounds at fixed $\rho$, the interval-restriction corollary, the Kitagawa compatibility check, or the threshold for beating Balke-Pearl? → [[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]]
> - Need sharp LATE bounds, the sign condition, non-monotonicity in $\rho$, point identification of complier means, or when the Wald ratio breaks down? → [[Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown]]
> - Need the three-step workflow or the FLU, IMPROVE, Beam and Head results? → [[Tian et al 2026 - Four Randomized Encouragement Applications]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Cross-world correlation and strata | [[Tian et al 2026 - Cross-World Correlation and Principal Strata]] | definition | [[Potential Outcomes Framework]], [[Instrumental Variables and Principal Stratification]] | each stratum share is its independence value plus or minus $\rho\gamma$; monotonicity iff $\rho=U_\rho$ |
| Sharp ATE bounds | [[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]] | theorem | strata note | bounds widen in $\rho$; strictly tighter than Balke-Pearl iff $\rho<U_\rho-d_\tau/\gamma$ |
| Sharp LATE bounds and Wald breakdown | [[Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown]] | theorem | strata note, ATE note, [[Local Average Treatment Effects]] | bounds need not be monotone in $\rho$; Wald ratio excluded iff $\rho<\bar\rho_{\tau_c}\le\bar\rho_\tau$ |
| Empirical workflow | [[Tian et al 2026 - Four Randomized Encouragement Applications]] | application | ATE and LATE notes | IMPROVE: LATE interval 43.11% narrower over $\rho\in[0.138, 0.335]$; Beam: Wald excluded below 0.281 |

## Notes

- [[Tian et al 2026 - Cross-World Correlation Bounds - Overview]] — CONTAINS: research question and answer, three insights, Table 1 summary, map of the cluster, headline applications table, conclusion and extensions, relevance to marketing measurement (leaky holdouts, a prior on $\rho$, Wald breakdown, geo tests, Bayesian reading), worked example link, related literature.
- [[Tian et al 2026 - Cross-World Correlation and Principal Strata]] — CONTAINS: setup and notation, Assumptions 1-3, Eq. (1) strata shares, feasible range and Proposition 1, Assumption 4, plausibility of positive $\rho$, FLU strata worked example, leaky-holdout illustration.
- [[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]] — CONTAINS: Theorem 1 (nine-term bounds), why smaller $\rho$ helps, Corollary 1, Balke-Pearl recovery, Lemma 1 (compatibility (4)), Proposition 2 threshold, Head worked check with the 0.112 discrepancy.
- [[Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown]] — CONTAINS: Theorem 2, collapse to Wald and sign condition, range bounds, Remark 1, Theorem 3, Corollaries 2-3 (Eq. 3), Proposition 3 breakdown point, Proposition 4 ordering and the three regimes, Head point-identification check, ad-lift illustration.
- [[Tian et al 2026 - Four Randomized Encouragement Applications]] — CONTAINS: three-step workflow, FLU (sign threshold 0.643), IMPROVE (43.11% LATE narrowing), Beam (three regimes table), Head (point identification, Wald outside), threshold-gap worked check, leaky-holdout workflow illustration.

## Sources
- [[raw/2611.32615 Tian et al 2026 - Cross-World Correlation Bounds.md]] — arXiv:2611.32615v1 (24 Nov 2026), 24 PDF pages read in full; the separate Supplementary Material (proofs, Balke-Pearl closed form, symmetric results) not read. Sole source.

## See Also
- [[Sensitivity Analysis in Observational Studies]] — sensitivity parameters for unmeasured confounding.
- [[Instrumental Variables]] — the econometric IV setup.
- [[From ITT to Treatment-on-the-Treated in Ad Experiments]] — the Wald ratio as used for ad lift.
