---
title: "Index: Jia Kallus Yu 2023 - Clustered Switchback Designs"
tags:
  - type/index
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
parent: "[[../_Index|Online Experimentation]]"
date_updated: 2026-12-03
concept_count: 6
---

# Jia Kallus Yu 2023 - Clustered Switchback Designs

> [!abstract] Routing Summary
> This folder captures Jia, Kallus & Yu (arXiv 2312.15574, 2023; v6 2026), *Clustered Switchback Designs for Experimentation Under Spatio-temporal Interference*: a model with graph spillover, rapidly mixing non-stationary Markov carryover and unobserved states; the Bernoulli clustered switchback design (spatial clusters crossed with time blocks); radius-$r$ truncated Horvitz-Thompson and Hájek estimators of the global average treatment effect; an MSE bound that is the product of switchback and cluster-randomization rates; corollaries for standard graphs and randomized clustering; and hotel-network simulations. It contains 6 notes plus this index.
> - Need the paper on one page, headline numbers or the geo/adstock reading? → [[Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview]]
> - Need Assumptions 1-4 (rapid mixing), $\delta$-FNE exposure, the GATE, Proposition 1 or Lemma 2? → [[Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE]]
> - Need the design, the truncated HT or Hájek estimator, the dependence graph or Lemma 1? → [[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator]]
> - Need Theorem 1, the bias and variance bounds, or the optimal radius and block length? → [[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]]
> - Need rates for specific graphs (Table 1, Corollaries 2-7), randomized clustering, or when to use which design (Table 2)? → [[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]]
> - Need the hotel occupancy model, Tables 3-4 or the HT vs Hájek vs DM comparison? → [[Jia Kallus Yu 2023 - Hotel Network Simulations]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Spatio-temporal interference model, GATE | [[Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE]] | definition | [[Potential Outcomes Framework]], [[Interference and Marketplace Experiments]] | rapid mixing $d_{\mathrm{TV}}(fP,f'P)\le e^{-1/t_{\text{mix}}}d_{\mathrm{TV}}(f,f')$; initial state costs $O(t_{\text{mix}}\log(NT)/NT)$ |
| Clustered switchback, truncated HT / Hájek | [[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator]] | method | model note, [[Switchback Experiment Design and Analysis]] | one coin per cluster-block cell; keep $Y_{it}$ only if $\mathcal N(i)$ had arm $a$ for the last $r$ rounds |
| MSE bound | [[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]] | theorem | design note | bias $\le2e^{-r/t_{\text{mix}}}$; MSE $\tilde O\big(\frac{t_{\text{mix}}}{T}\cdot\frac{\lvert\text{pairs}\rvert}{2^{-2d^{\max}}N^2}\big)$ |
| Special cases, design choice | [[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]] | theorem | bound note | lattice $\tilde O(t_{\text{mix}}h^2/TN)$; RGCR per block $\tilde O(t_{\text{mix}}D^3\kappa^5/TN)$ |
| Hotel simulations | [[Jia Kallus Yu 2023 - Hotel Network Simulations]] | application | design and special-case notes | joint 0.054 vs 0.130 vs 1.534; Hájek median 60x lower variance than HT |

## Notes

- [[Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview]] — CONTAINS: research question, four contributions, headline-numbers table, section-to-note map, related work, relevance to geo tests and adstock, limitations.
- [[Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE]] — CONTAINS: Def. Assumptions 1-3, Eq. 1, Def. Assumption 4 (rapid mixing), unobserved states, exposure mappings (Remark 1), Def. $\delta$-FNE (Eq. 2), Def. GATE, Proposition 1, Lemma 2 with proof idea, illustrative delivery-platform example.
- [[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator]] — CONTAINS: Def. clustering and Bernoulli clustered switchback, Def. radius-$r$ truncated HT (Eqs. 4-7), Remark 2 bias-variance trade-off, Def. truncated Hájek (Eq. 8), exposure-mapping variant (Eq. 9), Def. dependence graph and cluster degree, Lemma 1, worked exposure-probability example.
- [[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]] — CONTAINS: Theorem 1 (Eq. 10), Eq. 11, Proposition 2 with proof sketch, Proposition 3 and the three covariance regimes (Lemmas 4-7), Remark 10, Remark 5, Remark 4 and Corollary 1, Eqs. 15-16 for imposed block length, Remark 7 on Leung.
- [[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]] — CONTAINS: Table 1 in full, Corollaries 2-3, Remark 6 on Hu and Wager, Corollaries 4-6 and Def. $\kappa$-restricted growth, Corollary 7 with RGCR resampled per block, Remark 8, Table 2 and the when-to-use discussion, Section 3.4 exposure probabilities and Remark 9.
- [[Jia Kallus Yu 2023 - Hotel Network Simulations]] — CONTAINS: hotel occupancy Markov chain, outcome and parameter draws, synthetic and D.C. networks, Table 3 in full, synthetic results (Figs. 7-11), Table 4 in full, D.C. results (Figs. 12-16), summary of insights, recommended defaults.

## Sources
- [[raw/2312.15574 Jia Kallus Yu 2023 - Clustered Switchback Designs.md]] — arXiv:2312.15574v6 (14 Oct 2026), 37 PDF pages; pp. 1-28, 31-33 and 35 read. Sole source.

## See Also
- [[Switchback Experiment Design and Analysis]] — the single-unit switchback this paper extends.
- [[Interference and Marketplace Experiments]] — graph cluster randomization and marketplace interference.
- [[Geo-Experiment Methodology - Overview]] — geo tests as spatial cluster designs.
- [[Carryover (Adstock) Functional Forms]] — carryover in media models.
