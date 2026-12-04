---
title: "Callaway Goodman-Bacon SantAnna 2021 - Continuous DiD Setup and Causal Parameters"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - type/definition
  - doc/paper
source: "[[raw/2107.02637 Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment.md]]"
source_location: "Sec. 3 intro and 3.1, Figure 2, Assumptions 1-4, pp. 7-11"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment"
doc_type: paper
status: ingested
depends_on:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview]]"
  - "[[Group-Time Average Treatment Effects]]"
used_by:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses]]"
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]]"
  - "[[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]]"
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies]]"
aliases:
  - ATT(d|d)
  - average causal response on the treated
  - ACRT
  - level treatment effect
---

# Callaway Goodman-Bacon SantAnna 2021 - Continuous DiD Setup and Causal Parameters

> [!summary]
> In a two-period panel where some units move from no treatment to a dose $d$, a unit has a **level effect** $Y_t(d)-Y_t(0)$ and a **causal response** $Y_t'(d)$. Averaging over dose groups gives $ATT(d|d)$ (effect of dose $d$ on those who took $d$), $ATT(d)$ (effect of $d$ on all treated), $ACRT(d|d)$ and $ACRT(d)$ (their slopes), and four scalar summaries: $ATT^{loc}$, $ATT^{glob}$, $ACRT^{loc}$, $ACRT^{glob}$, each averaging over the dose distribution of the treated. Assumptions 1-4 (iid sampling, a mass of untreated units, no anticipation, continuous or discrete dose) set the stage for identification.

## Overview

The baseline case (Sec. 3) has periods $t=1,2$. Nobody is treated in period 1; in period 2 some units receive a dose $D_i$ with support $\mathcal D$ and the rest stay untreated. The dose may be continuous or multi-valued discrete, but the paper calls it "continuous". Extensions to multiple periods and staggered timing are in [[Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies]].

## Main Content

### Potential outcomes

Potential outcomes are indexed by the treatment sequence (Robins 1986), $Y_{i,t}(0,d)$; since everyone has $d=0$ in period 1 the paper writes $Y_{i,t}(d)$ for the outcome in period $t$ under period-two dose $d$. Observed outcomes are $Y_{i,t}=Y_{i,t}(D_i)$, and $\Delta Y=Y_{t=2}-Y_{t=1}$.

