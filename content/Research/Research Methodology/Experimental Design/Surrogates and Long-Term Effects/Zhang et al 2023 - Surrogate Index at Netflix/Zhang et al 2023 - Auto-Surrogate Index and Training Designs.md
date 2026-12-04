---
title: "Zhang et al 2023 - Auto-Surrogate Index and Training Designs"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/online-experimentation
  - type/method
  - doc/paper
source: "[[raw/2311.11922 Zhang et al 2023 - Surrogate Index at Netflix.md]]"
source_location: "Sec. 1 (para. 2-3) and Sec. 2 (Eqs. 1-3, training approaches 1-2), pp. 1-2; Sec. 3 (running-mean special case), p. 2"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Zhang et al 2023 - Surrogate Index at Netflix"
doc_type: paper
status: ingested
depends_on:
  - "[[Zhang et al 2023 - Surrogate Index at Netflix - Overview]]"
  - "[[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]]"
  - "[[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]]"
used_by:
  - "[[Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates]]"
aliases:
  - auto-surrogate index
  - auto-surrogate model
  - pre-test surrogate index
  - similar-test surrogate index
---

# Zhang et al 2023 - Auto-Surrogate Index and Training Designs

> [!summary]
> An **auto-surrogate** index predicts a unit's long-term average of a daily metric from that same metric's first $T$ daily values, $\mu_i=\beta_0+\sum_{t=1}^T\beta_tY_{it}+\epsilon_i$, and the long-term effect is estimated as the difference in mean predicted values between arms. The order $T$ is the number of days used; $T=63$ reproduces the direct difference in means, and equal weights $\beta_t=1/T$ with $\beta_0=0$ give the running mean. The regression is trained either on the same users' 63 days before allocation (Pre-Test) or on another A/B test in the same product space (Similar Test).

## Overview

The construction is the linear surrogate index of [[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]] with a special choice of surrogates: lagged values of the outcome itself, and no covariates.

## Main Content

### Direct long-term read (Eq. 1)

Members are allocated once ("single shot") to a control set $N_0$ or a test arm $N_a$. With $Y_{it}$ the outcome of member $i$ on day $t$ after allocation, the direct 63-day estimate is

$$
\hat\tau_{a,63}=\frac1{63\,|N_a|}\sum_{i\in N_a}\sum_{t=1}^{63}Y_{it}-\frac1{63\,|N_0|}\sum_{i\in N_0}\sum_{t=1}^{63}Y_{it}. \tag{1}
$$

It is unbiased for the long-term effect under random allocation (the paper adds "assuming SUTVA").

> [!definition] Auto-surrogate index of order $T$ (Zhang et al 2023)
> Let $\mu_i=\frac1{63}\sum_{t=1}^{63}Y_{it}$ be member $i$'s average daily outcome over the first two months. The auto-surrogate model of order $T\le 63$ is the linear regression
> $$
> \mu_i=\beta_0+\sum_{t=1}^{T}\beta_tY_{it}+\epsilon_i, \tag{2}
> $$
> and the surrogate index is its prediction $\hat\mu_{i,T}=\hat\beta_0+\sum_{t=1}^T\hat\beta_tY_{it}$. The long-term effect of arm $a$ is estimated by
> $$
> \hat\tau_{a,T}=\frac1{|N_a|}\sum_{i\in N_a}\hat\mu_{i,T}-\frac1{|N_0|}\sum_{i\in N_0}\hat\mu_{i,T}. \tag{3}
> $$

^def-zhang-auto-surrogate

Special cases:

- $T=63$: the regression fits $\mu_i$ exactly and (3) equals the direct estimate (1).
- $\beta_0=0$, $\beta_1=\dots=\beta_T=1/T$: the running mean of the first $T$ days, the naive "read the test early" estimate (shown in the paper's Fig. 2 for comparison).

In the language of [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]], the surrogates are $S_i=(Y_{i1},\dots,Y_{iT})$, there are no pre-treatment covariates $X_i$, and the index is linear. The paper paraphrases Surrogacy as the short-term outcomes "fully mediate all of the treatment's long-term effects and ... their effect on the long term can be identified".

### Where the index is trained

> [!definition] Pre-Test and Similar Test training designs (Zhang et al 2023)
> **Pre-Test.** For a given test, fit (2) on the 63 days of data from the same set of users before their allocation, so the "observational sample" is the experimental population in an untreated period.
>
> **Similar Test.** Fit (2) on data from another A/B test in the same product space.

^def-zhang-training-designs

Each design is a different bet on Comparability:

| Design | Observational sample | Comparability requires |
|---|---|---|
| Pre-Test | same users, the 63 days before allocation | the relation between early days and the 63-day average is stable over calendar time for these users, and the experiment does not change it |
| Similar Test | users of a different test in the same space | the relation transfers across tests and user samples |

The paper does not say whether Similar Test training used both arms of the other test or only its control arm, nor how standard errors for (3) were computed.

### What the design leaves out

- No other short-term metrics (the Athey et al. framework allows hundreds); an intervention that moves the long-term metric only through a different early behaviour is missed unless it shows in the early values of the same metric.
- No covariates and no nonlinearity.
- The index is fitted once per test (Pre-Test) or per similar test, not across the whole test library.

## Examples

> [!example] Example: an auto-surrogate for a 90-day revenue read (illustrative, not from the paper)
> **Setup.** A promotion test runs 14 days; the metric is revenue per user per day, and the decision metric is the 90-day average.
>
> **Training.** Take the same users' 90 days before the test (Pre-Test design) and regress each user's 90-day average on their first 14 daily values.
>
> **Estimate.** Score every user in the test with the fitted coefficients and difference the arm means of the predictions.
>
> **Risk.** A promotion that pulls purchases forward lifts days 1-14 and depresses days 15-90. In pre-period data early and late spend move together, so the index will read the pull-forward as a lasting gain: a Surrogacy failure that the Pre-Test design cannot detect.

## Connections

- The general index and its assumptions: [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]].
- Using pre-period values of the outcome is also the idea behind [[CUPED and Regression-Adjusted Variance Reduction]], but CUPED uses pre-allocation values as covariates to cut variance, while the auto-surrogate uses post-allocation values to predict the future.
- How the resulting estimates behave: [[Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates]].

## See Also

- [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] — a similar design with quarters instead of days, where the surrogates are the first $t$ quarters of employment, earnings and aid, plus covariates.
