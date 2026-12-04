---
title: "Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/overview
  - doc/paper
source: "[[raw/2009.10982 Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning.md]]"
source_location: "Whole paper, arXiv:2009.10982v1, pp. 1-26 (Secs. 1-7, references, Appendix)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Potential Outcomes Framework]]"
  - "[[DAGs and Causal Identification]]"
used_by:
  - "[[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]"
  - "[[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]]"
  - "[[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]]"
  - "[[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]]"
  - "[[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]]"
  - "[[Hung Chen 2026 - Proximal Surrogate Index - Overview]]"
aliases:
  - "An Introduction to Proximal Causal Learning"
  - Tchetgen Tchetgen et al 2020
  - proximal causal learning
  - proximal causal inference
---

# Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview

> [!summary]
> Tchetgen Tchetgen, Ying, Cui, Shi and Miao argue that measured covariates are at best proxies of the true confounding mechanism, so "no unmeasured confounders" given covariates is rarely credible. **Proximal causal learning** replaces that assumption with a different one: the analyst can sort covariates into common causes $X$, **treatment-inducing confounding proxies** $Z$ and **outcome-inducing confounding proxies** $W$. If $W$ and $Z$ are rich enough relative to the unmeasured confounder $U$ (completeness), the mean potential outcome is identified by the **proximal g-formula** $\beta(a)=\sum_{w,x}h(a,x,w)f(w,x)$, where the **outcome confounding bridge** $h$ solves $E(Y\mid a,z,x)=\sum_w h(a,x,w)f(w\mid a,x,z)$. The paper extends this to time-varying treatments, gives proximal g-computation, proximal two-stage least squares (runnable with standard IV software) and a recursive least squares algorithm, and finds right heart catheterization more harmful (-1.80 vs -1.25 days of 30-day survival) and methotrexate more protective than standard adjustment suggests.

## Overview

**Research question.** Causal inference from observational data rests on exchangeability: within strata of measured covariates $L$, treatment is as good as random. The assumption hinges on measuring every source of confounding, which is rarely realistic. A CD4 count is an error-prone snapshot of immune status, not immune status itself; a Mini-Mental State Examination score is an imperfect proxy of cognitive impairment. Adjusting for such proxies leaves residual confounding. Can one learn causal effects when covariates are only proxies of the confounders?

**Answer.** Yes, under assumptions the authors consider easier to reason about than exchangeability. The analyst must correctly classify covariates into three buckets: (a) common causes of treatment and outcome; (b) proxies related to the outcome only through the unmeasured confounder; (c) proxies related to the treatment only through the unmeasured confounder. Exchangeability given the measured covariates is not required. The paper calls learning about causal effects from such proxies "a challenging inverse problem", because the bridge function is defined by an integral equation (a Fredholm equation of the first kind).

**Contributions.**

1. A formal potential outcome framework for proximal causal learning, with the proxy classification, the conditional independence conditions (10)-(11) and their relation to the negative control literature (Sec. 3).
2. The proximal g-formula and the outcome confounding bridge function for a point treatment, summarising Miao, Geng and Tchetgen Tchetgen (2018), with intuition and closed forms for binary proxies (Sec. 3).
3. New identification results for time-varying treatments with time-varying proxies (Result 1, Sec. 4; general-$J$ proof in the Appendix).
4. Proximal g-computation for estimation; its linear special case, proximal two-stage least squares (P2SLS); and a proximal recursive least squares algorithm for longitudinal data that stays consistent when the proxy regressions are misspecified (Sec. 5, Appendix).
5. Two data applications (Sec. 6).

## Main Content

### Headline numbers

| Setting | Proximal estimate | Standard estimate |
|---|---|---|
| Right heart catheterization (RHC), SUPPORT ICU data, effect on days of survival up to 30 days | P2SLS $\hat\beta_a=-1.80$ (SE 0.43) | OLS $\hat\beta_a=-1.25$ (SE 0.28) |
| RHC, bridge coefficient on the outcome-inducing proxy serum pH | $\hat\eta_w=-16.92$ (SE 8.8): moderate evidence of unmeasured confounding | |
| Methotrexate (MTX) at baseline and month 6, effect on tender joints at month 12 | proximal recursive least squares $-0.37$ (-0.67, -0.13) | IPW least squares under sequential randomization $-0.23$ (-0.43, -0.02) |
| MTX, bridge coefficients on tender joint counts | $(\hat\eta_{w,0},\hat\eta_{w,1})=(0.785, 0.524)$, intervals (0.50, 1.1) and (0.33, 0.71): strong evidence of confounding bias | |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Sec. 1 (pp. 2-4) | motivation, three proxy buckets, HIV examples, linear structural model (1)-(2), proximal control variable | [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]] |
| Sec. 2 (pp. 4-6) | consistency (3), exchangeability (4), positivity (5), g-formula (6), Figure 1 | [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]] |
| Sec. 3 first part (pp. 6-8), Remarks 1-3, Appendix Table A.1 | Figure 2, assumptions (7)-(11), negative control connection, valid and invalid proxy graphs | [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]] |
| Sec. 3 second part (pp. 8-10), Remark 4 | bridge equation (12), completeness (13)-(16), proximal g-formula (15), binary closed form (17), reduction to the g-formula | [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]] |
| Sec. 4 (pp. 10-12), Appendix pp. 21-22 | longitudinal assumptions (18)-(24), Figure 3, Result 1 and its general-$J$ proof | [[Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments]] |
| Sec. 5 (pp. 12-16), Appendix pp. 22-24 | proximal g-computation, P2SLS (26)-(27), Remark 5, parametric longitudinal g-computation, proximal recursive least squares (28)-(31), binary-outcome closed forms, robustness argument (32)-(33) | [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]] |
| Sec. 6 (pp. 16-18), Appendix Tables A.2-A.3 | RHC point-treatment application; methotrexate time-varying application | [[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]] |
| Sec. 7 (pp. 18-19) | discussion and future work | this overview |

