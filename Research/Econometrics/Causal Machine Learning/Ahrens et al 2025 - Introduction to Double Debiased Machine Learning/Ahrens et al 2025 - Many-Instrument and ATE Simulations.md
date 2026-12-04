---
title: "Ahrens et al 2025 - Many-Instrument and ATE Simulations"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/machine-learning
  - topic/treatment-effects
  - type/example
  - doc/paper
source: "[[raw/2504.08324 Ahrens et al 2025 - Introduction to Double Debiased Machine Learning.md]]"
source_location: "Sec. 4 intro and 4.1, Table 2, Fig. 1, footnotes 11-12, pp. 24-26; Sec. 4.2, eq. (20), Table 3, Fig. 2, footnotes 13-14, pp. 27-29"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Ahrens et al 2025 - Introduction to Double Debiased Machine Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]]"
  - "[[Ahrens et al 2025 - Table of Neyman Orthogonal Scores]]"
  - "[[Instrumental Variables]]"
used_by:
  - "[[Ahrens et al 2025 - Implementation Guidance and Caveats]]"
aliases:
  - DML many-instruments simulation
  - 401(k)-calibrated ATE simulation
---

# Ahrens et al 2025 - Many-Instrument and ATE Simulations

> [!summary]
> Two Monte Carlo designs isolate the two biases. **Many instruments** (200 instruments, 6 relevant): every estimator uses an orthogonal score, so only cross-fitting differs. The two estimators without cross-fitting (2SLS and a boosted-tree first stage) have bias of about 0.32-0.37 and **zero** coverage; split-sample IV and DML with boosted trees have small bias and coverage 0.938 and 0.959. **ATE calibrated to 401(k) data** (true ATE about 6,889): random-forest nuisances with IPW or regression adjustment are badly biased (595-756) whether or not they are cross-fitted, while DML (AIPW score plus cross-fitting) has bias 47.3 and coverage 0.945. AIPW without cross-fitting has bias 142.0 and coverage 0.911.

## Overview

Section 4 is the tutorial's argument that both ingredients of DML are needed and that which one matters most depends on the problem: overfitting bias dominates in the first design, regularization bias in the second (p. 24). The underlying concepts are in [[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]].

## Main Content

### Design 1: many instruments (Sec. 4.1)

**Model.** $Y=\theta_0D+\varepsilon$, $D=g_0(Z)+\nu$, with $(\varepsilon,\nu)$ independent of $Z$. There are $p=200$ instruments, $\theta_0=0$, $g_0(Z)=Z'\pi_0$ with the first six entries of $\pi_0$ equal to 0.1 and the rest zero. $Z\sim N(0_p,0.4I_p+0.6\iota\iota')$; $(\varepsilon,\nu)$ is bivariate normal with unit variances and covariance 0.6 (footnote 11). OLS is biased upward by about 0.5. This is the classical many-instruments problem (Bekker 1994): a flexible first stage overfits the endogenous noise $\nu$, which is correlated with $\varepsilon$.

**Estimators**, all using the orthogonal IV score of Table 1 row (iii): oracle IV (known $g_0$); 2SLS on all 200 instruments; IV with a boosted-tree first stage fitted on the full sample; split-sample IV (SSIV, a linear first stage with 5-fold cross-fitting); DML with a boosted-tree first stage and 5-fold cross-fitting. Boosting used maximum depth 4, learning rate 0.1 and early stopping on a 20% validation set. DML with a linear first stage is SSIV in the sense of Angrist & Krueger (1995) and Angrist, Imbens & Krueger (1999); footnote 12 notes that Angrist and Krueger split once into two halves without cross-fitting, and that DML with a linear first stage and $K=n$ is jackknife IV.

> [!theorem] Table 2: many-instrument simulation ($n=1000$, 1000 replications)
> | Estimator | Bias | Median bias | SD | 95% coverage |
> |---|---|---|---|---|
> | Oracle IV | -0.0076 | -0.0036 | 0.0773 | 0.9570 |
> | 2SLS | 0.3228 | 0.3199 | 0.0447 | 0.0000 |
> | Boosted trees (no cross-fitting) | 0.3738 | 0.3751 | 0.0370 | 0.0000 |
> | Split-sample IV | -0.0325 | -0.0172 | 0.1725 | 0.9380 |
> | DML with boosted trees | -0.0201 | -0.0051 | 0.1075 | 0.9590 |
>
> Coverage uses homoskedastic standard errors.

