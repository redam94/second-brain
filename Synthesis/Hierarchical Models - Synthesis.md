---
title: "Hierarchical Models - Synthesis"
tags:
  - source/ingested
  - type/synthesis
  - doc/synthesis
  - topic/bayesian-statistics
  - topic/hierarchical-models
  - topic/partial-pooling
  - topic/meta-analysis
  - topic/market-response
doc_type: synthesis
concept: "[[Hierarchical Models]]"
sources:
  - "[[BDA3 - Overview]]"
  - "[[Empirical Bayes - Overview]]"
  - "[[Multiple Comparisons - Bayesian Perspective]]"
  - "[[Meager 2019 - Bayesian Hierarchical Analysis of Microcredit - Overview]]"
  - "[[Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta - Overview]]"
  - "[[Betancourt 2015 - HMC for Hierarchical Models - Overview]]"
  - "[[Bayesian Workflow Book - Overview]]"
  - "[[Bayesian Media Mix Modeling - Overview]]"
  - "[[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]]"
date_ingested: 2026-12-03
depends_on:
  - "[[Hierarchical Models]]"
used_by: []
aliases:
  - "Partial pooling and shrinkage synthesis"
---

# Hierarchical Models - Synthesis

> [!summary]
> Nine vault sources describe one mechanism. Units treated as exchangeable share a population distribution whose spread is learned from all of them together, and each unit's estimate becomes a precision-weighted compromise between its own data and the population. They agree on this algebra and differ on the prior for the between-group spread when groups are few, on whether every unit gains or only the total, and on whether the model sharpens conclusions or tempers them.

## The idea in brief

A hierarchical model has three layers: a data model for each group, a population distribution from which the group parameters are drawn, and a prior on that distribution's parameters ([[Hierarchical Models#^def-hierarchical-structure]]). It rests on exchangeability: when nothing known beforehand distinguishes the groups, their parameters can be treated as draws from one distribution ([[Hierarchical Models#^def-exchangeability]]).

In the normal case each group's estimate is a precision-weighted average of its own estimate and the population mean ([[Hierarchical Models#^partial-pooling-formula]]). Meager writes the weight on the population mean, for study $k$ with standard error $\widehat{se}_k$ and between-site standard deviation $\sigma_\tau$, as

$$
\omega_k = \frac{\widehat{se}_k^{\,2}}{\sigma_\tau^2 + \widehat{se}_k^{\,2}}
$$

