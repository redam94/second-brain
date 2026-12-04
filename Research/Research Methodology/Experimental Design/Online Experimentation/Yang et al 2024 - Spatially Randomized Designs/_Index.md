---
title: "Index: Yang et al 2024 - Spatially Randomized Designs"
tags:
  - type/index
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
parent: "[[../_Index|Online Experimentation]]"
date_updated: 2026-12-03
concept_count: 5
---

# Yang et al 2024 - Spatially Randomized Designs

> [!abstract] Routing Summary
> This folder captures Yang, Shi, Yao, Wang & Zhu (arXiv 2403.11400, 2024; v2 2025), *Spatially Randomized Designs Can Enhance Policy Evaluation*: global vs individual-randomized vs cluster-randomized designs for city-wide A/B tests under mean-field spatial interference and spatially correlated noise; OLS and cross-fitted doubly robust ATE estimators; MSE and power ratios against the global design, the curse of spatial interference and the optimal cluster size $c^*\asymp r$; a dynamic extension with carryover through a state equation, double reinforcement learning and switchback timing; and simulations plus a Didi Chuxing subsidy experiment. It contains 5 notes plus this index.
> - Need the paper on one page, headline numbers or the geo/adstock reading? → [[Yang et al 2024 - Spatially Randomized Designs - Overview]]
> - Need the ATE, the three designs, the mean-field model, the OLS estimators (4)-(5), the DR score (7) or Algorithm 1? → [[Yang et al 2024 - Spatial Designs and Mean-field Interference Models]]
> - Need Theorems 2.2, 2.4, 2.5, Corollary 2.6, which design wins, or how large clusters should be? → [[Yang et al 2024 - MSE, Power and Optimal Cluster Size]]
> - Need the dynamic model (13), Proposition 3.1 (direct plus delayed effect), the DRL estimator, temporal designs or Theorems 3.2 and 3.4? → [[Yang et al 2024 - Dynamic Setting with Carryover]]
> - Need Tables 1-3, the ride-hailing simulator or the Didi experiment? → [[Yang et al 2024 - Simulations and Didi Subsidy Experiment]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Spatial ATE, designs, mean-field models, OLS and DR estimators | [[Yang et al 2024 - Spatial Designs and Mean-field Interference Models]] | definition | [[Potential Outcomes Framework]], [[Interference and Marketplace Experiments]] | $\tau=\sum_\iota(\gamma_\iota+\theta_\iota)$; DR weight needs unit and neighbours in arm $a$ |
| MSE, power, optimal cluster size | [[Yang et al 2024 - MSE, Power and Optimal Cluster Size]] | theorem | designs note | OLS ratios $O(r^2/R)$ and $O(c/R+mr^2/R^2)$; DR extra $2^r$; $c^*\asymp r$ |
| Dynamic setting with carryover | [[Yang et al 2024 - Dynamic Setting with Carryover]] | method | designs and MSE notes, [[Switchback Experiment Design and Analysis]] | $\tau=\sum\{\gamma+\theta+c^\top(\Gamma+\Theta)\}$; same ratios under constant, independent or switchback timing |
| Simulations and Didi experiment | [[Yang et al 2024 - Simulations and Didi Subsidy Experiment]] | application | MSE and dynamic notes | DR ratio 0.062 at $R=144$; simulator MSE ratio 0.010-0.158; Didi $p=1.0158\times10^{-5}$ |

## Notes

- [[Yang et al 2024 - Spatially Randomized Designs - Overview]] — CONTAINS: research question, three contributions, headline-numbers table, section-to-note map, related work, relevance to geo tests and adstock, limitations.
- [[Yang et al 2024 - Spatial Designs and Mean-field Interference Models]] — CONTAINS: Def. spatial ATE and test (1), Def. global, individual- and cluster-randomized designs, Def. mean-field exposure, Def. linear model (2)-(3) and OLS estimators (4)-(5) with interior and boundary units, Def. semiparametric model (6) and DR score (7), Algorithm 1, worked exposure-probability example.
- [[Yang et al 2024 - MSE, Power and Optimal Cluster Size]] — CONTAINS: Def. Assumption 2.1, Theorem 2.2 (Eqs. 8-9), Cases 1-2, Fig. 2 values, Def. Assumption 2.3, Theorem 2.4 (Eqs. 10-11) and the curse of spatial interference, Remarks 1-2, Theorem 2.5 and Corollary 2.6, variance estimation, worked grid example.
- [[Yang et al 2024 - Dynamic Setting with Carryover]] — CONTAINS: Def. dynamic ATE, Def. models (13)-(14), Proposition 3.1, DRL Q-function and density ratio, Def. mean-field DRL estimator, Algorithm 2, Def. constant, independent and switchback temporal designs, Theorem 3.2, Theorem 3.4, adstock illustration.
- [[Yang et al 2024 - Simulations and Didi Subsidy Experiment]] — CONTAINS: grid layouts and DGPs, Table 1 in full, Fig. 4 power, dynamic DGPs, Table 2 as printed, ride-hailing simulator and Table 3 in full, Def. Didi experiment design and result, geo-test reading of Table 1.

## Sources
- [[raw/2403.11400 Yang et al 2024 - Spatially Randomized Designs.md]] — arXiv:2403.11400v2 (16 Nov 2025), 22 PDF pages; pp. 1-20 read, pp. 21-22 (references) and the supplementary material not read. Sole source.

## See Also
- [[Switchback Experiment Design and Analysis]] — the temporal design this paper crosses with spatial randomization.
- [[Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview]] — a design-based treatment of the same spatial-plus-carryover problem.
- [[Interference and Marketplace Experiments]] — interference and cluster randomization.
- [[Geo-Experiment Methodology - Overview]] — geo tests as spatial designs.
- [[Carryover (Adstock) Functional Forms]] — carryover in media models.
