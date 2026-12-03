---
title: "Differences-in-Differences - Synthesis"
tags:
  - source/ingested
  - type/synthesis
  - doc/synthesis
  - topic/econometrics
  - topic/causal-inference
  - topic/panel-data
  - topic/difference-in-differences
  - topic/geo-experiments
doc_type: synthesis
concept: "[[Differences-in-Differences]]"
sources:
  - "[[Mostly Harmless Econometrics - Overview]]"
  - "[[Difference-in-Differences with Multiple Time Periods - Overview]]"
  - "[[Synthetic Difference-in-Differences - Overview]]"
  - "[[Bayesian Difference in Differences]]"
  - "[[Blake Nosko Tadelis 2015 - Paid Search Effectiveness - Overview]]"
  - "[[Xu 2016 - Overview]]"
  - "[[Brodersen 2015 - Overview]]"
date_ingested: 2026-12-03
depends_on:
  - "[[Differences-in-Differences]]"
used_by: []
aliases:
  - DiD synthesis
  - Bayesian Difference in Differences synthesis
  - Identifying Assumptions for Staggered DiD synthesis
---

# Differences-in-Differences - Synthesis

> [!summary]
> The vault's sources agree that difference-in-differences (DiD) estimates the effect on the treated group by assuming that treated and comparison groups would have moved in parallel without treatment, and that this assumption carries the causal claim. The later sources show two ways the textbook regression fails: with staggered adoption and varying effects its coefficient is not a sensible average, and a clean pre-trend test is weak evidence that trends are parallel. Their remedies (group-time effects, sensitivity bounds, reweighting, factor models) are complementary ways of leaning less on parallel trends.

## The idea in brief

DiD compares the change over time in a treated group with the change over the same period in an untreated group. The vault's canonical statement is in [[Differences-in-Differences#The DD Setup]]:

$$
\hat\beta_{DD} = (\bar Y_{treat,after} - \bar Y_{treat,before}) - (\bar Y_{control,after} - \bar Y_{control,before})
$$

Subtracting each group's own past removes fixed differences, so the groups may differ in level but must share a trend ([[Differences-in-Differences#Common Trends Assumption]]). The same contrast is the interaction coefficient in a regression with group and period effects ([[Differences-in-Differences#Regression DD]]). What is assumed is clearest in the decomposition $\beta = \tau + \delta$: every estimated coefficient equals the causal effect plus a differential trend, and parallel trends is the claim that $\delta_{post} = 0$ ([[Event Study Designs and Dynamic Treatment Effects#^def-event-study-decomposition]]).

## How the sources use it

