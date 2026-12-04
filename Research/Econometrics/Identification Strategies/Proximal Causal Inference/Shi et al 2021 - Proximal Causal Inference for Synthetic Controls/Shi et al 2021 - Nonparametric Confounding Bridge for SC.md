---
title: "Shi et al 2021 - Nonparametric Confounding Bridge for SC"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - type/theorem
  - doc/paper
source: "[[raw/2108.13935 Shi et al 2021 - Proximal Causal Inference for Synthetic Controls.md]]"
source_location: "Sec. 3.3, Assumptions 2' and 3', Eqs. (17)-(18), Examples 2-3, Theorems 4-5, pp. 21-24"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Shi et al 2021 - Proximal Causal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Shi et al 2021 - Interactive Fixed Effects and SC Identification]]"
  - "[[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]]"
  - "[[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]"
used_by:
  - "[[Shi et al 2021 - Simulations and German Reunification]]"
aliases:
  - nonparametric synthetic control identification
  - synthetic control confounding bridge
  - synthetic control for count outcomes
---

# Shi et al 2021 - Nonparametric Confounding Bridge for SC

> [!summary]
> The linear factor model and linear weights are one case of a more general statement: there is some function $h$ of the donor outcomes whose conditional mean given the latent factors equals that of the treated unit's untreated outcome (a **confounding bridge**, Assumption 3'). Then $E[Y_t(0)]=E[h(W_{it,i\in\mathcal D})]$ and the effect on the treated is $\tau_t=E[Y_t-h(W_{it,i\in\mathcal D})]$ (Theorem 4), and with supplemental proxies $h$ satisfies the observable moment condition $E[Y_t-h(W_{it,i\in\mathcal D})\mid Z_t]=0$ before treatment (Theorem 5). This covers nonlinear models such as a multiplicative model for count outcomes, which the authors describe as under-studied in the SC literature.

## Overview

Proximal causal inference identifies effects nonparametrically, without a linear model (Miao, Shi and Tchetgen Tchetgen 2018). Section 3.3 carries this over to synthetic controls. The two linear-model assumptions are replaced by weaker ones, and the SC weights become a special case of a bridge function.

## Main Content

### Assumptions

**Assumption 2' (no interference).** $W_{it}(1)=W_{it}(0)$ for any $i$ and $t$.

> [!definition] Definition: confounding bridge for synthetic control (Shi et al 2021, Assumption 3')
> There exists a function $h(W_{it,i\in\mathcal D})$ such that the outcome model for $Y_t(0)$ is equivalent to a model for $h(W_{it,i\in\mathcal D}(0))$:
> $$
> E[Y_t(0)\mid\lambda_t]=E[h(W_{it,i\in\mathcal D}(0))\mid\lambda_t]\quad\text{for all } t\ge1. \qquad (17)
> $$

^def-shi-sc-confounding-bridge

In words, without treatment the effect of $\lambda_t$ on the treated unit can be recovered from its effect on the donors, through an unknown function $h$. Existence of $h$ under sufficient conditions is shown in Supplement Section F. This is the outcome confounding bridge of [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]], with $\lambda_t$ as the unmeasured confounder, the donor outcomes as $W$, and no treatment argument because only $Y_t(0)$ is needed.

**Example 2 (classical setting).** Assumptions 2-3 imply (10), $E[Y_t(0)\mid\lambda_t]=E[\sum_{i\in\mathcal D}\alpha_iW_{it}(0)\mid\lambda_t]$, which is (17) with $h(W_{it,i\in\mathcal D}(0))=\sum_{i\in\mathcal D}\alpha_iW_{it}(0)$. Identifying the bridge is then identifying the SC weights.

**Example 3 (count outcome).** A multiplicative model is more natural for counts, e.g. $E[Y_t(0)\mid\lambda_t]=\exp[\mu_0\lambda_t]$. Assumption 3' holds with $h(W_{it,i\in\mathcal D}(0))=\exp[f(W_{it,i\in\mathcal D}(0))]$ if $E[\exp[f(W_{it,i\in\mathcal D}(0))]\mid\lambda_t]=\exp[\mu_0\lambda_t]$ for all $t$. If $f$ is linear in $W_{it}(0)$, this is a condition on the moment generating function, and it may hold for Normal and Poisson outcomes.

