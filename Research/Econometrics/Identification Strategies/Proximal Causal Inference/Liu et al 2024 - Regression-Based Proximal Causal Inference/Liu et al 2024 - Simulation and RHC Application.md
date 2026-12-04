---
title: "Liu et al 2024 - Simulation and RHC Application"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/application
  - doc/paper
source: "[[raw/2402.00335 Liu et al 2024 - Regression-Based Proximal Causal Inference.md]]"
source_location: "Sec. 3 and Table 1, pp. 8-9; Sec. 4, p. 9; Appendix A.8, Eqs. (96)-(99), Figure 3 and Table 3, Appendix pp. 33-35"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Liu et al 2024 - Regression-Based Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]]"
  - "[[Liu et al 2024 - Link Combinations, Inference and Software]]"
  - "[[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]]"
used_by: []
aliases:
  - Liu et al 2024 RHC binary analysis
  - proximal logistic simulation
---

# Liu et al 2024 - Simulation and RHC Application

> [!summary]
> A simulation with binary $Y$ and $W$ generated exactly from the logistic proximal models shows the two-stage logistic estimator is close to unbiased from $N=250$ and has near-nominal bootstrap coverage from $N=500$, while a naive regression that ignores $U$ is biased by roughly $-0.55$ to $-0.7$ on the log odds ratio scale. Re-analysing the SUPPORT right heart catheterization (RHC) data with a **binary** outcome (alive at day 30) and a four-category outcome proxy built from pH and hematocrit, the proximal estimate is a log odds ratio of $-0.40$ (95% CI $-0.56$ to $-0.26$), against $-0.36$ ($-0.51$ to $-0.21$) from a standard logistic regression adjusting for all covariates. As with the continuous-outcome P2SLS, the proximal estimate suggests RHC is somewhat more harmful than conventional adjustment implies.

## Overview

The simulation tests the logit-link case of [[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]], the hardest of the matched cases. The application revisits the data set used in [[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]], so the continuous and binary versions can be compared.

## Main Content

### Simulation design (Appendix A.8)

The data follow Assumption 3 (the logistic models (96)-(97), identical to (16)-(17)). Generating $U$ consistently with the baseline-stratum location shift is not straightforward, because the error distribution in the stratum $Y=0,W=0$ induces the distribution of $U$ in the other strata. The authors derive $f(U\mid A,Z)$ through the odds-ratio parametrization (98) and sample it by accept-reject.

1. $A$ and $Z$ independent $N(0,0.5)$ (as printed; the paper does not say whether 0.5 is the variance or the standard deviation).
2. $U\mid A,Z$ from (98), with $m(A,Z)=E[U\mid A,Z,Y=0,W=0]=-0.4+0.8A+1.2Z-AZ$ and $\varepsilon\sim\text{Logistic}(0,0.3)$.
3. $(Y,W)$ from the four-level multinomial $f(Y,W\mid U,A,Z)\propto\exp\{Y(\beta_0+\beta_aA+\beta_uU)\}\exp\{W(\alpha_0+\alpha_uU)\}\exp\{\beta_wYW\}$ (99), with $\beta_0=-1.4$, $\beta_a=1.2$, $\beta_u=-0.7$, $\beta_w=\alpha_y=0.5$, $\alpha_0=-0.8$, $\alpha_u=0.5$.

Sample sizes $N\in\{250,500,1000,1500\}$, 500 repetitions each. Three estimators of $\beta_a$: a naive regression $Y\sim A+W$ that ignores $U$; the two-stage estimator of Sec. 2.4; and an oracle regression $Y\sim A+W+U$ that uses the unobserved $U$. The appendix calls the naive and oracle fits "linear regression models"; with a binary outcome and a target on the log odds ratio scale they are presumably logistic regressions, which the note does not verify. Inference uses the percentile bootstrap with 300 resamples: the bootstrap SE is the standard deviation of the 300 estimates and the 95% CI is their 2.5% and 97.5% quantiles.

### Simulation results (Table 3 and Figure 3)

| $N$ | Bias | Empirical SE | Bootstrap SE | Coverage of 95% CI |
|---|---|---|---|---|
| 250 | -0.07 | 0.55 | 0.88 | 0.97 |
| 500 | 0.02 | 0.49 | 0.61 | 0.95 |
| 1000 | 0.00 | 0.31 | 0.33 | 0.95 |
| 1500 | 0.02 | 0.27 | 0.28 | 0.94 |

