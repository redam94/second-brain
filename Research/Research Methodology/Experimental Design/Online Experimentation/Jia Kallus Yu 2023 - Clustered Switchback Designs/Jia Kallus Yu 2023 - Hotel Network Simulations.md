---
title: "Jia Kallus Yu 2023 - Hotel Network Simulations"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/application
  - doc/paper
source: "[[raw/2312.15574 Jia Kallus Yu 2023 - Clustered Switchback Designs.md]]"
source_location: "Sec. 4: 4.1 hotel occupancy model, 4.2 networks (Table 3, Figs. 4-6), 4.3 synthetic network results (Figs. 7-11, Table 4), 4.4 D.C. hotel network results (Figs. 12-16, summary of insights), pp. 19-28"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Jia Kallus Yu 2023 - Clustered Switchback Designs"
doc_type: paper
status: ingested
depends_on:
  - "[[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator]]"
  - "[[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]]"
used_by: []
aliases:
  - hotel occupancy simulation for clustered switchbacks
  - Washington DC hotel network experiment simulation
---

# Jia Kallus Yu 2023 - Hotel Network Simulations

> [!summary]
> In a simulated hotel-booking platform where letting a hotel post high-resolution photos raises its own bookings and lowers its neighbours', the clustered switchback with the HT estimator reached a best MSE of 0.054, against 0.130 for a pure switchback (2.39 times higher) and 1.534 for pure spatial clustering (28.2 times higher), on a 100-hotel synthetic network over $T=10{,}000$ rounds. The self-normalised Hájek estimator dominated both HT and difference in means, with a median variance 60 times lower than HT; on the 169-hotel Washington D.C. network its MSE stayed below 0.02, roughly 40 times below HT. Every estimator had an interior sweet spot in block length, and a recency radius of about half the block length was a robust default.

## Overview

The case study follows the rental-marketplace scenario of Farias et al. A platform such as TripAdvisor considers letting hotels upload high-resolution images, which may raise interest and bookings but costs datacenter capacity. Treated hotels upload high-resolution images, control hotels keep low resolution. Besides the direct effect on the treated hotel, competition creates an indirect effect that *lowers* bookings at neighbouring hotels.

## Main Content

### Hotel occupancy model (Section 4.1)

Hotel $i$'s state $S_{it}\in\{0,1,\dots,m_i\}$ is its occupancy, a random walk capped at capacity $m_i$. With probability $\lambda^l_{it}$ the state does not change. Arrival and departure intensities are $\lambda^a_{it}=\sigma(\alpha_{it}+\beta_{it}W_{it}-\gamma_{it}C_{it})$ (sigmoid $\sigma$) and $\lambda^d_{it}\in[0,1]$, where $C_{it}$ is the competition term: the fraction of $i$'s neighbours (excluding $i$) treated at $t$, clipped to $[0.25,0.75]$ (the paper prints it as $\min\{0.25,\max(0.75,\cdot)\}$ and describes it as projected into $[0.25,0.75]$). For interior states $s\in\{1,\dots,m_i-1\}$:

$$
\mathbb P(S_{i,t+1}=s+1\mid S_{it}=s)=\frac{(1-\lambda^l_{it})\lambda^a_{it}}{\lambda^d_{it}+\lambda^a_{it}}=:p^a_{it},\qquad \mathbb P(S_{i,t+1}=s-1\mid S_{it}=s)=\frac{(1-\lambda^l_{it})\lambda^d_{it}}{\lambda^d_{it}+\lambda^a_{it}}=:p^d_{it},
$$

and the state stays put with probability $1-p^a_{it}-p^d_{it}=\lambda^l_{it}$; at the boundaries $0$ and $m_i$ the walk can only move inward. The outcome is the platform's profit, a fixed listing fee plus a per-occupant commission:

$$
Y_{it}=a_i+b_{it}S_{it}.
$$

