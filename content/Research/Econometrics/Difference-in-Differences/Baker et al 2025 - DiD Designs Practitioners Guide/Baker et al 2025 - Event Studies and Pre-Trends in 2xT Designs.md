---
title: "Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/event-study
  - type/theorem
  - doc/paper
source: "[[raw/2503.13323 Baker et al 2025 - DiD Designs Practitioners Guide.md]]"
source_location: "Sec. 5 intro and Sec. 5.1, Assumption PT-ES, Eqs. (5.1)-(5.4), Figures 2-4, pp. 30-38"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Baker et al 2025 - DiD Designs Practitioners Guide"
doc_type: paper
status: ingested
depends_on:
  - "[[Baker et al 2025 - The 2x2 Building Block, Weights and Inference]]"
  - "[[Event Study Designs and Dynamic Treatment Effects]]"
used_by:
  - "[[Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE]]"
aliases:
  - 2xT event study
  - parallel trends for event studies
  - three lessons about pre-trends
---

# Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs

> [!summary]
> With one treatment date and many periods, an event study is a set of $2\times2$ DiDs, each comparing period $t$ with the last pre-period $g-1$. Post-period estimates are $ATT(t)$'s and need parallel trends in **every** post period, so long-run effects need stronger assumptions than short-run ones. Pre-period estimates are "pre-trends", and the guide draws three lessons: parallel trends is not testable, pre-trend tests are low-powered, and the useful move is to take a stand on how large a violation is plausible (e.g. Rambachan-Roth bounds) rather than eyeball the plot. It also shows that the static TWFE coefficient on a $2\times T$ panel is not the average of the post-period effects: in the Medicaid data $-2.53$ versus $-0.70$.

## Overview

Section 5 moves from two periods to many. Section 5.1 keeps one treated group (counties in states expanding in 2014) and one comparison group (states not expanded by 2019), and extends the data to 2009-2019 with population weights. The 2014 treatment date splits the sample into a pre window (2009-2013) and a post window (2014-2019), where the DiD estimates mean different things.

## Main Content

### Post-period effects

> [!definition] Definition: Assumption PT-ES, 2×T parallel trends (Baker et al 2025, Eq. 5.1)
> For all post-treatment periods $t\ge g$,
> $$
> \mathbb E_\omega\big[Y_{i,t}(0)-Y_{i,t=g-1}(0)\mid D_i=1\big]=\mathbb E_\omega\big[Y_{i,t}(0)-Y_{i,t=g-1}(0)\mid D_i=0\big].
> $$

^def-baker-pt-es

> [!theorem] Theorem: event-study identification (Baker et al 2025, Eq. 5.2)
> Under Assumptions NA and PT-ES, each $ATT(t)$, $t\ge g$, is identified by a $2\times2$ comparison of period $t$ with period $g-1$:
> $$
> \widehat{ATT}(t)=\big(\bar Y_{\omega,D=1,t}-\bar Y_{\omega,D=1,t=g-1}\big)-\big(\bar Y_{\omega,D=0,t}-\bar Y_{\omega,D=0,t=g-1}\big).
> $$

^thm-baker-event-study

The $ATT(t)$'s describe dynamics (health as a stock, slow behavioral responses). Identifying the 2019 effect needs parallel trends from 2014 to 2019; identifying only effects up to 2015 needs it only for 2014 and 2015. In Figure 3 the event-time-0 estimate equals the $2\times2$ result, $-2.6$, and the post-period estimates show no large mortality effects: their average over event times 0-5 is $-0.70$ (s.e. 1.95, 95% CI $[-4.53, 3.12]$).

### Pre-period estimates and three lessons

Under no anticipation, a $2\times2$ between a pre-period $g-k$ and $g-1$ measures only differential untreated trends:

$$
\tau_{-k}=\mathbb E_\omega[Y_{i,t=g-k}-Y_{i,t=g-1}\mid D_i=1]-\mathbb E_\omega[Y_{i,t=g-k}-Y_{i,t=g-1}\mid D_i=0].
$$

In Figure 3 no $\tau_{-k}$ is significant, individually or jointly, which is often read as support for parallel trends; but they average about 2.3, larger in magnitude than all but one post-period estimate, which others would read as a failure. The guide's three lessons (drawing on Bilinski and Hatfield 2018, Manski and Pepper 2018, Kahn-Lang and Lang 2020, Roth 2022, Rambachan and Roth 2023, Dette and Schumann 2024, Freyaldenhoven, Hansen, Pérez-Pérez and Shapiro 2024):

