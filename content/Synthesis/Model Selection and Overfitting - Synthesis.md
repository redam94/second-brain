---
title: "Model Selection and Overfitting - Synthesis"
tags:
  - source/ingested
  - type/synthesis
  - doc/synthesis
  - topic/bayesian-statistics
  - topic/model-comparison
  - topic/overfitting
  - topic/model-validation
doc_type: synthesis
concept: "[[Model Selection and Overfitting]]"
sources:
  - "[[Bayesian Workflow Book - Overview]]"
  - "[[Statistical Rethinking - Overview]]"
  - "[[BDA3 - Overview]]"
  - "[[Breiman 2001 - Statistical Modeling The Two Cultures - Overview]]"
  - "[[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview]]"
  - "[[Riley et al 2020 - Sample Size for Prediction Models - Overview]]"
  - "[[Meinshausen Buhlmann 2010 - Stability Selection - Overview]]"
  - "[[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]]"
  - "[[Bayesian Media Mix Modeling - Overview]]"
date_ingested: 2026-12-03
depends_on:
  - "[[Model Selection and Overfitting]]"
  - "[[Cross Validation Checking]]"
  - "[[Overfitting and Information Criteria]]"
used_by: []
aliases:
  - "Cross Validation Checking synthesis"
  - "Overfitting and Information Criteria synthesis"
---

# Model Selection and Overfitting - Synthesis

> [!summary]
> The sources agree that a model's fit to its own data flatters it, more so the more parameters it has, and that models should be scored by estimated out-of-sample prediction: an information criterion, cross-validation or held-out data. Picking the best-scoring model uses the data again and overfits when many candidates score alike. They differ on which estimate to use, whether to split the data, and whether to select one model at all. The media mix sources add that predictive fit does not identify the causal model.

## The idea in brief

In-sample fit always improves as parameters are added, while prediction of new data gets worse once the model learns noise ([[Overfitting and Information Criteria]]). The cure is to estimate how well the model predicts unseen data. The vault's canonical measure is the expected log predictive density, estimated by leave-one-out cross-validation ([[Model Selection Using Predictive Performance#^def-elpd|definition]]):

$$
\widehat{\text{elpd}}_{\text{LOO}} = \sum_{i=1}^n \log p(y_i \mid y_{-i})
$$

