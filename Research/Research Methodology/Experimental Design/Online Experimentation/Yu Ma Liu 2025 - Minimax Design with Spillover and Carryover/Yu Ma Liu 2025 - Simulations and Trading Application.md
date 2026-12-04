---
title: "Yu Ma Liu 2025 - Simulations and Trading Application"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/application
  - doc/paper
source: "[[raw/2501.14602 Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover.md]]"
source_location: "Sec. 5.1 (Table 2), pp. 24-25; Sec. 5.2 (Table 3, Fig. 1, Table 4, Fig. 2), pp. 25-29; Sec. 5.3 (Fig. 3), pp. 29-30; Sec. 6 (Tables 5-6), pp. 31-33; Sec. 7, p. 33"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover"
doc_type: paper
status: ingested
depends_on:
  - "[[Yu Ma Liu 2025 - Minimax Optimal Decision Points]]"
  - "[[Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing]]"
used_by: []
aliases:
  - Yu Ma Liu 2025 Table 2
  - human vs algorithmic trader slippage experiment
---

# Yu Ma Liu 2025 - Simulations and Trading Application

> [!summary]
> In simulations with $q_1=0.6$, $q_2=0.4$, the minimax design had the lowest combined risk in every scenario, on average 19.7% below re-randomizing every period and 3.7% below blocks of $p+1$, with $\mathbb T_1^*$ or $\mathbb T_2^*$ winning exactly where $\theta^*$ predicts. HT estimators were nearly unbiased with slightly conservative variance estimates and 95% intervals covering 93-97%. Multi-center experiments gave stable coverage and much sharper carryover-order tests than a single center. In a synthetic experiment built from human-versus-algorithmic stock-trading data, the blocks-of-$p+1$ design $\mathbb T_2^*$ minimised risk.

## Overview

All simulations hold potential outcomes fixed and redraw only the assignment (1,000 times), matching the finite-population framework.

## Main Content

### Comparing designs (Sec. 5.1)

Designs: $\mathbb T_1^*=\{1,2p+1,3p+1,\dots,T-2p+1\}$, $\mathbb T_2^*=\{1,2p+2,3p+3,\dots,T-2p\}$, $\mathbb T^1$ (every period) and $\mathbb T^2$ (blocks of $p+1$), with the carryover order correctly specified.

- **Model 1 (worst case):** $Y_{i,t}(q\mathbf 1,\mathbf 1)=B$, $Y_{i,t}(q\mathbf 1,\mathbf 0)=-B$, $B=1$.
- **Model 2 (linear, time effects, noise):** $Y_{i,t}(q\mathbf 1,z\mathbf 1)=\alpha_t+\epsilon_{i,t}+\sum_{\Delta t=0}^m\{\delta^{(\Delta t)}_qI_{t-\Delta t}(q=q_1)+\delta^{(\Delta t)}_zI_{i,t-\Delta t}(z=1)+\delta^{(\Delta t)}_{q,z}I_{i,t-\Delta t}(q=q_1,z=1)\}$ with $\alpha_t=\log t$, $\epsilon_{i,t}\sim N(0,1)$ i.i.d., and all $\delta=1$ for $\Delta t\le m$, 0 otherwise.

**Table 2 (combined risk; bold in the paper marks the minimum).**

