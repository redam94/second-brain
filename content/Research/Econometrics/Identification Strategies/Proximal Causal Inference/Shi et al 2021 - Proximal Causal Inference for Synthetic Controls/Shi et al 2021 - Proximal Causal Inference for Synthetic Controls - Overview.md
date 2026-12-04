---
title: "Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - type/overview
  - doc/paper
source: "[[raw/2108.13935 Shi et al 2021 - Proximal Causal Inference for Synthetic Controls.md]]"
source_location: "Whole paper, arXiv:2108.13935v4, pp. 1-37 (Secs. 1-6, references)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Shi et al 2021 - Proximal Causal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Synthetic Control]]"
  - "[[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]"
used_by:
  - "[[Shi et al 2021 - Interactive Fixed Effects and SC Identification]]"
aliases:
  - "Theory for identification and Inference with Synthetic Controls: A Proximal Causal Inference Framework"
  - Shi et al 2021
  - proximal synthetic control
---

# Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview

> [!summary]
> Shi, Li, Miao, Hu and Tchetgen Tchetgen read synthetic control (SC) as proximal causal inference. Under an interactive fixed effects model the latent common factors are the unmeasured confounder, the donor units' outcomes are noisy proxies of them, and that noise is why least-squares SC weights are inconsistent when the pre-treatment fit is imperfect. Control units **left out** of the donor pool (including units excluded for spillovers) and contemporaneous covariates can serve as a second set of proxies, which identify the weights through $E[Y_t-\sum_{i\in\mathcal D}\alpha_iW_{it}\mid Z_t]=0$. The weights are estimated by GMM without non-negativity or sum-to-one constraints, the post-treatment gap is analysed as a time series with a deterministic trend, and a stacked GMM gives asymptotically normal inference with HC or HAC errors. A nonparametric bridge version covers binary and count outcomes. In simulations PI keeps near-95% coverage where OLS-based SC falls to as low as 33.6%; for the 1990 German reunification it estimates -1200 USD of per-capita GDP (95% CI -2021 to -380, HC).

## Overview

**Research question.** SC builds a weighted average of control units to match a single treated unit, with weights typically estimated by regressing pre-treatment outcomes (and covariates) of the treated unit on those of the controls. Abadie, Diamond and Hainmueller (2010) justify the estimator when the fit to observed data is near perfect and advise against it otherwise. A second line of work (Ferman and Pinto 2019; Amjad et al. 2018; Powell 2018; Ferman 2021) asks only that the latent factor loadings be matched, and shows that least-squares weights are then inconsistent: the controls' pre-treatment trajectories measure the factors with error, an errors-in-variables problem. Existing fixes (lagged outcomes as instruments; singular value thresholding) need errors independent across units and over time. How can the SC weights and the effect on the treated be identified and estimated, with valid inference, when the pre-treatment fit is imperfect and errors are serially correlated?

**Answer.** Treat the problem as proximal causal inference. Split the proxies of the latent factors into two sets: one set (the donors) defines the SC, the other set helps estimate it. The authors argue such extra proxies are often on hand, because SC studies routinely discard control units from the donor pool.

**Contributions.**

