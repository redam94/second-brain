---
title: "Ahrens et al 2025 - Monopsony, Learner Choice and Stacking"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/machine-learning
  - topic/treatment-effects
  - type/application
  - doc/paper
source: "[[raw/2504.08324 Ahrens et al 2025 - Introduction to Double Debiased Machine Learning.md]]"
source_location: "Sec. 1, pp. 1-2; Sec. 6, Table 5, footnotes 18-19, pp. 35-38; Table 6 and closing discussion, pp. 38-39; Sec. 2.3.2 on cross-fitted residuals, p. 21"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Ahrens et al 2025 - Introduction to Double Debiased Machine Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Ahrens et al 2025 - Two Nuisance Biases and the DML Algorithm]]"
  - "[[Regularization Bias and the Partially Linear Model]]"
  - "[[Stacking and Predictive Model Averaging]]"
used_by:
  - "[[Ahrens et al 2025 - Implementation Guidance and Caveats]]"
aliases:
  - DML with text controls (MTurk monopsony)
  - CVC test for DML learner selection
  - stacking nuisance learners in DML
---

# Ahrens et al 2025 - Monopsony, Learner Choice and Stacking

> [!summary]
> Section 6 reanalyses Dube et al. (2020), who estimate the labour-supply elasticity facing employers on Amazon Mechanical Turk with a partially linear model whose controls are high-dimensional task characteristics, mostly text. The authors replace the original text features with fine-tuned DeBERTa v3 embeddings and run DML with 12 learners. Point estimates range from **-3.9 to 2.1**. The learners differ hugely in cross-fitted $R^2$: the three XGBoost specifications reach about 85% for the outcome and 74% for the treatment and agree on an elasticity of 0.040-0.061 (se about 0.022), while the neural networks predict almost nothing and give wild estimates. The cross-validation with confidence (CVC) test keeps only two XGBoost learners; stacking by constrained least squares puts all weight on the XGBoost learners and gives $\hat\theta=-0.0544$ (se 0.0198), consistent with Dube et al.'s range. Lesson: the best learner is rarely known in advance and need not be the same for each nuisance, so try a diverse set and let predictive diagnostics choose or combine.

## Overview

This is the tutorial's running example (it opens the paper) and its strongest evidence that learner choice can be first-order. It is the counterpoint to Chernozhukov et al.'s Pennsylvania bonus example recorded in [[Causal Machine Learning - Overview]], where seven learners gave almost the same answer.

## Main Content

### Data and model

- **Setting.** A cross-section of MTurk tasks (data from Ipeirotis 2010), $N=258{,}352$.
- **Model.** Partially linear, $Y=\theta_0D+g_0(X)+\varepsilon$, as in [[Regularization Bias and the Partially Linear Model]]. $Y$ is the log time until a task is filled, $D$ the log reward, and $X$ high-dimensional task characteristics. $\theta_0$ is the negative of the labour-supply elasticity facing the requester, a measure of monopsony power.
- **Controls.** Dube et al. combined hand-engineered features (allotted time, regex patterns, keyword counts, text lengths) with Doc2Vec, topic distributions and n-grams. The reanalysis keeps the hand-engineered features and replaces the text representations with embeddings from DeBERTa v3 fine-tuned by LoRA (footnote 18). Fine-tuning is done separately for the outcome and the treatment within each cross-fitting iteration.
- **DML settings.** $K=3$ folds formed by recruiter (requester), $S=5$ repetitions with median aggregation, standard errors clustered by recruiter, implemented with the R package ddml (glmnet, ranger, xgboost, keras). Footnote 19: an online appendix shows results with $K=5$ and with the dependence ignored.

### Table 5: twelve learners

| Learner | $\hat\theta$ (se) | Cross-fit $R^2$ outcome | Cross-fit $R^2$ treatment | CVC p outcome | CVC p treatment | Stack weight outcome | Stack weight treatment |
|---|---|---|---|---|---|---|---|
| (1) OLS | 0.7548 (2.3904) | .0643 | .2751 | .0696 | .1024 | 0 | 0 |
| (2) CV-Lasso | -0.0082 (1.3546) | .1471 | .3286 | .0464 | .0844 | .0007 | 0 |
| (3) CV-Ridge | 0.6370 (3.0233) | .0624 | .2834 | .0672 | .0528 | .0007 | 0 |
| (4) RF1 | -0.1938 (0.1344) | .1208 | .4836 | 0 | 0 | 0 | 0 |
| (5) RF2 | -0.1892 (0.1372) | .1169 | .4823 | 0 | 0 | 0 | 0 |
| (6) RF3 | -0.1812 (0.1412) | .1161 | .4817 | 0 | 0 | .0060 | 0 |
| (7) XGB1 | -0.0493 (0.0338) | .8520 | .7366 | 0 | 0 | .2371 | .2800 |
| (8) XGB2 | -0.0397 (0.0221) | .8622 | .7472 | .2004 | .4000 | .3354 | .3626 |
| (9) XGB3 | -0.0614 (0.0224) | .8636 | .7460 | .8000 | .5996 | .4159 | .3372 |
| (10) NN1 | -0.0096 (1.8719) | .0378 | .0260 | .0892 | .1000 | .0028 | .0001 |
| (11) NN2 | -3.9293 (3.1104) | .0108 | .1629 | .0788 | .0980 | .0005 | .0138 |
| (12) NN3 | 2.0811 (3.2329) | .0140 | .2164 | .1248 | .0880 | .0010 | .0062 |

