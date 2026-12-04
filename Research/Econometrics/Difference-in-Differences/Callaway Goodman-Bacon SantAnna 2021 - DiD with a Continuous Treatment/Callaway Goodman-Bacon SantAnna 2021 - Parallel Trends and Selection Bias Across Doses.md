---
title: "Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - type/theorem
  - doc/paper
source: "[[raw/2107.02637 Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment.md]]"
source_location: "Sec. 3.2.1, Assumption PT, Theorems 3.1-3.2, Figure 3, pp. 10-12; Remark 3.1, p. 14; App. A proofs, p. 35"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment"
doc_type: paper
status: ingested
depends_on:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Continuous DiD Setup and Causal Parameters]]"
  - "[[Identifying Assumptions for Staggered DiD]]"
used_by:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]]"
  - "[[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]]"
aliases:
  - selection bias in continuous DiD
  - dose-group selection bias
---

# Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses

> [!summary]
> Under parallel trends in **untreated** outcomes across all dose groups, the DiD of dose group $d$ against the untreated group identifies $ATT(d|d)$, and the treated-vs-untreated DiD identifies $ATT^{loc}$ (Theorem 3.1). But the difference in outcome paths between two dose groups equals a causal response **plus** a selection-bias term, $ATT(l|h)-ATT(l|l)$, the gap between the two groups' effects of the same dose (Theorem 3.2). PT says nothing about how treated potential outcomes differ across groups, so the slope of $\mathbb E[\Delta Y|D=d]$ in $d$ is not a causal response under PT.

## Overview

This is the paper's central identification result. It explains why a dose-response pattern in a DiD, often taken as extra evidence for causality, cannot by itself be read as the marginal effect of the dose.

## Main Content

