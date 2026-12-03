---
title: "Activity Bias in Advertising"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/causal-inference
  - topic/advertising
  - topic/activity-bias
  - type/concept
  - doc/paper
source: "[[raw/ssrn-2080235.pdf]]"
date_ingested: 2026-04-08
folder: "Research Methodology"
aliases:
  - "Activity bias"
  - "Lewis Rao Reiley"
doc_type: paper
source_location: "ssrn-2080235.pdf pp. 1-30"
depends_on:
  - "[[Conditional Independence Assumption]]"
  - "[[The Selection Problem]]"
  - "[[The Experimental Ideal]]"
  - "[[Omitted Variables Bias]]"
used_by:
  - "[[Observational vs Experimental Methods in Advertising]]"
  - "[[Power Analysis and Sample Size]]"
  - "[[Q - Common Pitfalls in Statistical Modeling]]"
  - "[[Q - Optimizing Media Spend on CLV with Delayed Feedback]]"
  - "[[Q - Using Experiment Results as Priors in a Bayesian MMM]]"
  - "[[User-Level Ad Experiments - Overview]]"
  - "[[Identity Fragmentation and the Privacy-Era Limits of User-Level Tests]]"
  - "[[AMSS Paid Search Module (Queries, Auction, Organic vs Paid)]]"
  - "[[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]]"
  - "[[Blake 2015 - SEM Mechanics and the Endogeneity of Click-Priced Spend]]"
  - "[[Gordon et al 2019 - Facebook Experiment Design and Exposure Endogeneity]]"
  - "[[Lewis Rao 2015 - Impact-to-SD Ratio Derivation and Calibrated Campaign]]"
  - "[[Blake Nosko Tadelis 2015 - Paid Search Effectiveness - Overview]]"
---

# Activity Bias in Advertising

> [!summary]
> Lewis, Rao, & Reiley (2011) demonstrate that observational methods massively overestimate the causal effects of online advertising. The key mechanism is **activity bias**: users who are exposed to ads are inherently more active online, and this correlated activity is misattributed to the ad.

## Three Experiments

### Experiment 1: Effects on Searches
- Large display ad campaign on Yahoo! Front Page
- **True effect** (from RCT): 5.4% increase in brand-related searches
- **Observational estimate**: 1198% increase (with no controls) to 872% (with all controls)
- Even with day dummies, session dummies, page views, and minutes spent as controls, observational methods overestimate by ~160x

### Experiment 2: Page Views
- Similar campaign tracking page views on advertiser's Yahoo! content
- Observational methods again showed large overestimates
- The "competitive effect" (supposedly driven by ad exposure) was minimal

### Experiment 3: Account Sign-ups
- Tracked sign-ups at a competitor website
- Control group showed the same spike in activity on the campaign day
- The observed correlation was entirely due to activity bias, not advertising

## Why Observational Methods Fail

> [!warning]
> The core problem is a violation of the [[Conditional Independence Assumption]]: ad exposure is correlated with browsing activity through unobserved confounders that cannot be controlled for, no matter how many observables are included.

- Users exposed to ads on a given day are **inherently more active** that day
- This activity bias affects *all* outcome measures — searches, page views, purchases
- Propensity score matching and regression with controls cannot fix this because the confounders (general online activity level) are too entangled with exposure

## See Also

- [[Observational vs Experimental Methods in Advertising]] — deeper analysis of why controls fail
- [[The Selection Problem]] — the fundamental challenge these experiments illustrate
- [[The Experimental Ideal]] — why RCTs are essential here
- [[Omitted Variables Bias]] — the formal framework for this bias
- [[Regression and the CEF]] — why adding more control variables cannot fix a violated CIA
- [[Standard Errors and Clustering]] — inference considerations in large-scale ad experiments
- [[Conditional Independence Assumption]] — the assumption violated by activity bias
- [[Instrumental Variables]] — exogenous variation approach when CIA fails, as it does here
- [[Research Questions in Econometrics]] — this paper is a worked answer to all four FAQs applied to online advertising measurement
- [[Sample Ratio Mismatch and Trustworthiness Checks]] — differential observation by arm
- [[Differences-in-Differences]] — DiD on pre/post exposure panels is a common observational ad-measurement design and inherits activity bias when exposure timing tracks browsing activity
- [[Experimental Benchmarks for Observational Ad Measurement]] — the large-scale sequel: how far PSM, regression and DML land from RCT answers at Facebook
- [[AMSS Paid Search Module (Queries, Auction, Organic vs Paid)]] — search spend follows latent demand
- [[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]] — ad targeting absorbs latent-demand credit
- [[Blake 2015 - SEM Mechanics and the Endogeneity of Click-Priced Spend]] — click-priced spend endogeneity as the search analogue of activity bias
- [[Gordon et al 2019 - Facebook Experiment Design and Exposure Endogeneity]] — user-induced endogeneity
- [[Lewis Rao 2015 - Impact-to-SD Ratio Derivation and Calibrated Campaign]] — browsing-shopping correlation as a bias source
