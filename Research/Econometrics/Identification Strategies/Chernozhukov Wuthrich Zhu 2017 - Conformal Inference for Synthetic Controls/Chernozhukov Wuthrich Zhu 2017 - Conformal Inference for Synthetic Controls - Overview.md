---
title: "Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - topic/conformal-prediction
  - type/overview
  - doc/paper
source: "[[raw/1712.09089 Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls.md]]"
source_location: "Whole paper, arXiv:1712.09089v10, main text pp. 1-31 (Secs. 1-5), figures and tables pp. 36-40; Online Appendix A-D, G and I read, E, F and H only in part (see raw record)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Synthetic Control]]"
  - "[[Synthetic Control Inference and Diagnostics]]"
  - "[[Conformal Prediction - Overview]]"
used_by:
  - "[[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]]"
  - "[[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]]"
aliases:
  - "An Exact and Robust Conformal Inference Method for Counterfactual and Synthetic Controls"
  - Chernozhukov Wuthrich Zhu 2017
  - Chernozhukov Wüthrich Zhu 2021
  - conformal inference for synthetic controls
  - CSC conformal inference
---

# Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview

> [!summary]
> Chernozhukov (MIT), Wüthrich (UC San Diego) and Zhu (Brandeis) give a permutation test for the effect of a policy on **one treated unit** observed for $T_0$ periods before and $T_*$ after the intervention, usable with almost any method that predicts the untreated outcome: difference-in-differences, synthetic control, a new tuning-free **constrained Lasso**, penalized regression, factor and matrix completion models, and time-series models. The trick is to treat the problem as counterfactual prediction. Under a sharp null the post-period counterfactual is known, so the predictor is fitted on **all** $T_0+T_*$ periods with the null imposed, and the residuals are permuted **over time**. The test is exact when the data are exchangeable, and approximately valid with explicit finite-sample bounds either when the predictor is consistent (data may trend) or when it is merely stable (model may be wrong, data stationary). Inverting the test gives pointwise confidence intervals. Rhode Island's 2003 decriminalization of indoor prostitution is found to lower female gonorrhea incidence.

## Overview

**Research question.** Synthetic control and related "counterfactual and synthetic control" (CSC) methods are used to estimate a policy's effect on a single aggregate unit, but inference is awkward. The usual placebo-in-space permutation (Abadie, Diamond and Hainmueller 2010) is randomization inference that presumes random assignment across units, which the paper calls implausible in CSC settings, and asymptotic methods need strong conditions. Can one get inference that works with modern high-dimensional estimators, holds under weak conditions and survives misspecification?

**Answer.** Recast the causal question as **counterfactual prediction** plus an **end-of-sample structural break test**, and borrow from conformal prediction (Vovk et al. 2005) and from end-of-sample stability tests (Dufour et al. 1994; Andrews 2003). The approach needs no model of how treatment was assigned. It uses the time dimension instead, relying on stationarity and weak dependence of the treated unit's errors and on many pre-periods, and it needs a model only for the treated unit's untreated outcome (a good "local" fit rather than a "global" one). The key identifying assumption is that the error distribution is **invariant to the intervention**.

The paper's contributions:

1. a general counterfactual model, $Y^N_{1t}=P^N_t+u_t$, nesting many CSC methods, and a permutation test of sharp nulls on the whole post-period trajectory of effects, with pointwise intervals by test inversion;
2. exact finite-sample validity when data are exchangeable, and finite-sample bounds on size distortion under (i) consistent estimation of the proxy or (ii) estimator stability with stationary, weakly dependent data, which allows misspecification;
3. primitive conditions for consistency of DiD, synthetic control, constrained Lasso, factor, interactive fixed effects, matrix completion and autoregressive proxies, including new results for synthetic control with very many controls;
4. extensions to average effects over time, several treated units and placebo tests;
5. simulations and an application.

## Main Content

### Headline numbers

| Setting | Result |
|---|---|
| Figure 1 simulation ($T_0=19$, $J=50$, synthetic control, AR(1) errors, nominal 10%) | rejection rate about 0.10 when the null is imposed in estimation, about 0.27-0.35 when the proxy is fitted on pre-periods only (read from the figure) |
| Appendix G, iid errors and stationary factors (Table I.1) | size between 0.09 and 0.11 for DiD, synthetic control and constrained Lasso, whether or not the proxy model is correct |
| Appendix G, trending factor, misspecified models (Tables I.3-I.4) | size up to 0.97 for DiD and 0.98 for synthetic control where they are misspecified; constrained Lasso stays at 0.07-0.12 in all four designs |
| Rhode Island, zero-effect null for 2004-2009 (Table 2) | p-values 0.08 (DiD), 0.04 (SC), 0.08 (constrained Lasso) with moving blocks; 0.01, 0.03, 0.01 with iid permutations |
| Rhode Island, placebo tests on pre-2004 data (Table 1) | constrained Lasso 0.89-1.00, SC 0.25-0.32, DiD 0.03-0.16 |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Sec. 1 (pp. 1-6) | motivation, contributions, literature | this overview |
| Sec. 2.1-2.2 (pp. 7-11), App. D (pp. 46-47) | Assumption 1, sharp null (1), statistic $S_q$, permutation sets, p-value (2), Algorithm 1, Theorem D.1 | [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]] |
| Sec. 2.3-2.4 (pp. 11-17), Sec. 4 (pp. 22-29) | DiD, SC, constrained Lasso, penalized regression, factor and matrix completion, AR and fused models; Lemmas 1-7 | [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]] |
| Sec. 3 (pp. 17-22), App. E start (p. 47) | Assumptions 2-5, Theorems 1-2, Remark 2 | [[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]] |
| App. A-C (pp. 41-46) | average effects, multiple treated units, placebo tests, structural breaks reading, Theorem C.1 prediction sets | [[Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets]] |
| Sec. 5 (pp. 29-31), Tables 1-2, Figures 1-6, App. G and I | Rhode Island application, simulations, Tables I.1-I.4 | [[Chernozhukov Wuthrich Zhu 2017 - Rhode Island Application and Simulations]] |

