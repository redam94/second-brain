---
title: "Posterior Predictive Checking - Synthesis"
tags:
  - source/ingested
  - type/synthesis
  - doc/synthesis
  - topic/bayesian-statistics
  - topic/bayesian-workflow
  - topic/model-checking
  - topic/posterior-predictive
  - topic/model-validation
doc_type: synthesis
concept: "[[Posterior Predictive Checking]]"
sources:
  - "[[BDA3 - Overview]]"
  - "[[Bayesian Workflow Book - Overview]]"
  - "[[Bayesian Workflow - Overview]]"
  - "[[Statistical Rethinking - Overview]]"
  - "[[Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta - Overview]]"
  - "[[Margossian 2022 - Bayesian Pharmacometrics - Overview]]"
  - "[[Simoiu 2017 - Infra-Marginality and the Threshold Test - Overview]]"
  - "[[Bayesian Media Mix Modeling - Overview]]"
  - "[[Simulation-Based Calibration - Overview]]"
  - "[[Counterfactual Inference]]"
date_ingested: 2026-12-03
depends_on:
  - "[[Posterior Predictive Checking]]"
  - "[[Prior Predictive Checking]]"
  - "[[Model Checking]]"
used_by: []
aliases:
  - "Prior Predictive Checking synthesis"
---

# Posterior Predictive Checking - Synthesis

> [!summary]
> The vault's sources agree on one procedure: simulate data from the model, before or after conditioning on the observed data, and compare the simulations with what was observed or with what is plausible. The aim is to find where a model fails, not to accept or reject it, and a check that reuses the fitting data can mislead. The sources differ on how to summarise a check (a p-value, a number or a graph) and on which way the reuse of data biases it.

## The idea in brief

A posterior predictive check draws replicated datasets $y^{\text{rep}}$ from the fitted model and compares them with the observed data $y$:

$$
p(y^{\text{rep}} \mid y) = \int p(y^{\text{rep}} \mid \theta)\, p(\theta \mid y)\, d\theta
$$