### Identification and the moment condition

Since $Y_t(1)$ is observed after treatment, only $E[Y_t(0)]$ is needed for the effect on the treated.

> [!theorem] Theorem: nonparametric identification of the effect on the treated (Shi et al 2021, Theorems 4-5)
> Under Assumptions 1, 2' and 3', $E[Y_t(0)]=E[h(W_{it,i\in\mathcal D})]$ for any $t$, so for any $t>T_0$
> $$
> \tau_t=E[Y_t-h(W_{it,i\in\mathcal D})].
> $$
> Under Assumptions 1, 3' and 4, for any $t\le T_0$ the bridge satisfies
> $$
> E[Y_t-h(W_{it,i\in\mathcal D})\mid Z_t]=0. \qquad (18)
> $$
> Proofs are in Supplement Section G. Theorems 1 and 2 are the special case under the linear Assumptions 2-3.

^thm-shi-sc-nonparametric-identification

The bridge cannot be read off (17) because $\lambda_t$ is unobserved; (18) is what makes it learnable from data.

### Uniqueness and estimation

- **Several solutions.** (18) may have more than one solution. Supplement Section H shows that if (i) the distribution of $\lambda_t$ is complete with respect to $Z_t$ and (ii) the conditional distribution of $(Y_t(0),W_t(0))$ given $\lambda_t$ is stationary, any solution of (18) is a bridge satisfying (17); different bridges then give the same $E[Y_t(0)]$. For that case Supplement Section E gives a nonparametric series estimator of the bridge and the ATT, based on Zhang et al. (2023, under review), "Proximal causal inference without uniqueness assumptions".
- **Unique bridge.** $h$ is uniquely identified if the distribution of $W_{it,i\in\mathcal D}$ is complete with respect to $Z_t$ (Supplement Section H). Compare the completeness conditions in [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]].
- **Parametric bridge.** With $h(W_{it,i\in\mathcal D};\alpha)$ for a finite-dimensional $\alpha$, identification becomes the standard condition that $E[h(W_{it,i\in\mathcal D};\alpha)-h(W_{it,i\in\mathcal D};\alpha')\mid Z_t]\ne0$ with positive probability for any $\alpha\ne\alpha'$ and $t\le T_0$.
- **Effect estimation.** After identifying $h$, the gap $e_t=Y_t-h(W_{it,i\in\mathcal D})=\tau_t+r_t$, $t=T_0+1,\dots,T$, is again a time series with $\tau_t=\tau(t/T)$ a smooth function on $(0,1]$ and $r_t=Y_t(0)-h(W_{it,i\in\mathcal D})$ mean zero by Theorem 4, so the methods of [[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]] apply with simple modifications.

## Examples

> [!example] A Poisson bridge for weekly conversions (illustrative, not from the paper)
> Let one latent factor drive weekly conversion counts. A log-linear bridge $h(W;\alpha)=\exp(\alpha_0+\alpha_1W_{1t}+\alpha_2W_{2t})$ in two donor markets' (scaled) conversion counts is fitted on pre-period weeks by GMM from $E[\{Y_t-h(W_t;\alpha)\}g(Z_t)]=0$, with $g(Z_t)$ built from left-out markets. Post-period, $\hat e_t=Y_t-h(W_t;\hat\alpha)$ is the weekly incremental count. A linear SC would force the treated market's expected conversions to be a weighted sum of donor counts, which can predict negative counts or miss the multiplicative way a demand shock scales a small and a large market.

## Connections

- The linear special case and its assumptions: [[Shi et al 2021 - Interactive Fixed Effects and SC Identification]], [[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]].
- The general bridge function, completeness and non-uniqueness: [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]].
- Poisson-outcome simulations: [[Shi et al 2021 - Simulations and German Reunification]].

## See Also

- [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]] — the paper on one page.
