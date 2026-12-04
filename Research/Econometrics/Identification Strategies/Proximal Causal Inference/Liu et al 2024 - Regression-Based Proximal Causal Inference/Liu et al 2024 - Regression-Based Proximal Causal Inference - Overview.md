---
title: "Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/overview
  - doc/paper
source: "[[raw/2402.00335 Liu et al 2024 - Regression-Based Proximal Causal Inference.md]]"
source_location: "Whole paper, arXiv:2402.00335v3: main text pp. 1-9 (Secs. 1-4) read in full; Appendix read in part (see raw record)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Liu et al 2024 - Regression-Based Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]"
  - "[[Generalized Linear Models]]"
used_by: []
aliases:
  - "Regression-Based Proximal Causal Inference"
  - Liu et al 2024
  - proximal two-stage GLM
---

# Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview

> [!summary]
> Liu, Park, Li and Tchetgen Tchetgen extend proximal two-stage least squares (P2SLS) from continuous outcomes to count, binary and polytomous outcomes and proxies, using two **generalized linear models** fitted with standard software. A first-stage GLM of the outcome-inducing proxy $W$ on treatment $A$ and the treatment-inducing proxy $Z$ (plus $Y$ when the outcome is categorical) yields a **proximal control variable**, the fitted linear predictor, which under the paper's models is a linear function of a conditional mean of the unmeasured confounder $U$. A second-stage GLM of $Y$ on $A$ and that variable (plus $W$ when $W$ is categorical) gives the effect of $A$ on the scale of its link: a mean difference, a log rate ratio or a log odds ratio, all conditional on $U$. The price is parametric structure: no treatment-by-$U$ interaction on the link scale, and a location-shift assumption on the distribution of $U$. Re-analysing right heart catheterization with a binary 30-day survival outcome gives a log odds ratio of $-0.40$ (95% CI $-0.56$ to $-0.26$) against $-0.36$ from standard logistic regression.

## Overview

**Research question.** Proximal causal inference (PCI) can remove bias from unmeasured confounding using a treatment-inducing proxy $Z$ (a negative control exposure) and an outcome-inducing proxy $W$ (a negative control outcome). The general theory identifies effects through a confounding bridge that solves an integral equation, which is typically ill-posed and hard to implement. The one easy estimator, P2SLS, needs continuous outcomes and linear models. Can PCI be carried out with off-the-shelf regression for the outcome types common in applied work, especially counts and binary outcomes?

**Answer.** Yes, by choosing structural GLMs for $Y$ and $W$ given $(A,Z,U)$ and an assumption on $U\mid A,Z$ that together make the observable regressions line up. For identity and log links, conditioning on $(A,Z)$ commutes with the link up to constants (collapsibility), and a location-shift model for $U$ turns the shift into a moment-generating-function constant. For logit links, which are not collapsible, the paper uses an odds-ratio parametrization of $(Y,W)$ given $(A,Z,U)$ and conditions each variable on a reference level of the other.

**Contributions.**

1. A unified two-stage GLM procedure for every combination of continuous, count, binary and polytomous $Y$ and $W$ with canonical links (Results 1-4, and the table of procedures in Appendix A.1).
2. Identification proofs built on link-function properties, moment generating functions and odds-ratio factorisations (Appendix A.2-A.7).
3. Asymptotic normality via stacked M-estimation with closed-form sandwich variance, and bootstrap inference (Appendix A.9).
4. The R package `pci2s` and SAS code (Appendix A.10).
5. A binary-outcome simulation and a re-analysis of the SUPPORT right heart catheterization data.

## Main Content

### Headline numbers