These are for the two-stage estimator. Figure 3 shows the naive estimator's bias centred around $-0.55$ to $-0.7$ at every $N$ (read from the box plots), and the oracle and two-stage estimators centred at zero, the two-stage one with a wider spread because it pays for not observing $U$. At $N=250$ the bootstrap SE overstates the empirical SE (0.88 vs 0.55), so coverage is conservative; by $N=1000$ the two agree, consistent with the asymptotics in [[Liu et al 2024 - Link Combinations, Inference and Software]].

### RHC application (Sec. 3)

The SUPPORT study is a prospective cohort of 5735 critically ill patients at five medical centres; the question is the effect of RHC in the first 24 hours of ICU care on 30-day survival. Seventy-three covariates are available, including ten physiological blood measurements that can serve as proxies (sodium, potassium, creatinine, bilirubin, albumin, PaO2/FiO2 ratio, PaCO2, arterial pH, white blood cell count, hematocrit). Following Tchetgen Tchetgen et al.:

| Role | Variable |
|---|---|
| $Y$ | binary: alive at day 30 |
| $A$ | binary: RHC in first 24 hours |
| $Z$ | PaO2/FiO2 ratio (`pafi1`), PaCO2 (`paco21`) |
| $W$ | polytomous: pH (`ph1`) and hematocrit (`hema1`), each dichotomised at its median; $W=0$ both low, $W=1$ pH high only, $W=2$ hematocrit high only, $W=3$ both high |
| $X$ | the remaining 68 covariates, including age, sex and the other physiological measurements |
| $U$ | disease severity |

The first stage is a polytomous logistic regression $W\sim A+Z+X+Y$; the fitted $\sum_{k=1}^3\operatorname{logit}\hat\Pr(W=k\mid A,Z,X,Y=0)$ enters a second-stage logistic regression of $Y$ on $A$, the control variable, $X$ and $W$ (the row "Binary $Y$, Polytomous $W$" of the A.1 table).

| Analysis | Estimate | 95% CI |
|---|---|---|
| Proximal two-stage logistic (log odds ratio, survival) | -0.40 | (-0.56, -0.26) |
| Standard logistic regression adjusting for all covariates including $Z$, $X$ and the $W$ categories | -0.36 | (-0.51, -0.21) |
| Continuous outcome (survival days up to 30), P2SLS | -1.80 days | (-2.64, -0.96) |
| Continuous outcome, OLS | -1.25 days | (-1.80, -0.70) |

The authors read the binary result as a decrease of 0.40 in the log odds of 30-day survival with RHC, with "slight attenuation" in the standard analysis. Both the continuous and the binary proximal analyses move the estimate further from zero than conventional adjustment.

### Discussion and limitations (Sec. 4)

- Nonparametric PCI is more general but requires solving ill-posed integral equations; the regression approach avoids that at the price of parametric models.
- The proxy allocation follows the ad hoc choice of Tchetgen Tchetgen et al., who checked robustness by permuting the roles of $Z$ and $W$. That approach has no formal guarantees; the DANCE algorithm for structural linear models (Kummerfeld, Lim and Shi) is cited as initial progress on choosing proxies from data.
- No treatment-by-unmeasured-confounder interaction is allowed on the GLM scale. More flexible methods handle such interactions at a computational cost.
- Right-censored survival outcomes are left for future work.

## Examples

> [!example] Reading the two RHC scales together (illustrative arithmetic, not from the paper)
> A log odds ratio of $-0.40$ is an odds ratio of $e^{-0.40}\approx0.67$ for 30-day survival. If survival without RHC were 70% for a patient (odds $0.7/0.3\approx2.33$), the odds with RHC would be about $1.56$, a survival probability of about 61%, a drop of about 9 percentage points for that patient. The standard estimate $e^{-0.36}\approx0.70$ gives about 62%. The gap between the two methods is small on this scale; it is larger on the days scale ($-1.80$ vs $-1.25$), which uses the full 30-day survival time rather than a binary cut.

## Connections

- The estimator tested: [[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]]; the variance theory the simulation checks: [[Liu et al 2024 - Link Combinations, Inference and Software]].
- The continuous-outcome analysis of the same data and the proxy allocation: [[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]].
- Another proximal simulation-plus-application note: [[Shi et al 2021 - Simulations and German Reunification]].

## See Also

- [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] — the paper on one page.
