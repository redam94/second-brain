---
title: "Wang et al 2026 - OVB in DiD - Overview"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/causal-sensitivity
  - type/overview
  - doc/paper
source: "[[raw/2609.19386 Wang et al 2026 - OVB in DiD.md]]"
source_location: "Whole paper, arXiv:2609.19386v1, main text pp. 1-34 (Secs. 1-7); appendices not viewed"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Wang et al 2026 - OVB in DiD"
doc_type: paper
status: ingested
depends_on:
  - "[[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]]"
  - "[[Omitted Variables Bias]]"
  - "[[Baker et al 2025 - Covariates and Conditional Parallel Trends]]"
used_by:
  - "[[Wang et al 2026 - Long and Short DiD Estimands]]"
aliases:
  - "Omitted Variable Bias in Difference-in-Differences Designs"
  - Wang Sant'Anna Chernozhukov Cinelli 2026
  - OVB sensitivity analysis for DiD
  - DiD omitted variable bias
---

# Wang et al 2026 - OVB in DiD - Overview

> [!summary]
> Wang, Sant'Anna, Chernozhukov and Cinelli turn "parallel trends might fail" into a question about an **omitted confounder** $U$ that drives both who gets treated and how untreated outcomes evolve. The gap between the DiD estimand that adjusts for $(X,U)$ and the one that adjusts for $X$ alone equals minus the error made when the controls' trend is extrapolated to the treated, and it factors exactly into **alignment** $\times$ **trend strength** $\times$ **selection strength** $\times$ an estimable **scale**. Alignment and trend strength are bounded by one, so the bias is governed mainly by selection strength, which can be read as a rise in the treated group's average treatment odds or as extra chi-squared imbalance between treated and controls. The paper adds robustness values (RV, XRV), bounds that benchmark $U$ against observed covariates or against a pre-trend, and double machine learning (DML) inference. In a minimum-wage study the conditional estimate $-3.66\%$ survives confounders as strong as the observed covariates at moderate alignment, but not an adversarial confounder as strong as region.

## Overview

**Research question.** Parallel trends cannot be tested, pre-trend and balance checks do not settle it, and the standard sensitivity tool (Rambachan-Roth extrapolation of pre-trends) says how big a violation would matter but not **why** it would arise, and it is unavailable in a two-period design with no pre-period. If the violation comes from unobserved confounding, how strong must the confounder be, in treatment selection and in untreated trends, to overturn a DiD conclusion, and is such a confounder plausible?

**Answer in five parts.**

1. **Bias as extrapolation error.** With long estimand $\theta$ (adjusting for $X,U$) and short estimand $\theta_s$ (adjusting for $X$), $\theta-\theta_s=-(\theta_0-\theta_{0s})$: the bias is how wrong the $X$-only prediction of the treated group's untreated trend is ([[Wang et al 2026 - Long and Short DiD Estimands]]).
2. **An exact OVB formula for the ATT.** Theorem 1 writes the bias as $-\rho_0\,C_{0\Delta Y}\,C_{0D}\,S_0$, with all non-identified pieces defined **among the untreated** ([[Wang et al 2026 - OVB Formula for the ATT]]).
3. **Selection strength in interpretable units.** $C^2_{0D}$ equals the relative increase in the treated group's average treatment odds when $U$ is added, or the extra chi-squared divergence $U$ adds; a Tan-type odds bound $\Lambda$ caps it at $(\Lambda-1)^2/\Lambda$ ([[Wang et al 2026 - Selection Strength via Treatment Odds and Imbalance]]).
4. **Bounds from things one can see.** Confounding no stronger than an observed covariate, or post-treatment bias related to a pre-trend, gives explicit bounds ([[Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends]]).
5. **Inference and reporting.** Neyman-orthogonal scores with cross-fitting estimate $\theta_s$, the scale and the bounds; RV and XRV summarize robustness in one number each ([[Wang et al 2026 - DML Inference and Robustness Values for DiD]]).

## Main Content

### Headline numbers (minimum wage and teen employment, Secs. 2 and 6)

