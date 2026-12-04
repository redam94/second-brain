---
title: "Yang et al 2024 - Spatial Designs and Mean-field Interference Models"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/definition
  - doc/paper
source: "[[raw/2403.11400 Yang et al 2024 - Spatially Randomized Designs.md]]"
source_location: "Sec. 2.1 (ATE, test (1), designs, mean-field approximation), pp. 3-5; Sec. 2.2 (models (2)-(3), estimators (4)-(5), semiparametric model (6), DR estimating function (7)), pp. 5-6; Algorithm 1, p. 7"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Yang et al 2024 - Spatially Randomized Designs"
doc_type: paper
status: ingested
depends_on:
  - "[[Yang et al 2024 - Spatially Randomized Designs - Overview]]"
  - "[[Potential Outcomes Framework]]"
  - "[[Interference and Marketplace Experiments]]"
used_by:
  - "[[Yang et al 2024 - MSE, Power and Optimal Cluster Size]]"
  - "[[Yang et al 2024 - Dynamic Setting with Carryover]]"
aliases:
  - global vs individual vs cluster randomized design
  - mean-field spatial interference model
  - Yang et al 2024 DR estimator
---

# Yang et al 2024 - Spatial Designs and Mean-field Interference Models

> [!summary]
> A city is split into $R$ spatial units observed over $N$ independent days. The estimand is the ATE summed over units, "treat every unit" minus "treat none". Three designs assign treatment: global (all units share one coin per day), individual-randomized (one coin per unit) and cluster-randomized (one coin per cluster of neighbouring units). Interference enters through the share $\bar A_{i,\iota}$ of treated interference neighbours. Under a linear model the ATE is $\sum_\iota(\gamma_\iota+\theta_\iota)$ and is estimated by OLS; under a semiparametric model it is estimated by a cross-fitted doubly robust estimator whose weight is the probability that a unit and its neighbourhood are all in arm $a$.

## Overview

The point of the setup is that the global design confounds the direct and spillover effects into one coefficient but needs no model of interference, while spatial designs let both be estimated, at the cost of modelling the spillover. Interior units of a cluster behave as if under a global design; boundary units carry the information that separates direct from spillover effects.

## Main Content

### Estimand and test

> [!definition] Spatial ATE (Yang et al 2024, Sec. 2.1)
> With $Y_\iota(\boldsymbol a)$ the potential daily outcome of unit $\iota\in\{1,\dots,R\}$ under the city-wide assignment $\boldsymbol a\in\{0,1\}^R$,
> $$
> \tau=\sum_{\iota=1}^R\mathbb E\{Y_\iota(\mathbf 1_R)-Y_\iota(\mathbf 0_R)\},
> $$
> and the one-sided test is $H_0:\tau\le0$ vs $H_1:\tau>0$ (1). Data are $(O_{i,\iota},A_{i,\iota},Y_{i,\iota})$ for days $i=1,\dots,N$, with covariates $O$ (for example the number of active drivers) and consistency $Y_{i,\iota}=Y_{i,\iota}(\boldsymbol A_i)$.

^yang2024-ate

The ATE is a sum, not an average, over units. In the nondynamic setting days are independent, so there is no carryover from one day to the next.

### The three designs

> [!definition] Global, individual-randomized and cluster-randomized designs (Yang et al 2024, Sec. 2.1)
> - **Global:** $A_{i,1}=\dots=A_{i,R}$ on each day $i$.
> - **Individual-randomized:** each $A_{i,\iota}$ is drawn independently with probability $p_\iota$.
> - **Cluster-randomized:** units are grouped by spatial proximity into $m$ non-overlapping clusters $\mathcal C_1,\dots,\mathcal C_m$ (for example by community detection or hierarchical clustering); all units in $\mathcal C_j$ share $A_i^{(j)}$, drawn independently with probability $p^{(j)}$.
>
> The individual design is the cluster design with $m=R$ and $\mathcal C_j=\{j\}$.

^yang2024-designs

### Mean-field interference

> [!definition] Interference neighbours and mean-field exposure (Yang et al 2024, Sec. 2.1)
> Each unit $\iota$ has an interference neighbour set $\mathcal N_\iota$ of size $n_\iota$ (heterogeneous across units; it can be identified with methods of Yuan, Altenburger and Kooti or Zhang, Yang and Yao). The general interference term $f_{\theta_\iota}(\{A_{i,j}\}_{j\in\mathcal N_\iota})$ is approximated by the neighbourhood treatment share
> $$
> \bar A_{i,\iota}=n_\iota^{-1}\sum_{k\in\mathcal N_\iota}A_{i,k}.
> $$

^yang2024-meanfield

### Parametric model and OLS estimators

