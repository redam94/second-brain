---
title: "Yang et al 2024 - MSE, Power and Optimal Cluster Size"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/theorem
  - doc/paper
source: "[[raw/2403.11400 Yang et al 2024 - Spatially Randomized Designs.md]]"
source_location: "Sec. 2.3: Assumption 2.1, Theorem 2.2 (Eqs. 8-9), Cases 1-2, Fig. 2, Assumption 2.3, Theorem 2.4 (Eqs. 10-11), Remarks 1-2, pp. 6-10; Sec. 2.4: Theorem 2.5, local alternative (12), Corollary 2.6, pp. 10-11"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Yang et al 2024 - Spatially Randomized Designs"
doc_type: paper
status: ingested
depends_on:
  - "[[Yang et al 2024 - Spatial Designs and Mean-field Interference Models]]"
used_by:
  - "[[Yang et al 2024 - Dynamic Setting with Carryover]]"
  - "[[Yang et al 2024 - Simulations and Didi Subsidy Experiment]]"
aliases:
  - curse of spatial interference
  - optimal cluster size scales with interference range
  - Yang et al 2024 Theorem 2.2
---

# Yang et al 2024 - MSE, Power and Optimal Cluster Size

> [!summary]
> With treatment probability $1/2$, the OLS estimator under unit-level randomization has MSE at most $(r+1)^2/\nu$ times that of the global design, where $r$ is the largest neighbourhood size and $\nu$ measures how much of the total noise variance is cross-unit covariance; this is $O(r^2/R)$ when covariance grows linearly with $R$. Cluster randomization gives $O(c/R+mr^2/R^2)$. For DR estimators unit-level randomization gains an extra factor $2^r$, the *curse of spatial interference*, which clustering confines to units whose neighbourhoods straddle more than two clusters. The optimal cluster size is $c^*=r$ (OLS) or $c^*\asymp r$ (DR), and spatial designs reach test consistency at signal sizes of order $r\sqrt R$ instead of $R$.

## Overview

The global design's ATE estimator sums $R$ unit estimates that all share one treatment coin per day, so spatially correlated noise adds up across the whole city. Randomizing across units decorrelates the treatment from that common noise; what remains is noise from the units whose treatment enters a given unit's regression, i.e. its interference neighbours. Hence the efficiency ratio depends on neighbourhood size relative to the city and on how concentrated the noise covariance is.

## Main Content

### OLS estimators

Let $\mathbb V=\mathrm{Var}(\vec e_i)\in\mathbb R^{R\times R}$ be the residual covariance across units. MSEs under arbitrary $p_\iota,p^{(j)}$ are in Theorem S.1 (supplement); they are minimised at $p=1/2$.

> [!definition] Assumption 2.1: balanced neighbour spread (Yang et al 2024)
> With $n^{(j)}_\iota$ the number of unit $\iota$'s interference neighbours in cluster $j$, $\omega=\max_{\iota,j_1,j_2}n^{(j_1)}_\iota/n^{(j_2)}_\iota\,\mathbb I(n^{(j_2)}_\iota>0)=O(1)$. It holds automatically when the interference range is fixed.

^yang2024-assump21

> [!theorem] Theorem 2.2: OLS MSE ratios (Yang et al 2024, Eqs. 8-9)
> Under consistency and $p=p^{(j)}=p_\iota=0.5$, let $r=\max_\iota n_\iota$ and $\nu=\sum_{\iota,\iota'}\mathbb V_{\iota\iota'}/\sum_\iota\mathbb V_{\iota\iota}$. Then
> $$
> \frac{\mathrm{MSE}(\hat\tau^i)}{\mathrm{MSE}(\hat\tau^g)}\lesssim\frac{(r+1)^2}{\nu},
> $$
> where the paper defines $a_N\lesssim b_N$ to mean $a_N/b_N=1+o(1)$. If also Assumption 2.1 holds and $\mathcal N_{\mathcal C_j}=\cup_{\iota\in\mathcal C_j}\mathcal N_\iota$,
> $$
> \frac{\mathrm{MSE}(\hat\tau^c)}{\mathrm{MSE}(\hat\tau^g)}=O\left(\frac{\sum_{j=1}^m\sum_{\iota,\iota'\in\mathcal C_j\cup\mathcal N_{\mathcal C_j}}\mathbb V_{\iota\iota'}}{\sum_{\iota,\iota'}\mathbb V_{\iota\iota'}}\right).
> $$

