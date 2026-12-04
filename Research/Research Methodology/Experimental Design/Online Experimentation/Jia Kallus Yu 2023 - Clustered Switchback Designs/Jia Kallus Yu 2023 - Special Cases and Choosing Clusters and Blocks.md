---
title: "Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/theorem
  - doc/paper
source: "[[raw/2312.15574 Jia Kallus Yu 2023 - Clustered Switchback Designs.md]]"
source_location: "Sec. 1.1, Table 1, pp. 3-4; Sec. 3.1-3.4: Table 2, Corollaries 2-7 (Eqs. 14, 17-19), Definition 9, Remarks 6, 8, 9, pp. 13-19"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Jia Kallus Yu 2023 - Clustered Switchback Designs"
doc_type: paper
status: ingested
depends_on:
  - "[[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]]"
used_by:
  - "[[Jia Kallus Yu 2023 - Hotel Network Simulations]]"
aliases:
  - when to use a clustered switchback
  - clustered switchback corollaries
---

# Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks

> [!summary]
> Specialising Corollary 1 recovers known rates: $\tilde O(t_{\text{mix}}/T)$ for a pure switchback (Hu and Wager), and, with spatial clustering, $\tilde O(t_{\text{mix}}/(TN))$ without interference, $\tilde O(t_{\text{mix}}h^2/(TN))$ on a 2D lattice with interference radius $h$, and $\tilde O(t_{\text{mix}}D^3\kappa^5/(TN))$ on restricted-growth graphs with randomized 1-hop-max clustering. The practical rule (Table 2): use a pure switchback when carryover washes out fast but the graph is dense, pure cluster randomization when carryover is long (mixing time of order $T$) and the graph is sparse, and the clustered switchback in between, where it beats both.

## Overview

Theorem 1 is stated for any clustering and block length. Sections 3.1-3.4 turn it into design advice: how the gain from crossing space and time depends on mixing speed and clustering quality, how the bound looks on standard graph families, and what to do when good clusterings do not exist.

## Main Content

### Corollaries alongside known results (Table 1)

MSE bounds, polylogarithmic factors in $N,T$ omitted. $D$ is the maximum degree, $d^{\max}_\Pi$ the maximum cluster degree, $N_c$ the maximum cluster size, $\kappa$ the growth constant, $h$ the interference radius.

| Interference graph | Clustering | Time blocks | MSE |
|---|---|---|---|
| No edges (no interference) | one node per cluster | $r=\tilde O(t_{\text{mix}})$ | Corollary 2: $\tilde O\big(\frac{t_{\text{mix}}}{TN}\big)$ |
| Arbitrary | all nodes in one cluster (pure switchback) | $r=\tilde O(t_{\text{mix}})$ | Corollary 3: $\tilde O\big(\frac{t_{\text{mix}}}{T}\big)$ (also Hu and Wager) |
| Max degree $D$ | max cluster degree $d^{\max}_\Pi$, max cluster size $N_c$ | $r=\tilde O(t_{\text{mix}})$ | Corollary 4: $\tilde O\big(\frac{t_{\text{mix}}Dd^{\max}_\Pi N_c2^{2d^{\max}_\Pi}}{TN}\big)$ |
| 2D spatial grid, edges within distance $h$ | uniform 2D grid | $r=\tilde O(t_{\text{mix}})$ | Corollary 6: $\tilde O\big(\frac{t_{\text{mix}}h^2}{TN}\big)$ |
| 2D spatial grid, edges within distance $h$ | uniform 2D grid | $r=T$ (pure GCR) | Leung: $\tilde O\big(\frac{h^2}{N}\big)$ |
| $\kappa$-restricted growth, max degree $D$ | 1-hop-max randomized clustering | $r=\tilde O(t_{\text{mix}})$ | Corollary 7: $\tilde O\big(\frac{t_{\text{mix}}D^3\kappa^5}{TN}\big)$ |
| $\kappa$-restricted growth, max degree $D$ | 1-hop-max randomized clustering | $r=T$ (pure GCR) | Ugander and Yin: $\tilde O\big(\frac{D^2\kappa^4}{N}\big)$ |