### Related work as the paper places it

- The ADH (2010) placebo permutation, also discussed by Firpo and Possebom (2018) and Abadie (2019), is randomization inference across units. Shaikh and Toulis (2019) model staggered adoption with a Cox proportional hazards model for adoption. This paper uses no assignment model.
- Asymptotic inference for CSC methods includes Li and Bell (2017), Carvalho et al. (2018), Li (2020), Hsiao et al. (2012), Gobillon and Magnac (2016), Chan and Kwok (2016), Xu (2017) and Li (2018). Conley and Taber (2011) work cross-sectionally with fixed $T_0$; this paper needs $T_0$ large.
- Cattaneo et al. (2021) give prediction intervals for per-period synthetic control effects that account for randomness in the weights and in the prediction error.
- The authors' earlier conformal prediction paper for time series (Chernozhukov et al. 2018) permutes blocks of data rather than residuals, cannot use all permutations unless data are iid, and does not cover non-stationary data, primitive conditions or validity under misspecification.
- Relative to Andrews' (2003) end-of-sample instability test, which uses subsampling, this paper focuses on causal inference, is exact under exchangeability with finite-sample bounds, stays valid under misspecification, needs stationarity only of $\{u_t\}$ rather than of the data, and allows high-dimensional estimators. Hahn and Shi (2017) suggest an Andrews variant for synthetic control; Ferman and Pinto (2019a) treat DiD with few treated units.

### Relevance to marketing measurement

- **One treated market, many weeks.** A geo test with a single launch DMA, or a regional campaign that was not randomized, matches this paper's setting exactly: one treated series, dozens of untreated series, and a long weekly pre-period. The test delivers a p-value for "no lift in any post week" and weekly intervals, using any lift model the team already runs (DiD, synthetic control, a regression on control markets, a factor model).
- **Fit under the null on all weeks.** The practical rule that differs from common practice is to refit the counterfactual model on pre and post weeks together, with the hypothesized lift subtracted from the post weeks, before permuting residuals. Figure 1 shows that fitting on the pre-period only inflates size from 10% to roughly 30% when $T_0=19$.
- **Few post weeks limit resolution.** With moving-block permutations there are only $T$ permutations, so the smallest attainable p-value is $1/T$. A 25-week panel cannot produce a p-value below 0.04 under that scheme (see the application note).
- **The invariance assumption is the real cost.** The method assumes the campaign shifts the level of sales but leaves the distribution of shocks alone. A campaign that also makes sales more volatile breaks the test's interpretation as a test of a mean effect; Appendix B reinterprets it as a test of "no change at all".
- **Experimental designs build on it.** [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview|Abadie and Zhao]] prove their blank-period test exact by appealing to this paper's Theorem D.1. Randomized geo designs such as [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview|Trimmed Match]] and [[Chen et al 2023 - Supergeo Design - Overview|supergeos]] use assignment-based randomization inference instead.
- **Calibrating an MMM.** A lift estimate with a valid interval for one market is the kind of target used to calibrate a marketing mix model (see [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]] and [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]]).

## Examples

See [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]] for a five-period walk through the moving-block p-value, and [[Chernozhukov Wuthrich Zhu 2017 - Rhode Island Application and Simulations]] for why 0.04 is the smallest moving-block p-value in the application.

## Connections

- Synthetic control background and the cross-unit placebo test this paper replaces: [[Synthetic Control]], [[Synthetic Control Inference and Diagnostics]], [[Synthetic Control Extensions]], [[Abadie 2021 - Overview]].
- Conformal ideas it adapts to time series: [[Conformal Prediction - Overview]], [[Split Conformal Prediction and the Coverage Guarantee]], [[Conformal Inference for Counterfactuals and ITEs]], [[Q - Exchangeability and What Replaces It When It Fails]].
- Sharp nulls and permutation p-values: [[Fisher Randomization Test and the Sharp Null]], [[Permutation Tests and Exact Inference]].
- Panel estimators whose proxies can be plugged in: [[Differences-in-Differences]], [[Generalized Synthetic Control Method]], [[Synthetic Difference-in-Differences - Overview]].
- The experimental-design counterpart: [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]], whose exact test rests on Theorem D.1 here.

## See Also

- [[SDID Inference - Bootstrap, Jackknife and Placebo]] — the placebo-style alternative used for synthetic DiD.
- [[Q - Comparing Geo-Test Estimators from TBR to Synthetic DiD]] — where synthetic control sits among geo-test estimators.