^yang2024-thm22

- If total covariance grows linearly in $R$ ($\nu\ge\epsilon R$), the individual ratio is $O(r^2/R)$: with a small interference range, unit-level randomization is far more efficient than global.
- **Case 1.** With $m=R$ singleton clusters the cluster bound reduces to $O((r+1)^2/\nu)$, matching the individual bound.
- **Case 2.** If covariances are uniformly bounded and total covariance over $R^2$ is bounded away from zero, Cauchy-Schwarz gives $\sum_j|\mathcal C_j\cup\mathcal N_{\mathcal C_j}|^2\le2\sum_j|\mathcal C_j|^2+2\sum_j|\mathcal N_{\mathcal C_j}|^2$; with largest cluster size $c$ and $|\mathcal N_{\mathcal C_j}|=O(r+|\mathcal C_j|)$, the ratio is $O(c/R+mr^2/R^2)$. Larger clusters raise within-cluster correlation; wider interference raises cross-cluster spillover.

Figure 2 shows three clusterings with $c=9$ on triangular, square and hexagonal tilings ($r=3,4,6$), with $\omega=1,3,3$ and $|\mathcal N_{\mathcal C_j}|=9,12,14$.

### DR estimators

Let $\sigma^2_O=\mathrm{Var}\{\sum_\iota[h_\iota(1,1,O,\bar O)-h_\iota(0,0,O,\bar O)]\}$ be the design-independent variance and $\delta^2_{N,\iota}$ the outcome-model error. Let $r_c(\iota)$ be the number of clusters that contain unit $\iota$ or one of its neighbours, $r_c=\max_\iota r_c(\iota)$, $\mathcal R_1=\{\iota:r_c(\iota)>2\}$, and $\nu_1,\nu_2$ the analogues of $\nu$ with the diagonal sum restricted to $\mathcal R_1$ and to its complement.