> [!definition] Definition: level effects and causal responses (Callaway Goodman-Bacon Sant'Anna 2021, Sec. 3.1)
> For a unit, the **level treatment effect** of dose $d$ at time $t$ is $Y_t(d)-Y_t(0)$. The **causal response** at $d$ is $Y_t'(d)$, the derivative of the potential outcome in the dose (for a continuous dose; strictly the limit $\lim_{h\to0^+}(Y_t(d+h)-Y_t(d))/h$, so differentiability is not required), or $(Y_t(d_j)-Y_t(d_{j-1}))/(d_j-d_{j-1})$ between adjacent doses of a discrete treatment. With a binary treatment the two coincide.

^def-cgs-level-effect-causal-response

### Building-block parameters

> [!definition] Definition: dose-specific average effects (Callaway Goodman-Bacon Sant'Anna 2021, Sec. 3.1)
> Average (level) treatment effects:
> $$
> ATT(d|d')=\mathbb E[Y_{t=2}(d)-Y_{t=2}(0)\mid D=d'],\qquad ATT(d)=\mathbb E[Y_{t=2}(d)-Y_{t=2}(0)\mid D>0].
> $$
> Average causal responses for a continuous dose:
> $$
> ACRT(d|d')=\left.\frac{\partial ATT(l|d')}{\partial l}\right|_{l=d}=\left.\frac{\partial\,\mathbb E[Y_{t=2}(l)\mid D=d']}{\partial l}\right|_{l=d},\qquad ACRT(d)=\frac{\partial ATT(d)}{\partial d}=\frac{\partial\,\mathbb E[Y_{t=2}(d)\mid D>0]}{\partial d}.
> $$
> For a discrete dose, $ACRT(d_j|d_k)=\mathbb E[Y_{t=2}(d_j)-Y_{t=2}(d_{j-1})\mid D=d_k]/(d_j-d_{j-1})$ and $ACRT(d_j)$ is the same contrast among all treated ($D>0$).

^def-cgs-att-acrt

- $ATT(d|d)$ is the effect of dose $d$ on the units that actually got $d$; $ATT(d|d')$ with $d'\neq d$ refers to a dose a group did not receive.
- $ATT(d)$ averages over **all** treated units, not only dose group $d$.
- The discrete $ACRT$ scales the change in expected outcomes by the change in dose, which differs from the Angrist and Imbens (1995) definition.

**Figure 2** draws $ATT(\cdot|d)$ as a concave curve: $ATT(d|d)$ and $ATT(d'|d)$ are heights, $ACRT(d|d)$ is the slope of a tangent, and a discrete $ACRT(d'|d)$ is the slope of a chord.

**Why the distinction matters.** All $ATT(d|d)$ could be large and positive while some $ACRT(d|d)$ are zero or negative. Mistaking a large ATT for an ACRT suggests that raising everyone's dose would have large effects; mistaking a small ACRT for an ATT suggests a policy failed when it only has small effects at the margin.

### Scalar summaries

> [!definition] Definition: local and global summary parameters (Callaway Goodman-Bacon Sant'Anna 2021, Sec. 3.1)
> $$
> ATT^{loc}=\mathbb E[ATT(D|D)\mid D>0],\qquad ATT^{glob}=\mathbb E[ATT(D)\mid D>0],
> $$
> $$
> ACRT^{loc}=\mathbb E[ACRT(D|D)\mid D>0],\qquad ACRT^{glob}=\mathbb E[ACRT(D)\mid D>0].
> $$
> "loc" averages effects that are local to each dose group's own dose; "glob" averages effects of each dose across all treated units. All four use the dose distribution among the treated as weights and are the best approximations to the functional parameters in mean squared distance; $ACRT^{loc}$ and $ACRT^{glob}$ are average-derivative parameters.

^def-cgs-summary-parameters

### Assumptions

- **Assumption 1 (random sampling).** $\{Y_{i,t=2},Y_{i,t=1},D_i\}_{i=1}^n$ is iid.
- **Assumption 2 (treatment).** No unit is treated in period 1; in period 2 the dose has support $\mathcal D=\{0\}\cup\mathcal D_+$ with $\mathcal D_+\subseteq(0,\infty)$, and $\mathbb P(D=0)>0$ (a mass of untreated units; the no-untreated case is in Remark 3.1).
- **Assumption 3 (no anticipation and observed outcomes).** For all $d\in\mathcal D$, $Y_{i,t=1}=Y_{i,t=1}(d)=Y_{i,t=1}(0)$ and $Y_{i,t=2}=Y_{i,t=2}(D_i)$.
- **Assumption 4 (continuous or multi-valued discrete).** Either (a) $\mathcal D_+=\mathcal D_+^c=(d_L,d_U)$ with a Lebesgue density $f_{D|D>0}(d)>0$ on it and $\mathbb E[\Delta Y|D=d]$ differentiable there (the lowest dose may be arbitrarily close to zero or strictly above it), or (b) $\mathcal D_+=\mathcal D_+^{mv}$, a set of positive integers indexing doses $d_j$ with $\mathbb P(D=d)>0$ for each.

## Examples

> [!example] Example: one market, two questions (vault illustration, not from the paper)
> A retailer runs extra TV weight in some DMAs: dose $d$ = added GRPs per week. Suppose markets that received $d=200$ would have gained 4 units of sales per store from $d=200$ ($ATT(200|200)=4$) but only 3 from $d=100$ ($ATT(100|200)=3$). The level effect of the campaign in those markets is 4. The discrete causal response between 100 and 200 GRPs in those markets is $ACRT(200|200)=(4-3)/100=0.01$ per GRP. A planner asking "should we keep the campaign?" wants the 4; a planner asking "should we add 100 more GRPs?" wants something like the 0.01, evaluated at the higher dose.

## Connections

- The binary multi-period analogue is $ATT(g,t)$: [[Group-Time Average Treatment Effects]].
- Causal responses generalize the "average causal effect" of a variable-intensity treatment in IV: [[Local Average Treatment Effects]].
- Dose-response curves estimated under unconfoundedness instead of parallel trends: [[Doss VandenBerg 2026 - Setup and Doubly Robust Pseudo-Outcomes]].

## See Also

- [[Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses]] — which of these parameters PT identifies.
- [[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]] — the stronger assumption needed for $ATT(d)$ and $ACRT$.