where $y_{-i}$ is every observation except $y_i$. A second problem sits on top of the first: even with cross-validated scores, "the act of selecting the model with the best predictive performance leads again to double use of data" ([[Model Selection and Overfitting#^wrn-double-dipping|double dipping]]).

## How the sources use it

| Source | What it uses the concept for | Key result |
|---|---|---|
| [[Bayesian Workflow Book - Overview\|Bayesian Workflow book]] | When selecting on LOO is safe | [[Model Selection and Overfitting]] |
| [[Statistical Rethinking - Overview\|Statistical Rethinking]] | Information criteria and regularizing priors | [[Overfitting and Information Criteria]] |
| [[BDA3 - Overview\|BDA3]] | Predictive accuracy for comparing models | [[Model Comparison]] |
| [[Breiman 2001 - Statistical Modeling The Two Cultures - Overview\|Breiman]] | Held-out accuracy as the test of a model | [[Breiman 2001 - Critique of Data Models - Goodness of Fit, Multiplicity and Predictive Accuracy]] |
| [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview\|Bergmeir et al.]] | When K-fold cross-validation suits time series | [[Bergmeir 2018 - Conclusions, Decision Rule and Scope Limits]] |
| [[Riley et al 2020 - Sample Size for Prediction Models - Overview\|Riley et al.]] | Sample size that keeps overfitting small | [[Riley 2020 - Shrinkage and Optimism Criteria for Overfitting]] |
| [[Meinshausen Buhlmann 2010 - Stability Selection - Overview\|Meinshausen and Bühlmann]] | Cross-validated selection admits noise variables | [[Stability Paths and the Stable-Variable Set]] |
| [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview\|Chan and Perry]] | Fit cannot choose among media mix models | [[Chan Perry 2017 - Five Plausible MMMs (Model Selection and Model Uncertainty)]] |
| [[Bayesian Media Mix Modeling - Overview\|Jin et al.]] | BIC to choose carryover and shape forms | [[MMM Model Selection and Application]] |

## Where the sources agree

**Apparent fit is optimistic.** Breiman accepts that too many parameters give "a biased estimate of accuracy" and removes the bias with cross-validation or a test set ([[Breiman 2001 - Critique of Data Models - Goodness of Fit, Multiplicity and Predictive Accuracy]]). Riley et al. define overfitting as predictions more extreme than they should be for new individuals ([[Riley 2020 - Shrinkage and Optimism Criteria for Overfitting#^def-overfit|definition]]). The Bayesian Workflow book shows the same double use of data distorting a calibration check ([[Cross Validation Checking#^ex-loo-pit-artifact|PIT versus LOO-PIT]]).

**Score by prediction of unseen data.** BDA3 and the Bayesian Workflow book use the expected log predictive density, estimated by cross-validation or an information criterion ([[Model Comparison]]). Importance sampling removes the need to refit for leave-one-out, and a Pareto $\hat{k}$ below 0.7 is the stated threshold for trusting it ([[Cross Validation Checking]]).

**Choosing the winner overfits when candidates are close.** For the Bayesian Workflow book the overfit is likely negligible when the models are few or the best is much better, but "if there are many models with similar performance, selecting just one model can lead to non-negligible overfitting" ([[Model Selection and Overfitting#^def-averaging-weight-argument|model-averaging-weight argument]]). The vault's time-series validation note calls this the optimism of the reported winner, zero for a pre-specified model and growing with the number of configurations tried ([[Out-of-Sample Validation for Time-Series Models#^def-selection-optimism|selection-on-holdout optimism]]). Meinshausen and Bühlmann give a case: with all but 6 of 4088 genes permuted, the cross-validated Lasso model includes 14 permuted variables ([[Stability Paths and the Stable-Variable Set#^ex-ss-riboflavin|riboflavin example]]).

**Small differences are not decisions.** The normal approximation to a difference in predictive density is calibrated only when the difference exceeds 4, the models are reasonably specified and the sample is not too small ([[Model Selection Using Predictive Performance#^wrn-three-scenarios|three scenarios]]).

## Where they disagree or differ in emphasis

**Which estimate.** The Statistical Rethinking note calls WAIC the most general information criterion ([[Overfitting and Information Criteria]]). The BDA3 note prefers importance-sampled leave-one-out to WAIC, and warns that Bayes factors are sensitive to the prior ([[Model Comparison]]). The Bayesian Workflow book makes the warning concrete: widening a prior from normal(0, 10) to normal(0, 100) divides the marginal likelihood by roughly $10^k$ while predictions stay essentially the same ([[Stacking and Predictive Model Averaging#^wrn-bayes-factor-sensitivity|Bayes factor sensitivity]]). Jin et al. use BIC and name DIC and WAIC as alternatives ([[MMM Model Selection and Application#^bic-eq|BIC]]).

**Whether to split the data.** Breiman recommends cross-validation or, with more data, a held-out test set. Riley et al. "do not recommend data splitting" and prefer all the data with bootstrap internal validation ([[Riley 2020 - Extensions - Subgroups, Variable Selection, ML and Model Updating]]). Bergmeir et al. find a single block held out at the end of a series noisy: for purely autoregressive models with uncorrelated errors, standard K-fold cross-validation was roughly twice as precise ([[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview]]).

**Select, shrink or combine.** Jin et al. pick one specification by BIC. The Bayesian Workflow book recommends multiverse analysis or stacking when the comparison is uncertain ([[Stacking and Predictive Model Averaging#^def-when-to-stack|when to stack]]), and its authors prefer expanding the model so that it bridges the alternatives. Riley et al. distrust estimated shrinkage, which is least reliable when it is most needed, and size the study so that little is required ([[Riley 2020 - Shrinkage and Optimism Criteria for Overfitting#^shrinkage-paradox|shrinkage paradox]]). Meinshausen and Bühlmann replace the prediction-optimal penalty with a bound on expected false selections ([[Meinshausen Buhlmann 2010 - Stability Selection - Overview]]).

## In practice

- **Fit does not validate a media mix model.** Chan and Perry: "a focus on predictive accuracy will not allow a modeler to eliminate models that produce inaccurate ROAS estimates", because seasonality, price and distribution often predict sales well without any ad variables ([[Chan Perry 2017 - Five Plausible MMMs (Model Selection and Model Uncertainty)#^thm-cp-selection-by-fit|their argument]]).
- **A criterion can decide on the penalty alone.** Jin et al.'s four shampoo specifications have almost identical negative log-likelihoods, so BIC picks the most parsimonious: 51.49 against 98.12 for the most complex ([[MMM Model Selection and Application#^shampoo-advertiser-bic-selection|BIC selection]]). The same note cautions that such criteria select the best regression model, not the best causal one.
- **Use time-ordered validation for driver models.** Bergmeir et al.'s theorem does not cover regressions on exogenous, persistent regressors. For those the vault's distillation prescribes rolling-origin evaluation with nested tuning, so that the reported score never chose the model, and null baselines ([[Bergmeir 2018 - Conclusions, Decision Rule and Scope Limits#^alg-decision-rule|decision rule]]).

## Open questions

- What should replace fit when several specifications fit equally? Chan and Perry's five models lead to different budget allocations ([[Chan Perry 2017 - Five Plausible MMMs (Model Selection and Model Uncertainty)#^thm-cp-model-uncertainty|lesson of the case study]]).
- Which cross-validation scheme suits time series? For model comparison the Bayesian Workflow book finds h-block cross-validation with a joint log score "more efficient" ([[Model Selection Using Predictive Performance#^def-cv-variants|choosing the scheme]]). Bergmeir et al. found h-block cross-validation "not competitive" for estimating the error of autoregressive forecasters, and their theorem covers one-step-ahead forecasts only ([[Bergmeir 2018 - Conclusions, Decision Rule and Scope Limits]]).

## Sources

- [[Bayesian Workflow Book - Overview]] — LOO comparison, double dipping, stacking.
- [[Statistical Rethinking - Overview]] — information criteria and regularizing priors.
- [[BDA3 - Overview]] — predictive density, WAIC, LOO, Bayes factors.
- [[Breiman 2001 - Statistical Modeling The Two Cultures - Overview]] — predictive accuracy as the test.
- [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview]] — K-fold cross-validation for time series.
- [[Riley et al 2020 - Sample Size for Prediction Models - Overview]] — shrinkage and optimism criteria.
- [[Meinshausen Buhlmann 2010 - Stability Selection - Overview]] — cross-validation over-selects variables.
- [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]] — fit cannot choose the causal model.
- [[Bayesian Media Mix Modeling - Overview]] — BIC among carryover and shape forms.
