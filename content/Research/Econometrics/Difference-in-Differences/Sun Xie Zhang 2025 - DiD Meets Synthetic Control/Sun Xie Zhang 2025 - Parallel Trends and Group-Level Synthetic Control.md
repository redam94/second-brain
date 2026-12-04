---
title: "Sun Xie Zhang 2025 - Parallel Trends and Group-Level Synthetic Control"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/synthetic-control
  - type/definition
  - doc/paper
source: "[[raw/2503.11375 Sun Xie Zhang 2025 - DiD Meets Synthetic Control.md]]"
source_location: "Secs. 2.1-2.2, Assumptions NA, PDS, O, PT, SC, Eq. (1), pp. 5-10"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Sun Xie Zhang 2025 - DiD Meets Synthetic Control"
doc_type: paper
status: ingested
depends_on:
  - "[[Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview]]"
  - "[[Synthetic Control Requirements]]"
  - "[[Baker et al 2025 - Covariates and Conditional Parallel Trends]]"
used_by:
  - "[[Sun Xie Zhang 2025 - Doubly Robust DiD-SC Moment]]"
aliases:
  - group-level synthetic control assumption
  - Assumption SC (Sun Xie Zhang)
  - covariate-dependent synthetic control weights
---

# Sun Xie Zhang 2025 - Parallel Trends and Group-Level Synthetic Control

> [!summary]
> Individuals are observed over $\mathcal T$ periods and belong to one of $N_G+1$ groups; group 1 is treated in the last period only. Two identifying assumptions are offered, and only one needs to hold. **Parallel trends**: conditional on covariates $X$, the treated group's untreated change from $\mathcal T-1$ to $\mathcal T$ equals that of every control group. **Synthetic control**: conditional on $X$, the treated group's untreated mean in every period is a fixed weighted average of the control groups' means, with weights that sum to one, may depend on $X$, and need not be non-negative; identifying them requires $\mathcal T\ge N_G$. Parallel trends is a strong cross-group restriction over two periods, synthetic control a weaker cross-group restriction that must persist over all periods; neither implies the other.

## Overview

The data are micro panels with a group structure: households within states, observed in a survey for a few years. Treatment is assigned to a whole group, for example a state policy. Asymptotics let the number of individuals $n$ grow, with $N_G$, $\mathcal T$ and the number of cross-fitting folds fixed.

## Main Content

### Setup (Sec. 2.1)

Group indicator $\mathcal G_g=\mathbf 1\{G=g\}$; group 1 is treated at $\mathcal T$, groups $2,\dots,N_G+1$ are controls ("donors"). Potential outcomes are written over treatment paths; with one treatment date, $Y_t(1)$ and $Y_t(0)$. Covariates $X$ are time-invariant.

> [!definition] Definition: target and sampling assumptions (Sun Xie Zhang 2025, Sec. 2.1)
> The target is the ATT in the treated period,
> $$
> \theta\equiv\mathbb E[Y_{\mathcal T}(1)-Y_{\mathcal T}(0)\mid G=1].
> $$
> **Assumption NA** (no anticipation): $Y_t(1)=Y_t(0)$ for $t<\mathcal T$. **Assumption PDS** (panel sampling): an iid sample of $(Y_1,\dots,Y_{\mathcal T},G,X)$. **Assumption O** (overlap): $p_g(X)=P(G=g\mid X)>0$ almost surely for every group.

^def-sxz-setup

The paper notes the approach extends to distributional targets by replacing $Y$ with $h(Y)$.

### The two identifying assumptions (Sec. 2.2)

> [!definition] Definition: Assumption PT, conditional parallel trends (Sun Xie Zhang 2025, Sec. 2.2)
> For each control group $g\ge2$,
> $$
> \mathbb E[Y_{\mathcal T}(0)-Y_{\mathcal T-1}(0)\mid G=1,X]=\mathbb E[Y_{\mathcal T}(0)-Y_{\mathcal T-1}(0)\mid G=g,X]\quad\text{a.s.}
> $$

^def-sxz-pt

> [!definition] Definition: Assumption SC, group-level synthetic control (Sun Xie Zhang 2025, Eq. 1)
> There are weight functions $w=(w_2,\dots,w_{N_G+1})$ summing to one such that, for almost all $x$,
> $$
> \mathbb E[Y_t(0)\mid G=1,X=x]=\sum_{g=2}^{N_G+1}w_g(x)\,\mathbb E[Y_t(0)\mid G=g,X=x],\qquad t=1,\dots,\mathcal T,
> $$
> and $\mathcal T\ge N_G$.

^def-sxz-sc

**Why this form of parallel trends.** It matches the group and time fixed-effects regressions applied researchers already run; it restricts only the last pre-period to the treated period, much weaker in time than the whole-horizon common trend of two-way fixed effects; with two or more control groups it is overidentified, so deviating controls can be tested and dropped (though at least one valid control must be chosen on domain knowledge); and conditioning on $X$ makes it more plausible when covariates differ across groups (Abadie 2005; Ghanem, Sant'Anna and Wüthrich 2026).

**Why this form of synthetic control.** Weights may vary with $X$, so the synthetic match is imposed only within covariate cells; they are constant over time, so pre-treatment data identify them and they carry into the treated period. Non-negativity is not needed but can be imposed without changing the theory. A factor model motivates it: if $Y_{i,t}(0)=\lambda(G_i,X_i)'F_t+\varepsilon_{i,t}$ with $\mathbb E[\varepsilon\mid X,G]=0$, Assumption SC holds when the treated group's loadings are a weighted average of the donors', $\lambda(1,x)=\sum_g w_g(x)\lambda(g,x)$.

**Short panels suffice.** Classical synthetic control needs the number of pre-periods to grow. Here one needs only $\mathcal T\ge N_G$, because the weights are identified from many individuals in each group; the authors note this often holds in monthly CPS data with states as groups. If $\mathcal T<N_G$, they suggest keeping only the most relevant donors, or a penalty in weight estimation as in synthetic DiD (left for future work).

**Contrast with other identification routes.** Gunsilius (2023) matches whole distributions and does not let weights depend on covariates. Assuming the post-treatment untreated outcome is independent of treatment given lagged outcomes (Robbins et al. 2017; Ding and Li 2019; Kellogg et al. 2021) is relatively strong; parallel trends is conceptually less demanding.

## Examples

> [!example] Worked example: when each assumption holds (illustration, not from the paper)
> A retailer raises prices in region A and holds out regions B, C and D, with four pre-periods of customer-level spend. Suppose untreated spend follows two regional demand factors. If B, C and D all had the same last-period change as A among customers of the same tenure, PT holds. If instead A's loadings equal $0.5$ B's $+0.3$ C's $+0.2$ D's for long-tenure customers and $0.2/0.4/0.4$ for new ones, PT can fail (each region moves differently) while SC holds with tenure-dependent weights, identified because four pre-periods plus the treated period give $\mathcal T=5\ge N_G=3$.

## Connections

- [[Synthetic Control Requirements]], [[Synthetic Control Bias Theory]] — why classical synthetic control needs long pre-periods; here many individuals per group take that role.
- [[Generalized Synthetic Control Method]] — the interactive fixed-effects model behind the factor motivation.
- [[Baker et al 2025 - Covariates and Conditional Parallel Trends]] — conditional parallel trends in the $2\times2$ case.

## See Also

- [[Sun Xie Zhang 2025 - Doubly Robust DiD-SC Moment]] — the moment that is valid under either assumption.
