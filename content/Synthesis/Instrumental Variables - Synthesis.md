---
title: "Instrumental Variables - Synthesis"
tags:
  - source/ingested
  - type/synthesis
  - doc/synthesis
  - topic/causal-inference
  - topic/econometrics
  - topic/instrumental-variables
doc_type: synthesis
concept: "[[Instrumental Variables]]"
sources:
  - "[[Mostly Harmless Econometrics - Overview]]"
  - "[[Li et al 2022 - Overview]]"
  - "[[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]]"
  - "[[User-Level Ad Experiments - Overview]]"
  - "[[Blake Nosko Tadelis 2015 - Paid Search Effectiveness - Overview]]"
  - "[[Causal Machine Learning - Overview]]"
  - "[[Generalized Random Forests - Local Moment Equations]]"
  - "[[BLP Demand Estimation - Overview]]"
  - "[[Plausible GMM - Overview]]"
date_ingested: 2026-12-03
depends_on:
  - "[[Instrumental Variables]]"
  - "[[Local Average Treatment Effects]]"
  - "[[Instrumental Variables and Principal Stratification]]"
used_by: []
aliases:
  - "Local Average Treatment Effects synthesis"
  - "Instrumental Variables and Principal Stratification synthesis"
---

# Instrumental Variables - Synthesis

> [!summary]
> An instrument moves the treatment and reaches the outcome only through the treatment. The sources agree that the instrumental-variables estimate is a ratio, the instrument's effect on the outcome divided by its effect on the treatment, and that when effects vary it is the average effect for compliers, the units whose treatment the instrument changes. They differ in whether the model is structural or built from potential outcomes, whether exclusion is exact or only plausible, and how the estimate is computed.

## The idea in brief

When treatment is related to unobserved causes of the outcome, adjusting for observed covariates does not remove the bias (see [[Potential Outcomes Framework - Synthesis]]). [[Instrumental Variables]] uses an instrument, a variable with two properties: relevance (it changes the treatment) and the exclusion restriction (it affects the outcome only through the treatment). With a binary instrument $z_i$ and a binary treatment $D_i$ the estimand is the Wald ratio:

$$
\frac{E[Y_i \mid z_i=1] - E[Y_i \mid z_i=0]}{E[D_i \mid z_i=1] - E[D_i \mid z_i=0]}
$$

