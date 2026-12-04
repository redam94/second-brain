---
title: "Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/event-study
  - type/theorem
  - doc/paper
source: "[[raw/2503.13323 Baker et al 2025 - DiD Designs Practitioners Guide.md]]"
source_location: "Secs. 5.2-5.3, Assumptions NA-S, PT-GT-Nev, PT-GT-NYT, PT-GT-all, CPT-GT-NYT, SO-GT, Eqs. (5.5)-(5.17), Figures 5-9, pp. 38-54"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Baker et al 2025 - DiD Designs Practitioners Guide"
doc_type: paper
status: ingested
depends_on:
  - "[[Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs]]"
  - "[[Group-Time Average Treatment Effects]]"
  - "[[Identifying Assumptions for Staggered DiD]]"
used_by:
  - "[[Baker et al 2025 - Forward-Engineering Checklist and Extensions]]"
aliases:
  - never-treated vs not-yet-treated parallel trends
  - PT-GT-NYT
  - negative weights in staggered TWFE
---

# Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE

> [!summary]
> With staggered adoption each treatment date defines a cohort $g$ with its own event study of group-time effects $ATT(g,t)$. Every $ATT(g,t)$ is still a $2\times2$, but now the analyst must choose a **comparison group**, and the choice is a choice of parallel-trends assumption: never-treated units only (PT-GT-Nev), not-yet-treated units (PT-GT-NYT), or all groups in all periods (PT-GT-all). The guide favors not-yet-treated comparisons as a middle ground, aggregates $ATT(g,t)$'s by event time with cohort-size weights, handles covariates with RA/IPW/DR per cell, and explains why the static TWFE regression fails: it uses already-treated units as controls, which puts negative weight on some effects when effects evolve over time. The authors do not recommend TWFE.

## Overview

The Medicaid data now have four expansion cohorts, 2014 (978 counties), 2015 (171), 2016 (93) and 2019 (140), and 1,222 counties not expanded by 2019 (Figure 5). Units first treated in the first sample period are dropped (no pre-period), and units treated after the panel ends count as "never treated" (states that expanded in 2020, 2021 and 2023 sit with states not expanded as of 2024).

## Main Content

### Building blocks and identification

Potential outcomes are indexed by treatment date, $Y_{i,t}(g)$, with $Y_{i,t}(\infty)$ the never-treated outcome and $G_i$ the unit's date. Assumption NA-S (no anticipation with staggered timing) says $Y_{i,t}(g)=Y_{i,t}(\infty)$ in pre-treatment periods.

> [!definition] Definition: group-time ATT (Baker et al 2025, Sec. 5.2.1)
> $$
> ATT(g,t)=\mathbb E_\omega\big[Y_{i,t}(g)-Y_{i,t}(\infty)\mid G_i=g\big],
> $$
> the average effect at time $t$ of starting treatment in period $g$, among units that did start in $g$. With $T$ periods each cohort has $T-1$ such event-study parameters.

^def-baker-att-gt

> [!definition] Definition: three staggered parallel-trends assumptions (Baker et al 2025, Sec. 5.2.2)
> **PT-GT-Nev.** For every treated cohort $g$ and $t\ge g$: $\mathbb E_\omega[Y_t(\infty)-Y_{t-1}(\infty)\mid G=g]=\mathbb E_\omega[Y_t(\infty)-Y_{t-1}(\infty)\mid G=\infty]$.
>
> **PT-GT-NYT.** For every treated cohort $g$, not-yet-treated cohort $g'$ and $t$ with $t\ge g$, $g'>t$: $\mathbb E_\omega[Y_t(\infty)-Y_{t-1}(\infty)\mid G=g]=\mathbb E_\omega[Y_t(\infty)-Y_{t-1}(\infty)\mid G=g']$.
>
> **PT-GT-all.** For all cohorts $g,g'$ and all periods $t$: $\mathbb E_\omega[Y_t(\infty)-Y_{t-1}(\infty)\mid G=g]=\mathbb E_\omega[Y_t(\infty)-Y_{t-1}(\infty)\mid G=g']$.

^def-baker-staggered-pt

