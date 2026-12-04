---
title: "Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/application
  - doc/paper
source: "[[raw/2009.10982 Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning.md]]"
source_location: "Sec. 6.1-6.2, pp. 16-18; Appendix Tables A.2-A.3, p. 26"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]"
used_by:
  - "[[Liu et al 2024 - Simulation and RHC Application]]"
aliases:
  - SUPPORT right heart catheterization proximal analysis
  - proximal proxy allocation algorithm
---

# Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications

> [!summary]
> Two re-analyses illustrate the methods. In the SUPPORT study of right heart catheterization (RHC) in ICU patients, four physiological measurements are allocated as proxies ($Z$ = PaO2/FiO2 ratio and PaCO2, $W$ = serum pH and hematocrit) and P2SLS gives an effect of -1.80 days (SE 0.43) on survival up to 30 days, against -1.25 (SE 0.28) by OLS. In a Wichita cohort of rheumatoid arthritis patients, proximal recursive least squares with $Z(j)$ = health assessment questionnaire and $W(j)$ = tender joint count estimates a stronger protective effect of methotrexate on tender joints at month 12 (-0.37) than inverse probability weighting under sequential randomization (-0.23).

## Overview

Both applications use the linear estimators of [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]] and a data-driven rule for allocating candidate proxies to the treatment-inducing and outcome-inducing buckets.

## Main Content

### 6.1 Point treatment: right heart catheterization (SUPPORT)

**Data.** The Study to Understand Prognoses and Preferences for Outcomes and Risks of Treatments (SUPPORT), on the effect of RHC during the initial care of critically ill ICU patients on survival up to 30 days (Connors et al. 1996). RHC was performed on 2184 patients within the first 24 hours of the ICU stay; 3551 were managed without it. Seventy-three covariates cover demographics (age, sex, race, education, income, insurance), estimated probability of survival, comorbidity, vital signs, physiological status and functional status. The outcome $Y$ is the number of days between admission and death or censoring at 30 days.

**Candidate proxies.** Ten physiological measurements from a blood test in the first 24 hours (serum sodium, potassium, creatinine, bilirubin, albumin, PaO2/(.01*FiO2) ratio, PaCO2, serum pH, white blood cell count, hematocrit) may carry substantial measurement error and are single snapshots of the underlying physiological state, so they can be viewed as confounding proxies. Four of them (pafi1, paco21, ph1, hema1) are strongly correlated with both treatment and outcome and are used to build $Z$ and $W$; the remaining 67 variables form $X$.

> [!definition] Definition: proxy allocation algorithm (Tchetgen Tchetgen et al 2020, Sec. 6.1)
> Treat every candidate proxy as equally likely to be a valid treatment-inducing or outcome-inducing proxy. Rank candidates by their association with the treatment (logistic regression of $A$ on $L$) and with the outcome (linear regression of $Y$ on $A$ and $L$). Then allocate in decreasing order of strength: the candidate most strongly associated with the outcome goes to $W$, the one most strongly associated with the treatment goes to $Z$, and so on, removing each allocated variable from the other list. A tie (the same variable topping both lists) is broken by prioritising one bucket or by randomising. Stop when all candidates are allocated.

^def-proximal-proxy-allocation

The algorithm gives $Z$ = (pafi1, paco21) and $W$ = (ph1, hema1). With the linear bridge $h(a,x,w)=\eta_0+\eta_aa+\eta_x'x+\eta_w'w$, $\eta_a=\beta_a=E\{h(1,X,W)-h(0,X,W)\}$, estimated by two-stage least squares through `ivreg(Y ~ A + X + W | A + X + Z, data = rhc)`.

**Results (Table A.2).**

| Variable | Proximal 2SLS estimate (SE, p) | OLS estimate (SE, p) |
|---|---|---|
| RHC | -1.80 (0.43, <0.001) | -1.25 (0.28, <0.001) |
| Age | 0.05 (0.04, 0.25) | -0.01 (0.01, 0.27) |
| Sex (female) | -1.10 (1.13, 0.33) | 0.49 (0.25, 0.05) |
| Race (black) | -0.89 (1.05, 0.40) | 0.39 (0.34, 0.25) |
| $W$: serum pH | -16.92 (8.80, 0.05) | 3.11 (1.41, 0.03) |
| $W$: hematocrit | -1.01 (0.69, 0.14) | -0.03 (0.02, 0.11) |
| $Z$: PaO2/(.01*FiO2) | (instrument) | 0.00 (0.00, 0.03) |
| $Z$: PaCO2 | (instrument) | 0.04 (0.01, 0.00) |

