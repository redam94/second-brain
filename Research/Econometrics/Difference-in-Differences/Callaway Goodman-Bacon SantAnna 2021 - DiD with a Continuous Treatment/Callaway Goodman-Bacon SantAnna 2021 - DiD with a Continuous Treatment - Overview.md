---
title: "Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/panel-data
  - type/overview
  - doc/paper
source: "[[raw/2107.02637 Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment.md]]"
source_location: "Whole paper, arXiv:2107.02637v8, main text pp. 1-32 (Secs. 1-6); Appendices B-C pp. 37-42; see raw record for pages not viewed"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment"
doc_type: paper
status: ingested
depends_on:
  - "[[Differences-in-Differences]]"
  - "[[Difference-in-Differences with Multiple Time Periods - Overview]]"
used_by:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Continuous DiD Setup and Causal Parameters]]"
aliases:
  - "Difference-in-Differences with a Continuous Treatment"
  - Callaway Goodman-Bacon Sant'Anna 2021
  - continuous DiD
  - continuous treatment DiD
---

# Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview

> [!summary]
> Callaway, Goodman-Bacon and Sant'Anna study difference-in-differences when units receive different **doses** of a treatment. Standard parallel trends identifies the effect of each dose on the units that chose it, $ATT(d|d)$, and its average over treated units. Comparing dose groups, which is what a dose-response slope does, mixes the causal response with **selection bias** (different dose groups would respond differently to the same dose); removing it needs **strong parallel trends**, a much stronger restriction on effect heterogeneity. The usual TWFE regression of $\Delta Y$ on dose has four valid decompositions, none of them a clean causal summary, so the authors propose estimators that target $ATT$ and $ACRT$ functions and dose-weighted aggregates directly. Applied to the 1983 Medicare PPS reform, the average level effect is 0.80 (s.e. 0.05), while the dose-weighted average causal response is $-0.08$ (s.e. 0.19) against a TWFE coefficient of 1.14.

## Overview

**Research question.** In many DiD applications the treatment comes in a dose or varies in intensity: pollution falls off with distance, localities spend different amounts, minimum wages differ. What causal parameters does such a design identify, under which parallel-trends assumption, and what does the familiar regression $Y_{i,t}=\theta_t+\eta_i+\beta^{twfe}D_i\cdot Post_t+v_{i,t}$ (Eq. 1.1) actually estimate?

**Answer in four parts.**

1. **Two kinds of effect.** A *level treatment effect* compares dose $d$ with no treatment, $Y_t(d)-Y_t(0)$; a *causal response* is the effect of a marginal increase in dose, $Y_t'(d)$ (after Angrist and Imbens 1995). They coincide for a binary treatment but not for a continuous one, and they need different identifying assumptions.
2. **Parallel trends (PT) is enough for levels, not for slopes.** Under PT on untreated outcomes, $ATT(d|d)=\mathbb E[\Delta Y|D=d]-\mathbb E[\Delta Y|D=0]$ (Theorem 3.1). Comparing adjacent dose groups recovers a causal response plus a selection-bias term (Theorem 3.2). **Strong parallel trends** (SPT) removes it (Theorem 3.3), but no pre-trend test can tell PT and SPT apart.
3. **TWFE has many readings and none is good.** $\beta^{twfe}$ is a weighted integral of causal responses plus selection bias, a weighted integral of level effects whose weights sum to zero, of scaled levels with negative weights, or of scaled $2\times2$ comparisons (Theorem 3.4). Even under SPT the causal-response weights differ from the dose distribution and depend on the size of the untreated group.
4. **Forward-engineered estimators.** Saturated regressions for discrete doses; parametric or nonparametric (Chen, Christensen and Kankanala sieve) regressions of $\Delta Y$ on dose among the treated for continuous doses; a binarized DiD for $ATT^{glob}$; plug-in averages for $ACRT^{glob}$; and the extensions to staggered timing and event studies.

## Main Content

### Headline numbers (Medicare PPS application, Sec. 6)

| Quantity | Estimate |
|---|---|
| Static TWFE coefficient on Medicare share (Fig. 1 notes) | 1.138 (0.099) |
| Mean change in capital-labor ratio for untreated hospitals (Fig. 4) | 0.37 |
| $\widehat{ATT}^{loc}$, nonparametric, 4987 treated observations | 0.80 (s.e. 0.05), about 18 percent of the 1983 mean outcome of 4.5 |
| $\widehat{ACRT}^{glob}$, dose-weighted average causal response | $-0.08$ (s.e. 0.19) |
| TWFE coefficient in the two-period data | 1.14; numerator of Eq. (3.1) 0.60, denominator 0.53 |
| Dropping the untreated hospitals | TWFE estimate shrinks by 78% |
| Event-study average of post-treatment $ATT$ (Fig. 8) | 0.755 (0.048) |
| Event-study average of post-treatment $ACRT$ (Fig. 10) | 0.220 (0.170) |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Sec. 1 (pp. 1-4) | motivation, contributions, related literature | this overview |
| Sec. 3.1 and 3.2 start (pp. 7-10) | potential outcomes, $ATT(d\mid d)$, $ATT(d)$, $ACRT$, local and global aggregates, Assumptions 1-4 | [[Callaway Goodman-Bacon SantAnna 2021 - Continuous DiD Setup and Causal Parameters]] |
| Sec. 3.2.1 (pp. 10-12), Remark 3.1, App. A | PT, Theorem 3.1, Theorem 3.2 selection bias, Figure 3 | [[Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses]] |
| Sec. 3.2.2 (pp. 12-14), Sec. 5.1 (pp. 21-23) | SPT, Theorem 3.3, Corollary 3.1, no untreated units, relaxing SPT | [[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]] |
| Sec. 3.3 (pp. 14-18), Table 1, Sec. 5.3 | TWFE decompositions, Theorem 3.4, Eq. (3.1), Remark 3.2 | [[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]] |
| Sec. 4 (pp. 18-21), App. B (pp. 36-38), Sec. 5.2, 5.4, App. C (pp. 38-42) | Eqs. (4.1)-(4.8), CCK sieve and uniform bands, staggered timing, Theorem C.1, event studies | [[Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies]] |
| Sec. 2 (pp. 5-7), Sec. 6 (pp. 25-32) | Acemoglu-Finkelstein Medicare PPS study, Figures 1 and 4-10 | [[Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application]] |