1. A proximal formalisation of SC: Theorem 1 (effect identified given weights that reproduce the treated unit's loadings, with no convex-hull constraint) and Theorem 2 (the conditional moment condition that identifies the weights from supplemental proxies).
2. A GMM estimator of the weights and, by stacking, of a constant effect on the treated (CATT), with asymptotic normality (Theorem 3), HC/HAC variance estimators, and an `R` `gmm` recipe; it reduces to 2SLS with serially independent homoskedastic errors.
3. The view of the post-treatment gap between treated unit and SC as a time series, which opens trend models, smoothing and ARMA-type pre-whitening for effect estimation, and allows stationary or nonstationary factors and serially correlated errors.
4. Nonparametric identification through a confounding bridge (Theorems 4-5), covering nonlinear models for binary and count outcomes.
5. Simulations (linear, AR(1) errors, time-varying effect, Poisson outcomes, conformal intervals) and a re-analysis of the 1990 German reunification.

## Main Content

### Headline numbers

| Setting | Proximal (PI) | Comparison |
|---|---|---|
| Simulations, coverage of 95% CIs, $N=2$ controls, no covariates, $T_0=T_1=200$ | 95.8% | unconstrained OLS 53.7% |
| Simulations, coverage, $N=2$, with covariate, $T_0=T_1=200$ | 95.1% (adjusted) | unconstrained OLS 33.6% |
| Simulations, coverage range across all 18 cells | 93.3% to 98.8% | unconstrained OLS 33.6% to 88.5% |
| German reunification, CATT on per-capita GDP (2002 USD) | -1200 USD; 95% CI (-2021, -380) HC, (-2369, -32) HAC | Abadie et al. (2015) about -1600 USD, no formal inference |
| Placebo reunification in 1975 | 125 USD; 95% CI (-289, 539) HC, (-282, 532) HAC | Abadie et al. (2015) method -243 USD |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Sec. 1 (pp. 3-6) | motivation, errors-in-variables critique, related remedies, contributions | this overview |
| Sec. 2 (pp. 6-11) | set-up, Assumptions 1-3, interactive fixed effects model (1)-(5), Figure 1, Theorem 1, Remarks 1-2, constrained OLS (8)-(9) and its inconsistency | [[Shi et al 2021 - Interactive Fixed Effects and SC Identification]] |
| Sec. 3 intro, 3.1 (pp. 12-16) | Assumption 4, sources of proxies, Theorem 2, GMM (13)-(14), Remark 3, Example 1 ($U_{PI}$ vs $U_{OLS}$) | [[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]] |
| Sec. 3.2 (pp. 16-21) | gap as time series, Assumption 5, Remark 4, CATT (15), stacked GMM (16), Theorem 3, HC/HAC, `gmm` code, Remark 5, conformal pointer | [[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]] |
| Sec. 3.3 (pp. 21-24) | Assumptions 2' and 3', Examples 2-3, Theorems 4-5, uniqueness, parametric bridge | [[Shi et al 2021 - Nonparametric Confounding Bridge for SC]] |
| Sec. 4 (pp. 24-29) | simulation design (19), Figure 2, Table 1, supplementary simulations | [[Shi et al 2021 - Simulations and German Reunification]] |
| Sec. 5 (pp. 29-31) | German reunification, Figure 3, effect and placebo | [[Shi et al 2021 - Simulations and German Reunification]] |
| Sec. 6 (pp. 31-33) | discussion, multiple treated units, limitations | this overview |

### Discussion (Sec. 6)

The framework is closely related to negative control methods for observational data (Lipsitch et al. 2010; Shi, Miao, Nelson and Tchetgen Tchetgen 2020; Shi, Miao and Tchetgen Tchetgen 2020). It complements traditional SC when the treated and donor units' characteristics do not match well, formalises estimation and inference for the effect on the treated via GMM, and complements instrumental-variable corrections for measurement error in panel data (Schennach 2016). **Multiple treated units** (Abadie and L'Hour 2021; Ben-Michael et al. 2021a): the simplest route is a separate proximal analysis per treated unit, with its own bridge and possibly its own donor pool, then a meta-analytic combination, either a common effect by inverse-variance weighting or heterogeneous unit effects pooled by a random-effects approach. **Two inference routes**: GMM with smoothing over many post-treatment periods, or conformal inference (Chernozhukov et al. 2021) per period or for $\gamma$ when the post-period is short. **Limitations**: the weights are not constrained to be non-negative and sum to one, because they reconstruct the treated unit's loading in the data-generating model rather than the observed data, and adding such restrictions may give irregular estimators (Andrews 1999); adjusting for covariates that the intervention may affect risks post-treatment bias; and formal donor selection is left for future work, noting that building the donor pool may implicitly use information on all units.

### Relevance to marketing measurement

- **Geo tests with one or a few treated markets.** A synthetic control market fitted on pre-period sales is the standard read-out for a single-market launch or a geo holdout, and time-based regression fits the treated series on control-market sales in the same way ([[Time-Based Regression Estimator for Geo Experiments]], [[SDID for Geo Experiments and Marketing Panels]]). Market-level sales are noisy measurements of the shared demand factors, so this paper's errors-in-variables argument applies directly: if the pre-period fit is not tight, least-squares weights are biased toward under-weighting the common factor, and the lift estimate absorbs part of any post-period demand swing.
- **Excluded markets are not wasted.** Geo designs routinely drop markets that neighbour the treated one (spillover through commuting or shared media), that ran their own promotion, or that matched poorly. The paper's point is that such markets can still be **supplemental proxies** $Z_t$, as long as their idiosyncratic noise is independent of the treated and donor markets' noise given the common factors. That turns the donor-selection step into an instrument set at no extra data cost.
- **Unconstrained weights.** Media markets differ in size, and a big treated market rarely sits in the convex hull of smaller donors. The proximal weights need not be non-negative or sum to one, which suits scale differences, at the cost of the interpretability that convex weights give.
- **Inference that respects autocorrelation.** Weekly sales gaps are autocorrelated. The stacked GMM with HAC errors gives an interval for the average lift that accounts for both weight estimation and serial correlation, and the time-series view invites a trend model for ramp-up or decay of the effect.
- **Counts and conversions.** The nonparametric bridge allows a log-linear SC for conversion counts or store visits, where a linear combination of donor counts is a poor model.
- **MMM link.** In a market-level MMM the same latent demand factors confound spend and sales ([[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]]); sales in unaffected markets or categories are the kind of proxy this framework formalises.

## Examples

See [[Shi et al 2021 - Interactive Fixed Effects and SC Identification]] for a one-factor example of the attenuation of least-squares weights and how a left-out control removes it, and [[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]] for a two-stage CATT calculation.

## Connections

- The proximal framework this paper specialises: [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]], with its proxy types, bridge function and P2SLS.
- Classical SC, its bias bound and its requirements: [[Synthetic Control]], [[Synthetic Control Bias Theory]], [[Synthetic Control Requirements]], [[Abadie 2021 - Overview]].
- Other factor-model and inference approaches to SC: [[Generalized Synthetic Control Method]], [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]] (whose conformal intervals this paper adapts for short post-periods), [[Synthetic Control Inference and Diagnostics]].
- Choosing the treated units under the same factor model: [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]].
- Later work in this folder: [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] (regression-based proximal estimators).

## See Also

- [[Instrumental Variables]] — the GMM weights are an IV regression with left-out units as instruments.
- [[Differences-in-Differences]] — the additive fixed effects special case (Remark 1).