The numerator is the reduced form and the denominator is the first stage. [[Local Average Treatment Effects]] sorts units by how their treatment responds to the instrument: compliers, always-takers, never-takers and defiers. Under monotonicity (no defiers) and exclusion, the ratio equals the average effect on compliers. The formal statements are [[Instrumental Variables and Principal Stratification#^def-iv-assumptions]] (assumptions) and [[Instrumental Variables and Principal Stratification#^def-cace]] (complier effect).

Compliance types are one case of principal strata: groups defined by the pair of values a post-treatment variable would take under each assignment, within which comparing potential outcomes is a valid causal comparison ([[Instrumental Variables and Principal Stratification]]).

## How the sources use it

| Source | What it uses the concept for | Key note |
|---|---|---|
| [[Mostly Harmless Econometrics - Overview]] | IV and two-stage least squares as the answer to omitted variables; the complier interpretation | [[Local Average Treatment Effects]] |
| [[Li et al 2022 - Overview]] | The complier effect in potential outcomes; Bayesian imputation of compliance types | [[Instrumental Variables and Principal Stratification]] |
| [[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]] | Random assignment as the instrument for ad exposure | [[Gordon et al 2019 - RCT Estimands, Unconfoundedness and Six Observational Estimators]] |
| [[User-Level Ad Experiments - Overview]] | The Wald ratio among users a ghost-ad system predicts would be exposed | [[Predicted Ghost Ads and Ghost Bids Mechanics]] |
| [[Blake Nosko Tadelis 2015 - Paid Search Effectiveness - Overview]] | A geo experiment's on/off indicator as the instrument for search spend | [[Blake 2015 - OLS vs IV Spend Elasticities and the Endogeneity Gap]] |
| [[Causal Machine Learning - Overview]] | Orthogonal scores for IV models with machine-learned nuisance functions | [[DML Estimators for ATE and the Interactive Model]] |
| [[Generalized Random Forests - Local Moment Equations]] | Instrumental forests: the IV ratio estimated locally in the covariates | same note, §7 |
| [[BLP Demand Estimation - Overview]] | Instruments for endogenous price in demand estimation | [[GMM Estimation and Instruments for Price Endogeneity]] |
| [[Plausible GMM - Overview]] | A prior over violations of the exclusion restriction | [[Plausible Moment Restriction Model]] |

## Where the sources agree

- **An instrument must move the treatment and be unrelated to the outcome's other causes.** [[Instrumental Variables]] states relevance and exclusion; [[Instrumental Variables and Principal Stratification#^def-iv-assumptions]] adds random assignment of the instrument and monotonicity. The price instruments in [[GMM Estimation and Instruments for Price Endogeneity#^valid-instruments]] follow the same logic: cost shifters move price but not demand.
- **The estimate is a reduced form divided by a first stage.** The Wald ratio in [[Instrumental Variables]], the intent-to-treat effect over the share exposed in [[From ITT to Treatment-on-the-Treated in Ad Experiments#^thm-itt-att]], the ratio of two doubly robust scores in [[DML Estimators for ATE and the Interactive Model#^def-late-score]] and the ratio of conditional covariances in [[Generalized Random Forests - Local Moment Equations]] share this form.
- **With varying effects, the estimate belongs to compliers.** [[Local Average Treatment Effects]] notes that different instruments identify different complier groups. In ad experiments the effect "is inherently conditional on the set of users who end up being exposed" ([[From ITT to Treatment-on-the-Treated in Ad Experiments#^def-itt-att]]).
- **The exclusion restriction is argued, not tested.** Gordon et al. defend it because users do not know their group ([[Gordon et al 2019 - RCT Estimands, Unconfoundedness and Six Observational Estimators]]). [[Plausible GMM - Overview]] says such restrictions rest on institutional knowledge and economic reasoning.

## Where they disagree or differ in emphasis

No two notes read here flatly contradict each other.

- **Structural model or potential outcomes.** [[Instrumental Variables]] starts from a constant-effect causal model and [[Local Average Treatment Effects]] then relaxes it. [[Instrumental Variables and Principal Stratification]] says two-stage least squares comes from structural equations, corresponds to a causal effect only in a few special cases once potential outcomes are used, and is less general than the Bayesian mixture model.
- **Complier effect and effect on the treated.** [[Local Average Treatment Effects]] stresses that the complier effect is not the population average in general. In an ad holdout, control users are never exposed, so there are no always-takers or defiers and the complier effect is the effect on exposed users ([[From ITT to Treatment-on-the-Treated in Ad Experiments#^thm-itt-att]]). When audience expansion leaks ads to control users, always-takers appear and that reading is lost ([[Intent-to-Treat, PSA and Ghost Ad Designs]]).
- **Exact or plausible exclusion.** Classical IV treats the restriction as exact. [[Plausible Moment Restriction Model#^ex-iv-plausible]] calls that a dogmatic prior, shows the bias when it fails, and puts a proper prior on the violation instead.
- **Computation.** [[Instrumental Variables]] uses packaged two-stage least squares, because running the stages by hand gives wrong standard errors. [[Instrumental Variables and Principal Stratification]] imputes latent compliance types from a compliance model and an outcome model. [[Causal Machine Learning - Overview]] uses cross-fitted orthogonal scores.
- **Instrument strength.** In ad holdouts the first stage is strong, with typically 0.3-0.8 of eligible users exposed; the difficulty is the noisy reduced form ([[From ITT to Treatment-on-the-Treated in Ad Experiments]]). Instruments built from rival products' characteristics become weak as the number of products grows, absent strong cost shifters ([[GMM Estimation and Instruments for Price Endogeneity#^valid-instruments]]).

## In practice

- **Holdout tests.** The effect on exposed users is the intent-to-treat effect divided by the share exposed; two-stage least squares with assignment as the instrument computes it. In Study 4 of Gordon et al., 0.012 percentage points and 37% exposure give 0.033 points ([[From ITT to Treatment-on-the-Treated in Ad Experiments]]).
- **Scaling adds no precision.** The $t$-statistic is unchanged. Precision comes from designs that identify the control users who would have been exposed ([[From ITT to Treatment-on-the-Treated in Ad Experiments#^thm-precision]]), such as [[Predicted Ghost Ads and Ghost Bids Mechanics#^def-pga-late]].
- **Geo experiments as instruments for spend.** On eBay's data the elasticity of revenue to search spend is 0.885 by OLS, 0.126 with region and date fixed effects, and 0.004 when the experiment instruments spend (0.0019 with fixed effects). Fixed effects remove seasonal and regional confounding but not consumer intent ([[Blake 2015 - OLS vs IV Spend Elasticities and the Endogeneity Gap#^olsiv-summary]]).
- **Do not extrapolate a complier effect.** Compliers are the users the delivery system reached at that budget; a larger budget assumes marginal users respond like average ones ([[From ITT to Treatment-on-the-Treated in Ad Experiments]]).
- **Doubtful instruments.** In the institutions-and-GDP application, letting the exclusion restriction fail widens the interval for the institutions coefficient modestly; it still excludes zero ([[Plausible GMM - Institutions and GDP Application]]).

## Open questions

- How should the prior on an exclusion violation be chosen? Its influence does not vanish with more data, because the structural parameter and the violation are not jointly identified ([[Plausible Moment Restriction Model]]).
- Would the Bayesian model for one-sided non-compliance in [[Instrumental Variables and Principal Stratification#^ex-71]] help with ad holdouts, which have that structure? No advertising note read here applies it.

## Sources

- [[Mostly Harmless Econometrics - Overview]] — IV, two-stage least squares and the complier effect.
- [[Li et al 2022 - Overview]] — the Bayesian treatment; principal stratification.
- [[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]] — assignment as instrument in ad experiments.
- [[User-Level Ad Experiments - Overview]] — ghost-ad designs; precision of the ratio.
- [[Blake Nosko Tadelis 2015 - Paid Search Effectiveness - Overview]] — a geo experiment instrumenting search spend.
- [[Causal Machine Learning - Overview]] — IV with machine-learned nuisance functions.
- [[Generalized Random Forests - Local Moment Equations]] — instrumental forests.
- [[BLP Demand Estimation - Overview]] — instruments for price in demand models.
- [[Plausible GMM - Overview]] — inference under a plausible exclusion restriction.