> [!theorem] Corollaries 2-3: no interference and pure switchback (Jia Kallus Yu 2023)
> With $\ell=r=r^*$ from Eq. 12:
> - **No interference** (graph without edges, singleton clusters; $|\{i\not\perp\!\!\!\perp i'\}|=N$, $d^{\max}_\Pi=1$): $\mathrm{MSE}(\hat\Delta^r)=O\big(\frac{t_{\text{mix}}}{TN}\log\frac{TN}{t_{\text{mix}}}\big)$ (Eq. 14).
> - **Pure switchback** (one cluster $\Pi_{\text{whole}}$; $d^{\max}_\Pi=1$, $|\{i\not\perp\!\!\!\perp i'\}|=N^2$): $\mathrm{MSE}(\hat\Delta^r)=O\big(\frac{t_{\text{mix}}}{T}\log\frac{T}{t_{\text{mix}}}\big)$.

^thm-jky-corollaries-2-3

**Comparison with Hu and Wager (Remark 6).** For $N=1$ the model and design coincide with Hu and Wager (2022). They study difference-in-means estimators that drop a burn-in period after each switch; plain versions are limited to MSE $T^{-2/3}$, while their bias-corrected estimator reaches $\tilde O(t_{\text{mix}}/T)$. The truncated HT estimator reaches the same improved rate (it resembles their estimator with $r=\ell$) and also covers $\ell\ne r$.

> [!theorem] Corollaries 4-6: bounded degree, restricted growth, spatial lattice (Jia Kallus Yu 2023)
> With $\ell=r=r^*$:
> - **Bounded degree** (Corollary 4): $\mathrm{MSE}(\hat\Delta^r)=\tilde O\big(\frac{t_{\text{mix}}}{T}\cdot\frac{Dd^{\max}_\Pi N_c2^{2d^{\max}_\Pi}}{N}\big)$, because $|\{i\not\perp\!\!\!\perp i'\}|\le NDd^{\max}_\Pi N_c$ (each unit's neighbourhood meets $d^{\max}_\Pi$ clusters of at most $N_c$ nodes, each with at most $D$ neighbours).
> - **$\kappa$-restricted growth** (Definition 9: $|B_{r+1}(u)|\le\kappa|B_r(u)|$ for all $u$ and $r\ge1$, where $B_r(u)$ is the ball of radius $r$), clusters from a greedy 3-net algorithm (Ugander et al. 2013: $d^{\max}_\Pi\le\kappa^3$ and $|\{i\not\perp\!\!\!\perp i'\}|\le N\kappa^5(D+1)$), Corollary 5: $\mathrm{MSE}(\hat\Delta^r)=\tilde O\big(\frac{t_{\text{mix}}}{T}\cdot\frac{D\kappa^52^{2\kappa^3}}{N}\big)$ (Eq. 17).
> - **$h$-neighbourhood interference on a $\sqrt N\times\sqrt N$ lattice** (edge if hop distance $\le h$), square clusters of side $2h$ ($\Pi=\Pi_{2h}$), Corollary 6: $\mathrm{MSE}(\hat\Delta^r)=\tilde O\big(\frac{t_{\text{mix}}h^2}{TN}\big)$. With cluster width twice the interference radius a unit touches at most 4 clusters (at a corner), and $|\{i\not\perp\!\!\!\perp i'\}|=\Theta(Nh^2)$ since those 4 clusters hold at most $16h^2$ nodes in a $4h\times4h$ square.

^thm-jky-corollaries-4-6

In the static setting Ugander et al. bound the variance by $D\kappa^52^{\kappa^3}/N$; Corollary 5 has $2^{2\kappa^3}$ because full exposure needs the neighbouring time blocks to agree too, so $p^{\min}_i$ carries the exponent $1+\lceil r/\ell\rceil=2$ when $r=\ell$.

### Randomized clustering (Section 3.3)

Theorem 1 assumes a fixed clustering. Randomized graph cluster randomization (RGCR; Ugander and Yin) samples a random clustering, and the conflict-graph design assigns treatments in the order of the leading eigenvector of the adjacency matrix. RGCR can be combined with switchbacks by **resampling an independent random clustering $\Pi_B$ for each time block** $B$ and assigning clusters independently; independence across blocks is all Theorem 1 needs. The HT estimator then uses the marginal exposure probability over the random clustering. Ugander and Yin's 1-hop-max clustering draws $Z_i\sim U(0,1)$ and puts $i$ in the cluster of $\arg\max_{j\in\mathcal N(i)}Z_j$; each node is interior to its cluster with probability at least $1/((D+1)\kappa)$, and nodes more than distance 4 apart have independent outcomes and exposures.

> [!theorem] Corollary 7: restricted-growth graphs with 1-hop-max RGCR per block (Jia Kallus Yu 2023, Eqs. 18-19)
> If $G$ has the $\kappa$-restricted growth property and maximum degree $D$, and treatments are assigned independently across time blocks by the 1-hop-max RGCR design, then
> $$
> \mathrm{MSE}\big(\hat\Delta^r\big)\le4e^{-2r/t_{\text{mix}}}+8(1+\sigma^2)\Big(\frac{r+\ell}{T}\Big)\Big(\frac{(1+D)\kappa^3}{N}\Big)\big(2(D+1)\kappa\big)^{1+\lceil r/\ell\rceil},
> $$
> and for a suitable $\ell=r$ (namely $\frac{t_{\text{mix}}}{2}\log\big(\frac{1}{8(1+\sigma^2)}\frac{T}{t_{\text{mix}}}\frac{N}{(1+D)^3\kappa^5}\big)$)
> $$
> \mathrm{MSE}\big(\hat\Delta^r\big)=\tilde O\Big(\frac{t_{\text{mix}}}{T}\cdot\frac{D^3\kappa^5}{N}\Big).
> $$
> The proof uses $p^{\min}_i\ge(2(D+1)\kappa)^{-(1+\lceil r/\ell\rceil)}$ and the bound $(1+D)\kappa^3$ on the number of nodes within distance 4.

^thm-jky-corollary-7

Randomizing the clustering turns the exponential dependence on $\kappa^3$ into a polynomial one. Compared with Ugander and Yin's static $D^2\kappa^4/N$, there is an extra $D\kappa$ from the block-boundary exponent and an extra factor $t_{\text{mix}}/T$, which is the variance reduction bought by time. Extending the conflict-graph design (which needs a modified HT estimator for sparse correlations) is left for future work (Remark 8).

### When to use which design (Sections 3.1 and Table 2)

Corollary 1 is roughly the product of the switchback MSE $t_{\text{mix}}/T$ and the cluster-randomization MSE $2^{2d^{\max}_\Pi}|\{i\not\perp\!\!\!\perp i'\}|/N^2$, so the gain depends on both mixing time and clustering quality.

| Design | When to use | MSE bound |
|---|---|---|
| Pure switchback | high temporal mixing; environment stable over time | $\tilde O\big(\frac{t_{\text{mix}}}{T}\big)$ |
| Pure spatial clustering | strong spatial interference; sparse or weakly connected graph | $O\big(\frac{\lvert\{i\not\perp\!\!\!\perp i'\}\rvert}{2^{-2d^{\max}_\Pi}N^2}\big)$ |
| Clustered switchback | both significant spatial interference and fast temporal dynamics | $\tilde O\big(\frac{t_{\text{mix}}}{T}\cdot\frac{\lvert\{i\not\perp\!\!\!\perp i'\}\rvert}{2^{-2d^{\max}_\Pi}N^2}\big)$ |

- **Slow mixing.** An absorbing state (customers who churn for good, patients who die in a trial) makes $t_{\text{mix}}$ of order $T$, so $t_{\text{mix}}/T=\tilde\Theta(1)$ and the bound is that of pure cluster randomization: set $r=\ell=T$.
- **Fast mixing, dense graph.** If no clustering keeps cluster degrees low while keeping the dependence graph sparse, put everyone in one cluster ($|\{i\not\perp\!\!\!\perp i'\}|/N^2=1$) and run a pure switchback. The paper's example: a ranking algorithm in a large marketplace, refreshed often (so past actions wash out fast), where sellers all compete in one market.
- **In between**, the clustered switchback lowers carryover bias while controlling spatial interference, and beats both extremes.

### Exposure probabilities (Section 3.4)

When the network does not separate into loosely connected clusters, the exponential dependence on $d_\Pi(i)$ in Eq. 11 can make exposure probabilities impractically small: with $\ell=r$ and $d_\Pi(i)=3$, $p^{\min}_i=2^{-6}\approx0.0156$. A more restrictive exposure mapping helps (Remark 9): Theorem 1 still applies with $p^r_{ita}=\mathbb P\big(\bigcap_{t'=t-r}^t\{W_{it'}=a\}\cap\bigcap_{t'=t-r}^t\{\phi_i(W_{\mathcal N(i)\setminus i,t'})=\phi_i(\mathbf a)\}\big)$. Under $\delta$-FNE with $\delta=0.25$, a unit with 8 other neighbours (4 in its own cluster, 2 in each of two neighbouring clusters, so $d_\Pi(i)=3$) is exposed to treatment when it and at least 3/4 of its neighbours are treated, which allows one neighbouring cluster to be in control: $p^{\min}_i=(3\cdot2^{-3})^2\approx0.1406$, nine times larger.

## Examples

> [!example] Choosing a design for a geo-by-week media test (interpretation, not from the paper)
> Suppose 200 DMAs with commuting-zone spillover, a 26-week test, and adstock that largely decays within 2-3 weeks. A pure switchback (all DMAs on or off together each block) wastes the 200 units; a pure geo test with fixed assignments for 26 weeks needs DMAs grouped into clusters wide enough to contain spillover, and gives few independent units. The paper's analysis suggests the middle option: cluster DMAs so that each one's spillover neighbourhood touches few clusters (the analogue of $d^{\max}_\Pi$), and re-randomize clusters every few weeks with blocks of roughly the decay time, discarding the first weeks after each switch (the radius $r$). Section 4's simulations suggest using the self-normalised (Hájek) estimator with $r$ about half the block length.

## Connections

- The pure-spatial row is the regime of matched geo experiments ([[Geo-Experiment Methodology - Overview]], [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]], [[Chen et al 2023 - Supergeo Design - Overview]]); supergeos are a clustering chosen to contain spillover and balance pairs.
- The pure-temporal row is [[Switchback Experiment Design and Analysis]].
- Graph cluster randomization and the bias-variance trade-off of cluster size: [[Interference and Marketplace Experiments]].

## See Also

- [[Jia Kallus Yu 2023 - Hotel Network Simulations]] — finite-sample evidence on these trade-offs.
- [[Q - How Adstock Breaks Switchback and Sequential Test Assumptions]] — carryover in ad experiments and the design changes it calls for.