| Setting | Proximal | Comparison |
|---|---|---|
| Simulation, binary $(Y,W)$, true log OR $\beta_a=1.2$, two-stage bias | $-0.07$ ($N=250$) to $0.02$ ($N=1500$) | naive regression ignoring $U$: bias about $-0.55$ to $-0.7$ (read from box plots) |
| Simulation, coverage of 95% percentile-bootstrap CI | 0.97, 0.95, 0.95, 0.94 for $N=250,500,1000,1500$ | — |
| RHC, binary 30-day survival, log odds ratio | $-0.40$ (95% CI $-0.56$, $-0.26$) | standard logistic regression $-0.36$ ($-0.51$, $-0.21$) |
| RHC, survival days up to 30, P2SLS (reviewed) | $-1.80$ days ($-2.64$, $-0.96$) | OLS $-1.25$ ($-1.80$, $-0.70$) |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Sec. 1 (pp. 1-2) | negative controls, PCI, limits of P2SLS, plan | this overview |
| Sec. 2.1-2.2 (pp. 2-5); App. A.2 | notation, Figure 1 DAGs, proxy conditions (1)-(3), linear models (4)-(5), Result 1, P2SLS steps, exclusion failure (10)-(11), proximal control variable | [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]] |
| Sec. 2.3 (pp. 5-6); App. A.3 | log-linear models (12)-(14), location shift, Result 2, MGF proof, overdispersion | [[Liu et al 2024 - Proximal Two-Stage Poisson Regression]] |
| Secs. 2.4-2.5 (pp. 6-7); App. A.4 | non-collapsibility, odds-ratio factorisation, logistic models (16)-(18), $\beta_w=\alpha_y$, Results 3-4, polytomous (20)-(23) | [[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]] |
| App. A.1, A.9, A.10 | table of procedures for all link pairs, covariates, M-estimation and sandwich variance, `pci2s`, SAS | [[Liu et al 2024 - Link Combinations, Inference and Software]] |
| Sec. 3 (pp. 8-9); App. A.8 | simulation design and Table 3; RHC binary analysis and Table 1 | [[Liu et al 2024 - Simulation and RHC Application]] |
| Sec. 4 (p. 9) | discussion and limitations | [[Liu et al 2024 - Simulation and RHC Application]] |

### Assumptions to keep in view

- The proxy conditions of PCI: $Z\perp\!\!\!\perp Y\mid A,X,U$ and $W\perp\!\!\!\perp(A,Z)\mid X,U$, with $W$ and $Z$ both relevant for $U$.
- Correct GLMs for $Y$ and $W$ given $(A,Z,U)$, linear in a scalar $U$ (or in a vector $U$ under rank conditions), with no treatment-by-$U$ interaction on the link scale.
- For log and logit links, a location-shift model for $U$ given $(A,Z)$ (in the baseline stratum $Y=0,W=0$ for logit links): the spread of the confounder around its conditional mean does not depend on treatment or proxy.
- The estimated effect is conditional on $U$ (and on $W$ for logit links), not a marginal average treatment effect. For logit links the conditional and marginal odds ratios differ.

### Relevance to marketing measurement

- **Binary and count KPIs.** Conversion, churn and click outcomes are binary; orders, store visits and installs are counts. Linear P2SLS on such outcomes gives an effect on the wrong scale and can predict impossible values. This paper's recipes give proximal estimates of a log odds ratio or a log rate ratio with logistic or Poisson regressions that analysts already run.
- **User-level ad effects with unmeasured intent.** Observational ad-lift studies are confounded by purchase intent and activity, which targeting picks up ([[Activity Bias in Advertising]]). Pre-campaign behaviour that reflects intent but cannot itself cause conversion is a candidate $Z$; behaviour driven by intent that the ad cannot change (for example engagement with unrelated content) is a candidate $W$. The proxy conditions are strong and must be argued for each pair; when the ad can move $W$, the estimate is biased, as the exclusion-failure algebra shows.
- **Geo and market-level counts.** Market-level orders or visits with an unmeasured local demand factor fit the proximal Poisson recipe, with unaffected-category sales as $W$ and lagged demand indicators as $Z$. The synthetic-control version of the same idea is [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]].
- **MMM.** In a regression MMM, unobserved demand confounds spend and sales ([[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]]). A two-stage proximal regression is a way to add a demand control built from proxies, provided the proxies satisfy the exclusion conditions; it is not a fix for media variables that drive the proxies.
- **Inference practice.** Second-stage standard errors that ignore the first stage are wrong; use the stacked sandwich in `pci2s` or bootstrap both stages together.

## Examples

Worked examples are in each note: the bias calculation in [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]], a store-visits Poisson case in [[Liu et al 2024 - Proximal Two-Stage Poisson Regression]], a conversion case in [[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]], a mixed-type lookup in [[Liu et al 2024 - Link Combinations, Inference and Software]], and the odds-ratio arithmetic for RHC in [[Liu et al 2024 - Simulation and RHC Application]].

## Connections

- The framework and the linear estimator this paper generalises: [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]], [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]].
- The general bridge function that the regression identities instantiate parametrically: [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]].
- Two-stage estimation with excluded variables: [[Instrumental Variables]].
- GLM links and their properties: [[Generalized Linear Models]].
- Proximal inference for panel data: [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]].

## See Also

- [[Potential Outcomes Framework]] — the potential outcomes $Y_a$ used to define the conditional effects.
- [[Activity Bias in Advertising]] — the unmeasured-confounding problem that proxies target in ad measurement.
