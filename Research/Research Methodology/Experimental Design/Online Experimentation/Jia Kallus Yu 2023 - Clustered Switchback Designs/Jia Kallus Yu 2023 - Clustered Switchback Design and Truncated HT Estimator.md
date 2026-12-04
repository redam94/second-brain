---
title: "Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/method
  - doc/paper
source: "[[raw/2312.15574 Jia Kallus Yu 2023 - Clustered Switchback Designs.md]]"
source_location: "Sec. 2.3-2.5: Definitions 3-8, Eqs. (4)-(9), Remarks 2-3, Lemma 1, Figure 3, pp. 8-11"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Jia Kallus Yu 2023 - Clustered Switchback Designs"
doc_type: paper
status: ingested
depends_on:
  - "[[Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE]]"
  - "[[Switchback Experiment Design and Analysis]]"
used_by:
  - "[[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]]"
  - "[[Jia Kallus Yu 2023 - Hotel Network Simulations]]"
aliases:
  - Bernoulli clustered switchback design
  - radius-r truncated Horvitz-Thompson estimator
  - truncated Hajek estimator for switchbacks
  - dependence graph of a clustering
---

# Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator

> [!summary]
> The design partitions units into spatial clusters and rounds into time blocks of length $\ell$, and flips one fair coin for each cluster-block cell. The estimator keeps an outcome $Y_{it}$ only if every unit in $i$'s neighbourhood received the same arm for the last $r$ rounds, and reweights it by the probability of that event (a radius-$r$ time-truncated Horvitz-Thompson estimator). Truncating at $r$ rather than looking back to time 1 misspecifies the exposure, but rapid mixing keeps the bias small while the exposure probability stays usable; a self-normalised Hájek version trades a little bias for much lower variance. Two estimated effects are independent whenever no cluster touches both units' neighbourhoods (Lemma 1).

## Overview

Cluster randomization alone handles spillover: if a unit and all its neighbours share a cluster, the unit sees the counterfactual "everyone treated" or "everyone control" with probability one half. Switchback alone handles carryover: long blocks let the system settle into the arm's regime before outcomes are used. The clustered switchback crosses the two and asks the estimator to use only outcomes whose recent spatial-and-temporal exposure matches a global counterfactual.

## Main Content

### The design

> [!definition] Definitions 3-4: clustering and Bernoulli clustered switchback design (Jia Kallus Yu 2023)
> A family $\Pi$ of subsets of $U$ is a **clustering** (partition) if $C\cap C'=\emptyset$ for distinct $C,C'\in\Pi$ and $\bigcup_{C\in\Pi}C=U$; each $C\in\Pi$ is a **cluster**.
>
> Given $\Pi$, partition $[T]$ uniformly into **time blocks** of length $\ell>0$ (except possibly the last). For each block $B\subseteq[T]$ and cluster $C\in\Pi$ draw $A_{CB}\sim\mathrm{Ber}(1/2)$ independently, and set $W_{it}=A_{CB}$ for all $(i,t)\in C\times B$.
>
> The design has two parameters: the clustering $\Pi$ (taken as given) and the block length $\ell$.

^def-jky-clustered-switchback

The two extremes are special cases: one cluster holding every unit is a pure switchback, and $\ell=T$ is a pure (graph) cluster-randomized design.

### The radius-$r$ truncated Horvitz-Thompson estimator

Because states evolve, $Y_{it}$ has exactly the counterfactual distribution under global arm $a$ only if $\mathcal N(i)$ received $a$ in *every* earlier round, an event of exponentially small probability in $t$. Rapid mixing means the last $r$ rounds are what matter.

> [!definition] Definition 5: radius-$r$ truncated HT estimator (Jia Kallus Yu 2023, Eqs. 4-7)
> For $r\ge0$, unit $i$, time $t$ and arm $a\in\{0,1\}$, the truncated exposure indicator and its probability are
> $$
> X^r_{ita}(W):=\prod_{t'=t-r}^{t}\mathbf 1\big(W_{\mathcal N(i),t'}=\mathbf a\big),\qquad p^r_{ita}=\mathbb P[X^r_{ita}=1],
> $$
> with $\mathbf a=(a,a,\dots,a)$. Define
> $$
> \hat Y^r_{ita}=\frac{X^r_{ita}}{p^r_{ita}}Y_{it},\qquad \hat\Delta^r_{it}=\hat Y^r_{it1}-\hat Y^r_{it0},\qquad \hat\Delta^r=\frac{1}{NT}\sum_{(i,t)\in U\times[T]}\hat\Delta^r_{it}.
> $$

^def-jky-truncated-ht

$Y_{it}$ and $X^r_{ita}$ are not independent (both depend on the treatments of the previous $r$ rounds). The estimator is biased, but its bias decays exponentially in $r$. It parallels Leung's spatially truncated HT estimator and the misspecified-exposure-mapping framework of Aronow et al. and Sävje.

**Remark 2 (why truncate).** The "true" exposure $X^{\text{True}}_{ita}(W)=\prod_{t'=1}^{t}\mathbf 1(W_{\mathcal N(i),t'}=\mathbf a)$ has probability exponentially small in $t/\ell$. Truncating at radius $r$ gives a much larger exposure probability at the cost of bias, so $r$ sets a **bias-variance trade-off**. Rapid mixing makes the truncated exposure a good proxy, since treatments long ago barely affect the current outcome.