([[Meager 2019 - Pooling Factors and Measuring External Validity#^thm-omega-shrinkage]]). Weight 1 is complete pooling and 0 is no pooling. Classical meta-analysis and the separate analyses are the limits $\sigma_\tau^2 = 0$ and $\sigma_\tau^2 \to \infty$ ([[Meager 2019 - Hierarchical Model Specifications#^thm-nesting]]). Partial pooling is everything between, and shrinkage is the resulting movement of each estimate toward the common mean.

## How the sources use it

| Source | Uses the concept to | Key note |
|---|---|---|
| [[BDA3 - Overview]] | Define the model; the eight schools example | [[Hierarchical Models]] |
| [[Empirical Bayes - Overview]] | Read James-Stein shrinkage as a Bayes rule with an estimated prior | [[Empirical Bayes Interpretation of Shrinkage]] |
| [[Multiple Comparisons - Bayesian Perspective]] | Replace multiple-comparisons corrections | [[Partial Pooling as Multiple Comparisons Correction]] |
| [[Meager 2019 - Bayesian Hierarchical Analysis of Microcredit - Overview]] | Aggregate seven randomised trials and measure external validity | [[Meager 2019 - Pooling Factors and Measuring External Validity]] |
| [[Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta - Overview]] | Run a fully Bayesian meta-analysis of a handful of studies | [[Roever 2020 - Prediction, Shrinkage and Credible Intervals]] |
| [[Betancourt 2015 - HMC for Hierarchical Models - Overview]] | Explain why hierarchical posteriors are hard to sample | [[Betancourt 2015 - Hierarchical Geometry and the Funnel]] |
| [[Bayesian Workflow Book - Overview]] | Show hyperprior sensitivity with three studies | [[Building Up to a Hierarchical Model - Coronavirus Testing]] |
| [[Bayesian Media Mix Modeling - Overview]] | Get informative priors by pooling brands or geos | [[Jin 2017 MMM - Conclusions, Limitations and Extensions]] |
| [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]] | Add independent variation to media mix models | [[Chan Perry 2017 - Opportunities (Better Data, Bayesian, Category, Geo, Controls, Graphs)]] |

## Where the sources agree

- **One formula in every tradition.** The posterior mean in a multilevel model ([[Partial Pooling as Multiple Comparisons Correction#^thm-posterior-pooling]]), the shrinkage estimate in a Bayesian meta-analysis ([[Roever 2020 - Prediction, Shrinkage and Credible Intervals#^thm-shrinkage]]) and James-Stein shrinkage read as a Bayes rule with an estimated prior ([[Empirical Bayes Interpretation of Shrinkage#^parametric-eb]]) are the same weighted average.
- **The amount of pooling is learned.** The posterior for $\tau$ is informed by how much the groups actually vary ([[Hierarchical Models]]). Partial pooling therefore corrects for multiple comparisons most when the groups are similar and least when they clearly differ ([[Partial Pooling as Multiple Comparisons Correction#^thm-zscore-shrinkage]]).
- **The target of shrinkage can be a regression.** Efron shrinks toward a fitted line ([[Empirical Bayes Interpretation of Shrinkage#^reg-shrinkage]]), and Meager's model with site covariates needs only conditional exchangeability ([[Meager 2019 - Hierarchical Model Specifications#^def-site-covariate-model]]). Without a group-level predictor, a multilevel model with many zip codes "will just partially pool most of the zip code adjustments to zero" ([[Building Up to a Hierarchical Model - Coronavirus Testing#^def-prevalence-mrp]]).

## Where they disagree or differ in emphasis

No two notes flatly contradict each other.

**Plug in the between-group variance, or integrate over it.** Empirical Bayes plugs in point estimates of the hyperparameters and so "ignores uncertainty in the estimated prior" ([[Empirical Bayes Interpretation of Shrinkage#^hierarchical-link]]). Röver starts from the fact that meta-analyses are often tiny (Cochrane median 3 studies), which makes plug-in estimates of heterogeneity unreliable ([[Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta - Overview]]).

**Which prior for the between-group scale when groups are few.** Both [[Hierarchical Models]] and Röver discourage inverse-gamma priors. The former recommends a half-Cauchy prior and warns that with few groups the posterior for $\tau$ can concentrate near zero and collapse to complete pooling. Röver recommends an informative prior for small $k$, such as a half-normal with scale 0.5 or 1.0, and shows that a half-Cauchy(0.5) prior "allows absurdly large heterogeneity" ([[Roever 2020 - Priors for the Effect and Heterogeneity]]). In the workflow chapter, with three sensitivity studies, a $\text{normal}_+(0,1)$ hyperprior gives a 95% interval for prevalence of (0.000, 0.160), and $\text{normal}_+(0,0.3)$ gives (0.001, 0.021). Hyperpriors that are too wide inflate uncertainty; too narrow, they pool everything and deflate it ([[Building Up to a Hierarchical Model - Coronavirus Testing]]).

**A gain in total, not for every unit.** [[Hierarchical Models]] says partial pooling "optimally balances bias and variance". Efron's guarantee covers total squared error only: in his simulation the outlying mean has error 2.04 under James-Stein against 1.08 under maximum likelihood, while the total falls from 10.12 to 8.13 ([[Stein's Paradox and Risk Dominance#^total-vs-individual]]).

**Sharper or more cautious.** Against separate analyses with classical corrections the model gives narrower intervals ([[Multiple Comparisons - Bayesian Perspective]]). Against complete pooling it does the reverse: the predictive interval for the next site is about three times as wide for profit ([[Meager 2019 - Bayesian Hierarchical Analysis of Microcredit - Overview]]). The baselines differ, so both can hold.

**Parameterisation.** With sparse data the posterior is a funnel ([[Betancourt 2015 - Hierarchical Geometry and the Funnel]]), and [[Hierarchical Models]] recommends the non-centred parameterisation. Betancourt and Girolami qualify this: it wins when the data are weak, and the centred form can be better when they are strong ([[Betancourt 2015 - Gibbs, Random-Walk Metropolis and Reparameterisation#^ex-cp-ncp-data-strength]]).

## In practice

- **Combining experiments.** The minimal model for a set of geo experiments or lift studies takes each test's estimate and standard error as data, with $\tau$ the variation of true lift across experiments ([[Roever 2020 - Normal-Normal Hierarchical Model and Likelihood]]). The Meager notes add, as the vault's extension and not the paper's claim: use the predictive distribution for the next site, not the interval for the average, as the prior for the next geo's channel effect, and beware a set that holds only the tests that "worked" ([[Meager 2019 - Conclusion, Limitations and Marketing Analogues]]).
- **Few experiments.** Judge the prior on $\tau$ by the spread of true effects it implies: is that a ratio you would believe ([[Roever 2020 - Priors for the Effect and Heterogeneity#^ex-tau-prior-marketing]])?
- **Media mix models.** With a couple of years of weekly national data the Bayesian model may be biased and prior-driven, and the proposed remedy is pooling across brands in a category or across geos ([[Jin 2017 MMM - Conclusions, Limitations and Extensions]]). Brands act independently, so a category dataset has more independent variability, and its posterior can be the prior for a brand outside the model ([[Chan Perry 2017 - Opportunities (Better Data, Bayesian, Category, Geo, Controls, Graphs)#^def-cp-category-model]]).

## Open questions

- How many groups are enough to learn the between-group scale from the data? Thirteen studies tolerate a weak hyperprior and three do not ([[Building Up to a Hierarchical Model - Coronavirus Testing#^ex-two-way-hyperprior-sweep]]); the sources give no general rule.
- Which units belong in the pool? Efron calls "Which others?" the central design question ([[Empirical Bayes Interpretation of Shrinkage#^learning-from-others]]), and Meager leaves the policymaker to judge whether a new context is exchangeable ([[Meager 2019 - Hierarchical Model Specifications#^def-exchangeability]]).

## Sources

- [[BDA3 - Overview]] — the definition and hyperprior advice.
- [[Empirical Bayes - Overview]] — shrinkage as an estimated prior.
- [[Multiple Comparisons - Bayesian Perspective]] — partial pooling as the multiple-comparisons correction.
- [[Meager 2019 - Bayesian Hierarchical Analysis of Microcredit - Overview]] — pooling factors and prediction for a new site.
- [[Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta - Overview]] — shrinkage formulas and heterogeneity priors for few studies.
- [[Betancourt 2015 - HMC for Hierarchical Models - Overview]] — funnel geometry and parameterisation.
- [[Bayesian Workflow Book - Overview]] — hyperprior sensitivity with few studies.
- [[Bayesian Media Mix Modeling - Overview]] — why a single-brand media mix model needs pooled priors.
- [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]] — category and geo media mix models.
