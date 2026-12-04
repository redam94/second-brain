---
title: "Chen Lim 2026 - RoAS-Focused Evaluation Framework"
tags:
  - source/ingested
  - topic/market-response
  - topic/model-validation
  - type/method
  - doc/paper
source: "[[raw/2611.06111 Chen Lim 2026 - When Predictive Fit Misleads.md]]"
source_location: "Sec. 4 intro, 4.4-4.5, Eq. (10), Algorithm 1, pp. 6, 8-9; Sec. 5.4, pp. 13-14"
date_ingested: 2026-12-03
folder: "Market Response Models/Bayesian Media Mix Modeling/Chen Lim 2026 - When Predictive Fit Misleads"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Lim 2026 - Motivating Example Fit vs RoAS]]"
  - "[[Chen Lim 2026 - MMM Specification and Constrained Estimation]]"
used_by:
  - "[[Chen Lim 2026 - Replicated Simulation Findings]]"
  - "[[Chen Lim 2026 - Geo-Holdout Application Two Advertisers]]"
  - "[[Chen Lim 2026 - Discussion and Practitioner Workflow]]"
aliases:
  - RoAS-MAE model selection
  - experimental-benchmark calibration framework
  - median-consensus RoAS diagnostic
---

# Chen Lim 2026 - RoAS-Focused Evaluation Framework

> [!summary]
> When credible experimental RoAS estimates exist, fit every plausible specification on training data, compute each one's channel RoAS for the same contrast the experiments measure, and select the specification with the smallest RoAS mean absolute error against the benchmarks (Algorithm 1, Eq. 10). When no benchmark exists, fit metrics cannot identify the RoAS-best specification, so report the median, interquartile range and range of RoAS across specifications as a sensitivity statement; a "closest to the componentwise median" rule belongs in reporting, not in selection.

## Overview

The framework rests on one sentence of Section 4: "An MMM used to report RoAS should be judged against the causal quantity it estimates." Out-of-sample $R^2$, MAPE and RMSE answer a different question (does the model follow sales?) and on a fixed sample $R^2$ and RMSE give the same ranking while MAPE can differ. RoAS also depends on how the adstock and saturation curves extrapolate to the counterfactual spend path, which sales fit does not test. The framework therefore keeps two questions apart: fit checks and causal checks.

## Main Content

### Scenario 1: an experimental benchmark is available (Sec. 4.4.1)

> [!definition] Definition: RoAS-MAE (Chen Lim 2026, Eq. 10)
> $$
> \text{RoAS-MAE}=\frac1C\sum_{i=1}^{C}\big|\mathrm{RoAS}_i^{\text{true}}-\mathrm{RoAS}_i^{\text{est}}\big|,
> $$
> where $\mathrm{RoAS}_i^{\text{true}}$ is the known RoAS in simulations or the experimental estimate in applications, and $\mathrm{RoAS}_i^{\text{est}}$ is the model's estimate from Eq. 5 over the matching window.

^def-chen-lim-roas-mae

> [!definition] Algorithm 1: RoAS-focused model evaluation (Chen Lim 2026)
> **Require:** training data $\mathcal D_{\text{train}}$, test data $\mathcal D_{\text{test}}$, benchmark values $\{\mathrm{RoAS}_i^{\text{true}}\}_{i=1}^{C}$, candidate set $\mathcal M$.
> 1. Set BestMAE $\leftarrow\infty$, $m^*\leftarrow\emptyset$.
> 2. For each $m\in\mathcal M$: estimate $\hat\Theta_m$ on $\mathcal D_{\text{train}}$ (Eq. B.10); compute $\widehat{\mathrm{RoAS}}_{i,m}$ on $\mathcal D_{\text{test}}$ for $i=1,\dots,C$ (Eq. 5); compute RoAS-MAE$_m$; if it is below BestMAE, update BestMAE and $m^*\leftarrow m$.
> 3. Return $m^*$.

^def-chen-lim-algorithm-1

The equal-weight absolute loss is chosen for transparency. A discrepancy with precision weights (fixed across candidates), or a business-value loss, fits the same framework. In the application the paper uses benchmark RoAS-MAPE as the selection criterion (Table 4).

### Scenario 2: no benchmark (Sec. 4.4.2, 5.4)

Experiments are costly and not always feasible. Without a benchmark, fit metrics cannot identify the RoAS-best specification, so the right output is the **spread** of RoAS across plausible specifications, reported as a sensitivity diagnostic.

A tempting shortcut is a consensus rule: take the componentwise median of the candidates' RoAS vectors and pick the specification closest to it. Section 5.4 shows why this should not be used to select:

- With adstock-included candidates the median-consensus model is much less accurate than the $R^2$ pick (mean RoAS-MAE 3.59 times; better in 7% of datasets), because the median of the four RoAS vectors is often far from the correct model.
- With adstock-omitted candidates and under a wrong carryover shape it is about as accurate as $R^2$ selection (1.02 and 1.01 times).
- Its choice depends on conventions such as the upper versus midpoint median and on dropping a single candidate (Table C.8).

"A consensus summary cannot replace causal validation." Without a benchmark, analysts should report the median, interquartile range and full range of RoAS across plausible specifications and present them as a sensitivity statement rather than a causal estimate.

### The six-step applied workflow (Sec. 4.5)

1. Fit substantively plausible specifications.
2. Compare their fit.
3. If experiments exist, compare each model's RoAS **for the same contrast** with the experimental estimates (RoAS-MAE, or a discrepancy with precision weights fixed across candidates).
4. If not, report the median, interquartile range and range of RoAS across specifications.
5. State which channel conclusions are stable and which depend on the specification.
6. Use the calibrated or sensitivity-qualified RoAS for decisions.

### When do fit and RoAS rankings diverge?

In the paper's simulations the rankings diverge most often when the candidates fit almost equally well, when sales are noisy, or when all candidates share a misspecified carryover ([[Chen Lim 2026 - Replicated Simulation Findings]]). The calibration step also needs the experiment to measure the same estimand as the model: Eq. 5 is computed over the experiment's own test weeks, with the channel switched off only there.

## Examples

> [!example] Example: Selecting with a two-channel benchmark
> Three candidate MMMs give (Search, Social) RoAS of A $=(2.0,1.0)$, B $=(1.2,0.2)$, C $=(2.5,0.5)$, with in-sample $R^2$ of 0.981, 0.986, 0.983. A geo-holdout gives benchmarks $(2.6,0.9)$. RoAS-MAE: A $=(0.6+0.1)/2=0.35$; B $=(1.4+0.7)/2=1.05$; C $=(0.1+0.4)/2=0.25$. Fit picks B; the benchmark picks C. If the benchmark's coefficient of variation were 50%, the paper's Finding 3 says not to let it override a clear fit difference; here the fit difference ($0.986$ versus $0.983$) is small, and the RoAS gap is large, so C is the defensible choice and the spread across A-C is what to report for Social.

## Connections

- Predictive-criterion model selection and its limits: [[Model Selection and Overfitting - Synthesis]], [[MMM Model Selection and Application]].
- Posterior predictive checks share the limitation of $R^2$ when used alone: [[Posterior Predictive Checking]].
- Turning a lift result into a prior instead of a selection target: [[Q - Using Experiment Results as Priors in a Bayesian MMM]].
- Model uncertainty as something to report: [[Chan Perry 2017 - Five Plausible MMMs (Model Selection and Model Uncertainty)]].

## See Also

- [[Chen Lim 2026 - Geo-Holdout Application Two Advertisers]] — the framework on real data.
- [[Chen Lim 2026 - Discussion and Practitioner Workflow]] — managerial implications.
