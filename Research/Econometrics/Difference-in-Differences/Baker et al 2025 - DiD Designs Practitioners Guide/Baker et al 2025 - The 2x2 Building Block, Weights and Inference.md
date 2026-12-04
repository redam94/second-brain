---
title: "Baker et al 2025 - The 2x2 Building Block, Weights and Inference"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - type/theorem
  - doc/paper
source: "[[raw/2503.13323 Baker et al 2025 - DiD Designs Practitioners Guide.md]]"
source_location: "Sec. 3, Eqs. (3.1)-(3.7), Assumptions NA and PT, Tables 2-3, pp. 6-15"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Baker et al 2025 - DiD Designs Practitioners Guide"
doc_type: paper
status: ingested
depends_on:
  - "[[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]]"
  - "[[Differences-in-Differences]]"
used_by:
  - "[[Baker et al 2025 - Covariates and Conditional Parallel Trends]]"
  - "[[Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs]]"
aliases:
  - 2x2 DiD building block
  - population-weighted ATT
  - four-means DiD estimator
---

# Baker et al 2025 - The 2x2 Building Block, Weights and Inference

> [!summary]
> The $2\times2$ design has one target, $ATT(2)$, the average effect in the post period on the treated group, possibly averaged with population weights. It is identified by **no anticipation** plus **parallel trends** in untreated outcomes, and equals the difference of two before-after changes in (weighted) group means. The interaction regression, the two-way fixed effects regression and the first-difference regression all reproduce that four-means number exactly. Weights are part of the estimand: in the Medicaid data the unweighted DiD is 0.1 deaths per 100,000 and the population-weighted one is $-2.6$. Standard errors depend on whether one takes a sampling, design-based or model-based view of where randomness comes from.

## Overview

Section 3 sets up the notation and vocabulary that every later section reuses: potential outcomes indexed by treatment, a weighted target parameter, the two identifying assumptions and the equivalence between "four means" and regression. Everything else in the guide is a $2\times2$ with something added.

## Main Content

### Setup

Units $i$ are observed in periods $t=1$ (pre) and $t=2$ (post). $D_i=1$ marks the treatment group (counties in states that expanded Medicaid in 2014), $D_i=0$ the comparison group (counties in states that had not expanded by 2019). Each unit has potential outcomes $Y_{i,t}(0)$ and $Y_{i,t}(1)$, and observed $Y_{i,t}=D_iY_{i,t}(1)+(1-D_i)Y_{i,t}(0)$ in the post period. A weight $\omega_i$ (here the county's 2013 adult population) defines weighted expectations $\mathbb E_\omega[\cdot]$.

> [!definition] Definition: Assumption NA, no anticipation (Baker et al 2025, Sec. 3)
> Treatment has no effect before it starts: in the pre-treatment period, treated units' observed outcomes are their untreated potential outcomes, $Y_{i,t=1}(1)=Y_{i,t=1}(0)$ (stated here in this note's notation).

^def-baker-no-anticipation

> [!definition] Definition: weighted ATT in the post period (Baker et al 2025, Eq. 3.2)
> $$
> ATT(2)=\mathbb E_\omega\big[Y_{i,t=2}(1)-Y_{i,t=2}(0)\mid D_i=1\big].
> $$
> With $\omega_i=1$ it is the average effect across treated counties; with population weights it is the average effect across treated **adults**.

^def-baker-weighted-att

The authors stress that weights are a choice of target, not a technical fix (citing Solon, Haider and Wooldridge 2015): a county-average and a person-average effect differ when effects vary with county size.

> [!definition] Definition: Assumption PT, parallel trends (Baker et al 2025, Eq. 3.3)
> $$
> \mathbb E_\omega\big[Y_{i,t=2}(0)-Y_{i,t=1}(0)\mid D_i=1\big]=\mathbb E_\omega\big[Y_{i,t=2}(0)-Y_{i,t=1}(0)\mid D_i=0\big].
> $$
> The (weighted) average change in untreated outcomes would have been the same in both groups.

^def-baker-parallel-trends

