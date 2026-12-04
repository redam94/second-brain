---
title: "Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - type/theorem
  - doc/paper
source: "[[raw/2107.02637 Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment.md]]"
source_location: "Sec. 3.2.2, Assumption SPT, Theorem 3.3, Corollary 3.1, pp. 12-14; Sec. 5.1, Eq. (5.1), pp. 21-23"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment"
doc_type: paper
status: ingested
depends_on:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses]]"
used_by:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]]"
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies]]"
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application]]"
aliases:
  - strong parallel trends
  - SPT assumption
---

# Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters

> [!summary]
> **Strong parallel trends** (SPT) says the average outcome path that the whole treated population would have had under dose $d$ equals the path dose group $d$ actually had. With PT it is equivalent to $ATT(d|d)=ATT(d)$: no selection into a particular dose on the basis of gains. Under SPT, $ATT(d)$, differences across doses and the causal responses $ACRT(d)$ are identified by the same contrasts that PT used (Theorem 3.3), and so are $ATT^{glob}$ and $ACRT^{glob}$ (Corollary 3.1). Because SPT concerns treated potential outcomes, no pre-treatment test can distinguish it from PT. Section 5.1 sketches three weaker routes: a known sign of selection bias (bounds), SPT on a sub-range of doses, and SPT conditional on covariates.

## Overview

The authors stress that they are not proposing SPT as an assumption researchers should readily adopt; in many applications it "may be a strong or implausible assumption". Their point is that many natural targets in continuous DiD need it, and that empirical work often writes as if it assumed PT while interpreting results as if it assumed SPT.

## Main Content

