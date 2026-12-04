---
title: "Index: Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover"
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

# Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover

> [!abstract] Routing Summary
> This folder captures Yu, Ma & Liu (arXiv 2501.14602, 2025), *Minimax Optimal Design with Spillover and Carryover Effects*: a two-stage time-series design that randomizes the population's treated probability and then units' treatments at chosen decision points; direct and spillover effects under $m$-carryover and stratified interference; Horvitz-Thompson estimators; the minimax coin (Theorem 1) and decision points (Theorem 2, Corollary 1), which generalise Bojinov et al.'s switchback; asymptotic normality, multi-center designs, misspecified carryover order and an order test; simulations and a stock-trading application. It contains 5 notes plus this index.
> - Need the paper on one page, headline numbers or the geo/adstock reading? → [[Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover - Overview]]
> - Need Assumptions 1-3, the direct and spillover effects, the two-stage assignment or the HT estimators? → [[Yu Ma Liu 2025 - Two-stage Time-series Design and Effect Definitions]]
> - Need the objective, Theorem 1 (fair coin), Theorem 2, $\theta^*$, Corollary 1 or Table 1? → [[Yu Ma Liu 2025 - Minimax Optimal Decision Points]]
> - Need variances, multi-center estimators, Assumptions 5-6, Theorems 3-4 or the carryover-order test? → [[Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing]]
> - Need Tables 2-6, coverage and order-test simulations, or the trading application? → [[Yu Ma Liu 2025 - Simulations and Trading Application]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Design, assumptions, estimands, HT estimators | [[Yu Ma Liu 2025 - Two-stage Time-series Design and Effect Definitions]] | definition | [[Potential Outcomes Framework]], [[Switchback Experiment Design and Analysis]] | direct effect at fixed share; spillover of share at fixed own treatment |
| Minimax decision points | [[Yu Ma Liu 2025 - Minimax Optimal Decision Points]] | theorem | design note | fair coin as $N\to\infty$; $\theta^*\le1/p$ gives $\{1,2p+1,3p+1,\dots\}$, else $\{1,2p+2,3p+3,\dots\}$ |
| Asymptotics, multi-center, order test | [[Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing]] | theorem | design and minimax notes | asymptotic normality; $p>m$ unbiased, $p<m$ biased; Wald test of $m\le p_1$ |
| Simulations and trading application | [[Yu Ma Liu 2025 - Simulations and Trading Application]] | application | minimax and asymptotics notes | risk 19.7% below every-period design; coverage 0.93-0.97; $\mathbb T_2^*$ best on trading data |

## Notes

- [[Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover - Overview]] — CONTAINS: research question, two contributions, headline-numbers table, section-to-note map, related work, relevance to geo tests and adstock, limitations.
- [[Yu Ma Liu 2025 - Two-stage Time-series Design and Effect Definitions]] — CONTAINS: Def. Assumptions 1-3, Def. direct and spillover effects, Def. two-stage assignment and common designs, Def. HT estimators, worked exposure-probability example.
- [[Yu Ma Liu 2025 - Minimax Optimal Decision Points]] — CONTAINS: Def. combined risk and Assumption 4, notation, Theorem 1 and Fig. S1, Theorem 2 with $\theta^*$, Corollary 1, Table 1, worked $\theta^*$ check against Table 2, flighting illustration.
- [[Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing]] — CONTAINS: variance and conservative estimator summary, Def. multi-center estimator, Def. Assumptions 5-6, Theorem 3, Theorem 4, Def. two-design order test, retailer illustration.
- [[Yu Ma Liu 2025 - Simulations and Trading Application]] — CONTAINS: Models 1-2, Table 2 in full, Table 3 in full, Table 4 summary, Figs. 1-3 findings, Def. trading application, Tables 5-6 in full, conclusion.

## Sources
- [[raw/2501.14602 Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover.md]] — arXiv:2501.14602v1 (24 Jan 2025), 111 PDF pages; main text pp. 1-34 read in full, supplement pp. S1-S2 and S9-S11 read, the rest of the supplement (proofs, Algorithm S1, extra simulations) not read. Sole source.

## See Also
- [[Switchback Experiment Design and Analysis]] — the single-unit minimax design this paper generalises.
- [[Interference and Marketplace Experiments]] — interference and two-stage designs.
- [[Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview]] — graph interference with Markov carryover.
- [[Yang et al 2024 - Spatially Randomized Designs - Overview]] — spatial randomization with mean-field interference.
- [[Carryover (Adstock) Functional Forms]] — carryover in media models.
