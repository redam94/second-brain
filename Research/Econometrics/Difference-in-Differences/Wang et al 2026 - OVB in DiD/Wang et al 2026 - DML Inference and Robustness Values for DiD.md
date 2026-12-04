---
title: "Wang et al 2026 - DML Inference and Robustness Values for DiD"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/causal-sensitivity
  - type/method
  - doc/paper
source: "[[raw/2609.19386 Wang et al 2026 - OVB in DiD.md]]"
source_location: "Sec. 5 (5.1-5.3), Eqs. (9)-(11), Algorithm 1, Lemma 3, Theorem 2, Remark 2, pp. 25-29"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Wang et al 2026 - OVB in DiD"
doc_type: paper
status: ingested
depends_on:
  - "[[Wang et al 2026 - OVB Formula for the ATT]]"
  - "[[Neyman Orthogonality]]"
  - "[[DML Estimators for ATE and the Interactive Model]]"
  - "[[Cinelli Hazlett 2020 - Robustness Value and Extreme Scenarios]]"
used_by:
  - "[[Wang et al 2026 - Minimum Wage Sensitivity Application]]"
aliases:
  - robustness value for DiD
  - extreme robustness value XRV
  - DML sensitivity bounds for the ATT
---

# Wang et al 2026 - DML Inference and Robustness Values for DiD

> [!summary]
> Given chosen values (or benchmarks) for alignment, trend and selection strength, the bounds are $\theta_\pm=\theta_s\pm\lvert\rho_0\rvert C_{0\Delta Y}C_{0D}S_0$. Everything estimable in them, $\theta_s$, $\sigma^2_{0s}$ and $\nu^2_{0s}$, has a Neyman-orthogonal score, so double machine learning with cross-fitting estimates them with flexible learners, gives asymptotically linear estimators and, by the delta method, one-sided confidence bounds for $\theta_\pm$. Two summary numbers suit routine reporting: the **robustness value** $RV$, the smallest equal strength of confounding in trends and selection that makes the result insignificant, and the **extreme robustness value** $XRV$, the smallest selection strength that does so when trend strength and alignment are left completely free.

## Overview

The approach follows Chernozhukov et al. (2018, 2026): write each target as the solution of a moment condition whose first-order sensitivity to the nuisance functions is zero, estimate nuisances on other folds, and average. With $Z=(\Delta Y,D,X)$, $p=P(D=1)$ and $\pi(X)=P(D=1\mid X)$, the nuisances are $\eta=(g_{0s},\pi,p)$.

## Main Content

### Scores (Eqs. 9-11)

$$
\psi_{\theta_s}=\Big(\frac{D}{p}-\frac{(1-D)\,O_X}{(1-p)\,O}\Big)(\Delta Y-g_{0s})-\frac{D\,\theta_s}{p},
$$

$$
\psi_{\sigma^2}=\frac{1-D}{1-p}\Big((\Delta Y-g_{0s})^2-\sigma^2_{0s}\Big),
$$

$$
\psi_{\nu^2}=2\,\frac{D}{p}\Big(\frac{O_X}{O}-\nu^2_{0s}\Big)-\frac{1-D}{1-p}\Big(\Big(\frac{O_X}{O}\Big)^2-\nu^2_{0s}\Big).
$$

Each is linear in its target, $\psi=\psi^a\beta+\psi^b$. The score for $\theta_s$ has the doubly robust DiD form: a treated mean of $\Delta Y-g_{0s}$ minus an odds-weighted control mean of the same residual.

### Algorithm and theory (Algorithm 1, Lemma 3, Theorem 2)

1. Split the sample into $L$ folds.
2. For each fold, fit $g_{0s}$ and $\pi$ on the other folds.
3. Solve the average of each score over all observations, using out-of-fold nuisances, for $\hat\theta_s$, $\hat\sigma^2_{0s}$, $\hat\nu^2_{0s}$.

