---
title: "Yu Ma Liu 2025 - Two-stage Time-series Design and Effect Definitions"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/definition
  - doc/paper
source: "[[raw/2501.14602 Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover.md]]"
source_location: "Sec. 2.1 (Assumptions 1-3, Remark), pp. 6-9; Sec. 2.2 (direct and spillover effects), pp. 9-10; Sec. 2.3 (assignment mechanism, Remarks), pp. 10-12; Sec. 3.1 (HT estimators), pp. 12-13"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover"
doc_type: paper
status: ingested
depends_on:
  - "[[Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover - Overview]]"
  - "[[Potential Outcomes Framework]]"
  - "[[Switchback Experiment Design and Analysis]]"
used_by:
  - "[[Yu Ma Liu 2025 - Minimax Optimal Decision Points]]"
  - "[[Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing]]"
aliases:
  - stratified interference with carryover
  - direct and spillover effects under carryover
  - two-stage switchback design
---

# Yu Ma Liu 2025 - Two-stage Time-series Design and Effect Definitions

> [!summary]
> $N$ units are observed for $T$ periods. Outcomes depend only on the last $m+1$ periods of treatment (carryover) and on others only through the population's treated probability over that window (stratified interference). The **direct effect** compares treated and untreated histories at a fixed treated probability; the **spillover effect** compares treated probabilities $q_1$ and $q_2$ at a fixed own treatment. A two-stage design draws, at each decision point, the treated probability and then each unit's treatment, both held until the next decision point. Horvitz-Thompson estimators keep a unit-period only if its whole $(p+1)$-period window matches the target history.

## Overview

The construction merges two familiar designs: a two-stage (randomized-saturation) design across units and a switchback over time. The time dimension is what makes the HT weights depend on *when* randomization happens, which is why the optimal design in [[Yu Ma Liu 2025 - Minimax Optimal Decision Points]] is a choice of decision points.

## Main Content

### Assumptions

The running example is a public-health programme: $N$ participants over $T$ days, $Z_{i,t}=1$ if participant $i$ takes a new medication on day $t$; the medication protects others (spillover) and has lasting effects such as immunity (carryover). Potential outcomes $Y_{i,t}(\mathbf Z_{1:N,1:T})$ are fixed (finite population).

