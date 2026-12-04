---
title: "Abadie Zhao 2021 - Factor Model and Bias Bounds"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - type/theorem
  - doc/paper
source: "[[raw/2108.02196 Abadie Zhao 2021 - Synthetic Controls for Experimental Design.md]]"
source_location: "Sec. 3, Eqs. (12)-(16), Assumptions 1-4, Theorem 1, pp. 15-18; Appendix A.1, pp. 38-40; Online Appendix OA.3, pp. OA.11-OA.13"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Abadie Zhao 2021 - Synthetic Controls for Experimental Design"
doc_type: paper
status: ingested
depends_on:
  - "[[Abadie Zhao 2021 - Synthetic Control Design Formulations]]"
  - "[[Synthetic Control Bias Theory]]"
used_by:
  - "[[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]]"
aliases:
  - synthetic control design bias bound
  - Abadie Zhao Theorem 1
---

# Abadie Zhao 2021 - Factor Model and Bias Bounds

> [!summary]
> Untreated and treated potential outcomes each follow a linear factor model with observed covariates $Z_j$ and unobserved loadings $\mu_j$. If the design's synthetic treated and synthetic control units reproduce the population averages of $Z_j$ and of the fitting-period outcomes exactly, the estimator's bias is at most a constant times $\sqrt{2\log(2J)}\,\bar\sigma/\sqrt{T_E}$; with approximate fit, a term linear in the fit discrepancy $d$ is added. The bound shrinks with more fitting periods, grows with the noise level, the number of factors and (slowly) the number of units, and does not depend on which design variant was used.

## Overview

Section 3 gives the formal properties of the base design (6). The bias result extends observational bounds (Abadie, Diamond and Hainmueller 2010; Vives-i-Bastida 2022) to a setting where the treated units are also chosen by the analyst, which is why the treated outcomes need a model of their own.

## Main Content

### The model

> [!definition] Definition: Assumption 1, linear factor model (Abadie Zhao 2021, Eqs. 12a-12b)
> $$
> Y^N_{jt}=\delta_t+\theta_t'Z_j+\lambda_t'\mu_j+\epsilon_{jt},
> $$
> $$
> Y^I_{jt}=\upsilon_t+\gamma_t'Z_j+\eta_t'\mu_j+\xi_{jt},
> $$
> where $Z_j$ ($R\times1$) are observed covariates with unknown coefficients $\theta_t,\gamma_t$; $\mu_j$ ($F\times1$) are unobserved loadings with factors $\lambda_t,\eta_t$; and $\epsilon_{jt},\xi_{jt}$ are idiosyncratic shocks. The first equation is the standard benchmark (Abadie, Diamond and Hainmueller 2010; Ferman 2021); the second is needed because the design chooses the treatment group too.

^def-abadie-zhao-factor-model

Let $\mathcal E\subseteq\{1,\dots,T_0\}$ be the **fitting periods**, $T_E=|\mathcal E|$, and $Y^E_j$ the $T_E\times1$ vector of unit $j$'s outcomes in those periods. The predictors are $X_j=(Y^{E\prime}_j,Z_j')'$, often rescaled (Abadie 2021).

**Assumption 2.** (i) $F\le T_E$; with $\lambda_E$ the $T_E\times F$ matrix of factors in fitting periods and $\zeta_E$ the smallest eigenvalue of $\lambda_E'\lambda_E$, $\underline\zeta=\zeta_E/T_E>0$. (ii) For each $j$, $\epsilon_{j1},\dots,\epsilon_{jT}$ are i.i.d. sub-Gaussian with mean zero and variance proxy $\bar\sigma^2$, and $\xi_{j,T_0+1},\dots,\xi_{jT}$ are i.i.d. sub-Gaussian with mean zero and variance proxy $\bar\sigma^2$, independent of the $\epsilon$'s. Shocks may be dependent across units. Sub-Gaussianity can be relaxed to bounded finite moments (a Cauchy distribution is not sub-Gaussian).

Probabilities are taken over $\epsilon$ and $\xi$, conditional on the other right-hand-side terms.

**Assumption 3 (perfect fit, with probability one).** (i) $\sum_jw^*_jZ_j=\sum_jv^*_jZ_j=\sum_jf_jZ_j$; (ii) $\sum_jw^*_jY^E_j=\sum_jv^*_jY^E_j=\sum_jf_jY^E_j$. The paper calls this strong.

**Assumption 4 (approximate fit).** There is $d>0$ such that $\|\sum_jw^*_jZ_j-\sum_jf_jZ_j\|^2\le Rd^2$ and $\|\sum_jw^*_jY^E_j-\sum_jf_jY^E_j\|^2\le T_Ed^2$, and the same for $v^*$.

Let $\bar\lambda=\max_{t,f}|\lambda_{tf}|$, with $\bar\eta$, $\bar\theta$ and $\bar\gamma$ the analogous bounds.

### Theorem 1