> [!theorem] Theorem: asymptotic linearity and confidence bounds (Wang et al 2026, Lemma 3 and Theorem 2)
> Under the conditions of Chernozhukov et al. (2018, Assumptions 3.1-3.2), the DML estimators are asymptotically linear with influence functions $\phi=\psi/(-\mathbb E[\psi^a])$. The plug-in bounds $\hat\theta_\pm=\hat\theta_s\pm\lvert\rho_0\rvert C_{0\Delta Y}C_{0D}\sqrt{\hat\sigma^2_{0s}\hat\nu^2_{0s}}$ are then asymptotically linear and Gaussian, and
> $$
> \Big[\hat\theta_--\Phi^{-1}(1-\alpha)\sqrt{\hat{\mathbb E}[\phi_-^2]/n},\;\;\hat\theta_++\Phi^{-1}(1-\alpha)\sqrt{\hat{\mathbb E}[\phi_+^2]/n}\Big]
> $$
> covers each bound with probability tending to $1-\alpha$ (one-sided).

^thm-wang-dml-bounds

Remark 2: since $\nu^2_{0s}-1=\chi^2(P_{X\mid D=1}\|P_{X\mid D=0})$, the procedure also gives a DML estimate of the chi-squared imbalance of the observed covariates, a balance diagnostic in its own right. Benchmarked bounds use the same scores with $X_{-j}$ in place of $X$, and pre-trend bounds use the delta method (paper's App. C, not read). The paper notes that parametric regressions can be used instead of machine learning.

### Sensitivity statistics for routine reporting (Sec. 5.3)

Let $CI^{\max}_{1-\alpha,\bar R^2_{\Delta Y},\bar R^2_D}(\theta)$ be the widest confidence interval over all confounders with $\lvert\rho_0\rvert\le1$, $\eta^2_{\Delta Y\sim U\mid X,D=0}\le\bar R^2_{\Delta Y}$ and $1-R^2_{O_{XU}\sim O_X\mid D=0}\le\bar R^2_D$.

> [!definition] Definition: robustness values for DiD (Wang et al 2026, Sec. 5.3)
> $$
> XRV_{\theta^*,\alpha}(\theta):=\inf\big\{XRV:\theta^*\in CI^{\max}_{1-\alpha,1,XRV}(\theta)\big\},\qquad RV_{\theta^*,\alpha}(\theta):=\inf\big\{RV:\theta^*\in CI^{\max}_{1-\alpha,RV,RV}(\theta)\big\}.
> $$
> $XRV$ leaves alignment and trend strength unrestricted and reports the minimum selection strength (share of the controls' treatment-odds variation explained by $U$) at which $H_0:\theta=\theta^*$ can no longer be rejected; confounders weaker than that are logically incapable of overturning the result. $RV$ reports the minimum common strength in trends and selection.

^def-wang-rv-xrv

The paper's App. D (not read) shows that estimated $RV$ and $XRV$ are asymptotically valid lower confidence bounds. These are the DiD analogues of [[Cinelli Hazlett 2020 - Robustness Value and Extreme Scenarios]].

## Examples

> [!example] Worked example: one-line sensitivity report for a lift study (illustration, not from the paper)
> "The DiD lift is 2.1% (95% CI 0.8% to 3.4%). $RV=6\%$: an omitted market trait would need to explain 6% of the holdout markets' residual sales-trend variation and 6% of their residual treatment-odds variation to make the lift insignificant. $XRV=0.5\%$: a trait explaining under 0.5% of the odds variation cannot do so however strongly it drives trends." A reader can then compare 6% with what the strongest measured covariate explains.

## Connections

- [[Neyman Orthogonality]], [[DML Estimators for ATE and the Interactive Model]], [[Causal Machine Learning - Overview]] — the estimation framework.
- [[Doubly-Robust Estimands for ATT(g,t)]], [[Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD]] — the doubly robust DiD estimand behind $\psi_{\theta_s}$.
- [[Cinelli Hazlett 2020 - Robustness Value and Extreme Scenarios]] — RV and extreme scenarios in regression.

## See Also

- [[Wang et al 2026 - Minimum Wage Sensitivity Application]] — Table 1's RV and XRV.
