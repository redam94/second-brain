---
title: "Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/definition
  - doc/paper
source: "[[raw/2312.15574 Jia Kallus Yu 2023 - Clustered Switchback Designs.md]]"
source_location: "Sec. 2 intro, 2.1-2.2: Assumptions 1-4, Eq. (1), Remark 1, Definition 1 (Eq. 2), Definition 2, Proposition 1 (Eq. 3), pp. 5-8; Figure 2, p. 6; Lemma 2, Appendix A, p. 31"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Jia Kallus Yu 2023 - Clustered Switchback Designs"
doc_type: paper
status: ingested
depends_on:
  - "[[Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview]]"
  - "[[Potential Outcomes Framework]]"
  - "[[Interference and Marketplace Experiments]]"
used_by:
  - "[[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator]]"
aliases:
  - rapid mixing assumption for experiments
  - delta-fractional neighborhood exposure
  - GATE under spatio-temporal interference
---

# Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE

> [!summary]
> Jia, Kallus and Yu model $N$ units observed for $T$ rounds whose mean outcomes depend on a hidden Markov state and on the treatments of their graph neighbourhood, with state transitions that also depend on the neighbourhood's treatments, may change arbitrarily over units and time, and mix rapidly at rate $t_{\text{mix}}$. The target is the global average treatment effect (GATE): the average outcome when every unit is treated in every round minus the average when none is. Rapid mixing makes the starting state matter only to order $t_{\text{mix}}\log(NT)/NT$ (Proposition 1), and it makes the dependence of $Y_{it}$ on treatments $m$ rounds back decay like $e^{-m/t_{\text{mix}}}$ (Lemma 2).

## Overview

Classical A/B testing assumes SUTVA: a unit's outcome depends only on its own treatment, assigned once. On platforms both halves fail. Units compete or share supply (spillover, or *spatial* interference), and today's treatment changes tomorrow's state, so outcomes depend on the treatment history (carryover, or *temporal* interference). Figure 2 of the paper places the work on a 2 by 2 map: interference versus heterogeneity, across space versus time. Clustered A/B tests (Ugander et al. 2013; Leung 2022) handle spillover and geographic heterogeneity; switchback tests (Bojinov et al.; Hu and Wager 2022) handle carryover and non-stationarity; this paper handles all four together.

## Main Content

### Units, rounds and the assignment

There are $T$ rounds and $N$ individuals. Each individual is assigned treatment ("1") or control ("0") in each round, giving a binary matrix $W\in\{0,1\}^{N\times T}$. Designs are **non-adaptive**: $W$ is drawn at the start and is independent of all other variables, states and outcomes included.

Spatial interference is described by a graph $G=(U,E)$ with $|U|=N$. The **interference neighbourhood** of $i$ is $\mathcal N(i)=\{i\}\cup\{j\in U\mid(i,j)\in E\}$. At time $t\in[T]$ individual $i$ has a state $S_{it}\in\mathcal S$.

