---
title: "Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - type/theorem
  - doc/paper
source: "[[raw/2107.02637 Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment.md]]"
source_location: "Sec. 1, Eq. (1.1), pp. 2-3; Sec. 3.3, Table 1, Theorem 3.4, Eq. (3.1), Remark 3.2, pp. 14-18; Sec. 5.3, p. 24"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment"
doc_type: paper
status: ingested
depends_on:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses]]"
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]]"
used_by:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application]]"
aliases:
  - TWFE with a continuous treatment
  - continuous-dose TWFE decomposition
---

# Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose

> [!summary]
> The two-period TWFE coefficient $\beta^{twfe}$ on $D_i\cdot Post_t$ equals the OLS slope of $\Delta Y$ on $D$ and can be written four ways (Theorem 3.4): (a) a positively weighted integral of $ACRT(l|l)$ **plus** selection bias; (b) a weighted integral of $ATT(l|l)$ with weights that integrate to **zero** (negative below the mean dose); (c) a weighted integral of $ATT(l|l)/l$ with negative weights that integrate to one; (d) a positively weighted integral of scaled $2\times2$ comparisons, each a causal response plus selection bias. SPT removes the bias terms but leaves weights that peak at the mean dose, differ from the dose distribution and depend on how many units are untreated. The authors' advice: choose the target and its weights explicitly ($ATT^{loc}$, $ACRT^{glob}$) instead of letting TWFE choose.

## Overview

The common practice is to run

$$
Y_{i,t}=\theta_t+\eta_i+\beta^{twfe}D_i\cdot Post_t+v_{i,t}, \tag{1.1}
$$

a specification motivated by two-period, two-group DiD and recommended by textbooks (Cameron and Trivedi 2005; Angrist and Pischke 2008; Wooldridge 2010) for more general cases. Researchers read $\beta^{twfe}$ in three ways: as a causal response (the effect of one more unit of dose); as a scaled level effect, reporting $d\times\beta^{twfe}$ for a representative $d$ as $ATT(d)$ (Acemoglu and Finkelstein: a 38 percent Medicare share times 1.129 gives about 0.42 for the average hospital, which implicitly sets $\beta^{twfe}=ATT(d|d)/d$); or as a scaled $2\times2$ effect between two representative doses such as the 25th and 75th percentiles. The question is which of these is justified and when.

## Main Content

### The weights (Table 1)

| Decomposition | Weights on $D>0$ | Weight on $D=0$ |
|---|---|---|
| Causal response | $w_1^{acrt}(l)=\dfrac{(\mathbb E[D\mid D\ge l]-\mathbb E[D])\,\mathbb P(D\ge l)}{\mathrm{Var}(D)}$ | $w_0^{acrt}=\dfrac{(\mathbb E[D\mid D>0]-\mathbb E[D])\,\mathbb P(D>0)\,d_L}{\mathrm{Var}(D)}$ |
| Levels | $w_1^{lev}(l)=\dfrac{l-\mathbb E[D]}{\mathrm{Var}(D)}f_D(l)$ | $w_0^{lev}=-\dfrac{\mathbb E[D]\,\mathbb P(D=0)}{\mathrm{Var}(D)}$ |
| Scaled levels | $w^s(l)=l\,\dfrac{l-\mathbb E[D]}{\mathrm{Var}(D)}f_D(l)$ | none |
| Scaled $2\times2$ | $w_1^{2\times2}(l,h)=\dfrac{(h-l)^2f_D(h)f_D(l)}{\mathrm{Var}(D)}$ | $w_0^{2\times2}(h)=\dfrac{h^2f_D(h)\,\mathbb P(D=0)}{\mathrm{Var}(D)}$ |

### Theorem 3.4