> [!definition] Assumptions 1-3: non-anticipativity, m-carryover, stratified interference (Yu Ma Liu 2025)
> 1. **Non-anticipativity:** outcomes at $t$ do not depend on assignments after $t$, so write $Y_{i,t}(\mathbf Z_{1:N,1:t})$.
> 2. **$m$-carryover:** for $t\ge m+1$, $Y_{i,t}$ depends only on $\mathbf Z_{1:N,(t-m):t}$.
> 3. **Stratified interference:** for $t\in[m+1,T]$, $Y_{i,t}(\mathbf Z_{1:N,(t-m):t})=Y_{i,t}(\mathbf Z'_{1:N,(t-m):t})$ whenever $\mathbf Z_{i,(t-m):t}=\mathbf Z'_{i,(t-m):t}$ and $\mathbb E(N^{-1}\sum_jZ_{j,t'})=\mathbb E(N^{-1}\sum_jZ'_{j,t'})$ for all $t'\in[t-m,t]$.
>
> With all units sharing a treated probability $Q_t=\mathbb E(Z_{i,t})$, outcomes reduce to $Y_{i,t}(\mathbf Q_{(t-m):t},\mathbf Z_{i,(t-m):t})$. The analyst specifies an order $p$ (ideally $p=m$; Theorem 4 covers $p\ne m$).

^yuma2025-assumptions

The authors note that the realised share $N^{-1}\sum_jZ_{j,t}$ may suit some applications better than its expectation, and that the difference is negligible for large $N$.

### Estimands

> [!definition] Direct and spillover effects (Yu Ma Liu 2025, Sec. 2.2)
> For $0<q_1,q_2<1$, writing $\mathbf 1,\mathbf 0$ for vectors of length $p+1$,
> $$
> \tau^d_i(q)=\frac{1}{T-p}\sum_{t=p+1}^T\big\{Y_{i,t}(q\mathbf 1,\mathbf 1)-Y_{i,t}(q\mathbf 1,\mathbf 0)\big\},\quad q\in\{q_1,q_2\},
> $$
> $$
> \tau^s_i(z)=\frac{1}{T-p}\sum_{t=p+1}^T\big\{Y_{i,t}(q_1\mathbf 1,z\mathbf 1)-Y_{i,t}(q_2\mathbf 1,z\mathbf 1)\big\},\quad z\in\{0,1\},
> $$
> and the population effects are $\tau^d(q)=N^{-1}\sum_i\tau^d_i(q)$ and $\tau^s(z)=N^{-1}\sum_i\tau^s_i(z)$: the lag-$p$ effect of sustained own treatment at a sustained share, and of a sustained share at sustained own treatment.

^yuma2025-estimands

### Assignment mechanism

> [!definition] Two-stage time-series assignment (Yu Ma Liu 2025, Sec. 2.3)
> Choose decision points $1=t_0<t_1<\dots<t_L\le T$ (with $t_{L+1}=T+1$), splitting $[T]$ into intervals $[t_l,t_{l+1}-1]$. At each $t_l$, independently:
> 1. draw the treated probability $Q_{t_l}\in\{q_1,q_2\}$ with probabilities $r_{q_1}$ and $r_{q_2}=1-r_{q_1}$;
> 2. draw $Z_{i,t_l}\sim\mathrm{Bernoulli}(Q_{t_l})$ independently for each unit.
>
> Both stay fixed through the interval. The set $\mathbb T=\{t_0,\dots,t_L\}$ is called the design.

^yuma2025-assignment

Common designs are $\mathbb T^1=\{1,2,\dots,T\}$ (re-randomize every period) and $\mathbb T^2=\{1,p+2,2p+3,\dots\}$ (blocks of length $p+1$). The authors stress that, unlike a cross-sectional two-stage experiment (randomize clusters, then units within treated clusters) or a switchback that only flips states, this design runs over a time series and chooses *when* to allocate, in order to minimise worst-case risk including that of spillover effects. A completely randomized version of stage 2 is possible but complicates the variances.

### Horvitz-Thompson estimators

> [!definition] HT estimators of direct and spillover effects (Yu Ma Liu 2025, Sec. 3.1)
> Let $I_{i,t}(\mathbf Q_{(t-p):t},\mathbf Z_{i,(t-p):t})$ indicate that the treated probabilities and unit $i$'s treatments over the last $p+1$ periods equal a target history, with probability $\mathrm{pr}_{i,t}(\cdot)$ known from the design. Then
> $$
> \hat\tau^d_i(q)=\frac{1}{T-p}\sum_{t=p+1}^T\left\{Y_{i,t}\frac{I_{i,t}(q\mathbf 1,\mathbf 1)}{\mathrm{pr}_{i,t}(q\mathbf 1,\mathbf 1)}-Y_{i,t}\frac{I_{i,t}(q\mathbf 1,\mathbf 0)}{\mathrm{pr}_{i,t}(q\mathbf 1,\mathbf 0)}\right\},
> $$
> $$
> \hat\tau^s_i(z)=\frac{1}{T-p}\sum_{t=p+1}^T\left\{Y_{i,t}\frac{I_{i,t}(q_1\mathbf 1,z\mathbf 1)}{\mathrm{pr}_{i,t}(q_1\mathbf 1,z\mathbf 1)}-Y_{i,t}\frac{I_{i,t}(q_2\mathbf 1,z\mathbf 1)}{\mathrm{pr}_{i,t}(q_2\mathbf 1,z\mathbf 1)}\right\},
> $$
> averaged over units to give $\hat\tau^d(q)$ and $\hat\tau^s(z)$. Both are unbiased because $\mathbb E[I_{i,t}]=\mathrm{pr}_{i,t}$.

^yuma2025-ht

(The printed direct-effect estimator writes $q_1$ inside the indicators while indexing by $q\in\{q_1,q_2\}$; the generic $q$ is meant.)

## Examples

*Interpretive illustration, not from the paper.* With $p=1$, $r_{q_1}=0.5$ and a design that re-randomizes every period, a unit-period counts toward $\hat\tau^d(q_1)$ as treated only if both the current and previous period drew $q_1$ (probability $0.5^2$) and the unit was treated both times (probability $q_1^2$). With $q_1=0.6$ that is $0.25\times0.36=0.09$, so weights of about 11. Holding assignments for two periods makes the window fall inside one interval more often, raising that probability and lowering the weights, at the cost of fewer independent draws; the optimal design balances the two.

## Connections

- The estimands extend the lag-$m$ effects of [[Switchback Experiment Design and Analysis]] to direct and spillover components, and the cross-sectional two-stage effects discussed in [[Interference and Marketplace Experiments]] to time series.
- Exposure through a share is a low-dimensional exposure mapping, like the mean-field term in [[Yang et al 2024 - Spatial Designs and Mean-field Interference Models]].
- Used by [[Yu Ma Liu 2025 - Minimax Optimal Decision Points]] and [[Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing]].

## See Also

- [[Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover - Overview]]
- [[Carryover (Adstock) Functional Forms]] — the media-model counterpart of $m$-carryover.