The vault's canonical statement is [[Posterior Predictive Checking#^def-ppc]], and BDA3's is in [[Model Checking]]. Each posterior draw of the parameters simulates one dataset ([[Margossian 2022 - Posterior Predictive Checks and LOO#^alg-ppc]]). A mismatch "indicates a failure of the model to describe an aspect of the data" ([[Posterior Predictive Checking#^def-test-summary]]).

A prior predictive check runs the same simulation from the prior, before any data are used, to see which datasets the model implies ([[Prior Predictive Checking#^def-prior-predictive-check]]). The prior check is a way to understand a model and its priors; the posterior check also examines the fit to a particular dataset ([[Posterior Predictive Checking#^def-ppc]]).

## How the sources use it

| Source | Uses the check to | Key note |
|---|---|---|
| [[BDA3 - Overview]] | Define the check and its p-value | [[Model Checking]] |
| [[Bayesian Workflow Book - Overview]] | Set out graphical checks, pointwise calibration and prior simulation | [[Posterior Predictive Checking]], [[Prior Predictive Checking]] |
| [[Bayesian Workflow - Overview]] | Place both checks in the model-building cycle | [[Evaluating Fitted Models]] |
| [[Statistical Rethinking - Overview]] | Teach the check as simulation from posterior samples | [[Posterior Sampling and Summarization]] |
| [[Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta - Overview]] | Test hypotheses and judge heterogeneity priors | [[Roever 2020 - Posterior Predictive Checks and Frequentist Connection]] |
| [[Margossian 2022 - Bayesian Pharmacometrics - Overview]] | Check a pharmacokinetic model against observed concentrations | [[Margossian 2022 - Posterior Predictive Checks and LOO]] |
| [[Simoiu 2017 - Infra-Marginality and the Threshold Test - Overview]] | Compare model-implied and observed search and hit rates | [[Simoiu 2017 - Model Checks Robustness and Placebo Tests]] |
| [[Bayesian Media Mix Modeling - Overview]] | Detect misspecification in a media mix model | [[Jin 2017 MMM - Shampoo Case Study Data, Diagnostics and Posteriors]] |
| [[Simulation-Based Calibration - Overview]] | Separate checking the model from checking the computation | [[Simulation-Based Calibration - Overview]] |
| [[Counterfactual Inference]] | Check the pre-period fit before a counterfactual forecast | [[Counterfactual Inference]] |

## Where the sources agree

- **The aim is to understand misfit, not to pass a test.** Model checking is about where the model fails, not binary accept or reject ([[Model Checking]]). The workflow book asks how well a model fits, not whether it does, "because fit is not a yes/no question" ([[Posterior Predictive Checking - Stochastic Learning in Dogs]]).
- **One summary is not enough.** A model can reproduce a total count while failing on the longest run or the number of switches ([[Posterior Sampling and Summarization]]). In the workflow book the same model and data pass an ungrouped check and fail a grouped one, hence its advice to check subgroups, "especially for groupings not included in the model" ([[Posterior Predictive Checking#^def-test-summary]]). Both workflow sources ask for "severe tests", checks likely to fail if the model would mislead on the questions that matter ([[Evaluating Fitted Models]]).
- **Reusing the fitting data distorts the check.** It "can be overly optimistic" ([[Evaluating Fitted Models]]), particularly for flexible or over-parameterized models ([[Margossian 2022 - Posterior Predictive Checks and LOO]]).
- **Priors that look weak on parameters can be strong on outcomes.** A $\text{normal}(0,50)$ prior on logistic regression coefficients makes nearly every simulated exam item show perfect or near-perfect discrimination, and independent $\text{normal}(0,1)$ priors on 15 predictors push the predicted probability to 0 or 1 ([[Prior Predictive Checking#^wrn-dimension-effect]]). A half-Cauchy(0.5) prior on heterogeneity implies a 97.5% prior predictive quantile of 5.051 for a study effect on the log odds ratio scale, against 1.092 for a half-normal(0.5) ([[Roever 2020 - Priors for the Effect and Heterogeneity]]).
- **A predictive check tests the model, not the computation.** Simulation-based calibration validates the computation; posterior predictive checks validate the model assumptions ([[Simulation-Based Calibration - Overview]]).

## Where they disagree or differ in emphasis

No two notes flatly contradict each other.

**P-value, number or picture.** BDA3 defines a posterior predictive p-value and reads values near 0 or 1 as misfit ([[Model Checking]]). The workflow book says "in our current practice we rarely use $p$-values" and relies on graphical checks ([[Posterior Predictive Checking]]). Simoiu and co-authors reduce the check to a root mean squared error: 0.1% for search rates and 2.9% for hit rates ([[Simoiu 2017 - Model Checks Robustness and Placebo Tests#^def-ppc]]). Röver uses the p-value for another job: testing a hypothesis about a parameter, such as $\tau = 0$, with replicates drawn from the posterior conditional on it ([[Roever 2020 - Posterior Predictive Checks and Frequentist Connection#^def-pp-pvalue]]).

**Which way reuse biases the check.** The workflow paper and Margossian call the bias optimistic. The workflow book shows it can also raise a false alarm. For a hierarchical beta-binomial model the ordinary calibration check gives $p = 0.000$ and the leave-one-out version gives $p = 0.28$, and the same reuse "can also overlook miscalibration" ([[Cross Validation Checking]]). The gap grows with model complexity relative to the number of observations.

**Whole distribution or each observation.** BDA3 and the workflow paper compare the distribution of $y$ with that of $y^{\text{rep}}$. The workflow book adds the probability integral transformation, which checks calibration observation by observation, and warns that perfect calibration "is not the ultimate goal of Bayesian inference" ([[Posterior Predictive Checking#^def-pit]]).

**Posterior draws or a point estimate.** BDA3 builds residuals from a posterior draw, not a point estimate ([[Model Checking]]). The workflow book accepts a 1955 check made from a point estimate and one replicate, because that model has two well-estimated parameters and the data replicate internally ([[Posterior Predictive Checking - Stochastic Learning in Dogs]]).

## In practice

- **Media mix models.** Jin and co-authors compute the autocorrelation of the residuals for each posterior draw and average over draws. Significant autocorrelation remains up to lag 15 weeks, which signals misspecification ([[Jin 2017 MMM - Shampoo Case Study Data, Diagnostics and Posteriors#^fig17]]). An editorial remark in the Margossian note adds that time series need leave-future-out checks, because leave-one-out ignores temporal order ([[Margossian 2022 - Posterior Predictive Checks and LOO]]).
- **Counterfactual forecasts.** Check the fit to the pre-intervention period before sampling the counterfactual ([[Counterfactual Inference]]).
- **Models that depend on past outcomes.** Replicate sequentially: a variable that is data when fitting must be simulated when replicating ([[Posterior Predictive Checking - Stochastic Learning in Dogs#^wrn-sequential-ppc]]).
- **Priors.** With many coefficients, set priors on outcomes and derive the prior on parameters ([[Prior Predictive Checking]]). With few lift tests, judge the heterogeneity prior by the ratio of true lifts it implies ([[Roever 2020 - Priors for the Effect and Heterogeneity#^ex-tau-prior-marketing]]).
- **Display.** Use a rootogram for counts and a calibration plot for binary outcomes ([[Posterior Predictive Checking]]), and sort a matrix display by a meaningful summary ([[Posterior Predictive Checking - Stochastic Learning in Dogs#^ex-sorting-the-display]]).

## Open questions

- When does a failed check require a change to the model? The workflow book says there is "no universal way to decide when a check fails or whether failure requires adjustments" ([[Posterior Predictive Checking]]).
- What should be checked in a model with many parameters, where useful summaries are hard to find? The book points to cross-validation checks ([[Posterior Predictive Checking#^def-test-summary]]).
- How should cross-validated checks be run for a time series such as a media mix model? No source read here works an example.

## Sources

- [[BDA3 - Overview]] — the definition and the p-value.
- [[Bayesian Workflow Book - Overview]] — graphical and pointwise checks, prior simulation, reuse of data.
- [[Bayesian Workflow - Overview]] — severe tests; both checks in the workflow.
- [[Statistical Rethinking - Overview]] — checking several summaries.
- [[Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta - Overview]] — p-values as hypothesis tests; heterogeneity priors.
- [[Margossian 2022 - Bayesian Pharmacometrics - Overview]] — the algorithm; limits of in-sample checks.
- [[Simoiu 2017 - Infra-Marginality and the Threshold Test - Overview]] — a check reported as prediction error.
- [[Bayesian Media Mix Modeling - Overview]] — residual autocorrelation over posterior draws.
- [[Simulation-Based Calibration - Overview]] — model checking versus computation checking.
- [[Counterfactual Inference]] — the pre-period check.