> [!definition] Linear mean-field model (Yang et al 2024, Eqs. 2-3)
> $$
> Y_{i,\iota}=\alpha_\iota+O_{i,\iota}^\top\beta_\iota+\gamma_\iota A_{i,\iota}+\theta_\iota\bar A_{i,\iota}+e_{i,\iota},
> $$
> with errors of mean zero, independent over days, correlated across space, and independent of covariates and treatments. A neighbourhood-average covariate $\bar O_{i,\iota}$ may be added. Under the global design $\bar A_{i,\iota}=A_{i,\iota}=A_i$, so the model collapses to $Y_{i,\iota}=\alpha_\iota+O_{i,\iota}^\top\beta_\iota+\gamma^g_\iota A_i+e_{i,\iota}$ with $\gamma^g_\iota=\gamma_\iota+\theta_\iota$, and
> $$
> \tau=\sum_\iota\gamma^g_\iota=\sum_\iota(\gamma_\iota+\theta_\iota).
> $$

^yang2024-linear-model

The OLS estimators take the treatment coefficients unit by unit and sum them:

- **Global (Eq. 4):** $\hat\tau^g=\sum_\iota u_3^\top\big(\sum_iZ^g_{i,\iota}Z^{g\top}_{i,\iota}\big)^{-1}\big(\sum_iZ^g_{i,\iota}Y_{i,\iota}\big)$ with $Z^g=(1,O^\top,A_i)^\top$ and $u_3$ picking the treatment coefficient.
- **Individual (Eq. 5):** regress on $Z^i=(1,O^\top,A,\bar A)^\top$ and sum $\hat\gamma^i_\iota+\hat\theta^i_\iota$ via $u_{34}=(0,0,1,1)^\top$.
- **Cluster (Eq. 5):** split each cluster into *interior* units $\mathcal C_j^0$ (all neighbours in $\mathcal C_j$) and *boundary* units $\partial\mathcal C_j$. On boundary units $\gamma$ and $\theta$ are separately estimable, so use $Z^c=(1,O^\top,A^{(j)},\bar A)^\top$ and $u_{34}$; on interior units $\bar A=A^{(j)}$, so only $\gamma+\theta$ is identified, and the global-style regressor $(1,O^\top,A^{(j)})^\top$ with $u_3$ is used.

### Semiparametric model and DR estimator

> [!definition] Semiparametric model and doubly robust score (Yang et al 2024, Eqs. 6-7)
> $Y_{i,\iota}=h_\iota(A_{i,\iota},\bar A_{i,\iota},O_{i,\iota},\bar O_{i,\iota})+e_{i,\iota}$ with $h_\iota$ unrestricted, so that $\tau=\sum_\iota\mathbb E[h_\iota(1,1,O_\iota,\bar O_\iota)-h_\iota(0,0,O_\iota,\bar O_\iota)]$. For arm $a$,
> $$
> \nu_{DR}(a,\iota,i,h,\pi)=\frac{\mathbb I(A_{i,\iota}=a,\bar A_{i,\iota}=a)}{\pi_\iota(a\mid\{O_{i,j}\})}\big[Y_{i,\iota}-h_\iota(a,a,O_{i,\iota},\bar O_{i,\iota})\big]+h_\iota(a,a,O_{i,\iota},\bar O_{i,\iota}),
> $$
> where $\pi_\iota(a\mid\cdot)=P(A_{i,\iota}=a,\bar A_{i,\iota}=a\mid\{O_{i,j}\})$ is known from the design (formulas in the supplementary Sec. 1.1). The score is unbiased if either $h$ or $\pi$ is correct, and
> $$
> \tilde\tau_{DR}=\frac1N\sum_{\iota}\sum_i\big[\nu_{DR}(1,\iota,i,\hat h,\pi)-\nu_{DR}(0,\iota,i,\hat h,\pi)\big].
> $$

^yang2024-dr

**Algorithm 1 (cross-fitting).** Split the days into $K\ge2$ equal folds; for each fold $k$, fit $\hat h^{(k)}_\iota$ on the other folds (any machine learner); average the score over fold $k$ using $\hat h^{(k)}$; use $\pi^i$, $\pi^c$ or $\pi^g$ according to the design. Cross-fitting (Chernozhukov et al. 2018) avoids metric-entropy conditions on the learner.

## Examples

*Interpretive illustration, not from the paper.* Take a unit with $n_\iota=4$ neighbours under an individual design with $p=0.5$. The DR weight for arm 1 needs the unit and all four neighbours treated, probability $2^{-5}=1/32$, so only about 3% of days enter the residual correction for that unit. Under a cluster design where the unit and its neighbours sit in one cluster, the same probability is $1/2$. This is the source of the $2^r$ factor in [[Yang et al 2024 - MSE, Power and Optimal Cluster Size]].

## Connections

- The ATE matches the global average treatment effect of [[Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE]] (summed rather than averaged), and the policy-evaluation view of Forastiere et al., Leung and Lu et al.
- Mean-field exposure is a low-dimensional exposure mapping of the kind discussed in [[Interference and Marketplace Experiments]].
- The DR score has the outcome-model-plus-weighted-residual form of [[Q - The Common Structure of Doubly-Robust Estimators]]; cross-fitting follows [[Causal Machine Learning - Overview]].
- Used by [[Yang et al 2024 - MSE, Power and Optimal Cluster Size]] and extended over time in [[Yang et al 2024 - Dynamic Setting with Carryover]].

## See Also

- [[Yang et al 2024 - Spatially Randomized Designs - Overview]]
- [[Geo-Experiment Methodology - Overview]] — geo tests as spatial designs.
