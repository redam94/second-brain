---
title: "Potential Outcomes Framework - Synthesis"
tags:
  - source/ingested
  - type/synthesis
  - doc/synthesis
  - topic/causal-inference
  - topic/econometrics
  - topic/experimental-design
doc_type: synthesis
concept: "[[Potential Outcomes Framework]]"
sources:
  - "[[Li et al 2022 - Overview]]"
  - "[[Mostly Harmless Econometrics - Overview]]"
  - "[[Randomization Inference - Overview]]"
  - "[[Propensity Score Matching - Overview]]"
  - "[[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]]"
  - "[[Bayesian Workflow Book - Overview]]"
  - "[[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]]"
  - "[[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]]"
  - "[[Zhang Vaver 2017 - Aggregate Marketing System Simulator - Overview]]"
date_ingested: 2026-12-03
depends_on:
  - "[[Potential Outcomes Framework]]"
  - "[[The Selection Problem]]"
  - "[[The Experimental Ideal]]"
used_by: []
aliases:
  - "The Selection Problem synthesis"
  - "The Experimental Ideal synthesis"
---

# Potential Outcomes Framework - Synthesis

> [!summary]
> The vault's sources define a causal effect the same way: a unit's outcome with the treatment compared with the same unit's outcome without it, only one of which is ever observed. A raw comparison of treated and untreated units therefore mixes the effect with selection bias, and randomization removes that bias by design. They differ in which average they target, whether potential outcomes are fixed or random, and how far they trust unconfoundedness without an experiment.

## The idea in brief