1. **PT-ES is not testable.** It restricts untreated outcomes in post periods; pre-trends measure differences in the "wrong" periods. They can be uninformative when measured long before treatment, or when units select on time-varying pre-treatment unobservables; Ghanem et al. (2022) show that then a necessary condition for parallel trends is a martingale property of untreated outcomes, which can fail whatever the pre-trends look like. If one is willing to assume parallel trends in **all** periods, the model is overidentified, pre-trends become a direct test, and more precise estimators exist (Borusyak et al. 2024; Gardner 2021; Wooldridge 2021; Chen, Sant'Anna and Xie 2024; others).
2. **Precision matters.** Pre-trend tests are low-powered against practically important violations (Roth 2022; Freyaldenhoven et al. 2024): Figure 3's pre-trends rule out neither flat trends nor large ones. A precisely estimated small violation is better news than an imprecise, potentially large one, and conditioning the analysis on passing a weak test can make bias worse.
3. **Take a stand on plausible violations.** Bilinski and Hatfield (2018) test against a non-zero differential trend that would explain the effect; Rambachan and Roth (2023) bound $ATT(t)$ assuming post-period violations are no larger than a chosen maximum, e.g. a multiple of the largest period-to-period pre-trend, and give confidence intervals for the resulting set. In the application the largest one-period pre-trend (between event times $-5$ and $-4$) is about 4 deaths; allowing violations that large gives an identified set $-2.6\pm4=[-6.6,1.4]$ for $ATT(2014)$ and a robust 95% interval $[-11.1, 5.1]$, implausibly wide in both directions, and wider at later event times. The authors caution against the "eye-test".

When pre-trends suggest a violation, options are conditional parallel trends (below) or modeling violations parametrically with unit-specific linear trends (Mora and Reggio 2019; Wooldridge 2021; Lee and Wooldridge 2023), which replaces parallel trends with a different, explicitly parametric assumption; sensitivity analysis such as Rambachan-Roth needs no such model.

### Estimation, multiple testing and aggregation

The event-study regression with unit and time fixed effects and group-by-period interactions, omitting $t=g-1$ (Eq. 5.3), reproduces the hand-computed (5.2) exactly. Because many coefficients are estimated, pointwise intervals understate uncertainty about the whole path; **uniform (sup-t) bands** fix this, computed by multiplier bootstrap (the default in the Callaway-Sant'Anna packages) or by simulation from the estimated covariance matrix (Montiel Olea and Plagborg-Møller 2018), and avoid Bonferroni's conservativeness.

> [!theorem] Theorem: static TWFE is not the average post-period effect (Baker et al 2025, Sec. 5.1.3, Eq. 5.4)
> Let $ATT_{avg}=\frac{1}{T-(g-1)}\sum_{t=g}^{T}ATT(t)$. The coefficient $\beta^{OLS}$ in $Y_{i,t}=\theta_t+\eta_i+\beta^{OLS}D_{i,t}+\varepsilon_{i,t}$ equals the average post-period $\widehat{ATT}(t)$ minus the average pre-period $\tau_{-k}$ (including the zero at $g-1$). It equals $ATT_{avg}$ only if parallel trends holds in every period, pre and post.

^thm-baker-static-twfe-2xT

In Figure 3, $ATT_{avg}=-0.70$ while $\beta^{OLS}=-2.53$; the latter is close to $ATT(2014)$ only by accident, from positive pre-period estimates offsetting small post-period ones.

### Covariates in event studies

Each $ATT(t)$ is a $2\times2$ with the long difference $Y_{i,t}-Y_{i,t=g-1}$ in place of $\Delta Y_{i,t=2}$. RA needs an outcome model per period, IPW uses the same propensity score as the $2\times2$, DR combines them. In the application (Figure 4) covariates change little, though Borgschulte and Vogler (2020), using IPW with LASSO-selected covariates, find stronger evidence of mortality reductions, which shows how much the covariate set matters.

## Examples

> [!example] Worked example: reading a geo test's pre-period (illustration, not from the paper)
> A 12-week geo test has 8 pre-weeks. Pre-period DiD estimates relative to week $-1$ are all insignificant but range up to 1.5% of sales, while the estimated lift is 2%. Lesson 2: the test could not have detected a 1.5% drift. Lesson 3: if a drift as large as the biggest week-to-week pre-period gap (say 1%) is plausible in the post period, the lift's bound becomes roughly $2\%\pm1\%$ per week before sampling error, and a robust interval may include zero. Reporting that interval is more honest than "pre-trends look flat".

## Connections

- [[Event Study Designs and Dynamic Treatment Effects]], [[Pre-Trend Testing and Its Pitfalls]], [[Honest DiD - Sensitivity to Parallel Trends Violations]] — the vault's notes on the same three lessons.
- [[Simultaneous Inference via Multiplier Bootstrap]] — uniform bands for event-study paths.
- [[Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies]] — event studies with a continuous dose.
- [[Wang et al 2026 - OVB in DiD - Overview]] — sensitivity to violations generated by an omitted confounder rather than bounded by pre-trends.

## See Also

- [[Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE]] — event studies with several treatment dates.