> [!definition] Assumption 2.3: limited overlap across clusters (Yang et al 2024)
> For each $\iota$, $\sum_{\iota'}\mathbb I(1\le m_{\iota\iota'}\le2)=O(cr)$, where $m_{\iota\iota'}$ counts clusters that meet both $\mathcal N_\iota\cup\{\iota\}$ and $\mathcal N_{\iota'}\cup\{\iota'\}$. It typically holds for distance-based interference.

^yang2024-assump23

> [!theorem] Theorem 2.4: DR MSE ratios (Yang et al 2024, Eqs. 10-11)
> Under the conditions of Theorem 2.2 and $R^{-1}\sum_\iota\delta^2_{N,\iota}\to0$, as $N\to\infty$
> $$
> \frac{\mathrm{MSE}(\tilde\tau^i_{DR})-N^{-1}\sigma^2_O}{\mathrm{MSE}(\tilde\tau^g_{DR})-N^{-1}\sigma^2_O}\lesssim\frac{(r+1)^22^r}{\nu},
> $$
> and under Assumption 2.3
> $$
> \frac{\mathrm{MSE}(\tilde\tau^c_{DR})-N^{-1}\sigma^2_O}{\mathrm{MSE}(\tilde\tau^g_{DR})-N^{-1}\sigma^2_O}=O\left(\frac{cr\cdot r_c\cdot2^{r_c}}{\nu_1}+\frac{cr}{\nu_2}\right).
> $$

^yang2024-thm24

- For fixed $r$ the individual ratio is $O(R^{-1})$, but it grows exponentially in $r$ because the DR weight $\mathbb I(\bar A=a)/P(\bar A=a)$ needs a whole neighbourhood in one arm. The authors call this the **curse of spatial interference**. A floor on $P(\bar A=a)$ is a partial fix.
- Cluster randomization is the principled fix: the exponential term involves only $r_c\le r$ and only units in $\mathcal R_1$; the remaining units contribute without the $2^{r_c}$ factor, scaled by the small share of boundary units. In Figure 2, $r=3,4,6$ but $r_c=3,3,4$.

### Which design, and how big the clusters (Remarks 1-2)

> [!theorem] Remarks 1-2: individual vs cluster, and optimal cluster size (Yang et al 2024)
> Under model (2), Theorem 2.2 and covariances positive and bounded above and below, with $m\approx R/c$,
> $$
> \frac{\mathrm{MSE}(\hat\tau^i)}{\mathrm{MSE}(\hat\tau^c)}=O\left(\frac{r^2}{c+mr^2/R}\right),
> $$
> so clusters win when $r\gg c$ and unit-level randomization wins when $r\ll c$. In the DR case, using $1/\nu_1+1/\nu_2=1/\nu$, clusters win when $r\gg\log c$ and unit-level randomization when $r\ll\log c$. Minimising $c+mr^2/R$ gives $c^*=r$ for OLS. For DR, smaller clusters help while $r_c$ stays constant, but once clusters are much smaller than the interference radius $r_c$ grows; hence $c^*\asymp r$.

^yang2024-remarks

### Power

> [!theorem] Theorem 2.5 and Corollary 2.6: asymptotic normality and test consistency (Yang et al 2024)
> Under Theorems 2.2 and 2.4, every estimator ($\hat\tau^g,\hat\tau^i,\hat\tau^c$ and their DR versions) is $\sqrt N$-asymptotically normal. For the Wald test $\hat T=\hat\tau/\sqrt{\widehat{\mathrm{Var}}(\hat\tau)}$ rejecting when $\hat T\ge c_\delta$, against local alternatives $\tau=h/\sqrt N$ (Eq. 12), with bounded $\mathbb V$ and $\sum\mathbb V_{\iota\iota'}/R^2$ bounded from zero, power tends to 1 if and only if
> - OLS: $h\gg c_\delta R$ (global); $h\gg c_\delta r\sqrt R$ (individual); $h\gg c_\delta(\sqrt m\,r+\sqrt{cR})$ (cluster);
> - DR: $h\gg c_\delta\sqrt{\sigma^2_O+R^2}$ (global); $h\gg c_\delta\sqrt{\sigma^2_O+r2^rR}$ (individual); $h\gg c_\delta\{\sigma^2_O+|\mathcal R_1|cr\,r_c2^{r_c}+(R-|\mathcal R_1|)cr\}^{1/2}$ (cluster).

^yang2024-power

Variances are estimated by sandwich formulas for OLS, and for DR by estimating $\mathbb V$ from residuals and $\sigma^2_O$ by the across-day variance of $\hat h(1,1,\cdot)-\hat h(0,0,\cdot)$; a bootstrap is an alternative. With fixed $r$ and $c\ll R$ the spatial thresholds grow more slowly than $R$, so spatial designs detect smaller effects, especially in large experiments.

## Examples

*Interpretive illustration, not from the paper.* Take $R=144$ units on a square grid with $r=4$, clusters of $c=9$ ($m=16$), bounded positive covariances. Case 2 gives cluster/global of order $9/144+16\cdot16/144^2\approx0.063+0.012=0.075$, and the individual/global order $r^2/R=16/144\approx0.11$; Remark 2 suggests clusters of about 4 units. These are orders of magnitude, not constants; Table 1 in [[Yang et al 2024 - Simulations and Didi Subsidy Experiment]] reports measured OLS ratios of 0.19-0.26 (individual) and 0.25-0.27 (cluster, leaving aside one printed entry of 0.090) for this layout.

## Connections

- Built on [[Yang et al 2024 - Spatial Designs and Mean-field Interference Models]].
- The $2^r$ exposure cost parallels the $2^{-d_\Pi(i)}$ exposure probabilities in [[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]].
- The power thresholds are the spatial analogue of the sample-size calculus in [[Power Analysis and Sample Size]].
- Extended to the dynamic setting in [[Yang et al 2024 - Dynamic Setting with Carryover]].

## See Also

- [[Yang et al 2024 - Spatially Randomized Designs - Overview]]
- [[Chen et al 2023 - Supergeo Design - Overview]] — choosing geo groupings.
