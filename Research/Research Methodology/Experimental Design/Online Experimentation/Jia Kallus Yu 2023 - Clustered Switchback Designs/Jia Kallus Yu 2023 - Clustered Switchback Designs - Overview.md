---
title: "Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/overview
  - doc/paper
source: "[[raw/2312.15574 Jia Kallus Yu 2023 - Clustered Switchback Designs.md]]"
source_location: "Whole paper, arXiv:2312.15574v6, 37 PDF pages (Sections 1-4 pp. 1-28, Appendices A-B pp. 31-37)"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Jia Kallus Yu 2023 - Clustered Switchback Designs"
doc_type: paper
status: ingested
depends_on:
  - "[[Switchback Experiment Design and Analysis]]"
  - "[[Interference and Marketplace Experiments]]"
used_by:
  - "[[Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE]]"
aliases:
  - "Clustered Switchback Designs for Experimentation Under Spatio-temporal Interference"
  - Jia Kallus Yu 2023
  - clustered switchback paper
---

# Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview

> [!summary]
> Jia, Kallus and Yu (Cornell; arXiv 2023, v6 2026) analyse experiments with spillover between units (a graph), carryover over time (rapidly mixing, non-stationary Markov states that are never observed) and arbitrary non-stationarity. Their clustered switchback design randomizes cells of spatial clusters crossed with time blocks; a radius-$r$ time-truncated Horvitz-Thompson estimator of the global average treatment effect has MSE of order $\frac{t_{\text{mix}}}{T}\cdot\frac{|\{\text{dependent pairs}\}|}{2^{-2d^{\max}_\Pi}N^2}$, the product of the pure-switchback and pure-cluster-randomization rates (Theorem 1, Corollary 1). In simulations on hotel networks the joint design beat a pure switchback by 58% and pure spatial clustering by 97% in MSE, and the self-normalised Hájek variant was the best estimator throughout.

## Overview

**Research question.** Platforms run experiments in which units interfere with each other (couriers, sellers or hotels compete) and treatments have lingering effects (supply, inventory and customer states change). Cluster-randomized designs address the first problem and switchbacks the second. Industry already crosses them (DoorDash randomizes promotions by region and hour), but the theory was missing: in network-interference work potential outcomes are deterministic given treatments, which fails once states evolve. How should one design and analyse such a spatio-temporal experiment, and how much does crossing space and time gain?

**Answer.** Four contributions:
1. A model in which outcomes and Markov state transitions depend on neighbourhood treatments, transitions mix at rate $t_{\text{mix}}$, kernels vary arbitrarily, and states are unobserved; the estimand is the GATE.
2. The Bernoulli clustered switchback design and a time-truncated HT estimator (plus a Hájek version) whose truncation radius trades bias for variance.
3. An MSE bound for any fixed clustering and block length, the optimal radius and block length, and corollaries that recover Hu and Wager's switchback rate, Ugander et al.'s and Leung's network rates, and new product rates for bounded-degree, restricted-growth and lattice graphs, including a version with randomized clustering resampled per block.
4. Simulations on a synthetic network and a 169-hotel Washington D.C. network.

## Main Content

### Headline numbers

| Setting | Result |
|---|---|
| Theorem 1 | $\mathrm{MSE}\le4e^{-2r/t_{\text{mix}}}+8(1+\sigma^2)\frac{r+\ell}{T}\frac{1}{N^2}\sum_{i\not\perp\!\!\!\perp i'}(p^{\min}_ip^{\min}_{i'})^{-1/2}$ |
| Optimal radius ($\ell=r$) | $r^*=\tilde\Theta(t_{\text{mix}}/2)$, growing logarithmically in $T$ and $N^2$ |
| Pure switchback (Cor. 3) | $O\big(\frac{t_{\text{mix}}}{T}\log\frac{T}{t_{\text{mix}}}\big)$ |
| 2D lattice, interference radius $h$ (Cor. 6) | $\tilde O\big(\frac{t_{\text{mix}}h^2}{TN}\big)$ vs Leung's $\tilde O(h^2/N)$ without time |
| Synthetic network, best HT MSE | joint 0.054; pure temporal 0.130 (2.39x); pure spatial 1.534 (28.2x) |
| HT vs Hájek variance at $r=40$ | ratio 5x to 1028x, median 60x |
| D.C. hotels | Hájek MSE below 0.02, about 40 times lower than HT |
| Practical defaults | recency $r\approx\ell/2$; DM burn-in about $0.1\ell$ |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1-1.1, Table 1, Fig. 1 (pp. 1-4) | motivation, DoorDash example, contributions, corollaries alongside known rates | this note; [[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]] |
| Sec. 1.2, Fig. 2 (pp. 4-6) | related work: SUTVA violations, carryover, spatio-temporal interference, off-policy evaluation | this note (Related work) |
| Sec. 2.1-2.2 (pp. 5-8) | Assumptions 1-4, exposure mappings, $\delta$-FNE, GATE, Proposition 1 | [[Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE]] |
| Sec. 2.3-2.5, Fig. 3 (pp. 8-11) | clustered switchback design, truncated HT and Hájek estimators, dependence graph, Lemma 1 | [[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator]] |
| Sec. 3 to 3.1 (pp. 11-15) | Theorem 1, Propositions 2-3, Remarks 4-7, Corollary 1 | [[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]] |
| Sec. 3.1-3.4, Table 2 (pp. 13-19) | when to use which design, Corollaries 2-7, randomized clustering, exposure probabilities | [[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]] |
| Sec. 4, Tables 3-4, Figs. 4-16 (pp. 19-28) | hotel occupancy model, synthetic and D.C. networks, results | [[Jia Kallus Yu 2023 - Hotel Network Simulations]] |
| Appendix A (pp. 31-32) | Lemmas 2-3, proof of Proposition 2 | [[Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE]], [[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]] |
| Appendix B (pp. 32-37) | Lemmas 4-7, Remark 10, proof of Proposition 3 | [[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]] (pp. 34, 36-37 not read) |
| Acknowledgements, References (pp. 28-31) | bibliography | not captured |