### Discussion and future work (Sec. 7)

The framework accepts that measured covariates generally fail to capture all confounding mechanisms and are at most proxy measurements of the underlying factors. It is closely related to negative control methods for detecting, and sometimes estimating, effects of point treatments (Lipsitch, Tchetgen Tchetgen and Cohen 2010; Miao and Tchetgen Tchetgen 2017; Miao, Shi and Tchetgen Tchetgen 2018; Shi et al. 2020). The proximal g-computation algorithm, P2SLS and recursive least squares all rely on a correctly specified **outcome** confounding bridge. The authors announce two developments for future papers: inverse-probability-weighting-type estimators built on a **treatment** confounding bridge function, so that there are two separate estimators of the average treatment effect resting on different models; and **doubly robust** estimators that remain unbiased in large samples if at least one of the two bridge models is correct (compare [[Q - The Common Structure of Doubly-Robust Estimators]]). [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] extends the outcome-bridge regression approach (P2SLS) to count and binary outcomes, and the review [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]] surveys later estimators.

### Relevance to marketing measurement

- **Unmeasured demand is the classic MMM confounder.** Ad spend is often set in response to expected demand (seasonal planning, budgets that follow sales, search spend that rises with brand interest), and the analyst rarely measures that demand directly ([[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]], [[Blake 2015 - SEM Mechanics and the Endogeneity of Click-Priced Spend]]). Proximal learning offers a route between "assume no unmeasured confounding" and "find a valid instrument": find two kinds of proxies of latent demand.
- **What the buckets look like in media data.** An outcome-inducing proxy $W$ must track latent demand but not be moved by the media being evaluated: for example, sales of a category or product line the campaign cannot plausibly affect, or the outcome measured before the campaign. A treatment-inducing proxy $Z$ must track latent demand or the planning process but have no direct effect on sales: for example, a planning forecast or a lagged spend decision. Each choice is an untestable claim, exactly as the paper stresses for its clinical proxies.
- **Activity bias in ad-lift studies.** Exposed users differ from unexposed users in latent online activity ([[Activity Bias in Advertising]]). Pre-period activity measures are natural candidates for $W$ (a "negative control outcome" in the paper's Remark 3 sense), which the proximal approach uses to remove the bias instead of merely detecting it.
- **Practical entry point.** In the linear case the estimator is a two-stage least squares fit with $W$ as the endogenous regressor and $Z$ as its instrument, so any IV routine an analyst already uses for MMM endogeneity can run it (see [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]).
- **A test for confounding comes free.** The bridge coefficient on $W$ is zero when there is no confounding through $U$, so its estimate (as in the RHC application) is a diagnostic for unmeasured confounding in a media model.

## Examples

See [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]] for the linear structural model that shows why regressing on a fitted proxy removes the bias, and [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]] for the binary-proxy closed form.

## Connections

- Exchangeability, positivity and the g-formula that proximal learning generalises: [[Potential Outcomes Framework]], [[Conditional Independence Assumption]], [[Time-Varying Treatments and G-computation]].
- Instrumental variables, which P2SLS borrows its computation from but whose exclusion restriction it does not need: [[Instrumental Variables]].
- Sensitivity analysis is the other response to unmeasured confounding: it bounds the bias instead of removing it with proxies ([[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]], [[Omitted Variables Bias]]).
- Later papers in this folder: [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]] (synthetic controls read as proximal inference), [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] (regression-based proximal estimators), [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]] (tutorial review).

## See Also

- [[Dillon et al - Unobserved Confounding and Quasi-Experimental Remedies]] — the vault's other treatment of unobserved confounding and quasi-experimental fixes.
- [[Differences-in-Differences]] — the paper cites Sofer et al. (2016), who show negative outcome control generalises difference-in-differences.