> [!theorem] Theorem: four decompositions of the TWFE coefficient (Callaway Goodman-Bacon Sant'Anna 2021, Theorem 3.4)
> Under Assumptions 1, 2, 3, 4(a) and PT, $\beta^{twfe}$ can be decomposed as follows.
>
> (a) Causal response decomposition:
> $$
> \beta^{twfe}=\int_{d_L}^{d_U}w_1^{acrt}(l)\left(ACRT(l|l)+\underbrace{\left.\frac{\partial ATT(l|h)}{\partial h}\right|_{h=l}}_{\text{selection bias}}\right)dl+w_0^{acrt}\,\frac{ATT(d_L|d_L)}{d_L},
> $$
> with weights that are always positive and integrate to 1.
>
> (b) Levels decomposition: $\beta^{twfe}=\int_{d_L}^{d_U}w_1^{lev}(l)\,ATT(l|l)\,dl$, where $w_1^{lev}(l)\lessgtr0$ for $l\lessgtr\mathbb E[D]$ and $\int_{d_L}^{d_U}w_1^{lev}(l)\,dl+w_0^{lev}=0$.
>
> (c) Scaled levels decomposition: $\beta^{twfe}=\int_{d_L}^{d_U}w^s(l)\,\dfrac{ATT(l|l)}{l}\,dl$, where $w^s(l)\lessgtr0$ for $l\lessgtr\mathbb E[D]$ and $\int_{d_L}^{d_U}w^s(l)\,dl=1$.
>
> (d) Scaled $2\times2$ decomposition:
> $$
> \beta^{twfe}=\int_{d_L}^{d_U}\int_{\mathcal D,h>l}w_1^{2\times2}(l,h)\left(\underbrace{\frac{\mathbb E[Y_{t=2}(h)-Y_{t=2}(l)\mid D=h]}{h-l}}_{\text{causal response}}+\underbrace{\frac{ATT(l|h)-ATT(l|l)}{h-l}}_{\text{selection bias}}\right)dh\,dl+\int_{d_L}^{d_U}w_0^{2\times2}(l)\,\frac{ATT(l|l)}{l}\,dl,
> $$
> with weights that are always positive and integrate to 1.
>
> If SPT replaces PT, the selection-bias terms in (a) and (d) vanish and the rest holds with $ACRT(l|l)\to ACRT(l)$ in (a), $ATT(l|l)\to ATT(l)$ in (b)-(d), and $\mathbb E[Y_{t=2}(h)-Y_{t=2}(l)|D=h]\to\mathbb E[Y_{t=2}(h)-Y_{t=2}(l)|D>0]$ in (d).

^thm-cgs-twfe-decomposition

Part (a) is mechanically related to Yitzhaki (1996). Its second term shows how TWFE handles the discrete jump from 0 to the lowest dose $d_L$: the scaled $ATT(d_L|d_L)/d_L$ is averaged in.

### What each decomposition says

- **(a) Causal responses.** Under PT, $\beta^{twfe}$ is a convex average of $ACRT(d|d)$ plus selection bias, whose sign depends on how effects vary across dose groups at a given dose (if higher-dose groups would have larger effects at every dose, $\beta^{twfe}$ is too large). Under SPT it is *weakly causal* (Blandhol, Bonney, Mogstad and Torgovitsky 2025), but the weights $w_1^{acrt}$ do not equal the dose density $f_{D|D>0}$ and depend on the entire dose distribution, **including the size of the untreated group**. In the application, dropping the untreated hospitals (which leaves the average causal responses unchanged) shrinks the estimate of $\beta^{twfe}$ by 78%. The recommended aggregate is $ACRT^{glob}$, identified in Corollary 3.1.
- **(b) Levels.** The weights integrate to zero, so $\beta^{twfe}$ is not even weakly causal for $ATT(d|d)$. It puts the same total negative weight on $ATT(d|d)$ below $\mathbb E[D]$ as positive weight above: TWFE uses above-average-dose units as an "effective treated group" and below-average-dose units, which may include treated units, as an "effective comparison group". In the Supplementary Appendix (SD.2, not read) this becomes a weighted Wald estimand:
  $$
  \beta^{twfe}=\frac{\mathbb E\big[w_1^{bin}(D)\Delta Y\mid D>\mathbb E[D]\big]-\mathbb E\big[w_0^{bin}(D)\Delta Y\mid D<\mathbb E[D]\big]}{\mathbb E\big[w_1^{bin}(D)D\mid D>\mathbb E[D]\big]-\mathbb E\big[w_0^{bin}(D)D\mid D<\mathbb E[D]\big]}, \tag{3.1}
  $$
  with $w_1^{bin}(d)=|d-\mathbb E[D]|/\mathbb E\big[|D-\mathbb E[D]|\,\big|\,D>\mathbb E[D]\big]$ and $w_0^{bin}(d)=|d-\mathbb E[D]|/\mathbb E\big[|D-\mathbb E[D]|\,\big|\,D\le\mathbb E[D]\big]$. Three problems follow: the denominator makes $\beta^{twfe}$ depend on the average distance between effective treated and comparison groups; the comparison group can contain treated units; and distance weights aggregate across doses. $ATT^{loc}$ has none of these problems, so the authors recommend it for level effects.
- **(c) Scaled levels.** $ATT(d|d)/d$ and $ATT(d)/d$ are "per-dosage" parameters; the weights integrate to one but are negative below the mean dose (the discrete-dose counterpart is Theorem S3 in de Chaisemartin and D'Haultfoeuille 2020's supplement). Averaging slopes from zero does not escape negative weights.
- **(d) Scaled $2\times2$.** Every pair of doses is compared, with positive weights that sum to one, but under PT each comparison carries selection bias, and even under SPT the weights are hard to interpret.

### No untreated units (Remark 3.2)

With no untreated units, (a) and (d) hold with $w_0^{acrt}=0$ and $w_0^{2\times2}=0$. For (b) and (c) $ATT(d|d)$ is not identified, and comparing with the least-treated group means replacing $ATT(l|l)$ by $ATT(l|l)-ATT(d_L|d_L)$, so negative weights and selection bias both enter.

### Multiple periods (Sec. 5.3)

The Supplementary Appendix (SB.2, not read) extends the decompositions to staggered adoption with continuous or multi-valued doses. TWFE then (i) keeps the weighting and selection-bias problems above, (ii) inherits the problems of binary staggered TWFE, including possible negative weights (de Chaisemartin and D'Haultfoeuille 2020; Goodman-Bacon 2021), and (iii) is affected by violations of parallel trends in pre-treatment periods.

### A note on randomized doses

The authors observe that all four decompositions also hold in a cross-section with a randomly assigned dose, so linear specifications can be poor summaries even when the dose is fully randomized.

## Examples

> [!example] Example: rescaling the dose (from the Medicare application, Sec. 6.2)
> Recoding the Medicare share from a 0-1 scale to 0-100 divides $\beta^{twfe}$ by 100 (1.14 becomes 0.0114) while $ATT^{loc}$ is unchanged, because $ATT^{loc}$ compares treated with untreated units and does not use the dose's units. Any "per unit of dose" summary inherits the scale; a level effect does not.

> [!example] Example: why the untreated share moves TWFE (vault reasoning from Table 1)
> In $w_1^{acrt}(l)$ the factor $\mathbb E[D\mid D\ge l]-\mathbb E[D]$ depends on $\mathbb E[D]$, which falls as more units sit at $D=0$. Adding zero-dose markets to a geo panel therefore changes how TWFE weights causal responses at each dose, even though no market's response changed. That is why dropping the untreated group shifted the estimate in the application.

## Connections

- Binary staggered TWFE and its negative weights: [[Difference-in-Differences with Multiple Time Periods - Overview]], [[Event Study Designs and Dynamic Treatment Effects]].
- TWFE as the default DiD regression in textbooks: [[Differences-in-Differences]].
- Practitioner guidance on why TWFE fails with heterogeneity and timing: [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]].

## See Also

- [[Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies]] — estimators that target $ATT^{loc}$ and $ACRT^{glob}$ directly.
- [[Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application]] — Figure 7 compares TWFE weights with the dose density.