| Model | $p$ | $N$ | $T$ | Objective | $\theta^*$ | $\mathbb T^*$ | $\mathbb T_1^*$ | $\mathbb T_2^*$ | $\mathbb T^1$ | $\mathbb T^2$ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 20 | 100 | $\mathcal L(1,0)$ | 1.238 | $\mathbb T_2^*$ | 0.412 | **0.403** | 0.416 | 0.410 |
| | | | | $\mathcal L(0,1)$ | 0.296 | $\mathbb T_1^*$ | **0.351** | 0.382 | 0.354 | 0.388 |
| | | | | $\mathcal L(0.5,0.5)$ | 0.722 | $\mathbb T_1^*$ | **0.382** | 0.392 | 0.385 | 0.399 |
| 1 | 2 | 20 | 160 | $\mathcal L(1,0)$ | 1.238 | $\mathbb T_2^*$ | 0.526 | **0.497** | 0.854 | 0.504 |
| | | | | $\mathcal L(0,1)$ | 0.296 | $\mathbb T_1^*$ | **0.447** | 0.455 | 0.634 | 0.459 |
| | | | | $\mathcal L(0.5,0.5)$ | 0.722 | $\mathbb T_2^*$ | 0.487 | **0.476** | 0.744 | 0.481 |
| 2 | 1 | 20 | 100 | $\mathcal L(1,0)$ | 1.238 | $\mathbb T_2^*$ | 2.949 | **2.895** | 3.003 | 2.954 |
| | | | | $\mathcal L(0,1)$ | 0.296 | $\mathbb T_1^*$ | **15.335** | 16.502 | 15.530 | 16.940 |
| | | | | $\mathcal L(0.5,0.5)$ | 0.722 | $\mathbb T_1^*$ | **9.142** | 9.698 | 9.266 | 9.947 |
| 2 | 2 | 20 | 160 | $\mathcal L(1,0)$ | 1.238 | $\mathbb T_2^*$ | 6.876 | **6.471** | 13.975 | 6.566 |
| | | | | $\mathcal L(0,1)$ | 0.296 | $\mathbb T_1^*$ | **30.685** | 31.007 | 43.367 | 31.412 |
| | | | | $\mathcal L(0.5,0.5)$ | 0.722 | $\mathbb T_2^*$ | 18.781 | **18.739** | 28.671 | 18.989 |

The $\theta^*=0.722$ rows switch design between $p=1$ ($\le1/p=1$, so $\mathbb T_1^*$) and $p=2$ ($>1/p=0.5$, so $\mathbb T_2^*$), as Corollary 1 predicts. Re-randomizing every period is worst when carryover is longer ($p=2$).

### Inference (Sec. 5.2)

Model 2 under $\mathbb T_1^*$ (results for $\mathbb T_2^*$ in the supplement), with three cases: correct ($p=m=2$), over-specified ($p=3>m=2$) and under-specified ($p=1<m=2$).

**Table 3 (single center, $\mathbb T_1^*$; true values $\tau^d(q_1)=6$, $\tau^d(q_2)=3$, $\tau^s(1)=6$, $\tau^s(0)=3$).** Variance / conservative estimate / coverage of 95% intervals:

| $N$ | $T$ | $p$ | $\tau^d(q_1)$ | $\tau^d(q_2)$ | $\tau^s(1)$ | $\tau^s(0)$ |
|---|---|---|---|---|---|---|
| 10 | 480 | 2 | 3.20 / 3.16 / 0.953 | 1.33 / 1.40 / 0.956 | 9.21 / 10.66 / 0.969 | 3.98 / 4.13 / 0.955 |
| 10 | 480 | 3 | 4.44 / 4.76 / 0.955 | 1.99 / 2.09 / 0.946 | 14.99 / 16.05 / 0.953 | 6.21 / 6.21 / 0.960 |
| 20 | 480 | 2 | 1.84 / 1.95 / 0.950 | 0.75 / 0.78 / 0.952 | 8.68 / 9.78 / 0.964 | 3.18 / 3.62 / 0.963 |
| 20 | 480 | 3 | 2.94 / 2.96 / 0.944 | 1.20 / 1.18 / 0.940 | 13.77 / 14.76 / 0.959 | 5.28 / 5.42 / 0.953 |
| 20 | 720 | 2 | 1.43 / 1.38 / 0.939 | 0.56 / 0.56 / 0.934 | 6.93 / 7.01 / 0.949 | 2.66 / 2.70 / 0.949 |
| 20 | 720 | 3 | 1.94 / 2.04 / 0.950 | 0.81 / 0.85 / 0.953 | 9.32 / 10.46 / 0.962 | 3.56 / 4.04 / 0.965 |

Biases are at most 0.11 in absolute value. Over-specification ($p=3$) raises variance, as Theorem 4 says. In the under-specified case, Q-Q plots ($N=10$, $T=480$; Fig. 1) still look normal.

**Table 4 (48 centers of 5 units, $\mathbb T_1^*$).** Variances are far smaller (for example $\tau^d(q_1)$: 0.38 at $T=120$, $p=2$; 0.11 at $T=480$), estimates close to them, coverage 0.939-0.965.