The table's column header reads "Recursive Proximal 2SLS". The text reports the bridge coefficient for ph1 as $\hat\eta_w=-16.92$ with standard error 8.8, "indicating moderate empirical evidence that unmeasured confounding might be biasing" the OLS estimate. The proximal estimate is substantially larger in magnitude than OLS, suggesting RHC may have an even more harmful effect on 30-day survival among critically ill ICU patients than previously documented.

### 6.2 Time-varying treatment: methotrexate in rheumatoid arthritis

**Data.** A re-analysis of Choi et al. (2002), who used a Cox marginal structural model under sequential randomization to study methotrexate (MTX) and survival. Here the endpoint is the average number of reported tender joints, a measure of disease progression, without appealing to sequential randomization. Inclusion: older than 18; at least two visits to the Wichita Arthritis Center between Jan 1, 1981 and Dec 31, 1999; rheumatoid arthritis by the 1958-1987 American College of Rheumatology criteria; no methotrexate before the first visit; survival beyond 12 months. Exposure is ever-treated versus never-treated (once started, a patient counts as on therapy for the rest of follow-up), which the authors liken to an intention-to-treat analysis giving a conservative estimate. A thousand and ten patients met the criteria; 183 were treated with MTX at month 6.

**Covariates.** Baseline: age, sex, past smoking, education, rheumatoid arthritis duration, calendar year, rheumatoid factor positivity. Time-varying: current smoking, health assessment questionnaire (haqc), number of tender joints (jc), patient's global assessment (gsc), erythrocyte sedimentation rate (esrc), number of disease-modifying antirheumatic drugs (dmrd), prednisone use (onprd2). Target: the joint effect of MTX at baseline and month 6 on tender joints at month 12.

**Comparison analysis.** A marginal structural linear model $E(Y_{\bar a})=\beta_0+\beta_a\text{cum}(\bar a)=\beta_0+\beta_a\{a(0)+a(1)\}$, fitted by inverse probability weighted least squares under sequential randomization given all baseline and time-varying covariates.

**Proximal analysis.** Proximal recursive least squares with linear bridges (28)-(29), $X$ = (age, education, sex, smoking, rheumatoid arthritis duration, calendar year). Tender joint count at baseline and month 6 is the natural outcome-inducing proxy, since tender joints at one year is the outcome. Other candidates (haqc, gsc, esrc, dmrd, rapos, onprd2) were reduced to those associated with both treatment and outcome, and the allocation algorithm gave $Z(j)$ = haqc($j$) and $W(j)$ = jc($j$).

**Results.**

| Method | Estimate of $\beta_{\bar a}$ (95% interval) |
|---|---|
| IPW least squares (needs sequential randomization) | -0.23 (-0.43, -0.02) |
| Proximal recursive least squares | -0.37 (-0.67, -0.13) |

The bridge coefficients on the tender-joint proxies, $(\hat\eta_{w,0},\hat\eta_{w,1})=(0.785, 0.524)$ with 95% intervals (0.50, 1.1) and (0.33, 0.71), are read as strong evidence of confounding bias. The authors conclude the results reinforce the potential protective effect of MTX on disease progression.

**Appendix Table A.3** reports two regressions: with dependent variable jc, mtxspan $-0.154$ (SE 0.057, p = 0.008) and fitted_jc $0.524$ (SE 0.097); with dependent variable h_1, cum_treatment $-0.188$ (SE 0.057). The table does not label which step of the algorithm each regression is, and its treatment coefficients do not match the $-0.37$ in the text; the note records both as printed.

## Examples

> [!example] How much the RHC conclusion moves
> OLS says RHC shortens survival within the 30-day window by about 1.25 days; the proximal estimate says about 1.80 days, an increase of roughly 44% in magnitude ($1.80/1.25\approx1.44$). The proximal standard error is about half as large again ($0.43/0.28\approx1.5$), the usual price of an IV-type estimator. Both intervals exclude zero. In a media analysis the analogous comparison, OLS versus P2SLS on the same covariates, shows how much a confounding proxy changes the channel coefficient and how much precision the correction costs.

## Connections

- The estimators used: [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]].
- The longitudinal identification result behind the methotrexate analysis: [[Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments]].
- Marginal structural models and IPW under sequential randomization, the comparison method: [[Time-Varying Treatments and G-computation]].

## See Also

- [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] — the paper on one page.
- [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] — later proximal estimators.
