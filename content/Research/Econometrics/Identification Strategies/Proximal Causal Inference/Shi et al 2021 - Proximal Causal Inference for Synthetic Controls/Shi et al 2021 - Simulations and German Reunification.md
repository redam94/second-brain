---
title: "Shi et al 2021 - Simulations and German Reunification"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - type/application
  - doc/paper
source: "[[raw/2108.13935 Shi et al 2021 - Proximal Causal Inference for Synthetic Controls.md]]"
source_location: "Sec. 4 (Eq. 19, Figure 2, Table 1), pp. 24-29; Sec. 5 (Figure 3), pp. 29-31"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Shi et al 2021 - Proximal Causal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]]"
  - "[[Shi et al 2021 - Nonparametric Confounding Bridge for SC]]"
used_by: []
aliases:
  - proximal synthetic control German reunification
  - proximal SC simulation coverage
---

# Shi et al 2021 - Simulations and German Reunification

> [!summary]
> In simulations from a factor model where the true SC weights do not sum to one, the proximal (PI) estimator has negligible bias that shrinks with $T_0$ and confidence intervals with close to 95% coverage, while unconstrained OLS on all controls is substantially biased with coverage between 33.6% and 88.5%, and its bias does not fall as controls are added. For the 1990 German reunification, using the five countries with non-zero Abadie et al. (2015) weights as donors and the other 11 OECD countries as proxies, PI estimates a reduction in West German per-capita GDP of 1200 USD (95% CI -2021 to -380 with HC errors, -2369 to -32 with HAC), against roughly -1600 USD from Abadie et al. (2015), and a 1975 placebo gives 125 USD (CI -289 to 539, HC).

## Overview

Section 4 checks bias and coverage of the GMM estimator of [[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]] against regression-based SC; Section 5 re-analyses the German reunification case study of Abadie, Diamond and Hainmueller (2015).

## Main Content

### Simulation design (Sec. 4)

$N$ control units and one treated unit, $T_0=50$, 100 or 200 pre-treatment periods and as many post-treatment periods ($T_0=T_1$). Data are generated as

$$
Y_t=\begin{cases}\tau+\mu_0^\top\lambda_t+C_{0t}^\top\xi+\varepsilon_{0t}, & t>T_0\\ \mu_0^\top\lambda_t+C_{0t}^\top\xi+\varepsilon_{0t}, & t\le T_0\end{cases}\qquad W_{it}=\mu_i^\top\lambda_t+C_{it}^\top\xi+\varepsilon_{it}, \qquad (19)
$$

with $\tau=2$ for all $t$ (so the CATT is 2), $\xi=1$ or $0$ for scenarios with or without a measured covariate, $C_{it}\sim N(0,1)$ and $\varepsilon_{it}\sim N(0,1)$ i.i.d. The latent factors are $\lambda_{tk}\sim N(\log t,1)$ i.i.d., $k=1,\dots,r$, with $r=1$, 5 or 10, so the factor means grow with $t$. There are $N=2r$ controls: the first $r$ form the donor pool ($|\mathcal D|=r$) with identity loadings, the treated unit has $\mu_0=(1,\dots,1)^\top$, so the true SC weights are all 1 and **do not sum to one**. The second half of the controls have the same loadings as the first ($\mu_{r+k}=\mu_k$) and serve as the supplemental proxies.

**Comparators.** Constrained OLS (Abadie et al. 2010, via the `Synth` package with default settings, pre-treatment covariates and outcomes as training data) and unconstrained OLS using all $N$ controls as donors, $Y_t=\mathbb 1(t>T_0)\tau+\sum_{i=1}^N\tilde\alpha_iW_{it}+C_0\xi_i+\nu_{it}$ (as printed); with $\xi=0$ this is classical SC without the non-negativity and sum-to-one constraints, and with $\xi=1$ an unconstrained version of Li's (2020) covariate-adjusted SC. Constrained OLS had generally worse bias than unconstrained OLS, so only the latter is reported. PI uses HC standard errors; with $\xi=1$ it is run with and without covariate adjustment. 2,000 Monte Carlo samples.

### Results

**Bias (Figure 2).** PI bias is negligible and decreases as $T_0$ and $T_1$ grow; unconstrained OLS is substantially biased, as expected because it solves a biased estimating equation. The OLS bias does not shrink as $N$ grows because, following Ferman (2021), the OLS weights converge to weights that minimise the variance of $\sum_{i\in\mathcal D}\alpha_i\varepsilon_{it}$, and in this design $\alpha_{i,i\in\mathcal D}$ does not decrease with $N$. Adjusting for the measured covariate gives PI similar bias with narrower Monte Carlo intervals.

**Coverage of 95% intervals (Table 1).**

