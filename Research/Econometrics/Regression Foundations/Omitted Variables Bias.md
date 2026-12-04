---
title: Omitted Variables Bias
aliases:
  - OVB
  - OVB Formula
tags:
  - source/ingested
  - topic/econometrics
  - topic/regression
  - topic/bias
  - type/concept
  - doc/textbook
source: "[[raw/Mostly Harmless Econometrics.pdf]]"
date_ingested: 2026-04-08
folder: "Econometrics/Regression Foundations"
doc_type: textbook
source_location: "MHE Ch. 3, pp. 21-82"
depends_on:
  - "[[Regression and the CEF]]"
  - "[[Conditional Independence Assumption]]"
  - "[[The Selection Problem]]"
used_by:
  - "[[Instrumental Variables]]"
  - "[[Differences-in-Differences]]"
  - "[[Activity Bias in Advertising]]"
  - "[[Researcher Degrees of Freedom]]"
  - "[[Q - Common Pitfalls in Statistical Modeling]]"
  - "[[Regularization Bias and the Partially Linear Model]]"
  - "[[Q - A Unified View of Sensitivity to Assumption Violations]]"
  - "[[Q - Covariate Adjustment for Precision vs Identification]]"
  - "[[Identity Fragmentation and the Privacy-Era Limits of User-Level Tests]]"
  - "[[Hooker Mentch Zhou 2021 - Conditional and Relearning Importance Measures]]"
  - "[[Dillon et al - SHAP and Causal Insights - Overview]]"
  - "[[Cinelli Hazlett 2020 - Partial R2 Parameterization and Bias Formulas]]"
  - "[[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]]"
  - "[[Cinelli Hazlett 2020 - Traditional OVB and Sensitivity Contours]]"
  - "[[Gordon et al 2019 - Sensitivity to Unobservables and Bias-Reduction Ratio]]"
  - "[[Lewis Rao 2015 - Impact-to-SD Ratio Derivation and Calibrated Campaign]]"
  - "[[Blake 2015 - OLS vs IV Spend Elasticities and the Endogeneity Gap]]"
  - "[[Blake 2015 - SEM Mechanics and the Endogeneity of Click-Priced Spend]]"
  - "[[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]]"
  - "[[Wang et al 2026 - OVB in DiD - Overview]]"
---

# Omitted Variables Bias

> [!summary]
> The OVB formula describes the mechanical relationship between regression coefficients in models with different sets of control variables. It shows how omitting relevant variables biases the coefficients on included variables.

## The Formula

If the "long" (correct) regression is:
$$
Y_i = \alpha^l + \rho^l s_i + A_i'\gamma^l + v_i^l
$$

and the "short" (omitted variable) regression is:
$$
Y_i = \alpha^s + \rho^s s_i + v_i^s
$$

Then:
$$
\rho^s = \rho^l + \gamma^l \cdot \delta_{As}
$$

where $\delta_{As}$ is the coefficient from regressing the omitted variable $A_i$ on $s_i$.

## Interpreting the Bias

The bias has two components:
1. $\gamma^l$ — the effect of the omitted variable on the outcome
2. $\delta_{As}$ — the correlation between the omitted variable and the included regressor

| $\gamma^l$ | $\delta_{As}$ | Bias direction |
|-----------|-------------|----------------|
| Positive | Positive | Upward (overestimate) |
| Positive | Negative | Downward (underestimate) |
| Negative | Positive | Downward |
| Negative | Negative | Upward |

## Schooling Example

For returns to schooling where "ability" ($A_i$) is omitted:
- Ability likely has positive effect on wages ($\gamma > 0$)
- Ability is positively correlated with schooling ($\delta > 0$)
- Therefore OLS without ability controls likely **overestimates** the return to schooling

> [!note] The OVB Formula is Mechanical
> It describes the relationship between short and long regressions whether or not either has a causal interpretation. It applies to any pair of nested regression specifications.

## See Also

- [[Conditional Independence Assumption]]
- [[Regression and the CEF]]
- [[Instrumental Variables]]
- [[Directed Acyclic Graphs]] — OVB arises when a fork or pipe in the DAG is not adjusted for; the DAG identifies which variables must be in $X$
- [[DAGs and Causal Identification]] — back-door criterion formalizes which omitted variables produce bias
- [[Table 2 Fallacy]] — OVB from mutual adjustment: control variables in multivariable regression have their own OVB problems and should not be interpreted as independent causal estimates
- [[Spurious Association and Confounds]] — fork/pipe/collider patterns that generate OVB
- [[Bayesian Linear Regression]] — Bayesian shrinkage as regularization that partially mitigates OVB in high-dimensional settings
- [[The Experimental Ideal]] — randomization eliminates OVB by construction; the gold-standard contrast to observational confounding
- [[Research Questions in Econometrics]] — FAQ #3 (identification strategy) is directly aimed at the OVB threat
- [[Regularization Bias and the Partially Linear Model]] — shrinkage on controls leaks into the treatment coefficient
- [[Hooker Mentch Zhou 2021 - Conditional and Relearning Importance Measures]] — proof of Theorem 3 is the omitted-variable formula applied to drop-and-refit importance
- [[Dillon et al - SHAP and Causal Insights - Overview]] — omitted latent need flips the sign of SHAP attributions
- [[Cinelli Hazlett 2020 - Partial R2 Parameterization and Bias Formulas]] — OVB in partial-R2 form
