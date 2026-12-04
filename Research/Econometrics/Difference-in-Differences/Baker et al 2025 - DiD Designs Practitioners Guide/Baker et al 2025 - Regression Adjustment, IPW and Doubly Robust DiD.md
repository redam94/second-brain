---
title: "Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - type/method
  - doc/paper
source: "[[raw/2503.13323 Baker et al 2025 - DiD Designs Practitioners Guide.md]]"
source_location: "Secs. 4.4-4.5, Eqs. (4.5)-(4.11), Tables 6-7, Figure 1, pp. 22-30"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Baker et al 2025 - DiD Designs Practitioners Guide"
doc_type: paper
status: ingested
depends_on:
  - "[[Baker et al 2025 - Covariates and Conditional Parallel Trends]]"
  - "[[Doubly-Robust Estimands for ATT(g,t)]]"
used_by:
  - "[[Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE]]"
aliases:
  - regression adjustment DiD
  - inverse probability weighted DiD (Baker et al)
  - doubly robust DiD (Baker et al)
---

# Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD

> [!summary]
> Starting from the conditional-parallel-trends identification result, three estimators target $ATT(2)$ directly. **Regression adjustment** (RA) models how untreated outcomes change with covariates and subtracts the prediction for each treated unit. **Inverse probability weighting** (IPW) models the propensity score and reweights comparison units so their covariates match the treated group's. **Doubly robust** (DR) combines both and stays consistent if either model is right. The authors recommend DR. In the weighted Medicaid data the three give $-3.46$, $-3.84$ and $-3.76$ deaths per 100,000; unweighted, IPW is less than half the size of RA. The same machinery, applied within user-chosen covariate partitions, estimates heterogeneous effects.

## Overview

All three estimators plug sample analogs into

$$
ATT(2)=\mathbb E_\omega[\Delta Y_{i,t=2}\mid D_i=1]-\mathbb E_\omega\Big[\mathbb E_\omega[\Delta Y_{i,t=2}\mid X_i,D_i=0]\,\Big|\,D_i=1\Big].
$$

The first term is a treated-group mean. The second needs either a model of the untreated outcome change given $X$ (RA), a model of treatment given $X$ (IPW), or both (DR).

## Main Content

### Regression adjustment (Eq. 4.5)

Fit a working model $\mu_{\omega,\Delta,D=0}(X)$, for example linear, $X'\beta_{D=0}$, by (weighted) regression of $\Delta Y_{i,t=2}$ on $X_i$ among **untreated** units; predict for every treated unit; average:

$$
\widehat{ATT}_{ra}(2)=\frac{\sum_i D_i\,\omega_i\big(\Delta Y_{i,t=2}-\hat\mu_{\omega,\Delta,D=0}(X_i)\big)}{\sum_i D_i\,\omega_i}.
$$

This is the outcome-regression approach of Heckman, Ichimura and Todd (1997a). In the weighted application the predicted untreated change for the average treated county is 7.2 deaths per 100,000, against an observed untreated change of 6.3 and a treated change of 3.7, so $\widehat{ATT}(2014)=-3.5$. Mortality changes in non-expansion counties are only weakly related to the covariates (Table 6). Standard errors must account for the first-step estimation (Sant'Anna and Zhao 2020; Callaway and Sant'Anna 2021 automate this). The estimator is only as good as $\hat\mu$: omit a relevant nonlinear term and it is biased; flexible models need large samples.

### Inverse probability weighting (Eqs. 4.6-4.9)

> [!theorem] Theorem: IPW representation of ATT(2) (Baker et al 2025, Eqs. 4.6-4.7; Abadie 2005)
> Under Assumptions NA, CPT and SO, with panel data,
> $$
> ATT(2)=\mathbb E\Big[\big(w_{\omega,D=1}(D)-w_{\omega,D=0}(D,X)\big)\Delta Y_{i,t=2}\Big],
> $$
> $$
> w_{\omega,D=1}(D)=\frac{D\omega}{\mathbb E[\omega D]},\qquad w_{\omega,D=0}(D,X)=\frac{\omega(1-D)p_\omega(X)/(1-p_\omega(X))}{\mathbb E\big[\omega(1-D)p_\omega(X)/(1-p_\omega(X))\big]},
> $$
> where $p_\omega(X)=P_\omega(D=1\mid X)$ is the propensity score.

^thm-baker-ipw-did

Reading the weights: treated units get equal ($\omega$-weighted) weight; untreated units get more weight the more they "look treated" (high $p_\omega(X)$), which makes the comparison group's covariate distribution match the treated group's (Rosenbaum and Rubin 1983). The population weights $\omega$ and the balancing weights multiply and are normalized within group. IPW is attractive when one understands how units select into treatment better than what drives outcome trends.

The sample version (4.8)-(4.9) replaces $p_\omega$ by a fitted logit (or by inverse probability tilting, Graham, Pinto and Egel 2012) and normalizes the weights. In the application the covariates predict expansion much better than they predict untreated mortality trends (Table 6), so IPW can move the estimate more than RA: unweighted IPW is $-0.86$ against RA's $-1.62$.