| Quantity | Value |
|---|---|
| Sample | 584 treated counties (states raising the minimum wage in 2007), 1,377 never-raising control counties |
| Unconditional ATT for 2007 | $-2.77\%$; 2006 pre-trend $-3.9\%$, significant |
| Conditional ATT for 2007 (random forests + DML) | $-0.0366$, s.e. 0.0105, 95% CI $[-0.0572,-0.0160]$; 2006 pre-trend $-3.8\%$ |
| Decomposition of the covariate adjustment | $0.0089 = 0.194\times0.117\times2.548\times0.154$ (alignment, trend, selection, scale) |
| Robustness value $RV_{\theta^*=0,\alpha=0.05}$ | 4.38% |
| Extreme robustness value $XRV_{\theta^*=0,\alpha=0.05}$ | 0.20% |
| Upper CI bound, confounder like region, $\lvert\rho_0\rvert=0.3$ / $=1$ | $-0.0041$ / $0.032$ |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Sec. 1 (pp. 1-6) | motivation, contributions, related work, notation | this overview |
| Sec. 3.1-3.2 start (pp. 11-14) | setup, Eq. (3), long and short estimands (4)-(6), Lemma 1 | [[Wang et al 2026 - Long and Short DiD Estimands]] |
| Sec. 3.2 (pp. 14-16) | Theorem 1, the four factors, the scale | [[Wang et al 2026 - OVB Formula for the ATT]] |
| Sec. 3.3-3.4 (pp. 16-20) | Lemma 2, Corollaries 1-2, Propositions 1-2, comparison of parameterizations | [[Wang et al 2026 - Selection Strength via Treatment Odds and Imbalance]] |
| Sec. 4 (pp. 21-24) | benchmarking against covariates and against a pre-period | [[Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends]] |
| Sec. 5 (pp. 25-29) | DML scores (9)-(11), Algorithm 1, Lemma 3, Theorem 2, RV and XRV | [[Wang et al 2026 - DML Inference and Robustness Values for DiD]] |
| Secs. 2, 6, 7 (pp. 7-10, 29-34) | minimum-wage example, Table 1, Figure 2, conclusion | [[Wang et al 2026 - Minimum Wage Sensitivity Application]] |

### Place in the literature (as the paper describes it)

- **Rambachan and Roth (2023)** bound the size of a parallel-trends violation using pre-trends; this paper explains how such violations arise and lets one benchmark them with covariates as well, and its pre-trend benchmark nests magnitude extrapolation.
- **Chernozhukov et al. (2026)** give a general OVB formula for linear functionals of the conditional expectation function, including the ATT; **Bach et al. (2025)** apply it to DiD with an unconditional parameterization. Here every sensitivity parameter is conditional on the untreated units only, so the analyst judges local, more interpretable quantities.
- **Huang and Pimentel (2025)** give a variance-based sensitivity analysis for weighting estimators. The differences: a selection parameter that does not break down when $X$ hardly predicts treatment (including the plain $2\times2$ with no covariates), a separate trend parameter, tighter bounds and DML inference.
- **Cinelli and Hazlett (2020, 2025)**: the partial-$R^2$ parameterization, robustness values, contour plots and benchmarking against covariates all carry over from the regression setting ([[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]]).

The authors list as future work staggered adoption (apply the analysis period by period and aggregate), benchmarking against a whole sequence of pre-trends, and continuous or multi-valued treatments.

## Relevance to marketing measurement

- **Non-random geo tests and launches.** When test markets are picked by the business (big, urban, high-growth), a DiD against holdout markets is only as good as conditional parallel trends. The paper's report gives the number a stakeholder needs: how strongly would an unmeasured market trait have to predict being picked, and predict untreated sales trends, to erase the lift? The XRV answers it even with no assumption on the trend side.
- **Observational ad-lift.** Exposed versus unexposed users or stores differ in their odds of exposure; $C^2_{0D}$ read as "how much would an omitted trait raise the exposed group's average odds of exposure" is a natural language for media planners, and the chi-squared imbalance reading links it to the balance tables analysts already produce.
- **Benchmarking with what is in the model.** If region, store size or baseline sales are the strongest observed drivers of selection, the covariate benchmark shows whether a confounder "as strong as region" would overturn the result, which is more persuasive than an arbitrary sensitivity grid.
- **Two-period tests.** Many campaign evaluations have one pre and one post period. Pre-trend extrapolation is then impossible, while this OVB analysis still works.
- **Calibrating an MMM.** A lift used as a prior in a Bayesian MMM ([[Q - Using Experiment Results as Priors in a Bayesian MMM]]) can carry its robustness value, so that a fragile quasi-experimental lift gets a wider prior than a randomized one.

## Connections

- [[Cinelli Hazlett 2020 - Partial R2 Parameterization and Bias Formulas]], [[Cinelli Hazlett 2020 - Robustness Value and Extreme Scenarios]], [[Cinelli Hazlett 2020 - Bounding Confounder Strength with Observed Covariates]] — the regression versions of each tool.
- [[Honest DiD - Sensitivity to Parallel Trends Violations]], [[Pre-Trend Testing and Its Pitfalls]] — the pre-trend route to sensitivity.
- [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]] — the guide's step 6 (sensitivity analysis) and its conditional-parallel-trends estimators; [[Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs]] for the Rambachan-Roth application.
- [[Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview]] — continuous doses, listed here as future work.
- [[Rosenman 2020 - Sensitivity Analysis and Implied Gamma]] — another odds-ratio style sensitivity model.

## See Also

- [[Doubly-Robust Estimands for ATT(g,t)]] — the doubly robust DiD form that the paper's score for $\theta_s$ shares.
- [[Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview]] — a design-side response to fragile parallel trends.