> [!definition] Definition: Assumption SPT, strong parallel trends (Callaway Goodman-Bacon Sant'Anna 2021, Sec. 3.2.2)
> For all $d\in\mathcal D$,
> $$
> \mathbb E[Y_{t=2}(d)-Y_{t=1}(0)\mid D>0]=\mathbb E[Y_{t=2}(d)-Y_{t=1}(0)\mid D=d].
> $$
> Under no anticipation the right-hand side is the observed path of dose group $d$. With a binary treatment SPT reduces to ordinary parallel trends. It is not nested with PT (it says nothing about untreated outcomes for every dose group), but it is typically much stronger because it involves $Y_t(d)$ for doses units did not take.

^def-cgs-strong-parallel-trends

**Interpretation as a homogeneity restriction.** Maintaining PT, SPT is equivalent to $ATT(d|d)=ATT(d)$ for all doses. Treated units may still select into treatment, but among the treated, selection into a particular amount on the basis of treatment effects is ruled out. It can also be read as a structural assumption that lets one extrapolate the effect of $d$ in dose group $d$ to the whole treated population.

> [!theorem] Theorem: identification under strong parallel trends (Callaway Goodman-Bacon Sant'Anna 2021, Theorem 3.3)
> Under Assumptions 1, 2, 3 and SPT:
>
> (a) for $d\in\mathcal D_+$, $ATT(d)=\mathbb E[\Delta Y|D=d]-\mathbb E[\Delta Y|D=0]$;
>
> (b) for $(h,l)\in\mathcal D_+\times\mathcal D_+$, $\mathbb E[Y_{t=2}(h)-Y_{t=2}(l)\mid D>0]=ATT(h)-ATT(l)=\mathbb E[\Delta Y|D=h]-\mathbb E[\Delta Y|D=l]$;
>
> (c) under Assumption 4(a), for $d\in\mathcal D_+^c$, $ACRT(d)=\partial\,\mathbb E[\Delta Y|D=d]/\partial d$;
>
> (d) under Assumption 4(b), $ACRT(d_j)=\big(\mathbb E[\Delta Y|D=d_j]-\mathbb E[\Delta Y|D=d_{j-1}]\big)/(d_j-d_{j-1})$.

^thm-cgs-spt-identification

**Same estimand, different meaning.** SPT changes the interpretation of the estimand, not its form: the slope of $\mathbb E[\Delta Y|D=d]$ is $ACRT(d|d)$ plus selection bias under PT and $ACRT(d)$ under SPT. Since only untreated potential outcomes are observed before treatment (Assumption 3), pre-period tests "cannot test the additional content" of SPT.

> [!theorem] Theorem: global summary parameters under SPT (Callaway Goodman-Bacon Sant'Anna 2021, Corollary 3.1)
> Under Assumptions 1, 2, 3 and SPT:
>
> (a) $ATT^{glob}=\mathbb E[\Delta Y|D>0]-\mathbb E[\Delta Y|D=0]$;
>
> (b) under Assumption 4(a),
> $$
> ACRT^{glob}=\mathbb E\left[\left.\frac{\partial\,\mathbb E[\Delta Y|D=d]}{\partial d}\right|_{d=D}\,\middle|\,D>0\right]=\int_{d_L}^{d_U}\left.\frac{\partial\,\mathbb E[\Delta Y|D=d]}{\partial d}\right|_{d=s}f_{D|D>0}(s)\,ds;
> $$
> (c) under Assumption 4(b),
> $$
> ACRT^{glob}=\sum_{j=1}^{J}\left(\frac{\mathbb E[\Delta Y|D=d_j]-\mathbb E[\Delta Y|D=d_{j-1}]}{d_j-d_{j-1}}\right)\mathbb P(D=d_j\mid D>0).
> $$

^thm-cgs-global-parameters

The authors' summary: identification in continuous DiD is a question about the dose-specific building blocks and the parallel-trends assumption, not about the aggregation chosen afterwards. Note that the estimand for $ATT^{glob}$ under SPT is the same as for $ATT^{loc}$ under PT.

### Relaxing strong parallel trends (Sec. 5.1; details in Supplementary Appendix SE, not read)

1. **A known sign of selection bias.** If higher dose groups would have larger effects at every dose ($ATT(d|l)\le ATT(d|h)$ for $l<h$), one gets bounds without SPT, for example $ACRT(d|d)\le\partial\,\mathbb E[\Delta Y|D=d]/\partial d$ (Proposition S7).
2. **SPT on a sub-region $\mathcal D_s\subseteq\mathcal D_+$.**
   $$
   \mathbb E[Y_{t=2}(d)-Y_{t=1}(0)\mid D\in\mathcal D_s]=\mathbb E[Y_{t=2}(d)-Y_{t=1}(0)\mid D=d]\quad\text{for }d\in\mathcal D_s, \tag{5.1}
   $$
   which gives, for $h,l\in\mathcal D_s$, $\mathbb E[\Delta Y|D=h]-\mathbb E[\Delta Y|D=l]=\mathbb E[Y_{t=2}(h)-Y_{t=2}(l)\mid D\in\mathcal D_s]$ (Proposition S8). Only comparisons inside $\mathcal D_s$ are causal. The assumption is non-nested with PT; with $\mathcal D_s$ a set of large doses it can be more plausible than PT, because it only asks that similar high-dose units have no selection bias among themselves, not that they share untreated trends with a very different untreated group.
3. **SPT conditional on covariates $X$.** Then $ATT_x(d)=\mathbb E[Y_{t=2}(d)-Y_{t=2}(0)\mid X=x,D>0]$ is identified and can be compared across doses without selection bias, an intermediate case that is local to $x$.

## Examples

> [!example] Example: when randomizing the dose buys SPT (vault illustration)
> In the three-market example of [[Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses]], the high-dose markets had $ATT(1|2)=4$ against $ATT(1|1)=2$. If instead the spend level were randomized among markets chosen to be treated, each dose group would be a random draw from the treated population, so $ATT(d|d)=ATT(d)$ for every $d$ and SPT holds by design. The cross-dose slope then estimates $ACRT(d)$ for the treated population. A geo test with randomized spend cells is the marketing version of this.

## Connections

- SPT is an assumption about effect heterogeneity, similar in spirit to the "no selection on gains" conditions behind IV interpretations: [[Local Average Treatment Effects]].
- Bounding under a known sign of bias is a partial-identification idea; for parallel-trends violations themselves see [[Honest DiD - Sensitivity to Parallel Trends Violations]].
- A way to make "how strong would a violation have to be" quantitative in DiD: [[Wang et al 2026 - OVB in DiD - Overview]].

## See Also

- [[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]] — what SPT does and does not fix in TWFE.
- [[Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application]] — negative $ACRT$ estimates and pre-trends that cast doubt on SPT.