**Overlap.** IPW is noisy when some untreated units have fitted scores near 1, since their weights explode. Check overlap by plotting propensity-score distributions by group (Figure 1: few untreated counties have very high scores, and non-expansion scores lie within the expansion counties' support). Trimming can help (Crump, Hotz, Imbens and Mitnik 2009; Sasaki and Ura 2022; Ma, Sant'Anna, Sasaki and Ura 2023); the `did` and `DRDID` R packages by default trim untreated units with scores above 0.995.

### Doubly robust (Eqs. 4.10-4.11)

> [!theorem] Theorem: doubly robust DiD estimand (Baker et al 2025, Eq. 4.10; Sant'Anna and Zhao 2020)
> $$
> ATT(2)=\mathbb E\Big[\big(w_{\omega,D=1}(D)-w_{\omega,D=0}(D,X)\big)\big(\Delta Y_{i,t=2}-\mathbb E_\omega[\Delta Y_{i,t=2}\mid X,D=0]\big)\Big].
> $$
> Dropping the outcome-regression term gives the IPW estimand (4.6); dropping the comparison-group weights gives the RA estimand (4.2). The plug-in estimator (4.11) is consistent if either the propensity-score model or the outcome model is correctly specified.

^thm-baker-dr-did

If both working models are slightly wrong their errors multiply, so DR does better than either alone. A footnote adds that such estimands come from the efficient influence function, and that with machine-learning nuisance estimates one gets "rate double robustness" (Kennedy, Ma, McHugh and Small 2017; Smucler, Rotnitzky and Robins 2019).

### Results (Table 7)

| | Regression | IPW | Doubly robust |
|---|---|---|---|
| Unweighted | $-1.62$ (4.73) | $-0.86$ (4.76) | $-1.23$ (4.61) |
| Weighted | $-3.46$ (2.29) | $-3.84$ (3.22) | $-3.76$ (3.59) |

Population-weighted results agree across methods; unweighted DR lies about halfway between RA and IPW.

**Recommendation.** Prefer DR to RA or IPW alone. When strong overlap fails, RA still produces a number because it extrapolates the outcome model to covariate values with no comparison units, which is only as credible as the model outside the data; DR can be made robust to weak overlap by trimming extreme scores with a bias correction that keeps the target $ATT(2)$ (Ma et al. 2023).

### Heterogeneity (Sec. 4.5)

CPT and SO also identify conditional effects $ATT_X(2)=\mathbb E_\omega[\Delta Y\mid X,D=1]-\mathbb E_\omega[\Delta Y\mid X,D=0]$. With discrete covariates, run a separate $2\times2$ in each cell (e.g. by Census region). With continuous or many covariates, choose a partition $PART(X)\in\{1,\dots,K\}$ (e.g. unemployment above or below the median), estimate $ATT_k(2)$ by RA, IPW or DR within each part, and recover

$$
ATT(2)=\sum_{k=1}^K P_\omega\big(PART(X)=k\mid D=1\big)\,ATT_k(2).
$$

Finer tools include Abadie's (2005) conditional-ATT curves or their best linear approximation. Choosing the partition is a trade-off: unit-level effects need strong assumptions and are noisy, a coarse partition can hide heterogeneity. The authors call for more guidance and point to sorted effects (Chernozhukov, Fernández-Val and Luo 2018) and generic machine-learning heterogeneity tools (Chernozhukov, Demirer, Duflo and Fernández-Val 2023) as candidates to adapt.

## Examples

> [!example] Worked example: IPW for a non-random geo launch (illustration, not from the paper)
> A brand launches TV in 30 markets it chose and holds out 70. Launch markets skew large and high-income. Fit a logit of "launched" on market size and income across all 100 markets. A holdout market with fitted score 0.6 gets weight $0.6/0.4=1.5$, one with 0.1 gets $0.1/0.9\approx0.11$; after normalizing, the weighted holdout markets resemble the launch markets, and the DiD of sales changes uses them as the counterfactual. Adding a regression of holdout sales changes on size and income (DR) protects against a misspecified logit. If some holdout markets have scores of 0.99, IPW is unstable: inspect the score histograms first.

## Connections

- [[Doubly-Robust Estimands for ATT(g,t)]] — the same estimands per group-time cell.
- [[Propensity Score and the Balancing Property]], [[Common Support and Overlap]] — propensity-score foundations.
- [[DML Estimators for ATE and the Interactive Model]], [[Neyman Orthogonality]] — why combining the two nuisance models gives product-rate robustness.
- [[Q - The Common Structure of Doubly-Robust Estimators]] — DR estimators across settings.

## See Also

- [[Baker et al 2025 - Covariates and Conditional Parallel Trends]] — the identification result these estimators target.
- [[Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE]] — RA, IPW and DR per $ATT(g,t)$.