| Source | What it uses DiD for | Note with the key result |
|---|---|---|
| [[Mostly Harmless Econometrics - Overview\|Mostly Harmless Econometrics]] | The textbook design: fixed effects, the two-group contrast, regression DD | [[Differences-in-Differences]] |
| [[Difference-in-Differences with Multiple Time Periods - Overview\|Callaway and Sant'Anna]] | Staggered adoption with effects that vary by cohort and over time | [[Group-Time Average Treatment Effects]] |
| [[Synthetic Difference-in-Differences - Overview\|Arkhangelsky et al., Roth, Rambachan]] | Reweighting a panel until trends are parallel; limits of pre-trend tests; sensitivity bounds | [[SDID vs DiD vs Synthetic Control]], [[Pre-Trend Testing and Its Pitfalls]] |
| [[Bayesian Difference in Differences\|PyMC tutorial]] | A Bayesian linear model with a posterior for the effect | the same note |
| [[Blake Nosko Tadelis 2015 - Paid Search Effectiveness - Overview\|Blake, Nosko and Tadelis]] | Analysing a paid-search geo experiment | [[Blake 2015 - Non-Brand DMA Geo Experiment and DiD Estimates]] |
| [[Xu 2016 - Overview\|Xu]] | A special case of an interactive fixed effects model | [[Generalized Synthetic Control Method]] |
| [[Brodersen 2015 - Overview\|Brodersen et al.]] | A special case of a Bayesian structural time-series model | [[Counterfactual Impact Estimation]] |

## Where the sources agree

- **Parallel trends is the identifying assumption.** The textbook note states it as common trends ([[Differences-in-Differences]]). The Bayesian note builds it in as one slope shared by both groups and warns that the effect is biased if the slopes differ ([[Bayesian Difference in Differences]]). The staggered framework lets it hold only after conditioning on covariates ([[Identifying Assumptions for Staggered DiD#^a4-never-treated]]).
- **Pre-treatment data identify only the pre-treatment part of the differential trend.** The leads estimate $\delta_{pre}$, while the assumption concerns $\delta_{post}$ ([[Pre-Trend Testing and Its Pitfalls]]). Reweighting does not escape this: its own weaker assumption is "an identification assumption without clear testable implications" ([[SDID vs DiD vs Synthetic Control]]).
- **DiD is a special case of richer models.** It is the case where the systematic part of the outcome is additive in unit and time ([[SDID vs DiD vs Synthetic Control#^def-sdid-factor-model]]), where factor loadings are identical across units ([[Generalized Synthetic Control Method]]), and where a state-space model has a zero-variance local level and a static regression ([[Brodersen 2015 - Overview]]).
- **Standard errors must respect dependence within units.** Cluster at the level of treatment assignment ([[Standard Errors and Clustering]]). The staggered framework's bootstrap handles clustering by drawing its weights at the cluster level ([[Simultaneous Inference via Multiplier Bootstrap#^theorem-3]]).

## Where they disagree or differ in emphasis

**Can the regression simply be extended?** The textbook note counts it an advantage of regression DD that covariates, states and time periods are easy to add ([[Differences-in-Differences]]). Callaway and Sant'Anna reply that with staggered timing the two-way fixed effects coefficient is a weighted sum whose weights can be negative, and that leads and lags do not repair it ([[Difference-in-Differences with Multiple Time Periods - Overview#^twfe-critique]]). Adding covariates linearly recovers the group-time effect only under homogeneous effects and no covariate-specific trends ([[Doubly-Robust Estimands for ATT(g,t)#^twfe-warning]]). The difference is one of setting. With a single treatment date the lead and lag coefficients are exactly two-by-two DiDs ([[Event Study Designs and Dynamic Treatment Effects#^thm-event-study-2x2]]); the critique applies once adoption is staggered and effects vary across cohorts.

**What does a clean pre-period show?** The textbook note calls common trends testable with pre-treatment data ([[Differences-in-Differences#Common Trends Assumption]]), and Callaway and Sant'Anna suggest plotting placebo effects to assess the assumption ([[Simultaneous Inference via Multiplier Bootstrap#^summary-inference]]). Roth's results are that such tests have low power, and that analysing only the datasets that pass can add bias in the same direction as the trend ([[Pre-Trend Testing and Its Pitfalls#^thm-pretest-prop2]]); the same note says the staggered framework's placebo effects face this critique too. Callaway and Sant'Anna themselves warn against using pre-tests to choose between versions of the assumption ([[Identifying Assumptions for Staggered DiD#^no-pretesting]]). No source says to stop plotting the pre-period. They differ on how much a flat one proves.

**What to do when parallel trends is doubtful.** The sources relax the assumption in different ways: condition on covariates ([[Identifying Assumptions for Staggered DiD]]), bound the post-treatment violation by what was seen before treatment ([[Honest DiD - Sensitivity to Parallel Trends Violations#^def-honest-delta-classes]]), reweight units and periods so that trends are parallel by construction, or estimate latent factors directly, which needs stronger rank assumptions than reweighting does ([[SDID vs DiD vs Synthetic Control]]). The sensitivity note calls bounding and reweighting "complementary, not competing", and it shows that the textbook's own check, group-specific linear trends, is the $M=0$ case of its smoothness bound.

## In practice

- **A geo test analysed by DiD.** eBay switched off non-brand paid search in 68 of 210 US DMAs and estimated an effect on log sales of 0.00659 with standard error 0.00553 ([[Blake 2015 - Non-Brand DMA Geo Experiment and DiD Estimates]]). The split was stratified on historical sales correlation, so the analysis leans on common trends, which the authors check with a placebo among DMAs that kept ads on.
- **Hand-picked markets bias plain DiD.** In a placebo study on CPS data where assignment depends on latent factors, DiD has RMSE 0.049 with bias 0.021, against 0.028 and 0.010 for synthetic DiD. Under random assignment both are unbiased, but RMSE is 0.044 against 0.024 ([[SDID for Geo Experiments and Marketing Panels]]; the marketing reading is that note's own).
- **"The pre-period chart is flat" is a pre-trend test.** Report the trend the pretest weeks could have detected ([[Pre-Trend Testing and Its Pitfalls]]), and for observational lift studies report the breakdown value at which the conclusion fails ([[Honest DiD - Sensitivity to Parallel Trends Violations]]).
- **Staggered rollouts.** Build event-study effects from group-time effects, not from the leads-and-lags regression ([[Event Study Designs and Dynamic Treatment Effects#^def-event-study-robust]]).
- **When a posterior is needed.** The Bayesian model gives the probability that the effect is positive and feeds decision calculations directly ([[Bayesian Difference in Differences]]).

## Open questions

- How large a post-treatment violation is plausible in a given study? The size of the bound has to come from context ([[Honest DiD - Sensitivity to Parallel Trends Violations]]).
- How long must the pre-period be before synthetic DiD beats DiD with a sensitivity analysis? The notes give a direction but no threshold ([[SDID vs DiD vs Synthetic Control]]).
- What would a Bayesian event study look like? One note suggests a smoothness prior on the event-study path ([[Event Study Designs and Dynamic Treatment Effects]]), but the vault's Bayesian note covers only the static model with one shared slope.
- Why do the vault's two minimum-wage estimates differ in sign? The textbook note reports that employment increased by 2.76 FTE in New Jersey relative to Pennsylvania ([[Differences-in-Differences]]); Callaway and Sant'Anna find about -3.1% for teen employment in county data ([[Aggregating Group-Time Effects#^min-wage-aggregation]]). The notes do not reconcile the two.

## Sources

- [[Mostly Harmless Econometrics - Overview]] — the textbook design and the common trends assumption.
- [[Difference-in-Differences with Multiple Time Periods - Overview]] — staggered adoption, the critique of two-way fixed effects, group-time effects.
- [[Synthetic Difference-in-Differences - Overview]] — one cluster for four papers: synthetic DiD, event studies, pre-trend tests, sensitivity bounds.
- [[Bayesian Difference in Differences]] — the Bayesian linear model; a single tutorial note with no overview.
- [[Blake Nosko Tadelis 2015 - Paid Search Effectiveness - Overview]] — a large advertising geo experiment analysed by DiD.
- [[Xu 2016 - Overview]] — DiD inside an interactive fixed effects model.
- [[Brodersen 2015 - Overview]] — DiD as a special case of a Bayesian structural time-series model.