Capacities $m_i$ are known; the other parameters are unknown and drawn independently as $\lambda^l_{it}=0.1$, $\lambda^d_{it}\sim U[0,1]$, $\alpha_{it}\sim N(-5,2)$, $\beta_{it}\sim N(10,4)$, $\gamma_{it}\sim U[0,0.5\beta_{it}]$, $a_i\sim U[0,1]$, $b_{it}\sim U[1,1.2]$, with initial occupancy uniform on $[0,m_i]$.

Because $C_{it}$ is clipped, there is network interference only once at least a quarter of the neighbours are treated, and having at least three quarters treated is equivalent to all being treated. Transitions are correlated across hotels only through treatments; states evolve independently, as Assumption 3 requires (correlated transitions are left for future work).

### Networks (Section 4.2)

1. **Synthetic.** $n=100$ hotels placed uniformly in the unit square, neighbours if their Euclidean distance is below $\kappa=0.2$, all capacities $m=30$.
2. **Washington D.C.** 169 hotels from the D.C. Geographic Information System (Office of the Chief Technology Officer). Capacity (maximum rooms) was available for 141; the other 28 were resampled with replacement from those, and capacities were divided by 10 to keep the state space small. Coordinates are scaled to the unit square. The text first gives $\kappa=0.035$ (about a 10-minute walk) and then uses an edge when the distance is at most $\kappa=0.1$, which is the graph summarised in Table 3.

| Statistic (D.C. graph, $\kappa=0.1$) | Value |
|---|---|
| Nodes | 169 |
| Edges | 4,332 |
| Mean degree | 51.3 |
| Median degree | 56 |
| Std. degree | 30.3 |
| Min / max degree | 0 / 95 |
| 10th / 90th percentile degree | 8 / 87 |
| Isolated nodes | 6 (3.6%) |
| Connected components | 7 |

The degree distribution is right-skewed and heterogeneous, reflecting dense downtown hotels and a few isolated peripheral ones.

The design has a block length $\ell$ and a spatial cluster width $s$ (a $(1/s)\times(1/s)$ grid); the extremes are a pure switchback and a pure spatial cluster-randomized design. The HT and Hájek estimators use a misspecified exposure mapping with recency $r$ (often reported as the fraction $f_r=r/\ell$) and the $\delta$-FNE threshold $\delta$; for $\delta\le0.25$ the spatial exposure mapping is correctly specified. The difference-in-means (DM) estimator discards a burn-in $b$ after each switch ($f_b=b/\ell$).

### Synthetic network results (Section 4.3)

Setting: $n=100$, $T=10{,}000$, $\delta=0.2$.

- **Design comparison (Fig. 7).** At equal numbers of spatio-temporal clusters $K=(1/s)^2(T/\ell)$, with HT tuned over all parameters, the best MSE was **0.054** for the joint design, **0.130** for pure temporal (2.39 times higher) and **1.534** for pure spatial (28.2 times higher). The gain is not just from having more clusters.
- **Recency (Fig. 8, $1/s=4$).** For fixed $\ell$, MSE is U-shaped in $f_r$: a short recency window leaves carryover from the previous block (bias), a long one discards most observations (variance). The optimum $f_r^*$ lies in $[0.5,1.0]$ for all block lengths shown, so $r\approx\ell/2$ is a robust choice. For fixed $f_r$, longer blocks first reduce MSE (less boundary contamination) and then raise it once $T/\ell$ is too small to average out noise.
- **Spatial granularity (Fig. 9, $\ell=100$).** Increasing $1/s$ from 1 to 4 cuts bias and MSE; beyond 4 variance rises because clusters hold fewer units. The sweet spot is $1/s\in\{3,4\}$ for this network, and granularity matters more than the recency fraction.
- **Joint heatmaps (Fig. 10).** Over $1/s\in\{1,\dots,8\}$ and $\ell\in\{40,\dots,1000\}$, HT's MSE is smallest at intermediate $\ell$ (about 200-400) and moderate $1/s$ (about 3-5); Hájek shows the same pattern at substantially lower MSE.
- **Estimators (Fig. 11, $1/s=3$).** Hájek uniformly dominates HT; at $\ell=100$, $f_r=0.5$ its MSE is about an order of magnitude smaller. DM with no burn-in has the lowest MSE among DM variants at large $\ell$ ($\ge200$), where carryover dies within a block, but is badly biased at small $\ell$ ($\le60$). At $r=40$ the variance ratio $\mathrm{Var}[\hat\tau_{HT}]/\mathrm{Var}[\hat\tau_{\text{Hájek}}]$ ranged from 5 to 1028 (median 60) with bias ratio near 1: the self-normalising denominator corrects for treated/control imbalance when there are few blocks.

