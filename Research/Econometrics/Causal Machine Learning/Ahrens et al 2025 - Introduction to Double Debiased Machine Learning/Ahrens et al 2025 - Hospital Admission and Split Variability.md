---
title: "Ahrens et al 2025 - Hospital Admission and Split Variability"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/machine-learning
  - topic/treatment-effects
  - type/application
  - doc/paper
source: "[[raw/2504.08324 Ahrens et al 2025 - Introduction to Double Debiased Machine Learning.md]]"
source_location: "Sec. 5 intro, p. 29; Sec. 5.1, eqs. (21)-(23), footnotes 15-17, pp. 30-33; Table 4, p. 34; Sec. 5.2, eq. (24), Fig. 3, pp. 33-35"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Ahrens et al 2025 - Introduction to Double Debiased Machine Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]]"
  - "[[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]]"
  - "[[Doubly-Robust Estimands for ATT(g,t)]]"
  - "[[Difference-in-Differences with Multiple Time Periods - Overview]]"
  - "[[Cross-Fitting and Sample Splitting]]"
used_by:
  - "[[Ahrens et al 2025 - Implementation Guidance and Caveats]]"
aliases:
  - DML for staggered adoption DiD
  - DML group-time ATT with median aggregation
---

# Ahrens et al 2025 - Hospital Admission and Split Variability