> [!definition] Definition 6: radius-$r$ truncated Hájek estimator (Jia Kallus Yu 2023, Eq. 8)
> $$
> \tilde\Delta^r=\frac{\sum_{(i,t)}X^r_{it1}Y_{it}/p^r_{it1}}{\sum_{(i,t)}X^r_{it1}/p^r_{it1}}-\frac{\sum_{(i,t)}X^r_{it0}Y_{it}/p^r_{it0}}{\sum_{(i,t)}X^r_{it0}/p^r_{it0}}.
> $$
> In large samples each denominator tends to $NT$ and the estimator behaves like HT (asymptotically unbiased). In finite samples it is biased but has much lower variance when exposure probabilities are small. The theory covers HT; Hájek is studied in simulation.

^def-jky-hajek

**Remark 3 (with an exposure mapping).** If outcomes and kernels depend on neighbours only through $\phi_i$, the exposure indicator becomes

$$
X^r_{ita}(W):=\prod_{t'=t-r}^{t}\mathbf 1(W_{it'}=a)\prod_{t'=t-r}^{t}\mathbf 1\big(\phi_i(W_{\mathcal N(i)\setminus i,t'})=\phi_i(\mathbf a)\big), \tag{9}
$$

which the simulations use with the $\delta$-FNE mapping of [[Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE#^def-jky-delta-fne|Definition 1]].

### The dependence graph

> [!definition] Definitions 7-8: dependence graph and cluster degree (Jia Kallus Yu 2023)
> Given a partition $\Pi$ of $U$, the **dependence graph** is $G_\Pi:=(U,E_\Pi)$, with an edge $(i,i')$ (written $i\not\perp\!\!\!\perp i'$, possibly $i=i'$) whenever some cluster $C\in\Pi$ satisfies $C\cap\mathcal N(i)\neq\emptyset$ and $C\cap\mathcal N(i')\neq\emptyset$. The **cluster degree** of $i$ is
> $$
> d_\Pi(i):=\big|\{C\in\Pi:C\cap\mathcal N(i)\neq\emptyset\}\big|,
> $$
> the number of clusters its neighbourhood touches; $d^{\max}_\Pi$ is its maximum over $i$.

^def-jky-dependence-graph

The dependence graph is always a supergraph of the interference graph; with singleton clusters it is the interference graph's second power (Figure 3 shows two units whose neighbourhoods meet one cluster $C$).

> [!theorem] Lemma 1: independence for far-apart individuals (Jia Kallus Yu 2023)
> Fix $\Pi$ and $r\ge0$. If $(i,i')\notin E_\Pi$, then under the Bernoulli clustered switchback design with clustering $\Pi$, $\hat\Delta^r_{it}\perp\!\!\!\perp\hat\Delta^r_{i't'}$ for all $t,t'$.
>
> **Why.** $\hat\Delta^r_{it}$ depends only on the treatments of the clusters meeting $\mathcal N(i)$; non-adjacent units in $G_\Pi$ meet disjoint sets of clusters; and clusters are randomized independently. (Assumption 3, independent transitions across units, is what makes the outcomes, not just the exposures, independent.)

^thm-jky-lemma-1

## Examples

> [!example] Exposure probability for an interior unit (from Eq. 11 and Sec. 3.4)
> Take $\ell=r$ and a unit whose neighbourhood touches $d_\Pi(i)$ clusters. The window $[t-r,t]$ overlaps at most $1+\lceil r/\ell\rceil=2$ time blocks, so full exposure needs $d_\Pi(i)\times2$ independent fair coins to agree: $p^{\min}_i=2^{-d_\Pi(i)(1+\lceil r/\ell\rceil)}$. A unit deep inside its cluster ($d_\Pi(i)=1$) has $p^{\min}_i=1/4$; a unit at a corner touching three clusters has $2^{-6}\approx0.0156$, so only about 1.6% of its observations enter the estimator. With $\delta$-FNE at $\delta=0.25$ and 8 neighbours split 4 / 2 / 2 across its own and two other clusters, one neighbouring cluster may be in the other arm, so $p^{\min}_i=(3\cdot2^{-3})^2\approx0.1406$, nine times larger (Remark 9).

## Connections

- With one cluster this is the regular switchback of [[Switchback Experiment Design and Analysis]] (Bojinov et al. flip a coin every $m$ periods; here blocks have length $\ell$). That paper's Horvitz-Thompson estimator also keeps only periods whose last $m$ assignments match a constant path, the hard-window analogue of $X^r_{ita}$.
- With $\ell=T$ it is graph cluster randomization, discussed in [[Interference and Marketplace Experiments]]; a geo experiment that randomizes DMAs is the spatial-only case with geography as the graph ([[Geo-Experiment Methodology - Overview]]).
- Inverse-probability weighting and its self-normalised form: [[Degtiar 2023 - Weighting and Matching Methods]] and [[Frequentist Causal Estimation]].

## See Also

- [[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]] — how bias and variance of $\hat\Delta^r$ depend on $r$, $\ell$ and the clustering.
- [[Jia Kallus Yu 2023 - Hotel Network Simulations]] — HT versus Hájek versus difference in means in practice.