| Theoretical prediction | Empirical finding (Table 4) | Status |
|---|---|---|
| Joint beats pure temporal | joint MSE 2.4 times lower | confirmed (Fig. 7) |
| Joint beats pure spatial | joint MSE 28 times lower | confirmed (Fig. 7) |
| HT beats DM asymptotically | HT beats DM only at small $\ell$ | finite-sample caveat (Fig. 11) |
| MSE U-shaped in $\ell$ | sweet spot at $\ell\approx200$-400 | confirmed (Figs. 10-11) |
| Bias-variance trade-off in $r$ | U-shaped MSE in $r$ | confirmed (Fig. 8) |
| Hájek behaves like an HT variant | Hájek median 60 times lower variance | consistent (Fig. 11) |

The joint design cut MSE by 58% relative to the pure switchback and 97% relative to pure spatial clustering at their optima. Theory says HT beats DM as $T\to\infty$, but at $T=10{,}000$ the best-tuned DM beat HT for $\ell\ge80$ (fewer than 125 blocks).

### D.C. hotel network results (Section 4.4)

Setting: $T=10{,}000$, true GATE by Monte Carlo, $1/s\in\{10,20,30\}$, $\ell\in\{20,40,60,80,100\}$.

- **Spatio-temporal designs (Figs. 12-13, $1/s=10$, $\delta=0.2$).** For all three estimators bias and MSE fall as $\ell$ grows. For Hájek and DM the MSE is mainly bias; for HT it is mainly variance.
- **Switchback only (Fig. 14, one cluster, $\ell\in\{20,40,\dots,4000\}$).** DM without burn-in is badly biased at small $\ell$; larger burn-in cuts bias but discards data. The MSE has a sweet spot in $\ell$ and a moderate burn-in ($b\approx0.1\ell$) is best.
- **HT (Fig. 15).** Highly sensitive to $r$: small $r$ gives bias, large $r$ inflates variance through near-zero inclusion probabilities. Its MSE reaches 0.8.
- **Hájek (Fig. 16).** MSE uniformly below 0.02, roughly 40 times lower than HT at comparable settings.

**Summary of insights.** (1) MSE: Hájek much smaller than HT, which is smaller than DM, often by an order of magnitude. (2) Every estimator has an interior optimum in $(\ell,r,b)$: the optimal $\ell$ balances washout (long blocks) against sample efficiency (short blocks), and the optimal $r$ balances bias against variance and scales roughly linearly with $\ell$. (3) Adding spatial clusters ($1/s>1$) helps, with diminishing returns beyond about $1/s\approx20$.

## Examples

> [!example] Default settings the authors recommend
> Randomize spatial cells crossed with time blocks; pick the block length near the sweet spot where carryover has washed out but many blocks remain; analyse with the truncated Hájek estimator with recency $f_r\approx0.5$ (that is, use an observation only if its neighbourhood has had the same arm for the last half block). If you use difference in means instead, drop a burn-in of about 10% of each block.

## Connections

- The burn-in DM estimator is Hu and Wager's; the exact-window HT estimator is the switchback estimator of [[Switchback Experiment Design and Analysis]].
- The finding that the self-normalised estimator wins in finite samples mirrors survey-sampling experience with Hájek versus Horvitz-Thompson; see [[Frequentist Causal Estimation]].
- The geographic network with spillover between nearby hotels is the same structure as spillover between neighbouring DMAs in a geo test ([[Geo-Experiment Methodology - Overview]]).

## See Also

- [[Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview]] — the paper on one page.
- [[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]] — the theory these simulations test.