> [!theorem] Theorem: four-means identification of ATT(2) (Baker et al 2025, Eqs. 3.4-3.5)
> Under Assumptions NA and PT,
> $$
> ATT(2)=\big(\mathbb E_\omega[Y_{i,t=2}\mid D_i=1]-\mathbb E_\omega[Y_{i,t=1}\mid D_i=1]\big)-\big(\mathbb E_\omega[Y_{i,t=2}\mid D_i=0]-\mathbb E_\omega[Y_{i,t=1}\mid D_i=0]\big).
> $$
> The treated group's observed change minus the comparison group's change; the second term stands in for the treated group's untreated change.

^thm-baker-four-means

Remarks the paper adds about PT:

- PT is an assumption about counterfactual trends; it trades off a selection story (who gets treated) against a time-series story (how untreated outcomes evolve), as discussed by Ghanem et al. (2022) and Marx et al. (2024).
- PT is sensitive to functional form: it can hold for $Y$ but fail for $\log Y$. Roth and Sant'Anna (2023b) show that PT is insensitive to transformations only if it holds for the whole distribution of $Y(0)$, which has testable implications; the paper reports p-values above 0.80 for that check in its application.

### The Medicaid 2×2 (Table 2)

| | Expansion 2013 | Expansion 2014 | Change | Non-expansion 2013 | Non-expansion 2014 | Change | DiD |
|---|---|---|---|---|---|---|---|
| Unweighted | 419.2 | 428.5 | 9.3 | 474.0 | 483.1 | 9.1 | 0.1 |
| Weighted | 322.7 | 326.5 | 3.7 | 376.4 | 382.7 | 6.3 | $-2.6$ |

Mortality is per 100,000 adults aged 20-64. Expansion counties had lower mortality in both years; the DiD uses only the change in the gap.

### Regression equivalence (Eq. 3.7, Table 3)

The same number comes out of

$$
Y_{i,t}=\alpha+\gamma D_i+\lambda\,\mathbf 1\{t=2\}+\beta^{2\times2}\big(D_i\times\mathbf 1\{t=2\}\big)+e_{i,t},
$$

and out of the two-way fixed effects version with unit and time effects, and the first-difference regression of $\Delta Y_i$ on $D_i$. In Table 3 the unweighted interaction coefficient is 0.1 (s.e. 3.7) in all three specifications, with constant 474.0, expansion-group coefficient $-54.8$ and post coefficient 9.1, which are exactly the comparison-group mean, the 2013 gap and the comparison-group change. With population weights the interaction is $-2.6$ (s.e. 1.5), constant 376.4, group gap $-53.7$, post 6.3. A footnote warns that the equivalence breaks if the weights change over time.

### Inference

The paper separates three views of where randomness comes from: **sampling-based** (units are draws from a larger population), **design-based** (treatment assignment is random, the units are fixed; Abadie et al. 2020, 2023; Rambachan and Roth 2024) and **model-based** (errors in a statistical model). The authors cluster standard errors by county, a sampling view; under a design-based view in which expansion is assigned at the state level, clustering by state would be the natural choice. Their advice is to say which view one takes and match the clustering to it.

## Examples

> [!example] Worked example: weights change the estimand (illustration, not from the paper)
> Two treated regions: a city with 900,000 adults whose mortality falls by 6 relative to its comparison group, and a rural area with 100,000 adults whose mortality rises by 2. The unweighted (region-average) $ATT$ is $(-6+2)/2=-2$; the population-weighted $ATT$ is $0.9\times(-6)+0.1\times 2=-5.2$. Both are correct answers to different questions. The Medicaid data show the same pattern on a smaller scale: weighting by population moves the DiD from 0.1 to $-2.6$, because, once counties count by population, mortality rose less in expansion counties (3.7) than in non-expansion counties (6.3).

## Connections

- [[Differences-in-Differences]] — the textbook $2\times2$ and its regression form.
- [[Group-Time Average Treatment Effects]] — the multi-period generalization of $ATT(2)$.
- [[Identifying Assumptions for Staggered DiD]] — no anticipation and parallel trends with many groups.
- [[Baker et al 2025 - Covariates and Conditional Parallel Trends]] — what changes when PT holds only conditional on covariates.
- [[Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses]] — the same building-block logic with a continuous dose.

## See Also

- [[Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs]] — many $2\times2$s, one per post period.
- [[Geo-Experiment Design and Power Analysis]] — choosing the unit of randomization, which also fixes the clustering level.