### Related work (Sec. 1.2)

- **Spillover.** Most work assumes neighbourhood interference with a low-dimensional exposure mapping and unit-level Bernoulli randomization; cluster-dependent assignment improves precision (Ugander et al. 2013; Jagadeesan et al.; Leung).
- **Carryover.** Bojinov et al. bound carryover by a fixed window; others use Markov states (Glynn et al., Farias et al., Hu and Wager), often for a single unit, a different objective (stationary outcomes) or with observed states.
- **Spatio-temporal.** Ni et al. allow only one-period carryover; Li and Wager give each unit an MDP driven by the *sum* of neighbours' outcomes and study large-sample mean-field limits; Wang studies asymptotics for panel data; Missault et al. use an $m$-carryover multi-unit switchback.
- **Off-policy evaluation.** The GATE is the reward difference between the all-1 and all-0 target policies under a clustered behaviour policy, but OPE methods usually need observed states and restrictions on non-stationarity that this paper avoids.

### Relevance to marketing measurement

- **Spillover between DMAs.** Geo tests treat DMAs as independent units, but people commute, shop and see media across DMA borders, national campaigns are delivered by budget-constrained auctions, and retail supply is shared. That is spatial interference: a control DMA next to a treated one is partly treated, so the plain treated-minus-control contrast underestimates the global effect (or overstates it when treated DMAs steal sales). The paper's answer is the one geo practitioners use informally, cluster neighbouring DMAs so that each one's spillover neighbourhood touches few randomization units, and it quantifies the price: precision falls exponentially in the number of clusters a neighbourhood touches ($p^{\min}_i=2^{-d_\Pi(i)(1+\lceil r/\ell\rceil)}$). See [[Geo-Experiment Methodology - Overview]] and [[Chen et al 2023 - Supergeo Design - Overview]].
- **Carryover is adstock.** Media effects decay over weeks ([[Carryover (Adstock) Functional Forms]]). An on/off flighting test that switches every week contaminates each block with the previous block's adstock; this is temporal interference. The truncated estimator's radius $r$ is a data-driven washout: use a week's sales only if the cell has been in the same arm for the last $r$ weeks, with $r$ a few adstock half-lives. Theory says $r$ and the block length should both scale with the mixing time, and simulations suggest $r\approx\ell/2$. See [[Q - How Adstock Breaks Switchback and Sequential Test Assumptions]].
- **Geo-by-time designs.** With few DMAs (tens of clusters after grouping), a fixed geo split gives few independent units, while a national on/off switchback wastes the cross-section. Re-randomizing clusters of DMAs every few weeks multiplies the number of randomization units and, by Corollary 1, multiplies the two error rates instead of paying for both. It needs carryover short relative to the test (an absorbing state such as permanent customer acquisition makes $t_{\text{mix}}$ of order $T$, and then a fixed geo split is better).
- **Estimand.** The GATE is "everyone exposed, always" minus "nobody, never", the quantity an MMM or a budget decision needs, rather than the local contrast a naive geo test measures. Under a long-run carryover model it is still averaged over the test horizon, so it is a short-run effect when adstock is long.
- **Analysis.** Use the Hájek (self-normalised) estimator; HT's variance blows up when few cells have the required exposure history.

## Examples

See [[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator]] for worked exposure probabilities and [[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]] for an interpretive geo-by-week design.

### Limitations and open directions

- The clustering is taken as given; there is no algorithm that jointly chooses clusters and blocks for a given graph and mixing time beyond the corollaries.
- Transitions must be independent across units given treatments (Assumption 3); correlated state transitions (a joint Markov chain over all hotels) are left open.
- The theory covers HT, while the recommended estimator (Hájek) is studied only in simulation; at realistic $T$ the best-tuned difference in means can beat HT.
- $t_{\text{mix}}$ is unknown in practice; the tuning formulas need it or a proxy.
- Conflict-graph designs and the modified HT estimator they require are not covered (Remark 8).
- No variance estimator or confidence interval is given; the results are MSE bounds.
- The v6 abstract drops the earlier version's claim of a matching lower bound, and the v6 text read here states only upper bounds.

## Connections

- Extends [[Switchback Experiment Design and Analysis]] (Bojinov et al.: hard $m$-carryover window, minimax design, exact randomization tests) from one unit to a network, with soft geometric forgetting.
- Extends graph cluster randomization ([[Interference and Marketplace Experiments]]) to Markov dynamics.
- Design-based inference background: [[Randomization Inference - Overview]], [[Potential Outcomes Framework]].
- Why panel methods that assume no interference are fragile here: [[Synthetic Control Requirements]].
- Sequential-decision framing: [[Dynamic Treatment Regimes Framework]], [[Q - A Map of Sequential Decision Methods from Bandits to RLHF]].

## See Also

- [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]] — a paired geo design that tolerates budget interference but assumes away geographic spillover.
- [[Online Experimentation - Overview]] — the A/B testing context.