Specifications: RF1 600 trees; RF2 and RF3 600 trees with minimum terminal node size 500 and 2000; XGB1 800 trees with early stopping after 10 rounds; XGB2 and XGB3 800 trees with minimum node size 500 and 2000; NN1-NN3 three feed-forward architectures. Only XGB3 carries a significance star in Table 5.

### Three diagnostic and selection tools

**1. Cross-fitted $R^2$.** Because cross-fitted residuals are $K$-fold cross-validation errors (p. 21), out-of-sample $R^2$ for each nuisance is free. Here it separates the learners cleanly: XGBoost about 85% (outcome) and 74% (treatment); the neural networks below 4% and 22% and with unstable estimates.

> [!definition] Cross-validation with confidence (CVC) test (Lei 2020)
> For each candidate learner, test $H_0$: this learner has the lowest predictive risk among the candidates, against the alternative that some other learner has lower risk. The learners with p-value above a threshold (typically 0.1 or 0.2) form a confidence set for the best learner.

^def-cvc-test

At threshold 0.2, only XGB2 and XGB3 are retained, for both the outcome and the treatment.

**2. Stacking (model averaging).** Following Wolpert (1996), Breiman (1996) and the "super learner" of van der Laan, Polley & Hubbard (2007), combine learners with weights chosen to minimise cross-validated prediction error. Weights can be re-estimated within each cross-fitting step or, more cheaply, estimated once on the full sample by regressing the outcome (or treatment) on the cross-fitted predictions (the paper cites its authors' companion study, Ahrens et al. 2025, on model averaging and DML). Here weights come from constrained least squares (non-negative, summing to one), estimated once on the full sample, and they fall almost entirely on the three XGBoost specifications.

**3. Single best and CVC-restricted averaging.** Pick the learner with the best cross-fitted $R^2$ for each nuisance, or average equally over the CVC set.

> [!theorem] Table 6: estimates after learner selection or averaging
> | Approach | $\hat\theta$ (se) | Cross-fit $R^2$ outcome | Cross-fit $R^2$ treatment |
> |---|---|---|---|
> | Stacking | -0.0544 (0.0198) | .8712 | .7576 |
> | Single best | -0.0601 (0.0182) | .8643 | .7498 |
> | CVC set | -0.0589 (0.0265) | .8643 | .6620 |
>
> Same settings as Table 5 ($K=3$, $S=5$, recruiter folds, clustered standard errors). All three agree with each other and with Dube et al.'s (2020) elasticities of 0.0299 to 0.198 across samples.

^thm-table6-stacking

### Takeaways stated by the authors (p. 39)

- The best learner is rarely known ex ante, and there is no reason the same learner should be best for each nuisance.
- Use a diverse set of learners; use cross-fitted $R^2$, the CVC test and model averaging to choose among or combine them.
- Related evidence they cite: calibrated simulations in Ahrens et al. (2025), Wüthrich & Zhu (2023), Giannone, Lenza & Primiceri (2021), Angrist & Frandsen (2022), Bach et al. (2024).

## Examples

> [!example] Example: reading Table 5 without the $R^2$ columns
> (Reading of the table.) A researcher who tried only OLS, ridge and a neural network would see estimates of 0.75, 0.64 and -3.93 with standard errors of 2-3, and might conclude the elasticity is unidentified. A researcher who tried only random forests would report about -0.19 with a standard error of 0.13, three times the stacked value. Only with the cross-fitted $R^2$ column does it become clear that those learners barely predict the outcome (6-15%) and that the XGBoost answers deserve the weight.

## Connections

- Stacking in general, and its relation to Bayesian model averaging: [[Stacking and Predictive Model Averaging]].
- An ad-spend DML study with many observed confounders: [[Dillon et al - Observed Confounding and Double ML for Ad Spend]].
- The contrasting 2018 evidence that learners agree: [[Causal Machine Learning - Overview]].
- Out-of-sample evaluation when data are dependent: [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview]].

## See Also

- [[Ahrens et al 2025 - Implementation Guidance and Caveats]]
- [[Ahrens et al 2025 - Many-Instrument and ATE Simulations]] — where the learner also mattered within cross-fitting.