**Coverage vs size (Fig. 2, $p=2$).** Multi-center experiments keep coverage near 95% across $N$ and $T$. A single center with short $T$ under-covers well below 95%. In a single center, a longer $T$ helps coverage more than a larger $N$, so the authors advise extending duration before adding participants.

### Order identification (Sec. 5.3, Fig. 3)

True $m=2$. In a single center, p-values for $H_0:m\le2$ stay high, while those for $H_0:m\le1$ fall only slowly as $T$ or $N$ grow (still well above 0.05 at the largest sizes shown). With multiple centers the $m\le1$ p-values drop below 0.05 quickly, correctly rejecting.

### Trading application (Sec. 6)

> [!definition] Application-based design (Yu Ma Liu 2025, Sec. 6)
> Data from Bojinov and Shephard (2019): 2016 trading in 10 markets across the US, Europe and Asia. Each trade goes to trader "A" or "B" (a human and an algorithmic trader, identities confidential) by an i.i.d. Bernoulli draw with probability of "A" equal to $q_1=0.75$ or $q_2=0.5$; three markets switched probability mid-year. Outcome: slippage (quoted minus traded price, a liquidity measure). Stratified interference is motivated by evidence (Brogaard et al. 2024) that the mix of human and algorithmic traders affects market quality.

^yuma2025-trading

A model with a linear time trend and lagged indicators for $q=q_1$, the share of "A" trades and their interaction ($p=2$) was fitted to the data; synthetic outcomes were then generated from the fitted coefficients plus $N(0,1)$ noise for $N=10$ markets and the last $T=244$ of 247 time points.

**Table 5 (combined risk).**

| Objective | $\theta^*$ | $\mathbb T^*$ | $\mathbb T_1^*$ | $\mathbb T_2^*$ | $\mathbb T^1$ | $\mathbb T^2$ |
|---|---|---|---|---|---|---|
| $\mathcal L(1,0)$ | 1.763 | $\mathbb T_2^*$ | 0.265 | **0.225** | 0.981 | 0.239 |
| $\mathcal L(0,1)$ | 0.902 | $\mathbb T_2^*$ | 0.528 | **0.510** | 1.230 | 0.537 |
| $\mathcal L(0.5,0.5)$ | 1.221 | $\mathbb T_2^*$ | 0.396 | **0.368** | 1.106 | 0.388 |

**Table 6 (under $\mathbb T_2^*$, 1,000 replications).**

| Estimand | True value | Bias | Variance | Conservative estimate | Coverage |
|---|---|---|---|---|---|
| $\tau^d(0.75)$ | -0.994 | -0.009 | 0.143 | 0.154 | 0.932 |
| $\tau^d(0.5)$ | -0.737 | -0.007 | 0.089 | 0.087 | 0.930 |
| $\tau^s(1)$ | -0.547 | 0.007 | 0.108 | 0.118 | 0.946 |
| $\tau^s(0)$ | -0.290 | 0.009 | 0.416 | 0.396 | 0.956 |

The authors read this as consistent estimation, negligible bias, conservative variance estimates and near-nominal coverage; two of the four estimates are in fact slightly below the Monte Carlo variances.

### Conclusion (Sec. 7)

The authors position the design for vaccination programmes with herd immunity, incentive strategies on digital platforms and education with peer effects and persistence, and list as future work optimization-based designs (Zhao 2024), time-varying covariates, and weaker interference assumptions.

## Examples

*Interpretive illustration, not from the paper.* Read Table 2's Model 2 rows as a campaign with a time trend: re-randomizing exposure every period ($\mathbb T^1$) roughly doubles the direct-effect risk relative to the minimax schedule when carryover spans two periods (13.975 vs 6.471). For a geo programme that toggles ad saturation weekly while adstock lasts two to three weeks, the analogue is to hold each saturation level for about $p+1$ weeks.

## Connections

- Tests the theory in [[Yu Ma Liu 2025 - Minimax Optimal Decision Points]] and [[Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing]].
- The trading data and slippage outcome are those of Bojinov and Shephard, also behind the single-unit analysis in [[Switchback Experiment Design and Analysis]].
- Compare simulation evidence in [[Jia Kallus Yu 2023 - Hotel Network Simulations]] and [[Yang et al 2024 - Simulations and Didi Subsidy Experiment]].

## See Also

- [[Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover - Overview]]
- [[Geo-Experiment Methodology - Overview]]
