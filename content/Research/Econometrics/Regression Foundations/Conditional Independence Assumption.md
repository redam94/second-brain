---
title: Conditional Independence Assumption
aliases:
  - CIA
  - Selection on Observables
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/identification
  - type/concept
  - doc/textbook
source: "[[raw/Mostly Harmless Econometrics.pdf]]"
date_ingested: 2026-04-08
folder: "Econometrics/Regression Foundations"
doc_type: textbook
source_location: "MHE Ch. 3, pp. 21-82"
depends_on:
  - "[[Regression and the CEF]]"
  - "[[The Selection Problem]]"
  - "[[The Experimental Ideal]]"
used_by:
  - "[[Omitted Variables Bias]]"
  - "[[Instrumental Variables]]"
  - "[[Activity Bias in Advertising]]"
  - "[[Observational vs Experimental Methods in Advertising]]"
  - "[[Q - Uncovering Causal Estimates from Non-Experimental Data]]"
  - "[[Causal Machine Learning - Overview]]"
  - "[[Honest Trees and Causal Forests]]"
  - "[[Regularization Bias and the Partially Linear Model]]"
  - "[[Q - Covariate Adjustment for Precision vs Identification]]"
  - "[[Experimental Benchmarks for Observational Ad Measurement]]"
  - "[[Strobl 2008 - Permutation Importance Null Hypotheses]]"
  - "[[Differences-in-Differences]]"
  - "[[Propensity Score Matching - Balancing Theorem and Failure Modes]]"
  - "[[Propensity Score and the Balancing Property]]"
  - "[[Gordon et al 2019 - RCT Estimands, Unconfoundedness and Six Observational Estimators]]"
  - "[[Dillon et al - Observed Confounding and Double ML for Ad Spend]]"
  - "[[Dillon et al - When SHAP Recovers Causal Effects]]"
  - "[[Model Reliance, Causal Effects and Conditional Model Reliance]]"
  - "[[Strobl 2008 - Marginal vs Conditional Importance and Spurious Correlation]]"
  - "[[Strobl et al 2008 - Conditional Variable Importance - Overview]]"
  - "[[Doss VandenBerg 2026 - Setup and Doubly Robust Pseudo-Outcomes]]"
  - "[[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]"
  - "[[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]]"
status: grounded
---

# Conditional Independence Assumption

> [!summary]
> The CIA states that, conditional on observed covariates $X_i$, potential outcomes are independent of treatment assignment. This is the key assumption that gives regression a causal interpretation — sometimes called "selection on observables."

## Formal Statement

For multi-valued treatment $s_i$ with potential outcomes $Y_{si} \equiv f_i(s)$:

$$
Y_{si} \perp\!\!\!\perp S_i | X_i
$$

This means that conditional on $X_i$, treatment is "as good as randomly assigned."

## From CIA to Causal Regression

Under the CIA with a linear constant-effects model $f_i(s) = \alpha + \rho s + \eta_i$:

1. Decompose $\eta_i = X_i'\gamma + v_i$ (the part explained by observables + remainder)
2. The CIA ensures $v_i$ is uncorrelated with $s_i$ conditional on $X_i$
3. This gives the causal regression: $Y_i = \alpha + \rho s_i + X_i'\gamma + v_i$

The coefficient $\rho$ has a causal interpretation as the average causal effect.

## When Does the CIA Hold?

- In **randomized experiments**, by design (possibly conditional on stratification variables)
- In **observational studies**, when you believe all confounders are observed and controlled for
- The big question: what are the right control variables $X_i$?

> [!warning] Bad Controls
> Not all controls are good. Variables that are themselves affected by treatment ("[[Omitted Variables Bias|bad controls]]") can introduce bias rather than remove it. Only include pre-treatment covariates or variables known to be unaffected by treatment.

## Related Concepts

| Concept | Relationship |
|---------|-------------|
| [[The Selection Problem\|Selection bias]] | What the CIA eliminates |
| [[Omitted Variables Bias\|OVB]] | What happens when CIA fails |
| [[Instrumental Variables\|IV]] | Alternative when CIA is implausible |
| Propensity score | Dimension-reducing tool under the CIA |

## See Also

- [[Regression and the CEF]]
- [[Omitted Variables Bias]]
- [[The Selection Problem]]
- [[Data Collection Models]] — Bayesian treatment of ignorability, the direct parallel to CIA
- [[Directed Acyclic Graphs]] — DAGs provide the algorithmic tool for finding the adjustment set that satisfies the CIA
- [[Nonparametric Causal Inference]] — flexible Bayesian outcome models (BART, BCF) that estimate effects under this assumption
- [[Strobl 2008 - Permutation Importance Null Hypotheses]] — conditional permutation importance tests a conditional-independence null
