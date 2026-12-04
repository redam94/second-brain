---
title: "Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover - Overview"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/overview
  - doc/paper
source: "[[raw/2501.14602 Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover.md]]"
source_location: "Whole paper, arXiv:2501.14602v1, main text pp. 1-34 (Sections 1-7) and supplement pp. S1-S2, S9-S11"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover"
doc_type: paper
status: ingested
depends_on:
  - "[[Switchback Experiment Design and Analysis]]"
  - "[[Interference and Marketplace Experiments]]"
used_by:
  - "[[Yu Ma Liu 2025 - Two-stage Time-series Design and Effect Definitions]]"
aliases:
  - "Minimax Optimal Design with Spillover and Carryover Effects"
  - Yu Ma Liu 2025
  - minimax spillover carryover design paper
---

# Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover - Overview

> [!summary]
> Yu, Ma and Liu (Tsinghua and Renmin; arXiv 2025) extend Bojinov, Simchi-Levi and Zhao's minimax switchback design from one unit to $N$ units that interfere. At each decision point a coin picks the population's treated probability ($q_1$ or $q_2$), and each unit is then treated with that probability; both stay fixed until the next decision point. Under $m$-period carryover and *stratified* interference (only the population's treated probabilities over the last $m+1$ periods matter), Horvitz-Thompson estimators target a **direct effect** (own treatment, share held fixed) and a **spillover effect** (share, own treatment held fixed). The minimax design picks the coin as a fair one (exactly when $q_1+q_2=1$ or as $N\to\infty$) and chooses decision points by a weighted worst-case risk; for $p>0$ it is either Bojinov et al.'s design or a new one with blocks of $p+1$. The estimators are asymptotically normal, conservative intervals exist, over-specifying the carryover order is safe, and a two-design test identifies the order.

## Overview

**Research question.** Vaccination campaigns, ride-sharing and e-commerce incentives, and education programmes all have both spillover (herd immunity, competition, peer effects) and carryover (immunity, learning persistence, lingering demand). Two-stage designs (Hudgens and Halloran) handle spillover in a cross-section; switchbacks (Bojinov et al. 2023) handle carryover for one unit, assigning the same treatment to all units at each time. No design jointly targeted direct and spillover effects under carryover in a multi-unit time series. What is the minimax optimal design for that problem, and how should the results be analysed?

**Answer.** Two contributions (Sec. 1):
1. A two-stage time-series design (first stage: treated probability per decision interval; second stage: unit treatments) and its minimax optimal version, minimising a weighted sum of the worst-case MSEs of direct and spillover estimators; it generalises Bojinov et al. and can differ from it when the carryover order is large or the direct effect is weighted heavily.
2. Asymptotics of the HT estimators (consistency and asymptotic normality as $NT\to\infty$ at suitable rates, including multi-center experiments), conservative variance estimators, behaviour under misspecified carryover order, and a test for the order; simulations and an application-based analysis built on stock-trading data show the design reduces risk.

## Main Content

### Headline numbers

| Setting | Result |
|---|---|
| Coin for the treated probability (Thm 1) | $r_{q_1}=r_{q_2}=0.5$ when $N\to\infty$ or $q_1+q_2=1$; for finite $N$ slightly above 0.5 (Fig. S1: about 0.56-0.62 at $N=1$ with $q_1=0.8,q_2=0.5$) |
| No carryover, $p=0$ (Cor. 1) | randomize every period, $\mathbb T^1=\{1,\dots,T\}$ |
| $\theta^*\le1/p$ (Cor. 1) | $\mathbb T_1^*=\{1,2p+1,3p+1,\dots\}$, the single-unit switchback of Bojinov et al. |
| $1/p<\theta^*\le(3p+2)/p^2$ (Cor. 1) | $\mathbb T_2^*=\{1,2p+2,3p+3,\dots\}$, blocks of $p+1$ |
| Simulated risk (Table 2) | minimax design lowers risk on average 19.7% vs randomizing every period and 3.7% vs blocks of $p+1$ |
| Coverage (Tables 3-4) | 95% intervals cover 0.934-0.969 single-center, 0.939-0.965 with 48 centers of 5 |
| Misspecified order (Thm 4) | $p>m$: unbiased, larger variance; $p<m$: asymptotic bias |
| Trading application (Tables 5-6) | $\mathbb T_2^*$ best: $\mathcal L(0.5,0.5)=0.368$ vs 0.396, 1.106, 0.388 |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1 (pp. 1-5) | motivation, related work, contributions | this note |
| Sec. 2-3.1 (pp. 6-13) | Assumptions 1-3, direct and spillover effects, two-stage assignment, HT estimators | [[Yu Ma Liu 2025 - Two-stage Time-series Design and Effect Definitions]] |
| Sec. 3.2, Table 1; Supp. B (pp. 13-18, S10) | objective, Assumption 4, Theorems 1-2, Corollary 1, $\theta^*$, Fig. S1 | [[Yu Ma Liu 2025 - Minimax Optimal Decision Points]] |
| Sec. 4 (pp. 18-23); Supp. S1-S2 | variances, multi-center, Assumptions 5-6, Theorems 3-4, order test | [[Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing]] |
| Sec. 5-7, Tables 2-6, Figs. 1-3 (pp. 23-33) | simulations, trading application, conclusion | [[Yu Ma Liu 2025 - Simulations and Trading Application]] |
| Supplement (pp. S3-S75) | variance formulas, proofs, Algorithm S1, more simulations | mostly not read |

### Related work (Sec. 1)

- **Interference.** Partial and stratified interference (Hudgens and Halloran; Tchetgen Tchetgen and VanderWeele; Liu and Hudgens), exposure mappings (Aronow and Samii), network interference (Leung), unknown interference (Sävje et al.).
- **Carryover.** Boruvka et al.; Bojinov and Shephard; Bojinov, Rambachan and Shephard; Viviano and Bradic. Carryover turns the design question from *how* to randomize into *when*.
- **Minimax designs.** Bojinov, Simchi-Levi and Zhao (2023) and Ni et al. (2023); a robust-optimization reading by Zhao (2024). Bojinov et al. assign all units identically at each time, i.e. a single-unit experiment.

### Relevance to marketing measurement

- **Spillover between DMAs and within them.** Stratified interference says an outcome depends on one's own exposure and on the *share* of the population exposed. In advertising that share matters: auction prices move with how many users a campaign targets, word of mouth and social proof grow with reach, and competitors react to market-wide pressure. A user-level ad-lift test at a single fixed share measures only the direct effect at that share. Randomizing the share itself (here $q_1$ vs $q_2$ over time) identifies the spillover effect, which is what a budget change actually moves. Across DMAs, the paper's multi-center version is partial interference: each geo is a center, spillover stays inside it, and centers are combined by size weights. See [[Geo-Experiment Methodology - Overview]] and [[Interference and Marketplace Experiments]].
- **Carryover is adstock.** The $m$-carryover assumption is a hard adstock window: sales at $t$ depend on exposure in the last $m+1$ periods ([[Carryover (Adstock) Functional Forms]]). The estimators keep a period only when the whole window has the same share and own treatment, a design-based washout. Set $p$ from the adstock length, erring above it (Theorem 4) but not far, because a larger $p$ throws away data; the two-design test can check whether carryover is longer than assumed.
- **Flighting schedules.** Corollary 1 says how often to re-randomize: never more often than the carryover length, with doubled first and last blocks, and with blocks of $p+1$ when the direct (per-user lift) effect is the priority or $N$ is large. See [[Q - How Adstock Breaks Switchback and Sequential Test Assumptions]].
- **Many geos beat a long single-geo test.** In simulation, single-center experiments with short $T$ under-covered badly, while splitting the same units into many independent centers kept coverage near 95%; in a single center, a longer test helped more than more units (Fig. 2).

## Examples

See [[Yu Ma Liu 2025 - Minimax Optimal Decision Points]] for Table 1 ($T=16$, $p=2$) and a worked $\theta^*$, and [[Yu Ma Liu 2025 - Simulations and Trading Application]] for an interpretive geo-saturation reading.

### Limitations and open directions

- Interference is only through the population's treated probability (stratified interference) and uses the *expected* share, not the realised one; general network interference is not covered.
- Only two treated probabilities $q_1,q_2$ are compared, and all units share the same probability at each time.
- Carryover is a hard window of known or bounded order; under-specification biases the estimators.
- The HT estimators weight outcome levels, so trends inflate variance (the simulations use $\alpha_t=\log t$; Table 2's Model 2 risks are an order of magnitude above Model 1's).
- Variances depend on cross-potential-outcome covariances that are not identifiable, so intervals are conservative.
- Exact formulas ($\gamma$ terms, variances, Algorithm S1) and all proofs are in the supplement, mostly not read here.
- Future work named by the authors: deterministic or stochastic optimization designs (Zhao), time-varying covariates, and relaxing stratified interference.

## Connections

- Generalises [[Switchback Experiment Design and Analysis]] (Bojinov et al.: $m$-carryover, minimax design $\{1,2m+1,3m+1,\dots\}$, order test) to $N$ interfering units; with $\theta^*\le1/p$ it returns the same design.
- The two-stage (saturation) idea comes from Hudgens and Halloran; see [[Interference and Marketplace Experiments]].
- Design-based inference: [[Randomization Inference - Overview]], [[Potential Outcomes Framework]].
- Companion approaches in this folder's neighbours: [[Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview]] (graph interference, Markov carryover) and [[Yang et al 2024 - Spatially Randomized Designs - Overview]] (mean-field spatial interference, model-based estimators).
- Panel methods that assume no interference: [[Synthetic Control Requirements]].

## See Also

- [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]] — a geo design without spillover or carryover modelling.
- [[Chen et al 2023 - Supergeo Design - Overview]] — choosing geo units.
- [[Online Experimentation - Overview]] — the A/B testing context.