> [!summary]
> Section 5 uses DML to estimate Callaway-Sant'Anna group-time ATTs of a first hospital admission on out-of-pocket medical spending, using 656 households from waves 7-11 of the Health and Retirement Study (the Dobkin et al. 2018 setting, sample as in Sun & Abraham 2021). Each $\mathrm{ATT}(g,t)$ is an ATT under conditional unconfoundedness for a differenced outcome, so it takes Hahn's efficient ATT score with three nuisances, estimated by random forests with $K=15$ folds. Five random splits give visibly different estimates (group 9's first-period effect ranges from 3204 to 3486, about 30% of its standard error), so the authors aggregate by the median with a variance that adds the spread across splits. Hospitalization raises spending sharply in the period after admission for all three cohorts. Covariate adjustment matters (group 9, wave 10: parametric AIPW 2534 vs DML 937), and in thin cells DML is much less precise than the parametric estimator.

## Overview

The DiD theory is in [[Difference-in-Differences with Multiple Time Periods - Overview]] and the doubly robust $\mathrm{ATT}(g,t)$ estimands in [[Doubly-Robust Estimands for ATT(g,t)]]. What this section adds is (a) the group-time ATT written as a DML score, (b) a demonstration that the random split is a material source of variation, and (c) the median-aggregation rule as practice. Median aggregation over splits is also described in [[Cross-Fitting and Sample Splitting]].

## Main Content

### Target and identification (Sec. 5.1)

Let $G_i$ be the period of a household's first admission, with potential outcomes $Y_{it}(0)$ and $Y_{it}(g)$, so $Y_{it}=Y_{it}(0)+\sum_{g=2}^T(Y_{it}(g)-Y_{it}(0))1\{G_i=g\}$. The target (eq. (21)) is
$$
\theta_0^{(g,t)}=\mathbb E\big[Y_{it}(g)-Y_{it}(0)\mid G_i=g\big].
$$
Under parallel trends conditional on age, gender, race and education, with the not-yet-hospitalized as comparison group,
$$
\theta_0^{(g,t)}=\mathbb E[\Delta_gY_{it}\mid G=g]-\mathbb E\big[\mathbb E[\Delta_gY_{it}\mid G\neq g,G>t,X]\,\big|\,G=g\big],\qquad \Delta_gY_{it}=Y_{it}-Y_{i,g-1}.
$$
Under no anticipation $\theta_0^{(g,t)}=0$ for $t<g$, which gives a pre-trend check. Each $(g,t)$ is thus an ATT with a differenced outcome, and Hahn (1998) gives its efficient score.

> [!definition] Group-time ATT score (eq. (22))
> $$
> m^{(g,t)}=\frac{1\{G=g\}\big(\Delta_gY-\ell^{(g,t)}(X)\big)}{\pi^g}-\frac{q(X)\,1\{G\neq g\}1\{G>t\}\big(\Delta_gY-\ell^{(g,t)}(X)\big)}{\pi^g\,(1-q(X))}-\frac{1\{G=g\}}{\pi^g}\,\theta ,
> $$
> with $q_0(X)=P(G=g\mid X,\{G=g\}\cup\{G>t\})$, $\ell_0^{(g,t)}(X)=\mathbb E[\Delta_gY\mid G\neq g,G>t,X]$ and $\pi_0^g=P(G=g)$. Footnote 16 credits Callaway & Sant'Anna (2021), Chang (2020) for DML in the two-group two-period DiD, and Sant'Anna & Zhao (2020).

^def-gt-att-score

### Implementation choices

- **Why ML at all.** Fully interacting the eight discrete control categories gives 3,072 indicators, more than the number of households, so a saturated parametric model is infeasible.
- **Folds.** $K=15$, larger than the usual 5-10 rule of thumb from the cross-validation literature, because per-cell samples are small.
- **Learner.** Random forest, 1000 trees, minimum node size 10.
- **Repetitions.** Five random partitions (Table 4, columns 1-5).

### Split-to-split variability and median aggregation

For group 9's first post-admission period (176 treated, 228 untreated households), the five estimates run from 3204 to 3486, a spread of about 30% of the standard error. The authors recommend replicating DML several times; a large spread across splits may signal that asymptotic approximations are unreliable (heavy tails, poor overlap, unstable nuisance estimates) or that the learner is unstable. They suggest reporting every replication, for example in an appendix.

> [!definition] Median aggregation over $S$ splits (eq. (23))
> $$
> \hat\theta_{\text{median}}=\operatorname{median}\{\hat\theta_s\}_{s=1}^S,\qquad \widehat{\operatorname{se}}_{\text{median}}=\sqrt{\operatorname{median}\big\{\widehat{\operatorname{se}}_s^{\,2}+(\hat\theta_s-\hat\theta_{\text{median}})^2\big\}_{s=1}^S},
> $$
> applied elementwise for vectors. Footnote 17: Chernozhukov et al. (2018) also allow mean aggregation; there is no formal argument for either, and the rule is a heuristic.

^def-median-aggregation-ahrens

### Table 4 (selected cells)

Estimates (standard errors) of $\mathrm{ATT}(g,t)$; the period $g-1$ is the reference (zero). "Median" is column (6); "Const." is the parametric estimator of Sant'Anna & Zhao (2020) without controls (column 7); "AIPW" is their parametric doubly robust estimator with controls, logit propensity and linear outcome model (column 8).

| Group, wave | Range over 5 splits | Median (DML) | Const. | Param. AIPW |
|---|---|---|---|---|
| 8, wave 8 | 2442.9 to 2592.9 | 2478 (798.8) | 3028.6 (913.5) | 2200.5 (839) |
| 8, wave 9 | 466 to 626.8 | 519.9 (602.8) | 1247.7 (860.7) | -14.3 (681) |
| 8, wave 10 | 614.8 to 803 | 723.7 (599.9) | 800.1 (1007.5) | 998.9 (570.2) |
| 9, wave 7 (pre) | 1324.4 to 1412 | 1358.5 (994.1) | 170 (1128.4) | 1717.8 (1324.8) |
| 9, wave 9 | 3204.5 to 3485.6 | 3280.4 (941.9) | 3324.4 (958.8) | 3789.9 (1338.6) |
| 9, wave 10 | 904.6 to 1059.8 | 936.9 (433.7) | 106.8 (650.7) | 2533.6 (421.7) |
| 10, wave 7 (pre) | -1856.9 to -577.4 | -1491.7 (2223.3) | 591 (1268.9) | 1221.5 (1126.7) |
| 10, wave 8 (pre) | 209 to 249.5 | 235.4 (1019.2) | 410.6 (1027.1) | 246.7 (1026.2) |
| 10, wave 10 | 2343.6 to 2731.1 | 2690.2 (1260.2) | 3091.5 (995.4) | 3796.1 (931.6) |

**Findings.**
- In the period right after admission, spending rises substantially and significantly for all three cohorts (groups 8, 9, 10).
- **Comparison with parametric AIPW** (p. 33). If both parametric nuisance models are correct, Sant'Anna-Zhao is first-order equivalent to DML; if one is wrong, inference stays valid with some efficiency loss; if both are wrong, it is inconsistent. The authors suggest running the other estimator as a robustness check.
- **Covariates matter.** The no-control column differs materially from both adjusted columns, and the two adjusted estimators can disagree: group 9 in wave 10 is 2534 (se 422) parametrically and 937 (se 434) by DML.
- **Thin cells.** Group 10 in wave 7 (a pre-period) gives DML -1492 (2223) against parametric 1222 (1127).

### Dynamic effects (Sec. 5.2)

> [!definition] Event-time aggregation (eq. (24))
> $$
> \tau_0^{(e)}=\sum_{g\in\mathcal G}1\{g+e\le T\}\,P(G=g\mid G+e\le T)\,\theta_0^{(g,g+e)},
> $$
> with the cohort probabilities estimated by binning.

^def-event-time-aggregation-ahrens

Figure 3: no significant pre-treatment effects, a large significant increase immediately after admission, DML and parametric AIPW similar overall, and small variation across splits. At event time $-3$ only group 10 contributes (163 treated, 65 never-treated), and DML is much less precise than the parametric estimator there; the authors' reading is that functional-form restrictions shape inference when data are limited, so DML serves as a robustness check. Other learners reported on the companion website give similar answers (random forest with minimum node 100: first-period effect 2903, se 497; minimum node 1: 2666, se 571; no pre-treatment estimate significant at 5%), in contrast with Section 6, where the learner matters a great deal.

## Examples

> [!example] Example: what median aggregation does to the standard error
> (Arithmetic on the paper's reported spread.) If the five estimates for group 9's first period were spread around a median of 3280 with a typical deviation of about 100 and a per-split standard error of about 1000, the aggregated variance adds roughly $100^2=10{,}000$ to a per-split variance near $1{,}000{,}000$, about 1%. The penalty for split noise is small here because the spread is small relative to sampling error; if it were comparable, the aggregated standard error would grow noticeably, which is the intended warning.

## Connections

- Staggered designs, TWFE pitfalls and comparison groups: [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]], [[Event Study Designs and Dynamic Treatment Effects]].
- The doubly robust ATT(g,t) estimands of Callaway-Sant'Anna and Sant'Anna-Zhao: [[Doubly-Robust Estimands for ATT(g,t)]].
- Uniform bands for event-study aggregates: [[Simultaneous Inference via Multiplier Bootstrap]].
- Median aggregation in the 2018 paper: [[Cross-Fitting and Sample Splitting]].

## See Also

- [[Ahrens et al 2025 - Monopsony, Learner Choice and Stacking]] — the contrasting case where learner choice dominates.
- [[Ahrens et al 2025 - Implementation Guidance and Caveats]]