> [!theorem] Theorem: bias of the synthetic control design estimator (Abadie Zhao 2021, Theorem 1)
> Under Assumptions 1-3, for any $t\ge T_0+1$,
> $$
> \big|\mathbb E[\hat\tau_t-\tau_t]\big|\le\frac{\bar\lambda(\bar\eta+\bar\lambda)F}{\underline\zeta}\sqrt{2\log(2J)}\,\frac{\bar\sigma}{\sqrt{T_E}}. \tag{15}
> $$
> Under Assumptions 1, 2 and 4,
> $$
> \big|\mathbb E[\hat\tau_t-\tau_t]\big|\le\Big((\bar\gamma+\bar\theta)R+\frac{\bar\lambda(\bar\eta+\bar\lambda)F}{\underline\zeta}(1+\bar\theta R)\Big)d+\frac{\bar\lambda(\bar\eta+\bar\lambda)F}{\underline\zeta}\sqrt{2\log(2J)}\,\frac{\bar\sigma}{\sqrt{T_E}}. \tag{16}
> $$

^thm-abadie-zhao-bias-bound

### Reading the bound (paper's remarks)

- It is invariant to the sign and scale of $\lambda_t,\eta_t$. Bound (16) does not depend on the scale of $Z$ ($\bar\theta d$ is unchanged by rescaling), but the scale of $Y$ matters.
- It does not depend on which design formulation (Constrained or Unconstrained) produced the weights.
- The bias is governed by $\bar\sigma/\sqrt{T_E}$. It is small when a good pre-period fit comes from implicitly fitting the latent $\mu_j$, and large when the fit comes from overfitting transitory shocks $\epsilon$. A short fitting window combined with noisy outcomes raises the risk.
- For fixed $T_E$ the bound increases with $J$: larger donor pools create more room to overfit.
- $F$ enters linearly, so observed predictors $Z_j$ should be included in $X_j$; leaving them out moves them into $\mu_j$ and raises $F$. A footnote uses the Poincaré separation theorem: such a shift cannot increase $\underline\zeta$ nor decrease $\bar\lambda,\bar\eta$, so (15) cannot fall, though (16) need not rise since $R$ falls.

### Proof idea (App. A.1)

Decompose

$$
\hat\tau_t-\tau_t=\Big(\sum_jw^*_jY^I_{jt}-\sum_jf_jY^I_{jt}\Big)-\Big(\sum_jv^*_jY^N_{jt}-\sum_jf_jY^N_{jt}\Big). \tag{A.1}
$$

Substitute the factor models and premultiply the fitting-period equations by $\eta_t'(\lambda_E'\lambda_E)^{-1}\lambda_E'$ to eliminate the imbalance in $\mu$. Under Assumption 3, the only term with non-zero mean is $-\eta_t'(\lambda_E'\lambda_E)^{-1}\lambda_E'\sum_jw^*_j\epsilon^E_j$ (and its analogue for $v^*$), because the weights depend on the fitting-period shocks. Cauchy-Schwarz and the eigenvalue bound make the projected shocks sub-Gaussian with proxy $(\bar\eta\bar\lambda F/\underline\zeta)^2\bar\sigma^2/T_E$, and the maximum of sub-Gaussians over the simplex (Rigollet and Hütter 2019, Theorem 1.16) supplies the $\sqrt{2\log(2J)}$ factor. Under Assumption 4 the remaining imbalance terms give the part linear in $d$.

### The ATT target (Online Appendix OA.3)

For the weighted ATT $\tau^T_t=\sum_jw^*_j(Y^I_{jt}-Y^N_{jt})$, the fit conditions compare treated and control units with each other only. **Assumption 5:** $\sum_jw^*_jZ_j=\sum_jv^*_jZ_j$ and $\sum_jw^*_jY^E_j=\sum_jv^*_jY^E_j$; **Assumption 6** is its approximate version with discrepancy $d$. Theorem OA.5: under Assumptions 1, 2 and 5,

$$
\big|\mathbb E[\hat\tau^T_t-\tau^T_t]\big|\le\frac{\bar\lambda^2F}{\underline\zeta}\,2\sqrt{2\log(2J)}\,\frac{\bar\sigma}{\sqrt{T_E}},
$$

and under Assumption 6 the term $\big(\bar\theta R+\frac{\bar\lambda^2F}{\underline\zeta}(1+\bar\theta R)\big)d$ is added. In simulations for $\tau^T$ (Tables OA.1-OA.2, of which OA.1 was not viewed) results are qualitatively like Table 2, except that at intermediate and large $\beta$ the Weakly-targeted design outperforms the others, as its weights target $\tau^T$ more as $\beta$ grows.

## Examples

> [!example] Example: what quadrupling the fitting window buys (vault arithmetic from Eq. 15)
> Holding the factor constants fixed, the bound scales as $\sqrt{\log(2J)/T_E}$. With $J=45$ units (the Walmart panel) $\sqrt{2\log 90}\approx3.0$; with $J=15$ (the simulations) $\sqrt{2\log30}\approx2.6$. Moving from $T_E=25$ to $T_E=100$ fitting weeks halves the bound, while tripling the donor pool from 15 to 45 units raises it by only about 15%. Long pre-periods matter far more than the number of candidate markets.

## Connections

- The observational version of these bounds and the overfitting argument: [[Synthetic Control Bias Theory]], [[Abadie 2021 - Overview]].
- Interactive fixed-effects estimation of the same factor model: [[Generalized Synthetic Control Method]].
- The test in [[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]] uses the same model but needs only part of Assumption 3.

## See Also

- [[Abadie Zhao 2021 - Synthetic Control Design Formulations]] — the designs whose weights $w^*,v^*$ enter the bound.
- [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]] — the paper on one page.