> [!definition] Assumptions 1-3 (Jia Kallus Yu 2023, Sec. 2.1)
> **Assumption 1 (outcome function).** $Y_{it}=\mu_{it}\big(S_{it},W_{\mathcal N(i),t}\big)+\epsilon_{it}$, where $\epsilon_{it}$ has mean zero and the outcome function $\mu_{it}:\mathcal S\times\{0,1\}^{\mathcal N(i)}\to[0,1]$.
>
> **Assumption 2 (uncorrelated noise).** With $S=(S_{it})$, there is a constant $\sigma$ such that for all $i,i',t,t'$
> $$
> \mathbb E[\epsilon_{it}\mid S,W]=0\quad\text{and}\quad \mathbb E[\epsilon_{it}\epsilon_{i't'}\mid S,W]\le\sigma^2\cdot\mathbf 1(i=i'\text{ and }t=t').
> $$
>
> **Assumption 3 (independent transitions given the assignment).** States of different individuals evolve independently, through Markov kernels that depend on the current treatments of the neighbourhood:
> $$
> \mathbb P\big(\{S_{it}\}_{i\in U}\mid\{S_{it'}\}_{i\in U,t'<t},W\big)=\prod_{i\in U}\mathbb P\big(S_{it}\mid S_{i,t-1},W_{\mathcal N(i),t}\big).
> $$
> The kernel $P^w_{it}(S_{i,t+1}\mid S_{it})=\mathbb P(S_{i,t+1}\mid S_{it},W_{\mathcal N(i),t}=w)$ may vary arbitrarily across $i$, $t$ and $w$, which is what makes the model non-stationary.

^def-jky-assumptions-1-3

Temporal interference comes from the state: the distribution of $S_{it}$ depends on all past neighbourhood treatments. Together, Assumptions 1 and 3 give

$$
\mathbb E[Y_{it}\mid W]=\mathbb E\big[Y_{it}\mid W_{\mathcal N(i),t'\le t}\big], \tag{1}
$$

so $i$'s mean outcome at $t$ depends only on its neighbourhood's treatments up to $t$.

> [!definition] Assumption 4: rapid mixing (Jia Kallus Yu 2023; from Hu and Wager 2022)
> There is a constant $t_{\text{mix}}>0$ such that for every individual $i$, time $t$, neighbourhood treatment vector $w$ and pair of state distributions $f,f'$,
> $$
> d_{\mathrm{TV}}\big(fP^w_{it},\,f'P^w_{it}\big)\le e^{-1/t_{\text{mix}}}\cdot d_{\mathrm{TV}}(f,f').
> $$
> Each transition shrinks the total-variation distance between any two state distributions by the factor $e^{-1/t_{\text{mix}}}$.

^def-jky-rapid-mixing

Only $W$ and $Y$ are observed, never the states. This rules out estimators that learn the Markov dynamics directly, and it makes the results robust: they need only that *some* state representation makes the dynamics Markov. The complexity of that representation shows up only through $t_{\text{mix}}$.

### Exposure mappings (Remark 1, Definition 1)

Assumptions 1 and 3 allow dependence on the full neighbourhood treatment vector. More structure can be imposed with an **exposure mapping** $\phi_i$ that sends the treatments of $i$'s neighbours to a discrete exposure level: the outcome becomes $Y_{it}=\mu_{it}\big(S_{it},W_{it},\phi_i(W_{\mathcal N(i)\setminus i,t})\big)+\epsilon_{it}$, and the transition kernel becomes $\mathbb P\big(S_{it}\mid S_{i,t-1},W_{it},\phi_i(W_{\mathcal N(i)\setminus i,t})\big)$. Kernels are then indexed by exposure levels, and the results carry through. The identity is the most general mapping; the count of treated neighbours, $\phi_i(w)=\lVert w\rVert_1$, is a common choice.

> [!definition] Definition 1: $\delta$-fractional neighbourhood exposure ($\delta$-FNE; Eckles et al.)
> $$
> \phi_i\big(W_{\mathcal N(i)\setminus i,t}\big)=\begin{cases}1 & \text{if } \lVert W_{\mathcal N(i)\setminus i,t}\rVert_1\ge(1-\delta)\,|\mathcal N(i)\setminus i|,\\ 0 & \text{if } \lVert W_{\mathcal N(i)\setminus i,t}\rVert_1\le\delta\,|\mathcal N(i)\setminus i|,\\ W_{\mathcal N(i)\setminus i,t} & \text{otherwise.}\end{cases}
> $$
> Under $\delta$-FNE, two treatment vectors $W,W'$ give unit $i$ the same outcome function and transition kernel at $t$ if $W_{it}=W'_{it}$ and the fraction of treated neighbours is at least $1-\delta$ in both, or at most $\delta$ in both.

^def-jky-delta-fne

### The estimand

> [!definition] Definition 2: global average treatment effect (Jia Kallus Yu 2023)
> Let $\mathcal D$ be an initial state distribution over $\mathcal S^N$ and write $\mathbb E_{\mathcal D}[\cdot]=\mathbb E[\cdot\mid\mathbf S_0\sim\mathcal D]$. The GATE is
> $$
> \Delta=\Delta_{\mathcal D}:=\frac{1}{NT}\sum_{(i,t)\in U\times[T]}\Delta_{it},\qquad \Delta_{it}=\mathbb E_{\mathcal D}[Y_{it}\mid W=\mathbf 1]-\mathbb E_{\mathcal D}[Y_{it}\mid W=\mathbf 0].
> $$
> It compares continuous global deployment of treatment with continuous global control, averaged over individuals and rounds. The results still hold if $\mathbf 1$ and $\mathbf 0$ are replaced by any pair of fixed treatment sequences.

^def-jky-gate

> [!theorem] Proposition 1: the initial state does not matter (Jia Kallus Yu 2023)
> Under Assumption 4, for any distributions $\mathcal D,\mathcal D'$ over $\mathcal S^N$,
> $$
> \big|\mathbb E_{\mathcal D}[Y_{it}]-\mathbb E_{\mathcal D'}[Y_{it}]\big|=O\big(e^{-t/t_{\text{mix}}}\big)\quad\forall i,t, \tag{3}
> $$
> and consequently $|\Delta_{\mathcal D}-\Delta_{\mathcal D'}|=O\big(t_{\text{mix}}\log(NT)/NT\big)$.
>
> **Reading.** Misspecifying the initial distribution costs $\tilde O(1/NT)$ in the estimand and therefore $\tilde O(1/(NT)^2)$ in MSE, lower order than the main bound, so $\mathcal D$ is suppressed from then on.

^thm-jky-prop-1

> [!theorem] Lemma 2: decaying temporal interference (Jia Kallus Yu 2023, App. A)
> Take $1\le m<t\le T$ and $i\in U$. If treatment matrices $w,w'\in\{0,1\}^{N\times T}$ agree on $\mathcal N(i)\times[t-m,t]$, then
> $$
> d_{\mathrm{TV}}\big(\mathbb P[Y_{it}\in\cdot\mid W=w],\,\mathbb P[Y_{it}\in\cdot\mid W=w']\big)\le e^{-m/t_{\text{mix}}}.
> $$
>
> **Proof idea.** Propagate the two state distributions with the Chapman-Kolmogorov equation. Over the window where $w$ and $w'$ agree the same kernel is applied to both, so each step contracts their distance by $e^{-1/t_{\text{mix}}}$ (Assumption 4); after $m$ steps the distance is at most $e^{-m/t_{\text{mix}}}$, and the data-processing inequality carries the bound from states to outcomes.

^thm-jky-lemma-2

## Examples

> [!example] What the pieces look like for a delivery platform (illustration built on Figure 1)
> DoorDash randomizes promotions by region and hour (the paper's Figure 1 shows cities from New York to Houston crossed with hours from 5 pm to 10 pm). A region is a unit; its neighbourhood is the set of regions that share couriers or customers with it. The hidden state is, say, courier supply and queued orders in the region; a promotion raises demand now and depletes supply later (carryover), and it pulls couriers from adjacent regions (spillover). Assumption 4 says that whatever the promotion schedule, the supply state forgets its starting point geometrically fast. The GATE is the average revenue difference between "promotion everywhere, all evening" and "promotion nowhere".

## Connections

- The single-unit special case ($N=1$) is the switchback setting of [[Switchback Experiment Design and Analysis]], with $m$-carryover replaced by geometric forgetting: Lemma 2 is a soft version of the $m$-carryover assumption.
- The no-carryover special case ($T=1$) is network interference with a neighbourhood exposure model, as surveyed in [[Interference and Marketplace Experiments]]; the GATE is the global treatment effect estimand there.
- In SUTVA terms ([[Potential Outcomes Framework]]), Assumption 1 drops "no interference" and Assumption 3 drops "no carryover", replacing both with structure (a graph and a mixing chain).
- The Markov-state view connects to off-policy evaluation in reinforcement learning (Sec. 1.2): the GATE is the difference in mean reward between the all-1 and all-0 target policies, with clustered randomization as the behaviour policy. Unlike most OPE work, states need not be observed and non-stationarity is arbitrary. For sequential-decision background in the vault see [[Dynamic Treatment Regimes Framework]].

## See Also

- [[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator]] — the design and estimator built on this model.
- [[Carryover (Adstock) Functional Forms]] — the marketing-model counterpart of carryover: deterministic geometric decay of spend, where this paper uses geometric forgetting of a hidden state.
