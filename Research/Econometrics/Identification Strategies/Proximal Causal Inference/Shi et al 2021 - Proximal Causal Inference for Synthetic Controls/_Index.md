---
title: "Index: Shi et al 2021 - Proximal Causal Inference for Synthetic Controls"
tags:
  - type/index
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
parent: "[[Research/Econometrics/Identification Strategies/Proximal Causal Inference/_Index|Proximal Causal Inference]]"
date_updated: 2026-12-03
concept_count: 5
---

# Shi et al 2021 - Proximal Causal Inference for Synthetic Controls

> [!abstract] Routing Summary
> This folder captures Shi, Li, Miao, Hu & Tchetgen Tchetgen (arXiv 2108.13935, v4 2023), *Theory for identification and Inference with Synthetic Controls: A Proximal Causal Inference Framework*. It reads synthetic control as proximal causal inference: latent common factors are the unmeasured confounder, donor outcomes are noisy proxies, and control units left out of the donor pool identify the SC weights through a conditional moment condition. It covers the interactive fixed effects set-up and why least-squares SC weights are inconsistent, the proxy assumption and GMM weights, the post-treatment gap as a time series with stacked-GMM inference, the nonparametric bridge for nonlinear outcomes, and the simulations and German reunification application. It builds on the definitions in [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]. It contains 6 notes plus this index.
> - Need the paper on one page, headline numbers or the geo-test reading? → [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]]
> - Need the factor model, Assumption 3, Theorem 1, or why constrained OLS weights are inconsistent? → [[Shi et al 2021 - Interactive Fixed Effects and SC Identification]]
> - Need Assumption 4, which units can be proxies, Theorem 2 or the GMM weight estimator? → [[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]]
> - Need CATT estimation, the stacked GMM (16), Theorem 3, HC/HAC errors or the `gmm` code? → [[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]]
> - Need binary or count outcomes, the SC confounding bridge or Theorems 4-5? → [[Shi et al 2021 - Nonparametric Confounding Bridge for SC]]
> - Need Table 1 coverage, the simulation design or the German reunification estimates? → [[Shi et al 2021 - Simulations and German Reunification]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Factor model and SC identification | [[Shi et al 2021 - Interactive Fixed Effects and SC Identification]] | theorem | [[Synthetic Control]], [[Synthetic Control Bias Theory]], [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]] | $\mu_0=\sum_{\mathcal D}\alpha_i\mu_i\Rightarrow\tau_t=E[Y_t-\sum_{\mathcal D}\alpha_iW_{it}]$ |
| Proxies and GMM weights | [[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]] | method | factor-model note, [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]], [[Instrumental Variables]] | $E[Y_t-\sum_{\mathcal D}\alpha_iW_{it}\mid Z_t]=0$, $t\le T_0$ |
| Effect estimation and inference | [[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]] | method | proxies note | $\sqrt T(\hat\theta-\theta)\to N(0,\Sigma_0S\Sigma_0^\top)$ |
| Nonparametric bridge | [[Shi et al 2021 - Nonparametric Confounding Bridge for SC]] | theorem | factor-model and proxies notes, bridge note of Tchetgen Tchetgen 2020 | $\tau_t=E[Y_t-h(W_{\mathcal D})]$, $E[Y_t-h(W_{\mathcal D})\mid Z_t]=0$ |
| Simulations and application | [[Shi et al 2021 - Simulations and German Reunification]] | application | inference and bridge notes | coverage PI 93.3-98.8% vs OLS 33.6-88.5%; reunification -1200 USD |

## Notes

- [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]] — CONTAINS: research question, contributions, headline-numbers table, section-to-note map, Sec. 6 discussion (negative controls, multiple treated units, limitations), relevance to marketing measurement (geo tests, excluded markets as proxies, unconstrained weights, HAC inference, counts, MMM).
- [[Shi et al 2021 - Interactive Fixed Effects and SC Identification]] — CONTAINS: set-up and target $\tau_t$, Assumption 1, Def. interactive fixed effects model (1)-(2), Eqs. (3)-(5), Remark 1, Def. existence of SC (6), Theorem 1 (7), Remark 2 on constraints and non-uniqueness, Eqs. (8)-(9), inconsistency of constrained OLS, related remedies, one-factor attenuation example.
- [[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]] — CONTAINS: Def. supplemental proxy (Assumption 4), sources of proxies including the tobacco-study example, Eqs. (10)-(12), Theorem 2, link to the bridge equation, Def. GMM estimator (13)-(14), Remark 3, Example 1 ($U_{PI}$ vs $U_{OLS}$), geo example.
- [[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]] — CONTAINS: asymptotic regime, contrast $e_t=\tau_t+r_t$, Assumption 5, Remark 4, time-series estimation options, CATT (15), Def. stacked GMM (16), Theorem 3, HC/HAC, `gmm` code and 2SLS equivalence, Remark 5 joint estimation, conformal pointer, worked CATT example.
- [[Shi et al 2021 - Nonparametric Confounding Bridge for SC]] — CONTAINS: Assumption 2', Def. SC confounding bridge (17), Examples 2-3 (linear, count), Theorems 4-5 (18), uniqueness and completeness, series estimator without uniqueness, parametric bridge identification, Poisson bridge example.
- [[Shi et al 2021 - Simulations and German Reunification]] — CONTAINS: DGP (19), comparators, Figure 2 findings, Table 1 in full with the text-table discrepancy, supplementary simulations (AR(1), time-varying effect, Poisson, conformal), German reunification data, proxy allocation, covariates, effect and placebo table, limitations, HC vs HAC example.

## Sources
- [[raw/2108.13935 Shi et al 2021 - Proximal Causal Inference for Synthetic Controls.md]] — arXiv:2108.13935v4 (18 Feb 2023), 37 PDF pages, main text and references read in full; the Supplementary Material (Sections A-I) is not in the v4 PDF and was not read. Sole source.

## See Also
- [[Synthetic Control]] — the classical method this paper reinterprets.
- [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]] — conformal inference, adapted here for short post-periods.
- [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]] — the same factor model used to design experiments.
- [[Time-Based Regression Estimator for Geo Experiments]] — a geo-test estimator that fits the treated series on control series and so faces the same errors-in-variables issue.