Each unit has two potential outcomes, $Y_i(1)$ with the treatment and $Y_i(0)$ without it, and its causal effect is their difference ([[Causal Estimands#^def-ite]]). Only one of the two is ever observed, which [[Potential Outcomes Framework]] calls the fundamental problem of causal inference. Two potential outcomes per unit are enough only if the treatment has one version and no unit's treatment changes another unit's outcome: SUTVA ([[Potential Outcomes Framework#^def-sutva]]).

[[The Selection Problem]] splits the difference in observed group means into two parts:

$$
E[Y_i \mid D_i=1] - E[Y_i \mid D_i=0] = \underbrace{E[Y_{1i}-Y_{0i} \mid D_i=1]}_{\text{effect on the treated}} + \underbrace{E[Y_{0i} \mid D_i=1] - E[Y_{0i} \mid D_i=0]}_{\text{selection bias}}
$$

Selection bias is the gap that would exist between the groups with nobody treated. Random assignment makes treatment independent of the potential outcomes, so the gap vanishes and the difference in means is the average treatment effect ([[The Experimental Ideal]]). Without randomization the substitute is ignorability: unconfoundedness given observed covariates, plus overlap ([[Potential Outcomes Framework#^def-ignorability]]).

## How the sources use it

| Source | What it uses the concept for | Note with the key result |
|---|---|---|
| [[Li et al 2022 - Overview]] | States the framework, then imputes the missing potential outcomes from a posterior | [[General Structure of Bayesian CI]] |
| [[Mostly Harmless Econometrics - Overview]] | Derives the selection-bias decomposition; the experiment is its benchmark | [[The Selection Problem]] |
| [[Randomization Inference - Overview]] | Holds potential outcomes fixed and tests using the random assignment alone | [[Sharp vs Weak Null Hypotheses]] |
| [[Propensity Score Matching - Overview]] | Uses strong ignorability to justify matching on the propensity score | [[Propensity Score and the Balancing Property]] |
| [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]] | Derives the same counterfactuals from structural equations and a graph | [[Bareinboim 2016 - SCM Principles and Confounding Bias]] |
| [[Bayesian Workflow Book - Overview]] | Computes effects by simulating both treatment conditions | [[Causal Inference as Generalization]] |
| [[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]] | Tests unconfoundedness-based estimators against 15 Facebook ad experiments | [[Gordon et al 2019 - RCT Estimands, Unconfoundedness and Six Observational Estimators]] |
| [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]] | Applies the decomposition to the on and off periods of an ad channel | [[Chan Perry 2017 - Why Experiments and Matching Fall Short for MMM Questions]] |
| [[Zhang Vaver 2017 - Aggregate Marketing System Simulator - Overview]] | Simulates counterfactual scenarios to get ground-truth ROAS | [[AMSS Ground Truth - Counterfactual Scenarios and Simulated ROAS]] |

## Where the sources agree

- **A naive comparison is the effect on the treated plus selection bias.** [[The Selection Problem]] gives the decomposition for individuals and [[Chan Perry 2017 - Why Experiments and Matching Fall Short for MMM Questions#^def-cp-selection-decomp]] gives the same one for time periods. [[Gordon et al 2019 - Facebook Experiment Design and Exposure Endogeneity]] presents its three causes of non-random ad exposure as the advertising version.
- **Randomization removes the bias by design.** [[The Experimental Ideal]] and [[Potential Outcomes Framework]] both say so. [[Fisher Randomization Test and the Sharp Null]] adds that a randomization test is valid because of the assignment mechanism alone.
- **Without randomization, everything rests on unconfoundedness, which the data cannot confirm.** [[Potential Outcomes Framework#^def-ignorability]] calls it "fundamentally untestable".
- **Design comes before analysis.** [[Propensity Score Matching - Overview]] and [[Potential Outcomes Framework]] separate a design stage, which secures overlap and balance without using the outcome, from the analysis. [[Li et al 2022 - Overview]] adds that Bayesian analysis cannot substitute for good design.

## Where they disagree or differ in emphasis

No two notes read for this synthesis flatly contradict each other. They differ in stance.

- **Fixed or random potential outcomes.** In [[Randomization Inference - Overview#^def-design-based]] potential outcomes are fixed constants of a finite population and only the assignment is random. In [[General Structure of Bayesian CI]] every quantity is a random variable and the missing outcomes are imputed.
- **Which average.** [[Causal Estimands]] separates sample, population, conditional and mixed averages. [[Causal Inference as Generalization]] shows the choice matters: one fitted model gives a sample average effect of $-0.96 \pm 0.10$ and a population average effect of $-0.60 \pm 0.11$, because the effect varies with a covariate whose distribution differs between sample and population.
- **No effect for anyone, or none on average.** Fisher's sharp null says every unit's effect is zero and Neyman's weak null says the average is zero. The first implies the second, not the reverse, so a test built for the sharp null need not control type I error under the weak one ([[Sharp vs Weak Null Hypotheses#^thm-sharp-implies-weak]]).
- **How plausible unconfoundedness is.** [[Propensity Score and the Balancing Property#^thm-ignorability]] argues it is "more plausible than it first sounds", because adjusting for observed covariates also adjusts for unobserved ones correlated with them. [[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]] reports that for ad exposure chosen by a delivery optimizer, matching achieved excellent balance and still left bias.
- **Potential outcomes or structural models.** [[Bareinboim 2016 - SCM Principles and Confounding Bias]] treats the two as logically equivalent, but holds that assumptions drawn as missing arrows in a graph can be scrutinized in a way ignorability-type assumptions cannot.

## In practice

- **Media mix models.** If ads follow seasonal demand, the on-periods would have had higher sales anyway: selection bias. Matching would need an untreated period for every configuration of the controls, which about 156 correlated weekly rows cannot supply ([[Chan Perry 2017 - Why Experiments and Matching Fall Short for MMM Questions]]).
- **Exposed versus unexposed users.** Inside a randomized test group, exposure is still selected by user activity, targeting and auction competition. In Study 4 of Gordon et al. the exposed-versus-unexposed lift is 316% against an experimental lift of 73% ([[Gordon et al 2019 - Facebook Experiment Design and Exposure Endogeneity#^exa-g19-facebook-experiment-1]]).
- **Name the estimand first.** In a holdout test, random assignment and SUTVA identify the intent-to-treat effect. The effect on exposed users also needs an exclusion restriction ([[From ITT to Treatment-on-the-Treated in Ad Experiments#^def-assumptions]]); see [[Instrumental Variables - Synthesis]].
- **Check SUTVA.** Spillover from treated to control units must be modeled ([[Causal Inference as Generalization]]).
- **Simulated ground truth.** A simulator can run both scenarios: ROAS compares a channel's budget with that budget set to zero ([[AMSS Ground Truth - Counterfactual Scenarios and Simulated ROAS#^def-amss-scenario]]). Interventions must be on settings that can actually be set, such as budgets ([[AMSS Ground Truth - Counterfactual Scenarios and Simulated ROAS#^def-amss-counterfactual-types]]).

## Open questions

- When is unconfoundedness credible enough to act on without an experiment? In Gordon et al. the missing covariates would sometimes need 5-10× the explanatory power of everything observed to close the gap ([[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]]).
- What happens to overlap as ad targeting becomes deterministic? Propensity scores would collapse to 0 and 1 ([[Gordon et al 2019 - RCT Estimands, Unconfoundedness and Six Observational Estimators]]).
- How should a Bayesian analysis report quantities the data do not identify, such as the correlation between a unit's two potential outcomes ([[General Structure of Bayesian CI#^ex-31]])?
- What design-stage procedure suits high-dimensional covariates? [[Li et al 2022 - Overview]] lists it as open.

## Sources

- [[Li et al 2022 - Overview]] — framework, assumptions, estimands, Bayesian imputation.
- [[Mostly Harmless Econometrics - Overview]] — selection-bias decomposition; the experimental benchmark.
- [[Randomization Inference - Overview]] — fixed potential outcomes; sharp and weak nulls.
- [[Propensity Score Matching - Overview]] — strong ignorability and design before analysis.
- [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]] — structural-model account of counterfactuals.
- [[Bayesian Workflow Book - Overview]] — effects by simulation; sample versus population averages.
- [[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]] — unconfoundedness tested against 15 ad experiments.
- [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]] — selection bias in aggregate media mix data.
- [[Zhang Vaver 2017 - Aggregate Marketing System Simulator - Overview]] — simulated counterfactual ground truth.