^thm-table2-many-iv

**Reading.** Both full-sample estimators never covered the truth in 1000 replications, even though their scores are orthogonal. The two cross-fitted estimators are close to unbiased with near-nominal coverage, and DML with boosted trees is clearly more precise than SSIV (SD 0.108 vs 0.173) because the regularised, flexible first stage uses the six relevant instruments better than unregularised OLS on 200. The authors' conclusion is that "choice of learner can matter substantially in practice" (p. 26).

### Design 2: ATE calibrated to 401(k) data (Sec. 4.2)

**Calibration.** The design mimics Poterba, Venti & Wise (1995): $D$ is 401(k) eligibility, $Y$ net financial assets, $X$ age, income, education, family size, two-earner status, home ownership and other pension coverage, 9,915 observations. Footnote 13: $r_0$ and $\ell_0$ are estimated once by random forests (1000 trees, minimum node size 10) on the real data; simulated treatments are $d\sim\text{Bernoulli}(\hat r(x))$ and outcomes $y=\hat\ell(d,x)+\varepsilon$ with normal noise whose variance differs by treatment group. The true ATE is about 6,889.

**Estimators.** Three scores (IPW, AIPW, regression adjustment $m_{\text{RA}}=\ell(1,X)-\ell(0,X)-\theta$), each with and without cross-fitting, nuisances by random forest (1000 trees, maximum depth 8 for the outcome and 4 for the propensity), $K=10$. "DML" is AIPW with cross-fitting. Intervals for DML and AIPW use (19); intervals for IPW and RA use the infeasible simulation standard deviation.

> [!theorem] Table 3: ATE simulation (10,000 replications)
> | | DML | RA, cross-fit | IPW, cross-fit | AIPW | RA | IPW |
> |---|---|---|---|---|---|---|
> | Orthogonal | yes | no | no | yes | no | no |
> | Cross-fit | yes | yes | yes | no | no | no |
> | Bias | 47.3 | 594.9 | 756.4 | 142.0 | 644.0 | 747.3 |
> | Median bias | 60.8 | 597.8 | 755.1 | 154.7 | 647.1 | 745.6 |
> | MAD | 502.2 | 701.1 | 923.7 | 508.8 | 734.4 | 914.9 |
> | SD | 627.4 | 606.2 | 841.7 | 619.2 | 604.7 | 837.3 |
> | Coverage | 0.945 | 0.834 | 0.851 | 0.911 | 0.815 | 0.853 |

^thm-table3-ate

**Reading.** Cross-fitting does almost nothing for the non-orthogonal scores (RA bias 644 to 595, IPW 747 to 756): their problem is regularization bias, which only an orthogonal score removes. DML is nearly unbiased, more concentrated than IPW and about as dispersed as RA (Fig. 2). AIPW without cross-fitting undercovers (0.911); footnote 14 adds that with the simulation standard deviations DML and AIPW coverage would be 0.948 and 0.945, so part of AIPW's shortfall comes from the variance estimate.

### What the pair of designs shows

| | Many instruments | 401(k) ATE |
|---|---|---|
| Dominant bias | overfitting | regularization |
| Decisive ingredient | cross-fitting | orthogonal score |
| Learner effect | boosted trees beat a linear first stage within cross-fitting | random forests fine once the score is orthogonal |

## Examples

> [!example] Example: the scale of the 401(k) bias
> Against a true ATE of about 6,889, regression adjustment with a cross-fitted random forest is off by about 595 on average, roughly 9% of the effect, and its interval (even with the infeasible true SD) covers only 83% of the time. DML's average error of 47.3 is under 1% of the effect. For a lift study, a 9% systematic overstatement of incrementality would carry straight into ROI.

## Connections

- Many-instrument bias and 2SLS: [[Instrumental Variables]].
- Propensity weighting and regression adjustment as non-orthogonal special cases: [[Propensity Score and the Balancing Property]], [[DML Estimators for ATE and the Interactive Model]].
- The 401(k) data also appear in the 2018 DML applications summarised in [[Causal Machine Learning - Overview]].

## See Also

- [[Ahrens et al 2025 - Hospital Admission and Split Variability]]
- [[Ahrens et al 2025 - Monopsony, Learner Choice and Stacking]]