> [!definition] Definition: Assumption PT, parallel trends (Callaway Goodman-Bacon Sant'Anna 2021, Sec. 3.2.1)
> For all $d\in\mathcal D_+$,
> $$
> \mathbb E[Y_{t=2}(0)-Y_{t=1}(0)\mid D=d]=\mathbb E[Y_{t=2}(0)-Y_{t=1}(0)\mid D=0].
> $$
> The evolution of untreated outcomes that units with any dose $d$ would have experienced equals the evolution for the untreated group.

^def-cgs-parallel-trends

> [!theorem] Theorem: identification of ATT(d|d) under PT (Callaway Goodman-Bacon Sant'Anna 2021, Theorem 3.1)
> Under Assumptions 1, 2, 3 and PT, $ATT(d|d)$ is identified for all $d\in\mathcal D_+$:
> $$
> ATT(d|d)=\mathbb E[\Delta Y\mid D=d]-\mathbb E[\Delta Y\mid D=0].
> $$
> Furthermore, $ATT^{loc}=\mathbb E[\Delta Y\mid D>0]-\mathbb E[\Delta Y\mid D=0]$.

^thm-cgs-att-dd

This generalizes Fricke (2017) from two doses to richer patterns. PT is **not** strong enough to identify $ATT(d)$, the effect of $d$ on all treated units.

> [!theorem] Theorem: comparisons across dose groups mix causal effects and selection bias (Callaway Goodman-Bacon Sant'Anna 2021, Theorem 3.2)
> Under Assumptions 1, 2, 3 and PT:
>
> (a) For $(h,l)\in\mathcal D_+\times\mathcal D_+$,
> $$
> \mathbb E[\Delta Y|D=h]-\mathbb E[\Delta Y|D=l]=ATT(h|h)-ATT(l|l)=\underbrace{\mathbb E[Y_{t=2}(h)-Y_{t=2}(l)\mid D=h]}_{\text{causal effect}}+\underbrace{\big(ATT(l|h)-ATT(l|l)\big)}_{\text{selection bias}}.
> $$
> (b) If Assumption 4(a) also holds, for $d\in\mathcal D_+^c$,
> $$
> \frac{\partial\,\mathbb E[\Delta Y|D=d]}{\partial d}=\frac{\partial ATT(d|d)}{\partial d}=ACRT(d|d)+\underbrace{\left.\frac{\partial ATT(d|l)}{\partial l}\right|_{l=d}}_{\text{local selection bias}}.
> $$
> (c) If instead Assumption 4(b) holds,
> $$
> \frac{\mathbb E[\Delta Y|D=d_j]-\mathbb E[\Delta Y|D=d_{j-1}]}{d_j-d_{j-1}}=ACRT(d_j|d_j)+\underbrace{\frac{ATT(d_{j-1}|d_j)-ATT(d_{j-1}|d_{j-1})}{d_j-d_{j-1}}}_{\text{scaled selection bias}}.
> $$

^thm-cgs-selection-bias

**Reading the theorem.** Outcome paths differ between dose groups for two reasons: the causal response to the different dose, and the fact that the groups could have different effects of the **same** dose. PT restricts untreated outcomes only, so it does not rule out the second. The selection-bias term is "a version of selection-on-gains": in Figure 3, with doses $d$ and $d'=d+1$, the chord from $(d,ATT(d|d))$ to $(d',ATT(d'|d'))$ is steeper than $ACRT(d'|d')$ because it jumps from one group's $ATT$ curve to the other's, and the jump equals $ATT(d|d')-ATT(d|d)$. That term is not identified because $Y_{t=2}(d)$ is never seen for the dose-$d'$ group.

**Proof idea (App. A).** Add and subtract $\mathbb E[\Delta Y|D=0]$ and use Theorem 3.1 to get $ATT(h|h)-ATT(l|l)$; then add and subtract $\mathbb E[Y_{t=2}(l)|D=h]$ to split it into $\mathbb E[Y_{t=2}(h)-Y_{t=2}(l)|D=h]$ and $ATT(l|h)-ATT(l|l)$ (Eqs. A.2-A.4). Part (b) takes $h\to0$ in the same split; part (c) sets $h=d_j$, $l=d_{j-1}$.

### No untreated units (Remark 3.1)

Many continuous designs have every unit treated to some degree. Then $ATT(d|d)$ and $ATT(d)$ cannot be recovered directly, but one can compare dose group $d$ with the lowest dose $d_L$. Under PT with no untreated units,

$$
\mathbb E[\Delta Y|D=d]-\mathbb E[\Delta Y|D=d_L]=ATT(d|d)-ATT(d_L|d_L),
$$

which by Theorem 3.2 mixes the average causal response of moving from $d_L$ to $d$ with selection bias. Under strong parallel trends the same contrast equals $ATT(d)-ATT(d_L)=\mathbb E[Y_{t=2}(d)-Y_{t=2}(d_L)\mid D>0]$, with no selection bias. So, unlike the binary case, dose variation can teach something without an untreated group, but only under a stronger assumption (see also Fricke 2017; details in the Supplementary Appendix SD.1, not read).

## Examples

> [!example] Example: a dose slope driven by selection (vault illustration with invented numbers)
> Two sets of markets get a spend increase: low dose $l=1$ and high dose $h=2$ (in \$100k). Suppose every market's untreated trend is the same (PT holds), and true effects are
>
> | | effect of dose 1 | effect of dose 2 |
> |---|---|---|
> | low-dose markets | $ATT(1\mid 1)=2$ | $ATT(2\mid 1)=2.5$ |
> | high-dose markets | $ATT(1\mid 2)=4$ | $ATT(2\mid 2)=4.5$ |
>
> The high-dose markets were picked because they respond more. The observed DiD gap between the groups is $ATT(2|2)-ATT(1|1)=4.5-2=2.5$ per \$100k. The causal effect of the extra \$100k in high-dose markets is $ATT(2|2)-ATT(1|2)=0.5$, and the selection bias is $ATT(1|2)-ATT(1|1)=2$. The naive "marginal return" is five times the truth, even though parallel trends holds exactly.

## Connections

- The binary-treatment versions of PT and no-anticipation: [[Identifying Assumptions for Staggered DiD]].
- Selection-on-gains in the potential-outcomes framework: [[Local Average Treatment Effects]].
- Pre-trend tests cannot detect this bias, since it concerns treated potential outcomes: [[Pre-Trend Testing and Its Pitfalls]].

## See Also

- [[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]] — the assumption that sets the selection-bias term to zero.
- [[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]] — the same bias term inside $\beta^{twfe}$.