### Related work as the paper places it

- **Fricke (2017)** is the closest paper: two periods and three doses (H, L, 0), with dose-specific ATTs under PT and stronger assumptions for an H vs L contrast without an untreated group. This paper generalizes to richer dose distributions, multiple periods and staggered adoption.
- **de Chaisemartin and D'Haultfoeuille** study fuzzy designs (2018) and intertemporal effects with continuous treatments (2025); they target aggregated parameters, not dose-specific heterogeneity, and do not treat average causal responses.
- **TWFE bias with binary staggered treatment** (Goodman-Bacon 2021; de Chaisemartin and D'Haultfoeuille 2020; Sun and Abraham 2021; Borusyak et al. 2024): this paper extends the logic to doses and shows that one coefficient can have several "building block" interpretations, with new bias terms depending on the parallel-trends assumption.
- **Yitzhaki (1996, Proposition 2)**: the OLS slope on a continuous regressor is a weighted average of local slopes; the causal-response decomposition builds on it, extended to a mass of untreated units.
- The authors note that all four TWFE decompositions would still hold in a cross-section with a **randomly assigned dose**, so linear specifications can mislead even under full randomization.

## Relevance to marketing measurement

- **Heavy-up and spend-level geo tests are continuous DiD.** A test that raises spend by different amounts in different DMAs, or a campaign whose weight varies across markets (GRPs, impressions per capita), is a dose design. The paper's distinction maps directly: "did the campaign lift sales in the markets that ran it?" is a level question ($ATT^{loc}$, identified by a simple binarized DiD against holdout markets), while "what does one more unit of spend buy?" is a causal-response question ($ACRT$), which needs strong parallel trends.
- **Why market-level spend-response slopes are fragile.** Markets that get more spend are often chosen because they respond more. That is exactly the paper's selection bias: high-dose markets' $ATT$ curves sit above low-dose markets' curves, so a cross-market slope overstates the marginal return. Randomizing the dose level across markets is what makes SPT credible.
- **Do not read a TWFE "spend coefficient" as a marginal ROI.** The TWFE weights on causal responses peak near the mean dose, ignore the actual dose distribution and change when the share of zero-spend markets changes (in the application, dropping the untreated group moves the estimate by 78%). For an MMM-style response curve, estimate $ATT(d)$ or $ACRT(d)$ and aggregate with the dose density, or impose a shape (see [[Shape of the Marketing Response Function]], [[Shape (Saturation) Effects]]) knowing it is an assumption.
- **Calibrating an MMM.** A dose-response from a multi-cell geo test gives points on the saturation curve only under SPT; under PT alone it gives the effect at each tested level for the markets that got it. See [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]] for structural calibration from geo tests and [[Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview]] for monotone or concave dose-response bands with measured confounding.

## Examples

See [[Callaway Goodman-Bacon SantAnna 2021 - Parallel Trends and Selection Bias Across Doses]] for a three-market worked example of selection bias, and [[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]] for why rescaling the dose rescales $\beta^{twfe}$ but not $ATT^{loc}$.

## Connections

- Binary multi-period DiD that this paper extends: [[Difference-in-Differences with Multiple Time Periods - Overview]], [[Group-Time Average Treatment Effects]], [[Identifying Assumptions for Staggered DiD]], [[Aggregating Group-Time Effects]].
- Textbook DiD and the TWFE regression: [[Differences-in-Differences]], [[Differences-in-Differences - Synthesis]].
- Causal responses come from the IV literature on variable intensity: [[Local Average Treatment Effects]], [[Instrumental Variables]].
- Event studies and pre-trends: [[Event Study Designs and Dynamic Treatment Effects]], [[Pre-Trend Testing and Its Pitfalls]], [[Honest DiD - Sensitivity to Parallel Trends Violations]].
- A practitioner guide by the same authors that treats continuous doses as one of its forward-engineering cases: [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]].
- Sensitivity of DiD estimates to omitted confounding, with the same "what violation would overturn this?" logic: [[Wang et al 2026 - OVB in DiD - Overview]].

## See Also

- [[Neyman Orthogonality]] — the Neyman-orthogonal moment (4.8) for $ACRT^{glob}$ that the authors leave for double machine learning.
- [[Geo-Experiment Design and Power Analysis]] — designing the geo tests whose spend levels would form the dose.