> [!theorem] Theorem: ATT(g,t) as a 2×2 under each assumption (Baker et al 2025, Eqs. 5.5-5.7)
> For $t\ge g$:
> - under PT-GT-Nev, $ATT(g,t)=\mathbb E_\omega[Y_t-Y_{g-1}\mid G=g]-\mathbb E_\omega[Y_t-Y_{g-1}\mid G=\infty]$ (5.5);
> - under PT-GT-NYT, $ATT(g,t)=\mathbb E_\omega[Y_t-Y_{g-1}\mid G=g]-\mathbb E_\omega[Y_t-Y_{g-1}\mid G>\max\{g,t\}]$ (5.6);
> - under PT-GT-all, for any $t_{pre}<g$ and any $g'>t$, $ATT(g,t)=\mathbb E_\omega[Y_t-Y_{t_{pre}}\mid G=g]-\mathbb E_\omega[Y_t-Y_{t_{pre}}\mid G=g']$ (5.7).

^thm-baker-att-gt-identification

PT-GT-all also justifies (5.8), which replaces $Y_{g-1}$ by the average of all pre-periods, though there is no guarantee it is more precise than (5.6) (Harmon 2024); the efficient way to combine baselines and comparison groups depends on serial correlation (Chen, Sant'Anna and Xie 2024).

### Which parallel trends?

- **PT-GT-all** gives the most precise estimates but imposes parallel **pre**-trends that identification of $ATT(g,t)$ does not need; if pre-trends differ, estimates are biased.
- **PT-GT-Nev** avoids compositional change in the comparison group, restricts no pre-trends, and avoids comparisons with units that may have timed adoption on pre-treatment outcomes (states expanding in 2016 might have reacted to recent mortality). But never-treated units may have stayed untreated for reasons tied to $Y(0)$ trends, may be too different from the treated, or too few.
- **PT-GT-NYT** is the authors' middle step and their choice for Medicaid: more information than never-treated alone, less exposure to pre-trend violations than PT-GT-all. Cohorts for which parallel trends is implausible should be dropped. Above all, state which assumption is imposed.

### Estimators without covariates

Plug-in versions: $\widehat{ATT}_{nyt}(g,t)$ (5.9, Callaway and Sant'Anna 2021), $\widehat{ATT}_{never}(g,t)$ (5.10, Callaway and Sant'Anna 2021; Sun and Abraham 2021, whose fully saturated regression (5.11) gives $\hat\beta^{SA}_{g,e}=\widehat{ATT}_{never}(g,g+e)$), and $\widehat{ATT}_{avg}(g,t)$ for (5.8). Wooldridge's (2021) extended TWFE (5.12), with cohort-by-period interactions only in post periods, is consistent under PT-GT-all and numerically equal to the imputation estimators (Gardner 2021; Liu et al. 2024; Borusyak et al. 2024) in balanced panels without covariates, but its implicit weighting of baselines and comparison units is not known. Local projections (Dube, Girardi, Jordà and Taylor 2024) and stacked DiD can reproduce $\widehat{ATT}_{nyt}$.

In Figure 6 (not-yet-treated comparisons) the 2014, 2016 and 2019 cohorts show no significant mortality change; the 2015 cohort's mortality **rose** after expansion; the 2016 cohort shows possibly non-negligible, insignificant pre-trends. The 2015, 2016 and 2019 cohorts hold only 6%, 2% and 3% of the U.S. population, so separate estimates are noisy and aggregation helps.

### Aggregation

> [!definition] Definition: event-time aggregation (Baker et al 2025, Eq. 5.13)
> $$
> ATT_{es}(e)=\sum_{g} w^{es}_{\omega,g,e}\,ATT(g,g+e),\qquad w^{es}_{g,e}=\mathbf 1\{g+e\le T\}\,P_\omega\big(G=g\mid G+e\le T,\ G\le T\big).
> $$
> The average effect among units exposed for exactly $e$ periods, weighting cohorts by size among those observed $e$ periods after treatment.

^def-baker-event-time-aggregation

Event time 0 averages $ATT(2014,2014)$, $ATT(2015,2015)$, $ATT(2016,2016)$, $ATT(2019,2019)$; event time 1 drops the 2019 cohort. Cohort weights matter: the 2014 cohort holds 80% of treated adults, the 2016 cohort 3.5%. Because cohorts drop out at later event times ("imbalance in event time"), a balanced version (5.14) keeps only cohorts observed for a fixed window. With doubly robust estimation and not-yet-treated comparisons, the average over event times 0-5 is 0.03 (s.e. 1.91, 95% CI $[-3.72, 3.78]$) without covariates (Figure 8), with pre-trends near zero.

### Covariates

Assumption CPT-GT-NYT conditions PT-GT-NYT on $X$; SO-GT requires $\epsilon<P_\omega[G=g\mid X]<1-\epsilon$. Then RA, IPW and DR estimands for each $ATT(g,t)$ follow the $2\times2$ formulas with long differences $Y_t-Y_{g-1}$, comparison units $G>t$, and a propensity score for cohort $g$ versus not-yet-treated units. With covariates (Figure 9) the event-time average is $-2.35$ (s.e. 4.11, 95% CI $[-10.40, 5.70]$): no detectable effect, and effects are unlikely to be larger than a reduction of 11 or an increase of 6 deaths per 100,000 over six years. Wooldridge's (2021) extended TWFE can include covariates; imputation-type methods let covariates affect levels and changes but do not build on conditional parallel trends in this form.

### Why TWFE fails with staggered timing (Sec. 5.3)

> [!theorem] Theorem: already-treated comparisons in TWFE (Baker et al 2025, Eqs. 5.16-5.17)
> Two periods, cohorts $G=1$ (treated from period 1), $G=2$ and $G=\infty$, shares $p_g$. In first differences TWFE compares means:
> $$
> \beta^{twfe}=\big(\mathbb E[\Delta Y\mid G=2]-\mathbb E[\Delta Y\mid G=\infty]\big)(1-w_1)+\big(\mathbb E[\Delta Y\mid G=2]-\mathbb E[\Delta Y\mid G=1]\big)w_1,\quad w_1=\frac{p_1}{p_1+p_\infty}.
> $$
> Under parallel trends and no anticipation the second DiD equals $ATT(2,2)-\big(ATT(1,2)-ATT(1,1)\big)$, so
> $$
> \beta^{twfe}=ATT(2,2)+w_1ATT(1,1)-w_1ATT(1,2).
> $$
> $ATT(1,2)$ gets negative weight unless effects do not change over time.

^thm-baker-twfe-negative-weight

In general, Goodman-Bacon (2021) decomposes the TWFE **estimator** into all $2\times2$ comparisons between cohorts, with positive weights that are larger for bigger cohorts and cohorts treated mid-panel; decompositions of the **estimand** (Goodman-Bacon 2021; de Chaisemartin and D'Haultfoeuille 2020; Borusyak et al. 2024; others) show the already-treated comparisons bias $\beta^{twfe}$ away from $ATT_{avg}$, possibly to the opposite sign (Baker et al. 2022). TWFE event studies suffer similarly when dynamics differ across cohorts (Sun and Abraham 2021), and variance weighting is unintuitive even when effects are constant over time within cohorts. TWFE may come close to the robust estimators when many units are untreated or dynamics are small, but "the only way to be sure" is to estimate both, and then one may as well report the one built on a stated target and assumption.

## Examples

> [!example] Worked example: a staggered market launch (illustration, not from the paper)
> Three equal-sized sets of markets: A launches in week 1 of a two-week window, B in week 2, C never. Suppose A's lift grows from 2% in week 1 to 6% in week 2 and B's lift in its first week is 2%. With $w_1=1/2$ the TWFE coefficient is $2+\tfrac12\cdot2-\tfrac12\cdot6=0$: a zero "campaign effect" although every treated market-week has a positive lift. Comparing B only with C (or with not-yet-launched markets) gives 2%, the correct first-week lift for B.

## Connections

- [[Group-Time Average Treatment Effects]], [[Identifying Assumptions for Staggered DiD]], [[Doubly-Robust Estimands for ATT(g,t)]], [[Aggregating Group-Time Effects]] — the Callaway-Sant'Anna framework in the vault.
- [[Difference-in-Differences with Multiple Time Periods - Overview]] — overview of that framework.
- [[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]] — TWFE decompositions when the treatment has a dose.
- [[SDID vs DiD vs Synthetic Control]] — a different answer to "which comparison units?", via unit weights.

## See Also

- [[Baker et al 2025 - Forward-Engineering Checklist and Extensions]] — the general recipe these sections illustrate.
- [[Synthetic Difference-in-Differences - Overview]] — staggered-adoption geo panels with reweighted controls.