| Controls $N$ | OLS, $\xi=0$ ($T_0$ = 50 / 100 / 200) | PI, $\xi=0$ | OLS, $\xi=1$ | PI, $\xi=1$ (adjusted) |
|---|---|---|---|---|
| 2 | 75.7% / 66.5% / 53.7% | 94.8% / 95.7% / 95.8% | 65.2% / 52.2% / 33.6% | 93.3% / 94.8% / 95.1% |
| 10 | 84.6% / 78.8% / 75.0% | 96.2% / 95.7% / 94.6% | 79.6% / 74.2% / 66.7% | 95.6% / 95.7% / 96.1% |
| 20 | 88.5% / 86.4% / 84.0% | 97.4% / 95.2% / 95.7% | 87.4% / 83.6% / 78.8% | 98.8% / 96.7% / 96.2% |

The text describes OLS coverage as "nearly equal to zero for large $T_0$"; Table 1 as printed in v4 shows a minimum of 33.6%. The note records the table.

**Further simulations (Supplement Section I, summarised in the main text).** AR(1) errors $\varepsilon_{it}=0.1\varepsilon_{i,t-1}+\nu_{it}$ with HAC standard errors (I.1), a time-varying effect $\tau(t/T;\gamma)=\gamma_0+\gamma_1t/T$ with $\gamma=(1,1)^\top$ and time standardised by $T$ following Hamilton (1994, Ch. 16.1) (I.2): results similar. Poisson count outcomes (I.3), which the authors believe have not been formally studied in the SC literature: PI bias decreases with sample size and coverage is near nominal, but covariate adjustment is slightly unstable and may need larger samples. The constrained-OLS bias matches the warnings of Abadie et al. (2010), Abadie (2021) and Abadie and Vives-i-Bastida (2022) to use it only with a good pre-treatment fit; the simulations did not check fit in advance. Conformal intervals for $\tau_{T_0+1}$ with $T_1=1$ (Supplement A.2) are well calibrated but much wider than the intervals that pool many post-treatment periods.

### German reunification (Sec. 5)

**Data.** Annual country-level panel, 1960-2003 ($t=1,\dots,44$): West Germany (treated) and 16 OECD countries; data and code from Hainmueller (2014). Outcome: per-capita GDP in 2002 U.S. dollars.

**Proxy allocation.** The five countries that received non-zero weights in Abadie et al. (2015), Austria, Japan, the Netherlands, Switzerland and the USA, form the donor pool $W_{it,i\in\mathcal D}$. The other 11 are supplemental proxies, $Z_t=W_{jt,j\in[N]\setminus\mathcal D}$.

**Covariates.** Three GDP predictors $C_{it}$, $i=0,\dots,16$: inflation (annual percentage change in consumer prices relative to 1995), industry share of value added, and trade openness (exports plus imports as a percentage of GDP), with missing values carried forward within country. Other covariates of Abadie et al. (2015) were dropped for excessive missingness. A linear additive model with unit-specific covariate effects (Assumption 2'' in Supplement Section C) is fitted by GMM with an identity weight matrix on 1960-1990 to get $\alpha$ and $\xi$.

**Fit (Figure 3a).** Pre-treatment, the gap between West Germany and its synthetic version is close to zero for PI, unconstrained OLS and Abadie et al. (2015); only the simple average of the 16 controls misses. The series diverge after 1990.

**Effect.** CATT by GMM with the Supplement's Eq. (S.7) and instruments $\tilde g=[\mathbb 1(t\le T_0)\tilde W_{jt,j\in[N]\setminus\mathcal D}^\top,\mathbb 1(t>T_0)]^\top$.

| Analysis | Estimate | 95% CI (HC) | 95% CI (HAC) |
|---|---|---|---|
| Reunification, PI | -1200 USD | (-2021, -380) | (-2369, -32) |
| Reunification, Abadie et al. (2015) | about -1600 USD | not available | not available |
| Placebo reunification in 1975, PI | 125 USD | (-289, 539) | (-282, 532) |
| Placebo reunification in 1975, Abadie et al. (2015) | -243 USD | not reported | not reported |

The placebo results give no evidence against the PI approach. Conformal prediction intervals for the per-year effects are in Supplement A.3.

**Limitations the authors flag.** The GDP predictors may themselves be affected by reunification, so adjusting for them can introduce post-treatment bias; mediation methods for direct effects (Acharya et al. 2016; Dukes et al. 2021) could be adapted. Donor-pool construction may implicitly use information on all units, and formal donor selection is left to future work.

## Examples

> [!example] Reading the two interval types
> The HAC interval (-2369, -32) is about 1.4 times as wide as the HC interval (-2021, -380): widths 2337 versus 1641. The HC interval treats the moment contributions as serially uncorrelated; the HAC interval allows annual GDP gaps to be autocorrelated, which widens it, and it still excludes zero, but only just. (The paper reports both without choosing; the reading is the note's.) In a geo test on weekly sales, autocorrelated weekly gaps are the norm, and the HAC version is the one to report.

## Connections

- The estimator and its inference: [[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]].
- The count-outcome theory behind the Poisson simulations: [[Shi et al 2021 - Nonparametric Confounding Bridge for SC]].
- Classical synthetic control and its placebo tests: [[Synthetic Control]], [[Synthetic Control Inference and Diagnostics]], [[Abadie 2021 - Overview]].

## See Also

- [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]] — the paper on one page.
- [[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]] — the first proximal applications, in cross-sectional and longitudinal medical data.
