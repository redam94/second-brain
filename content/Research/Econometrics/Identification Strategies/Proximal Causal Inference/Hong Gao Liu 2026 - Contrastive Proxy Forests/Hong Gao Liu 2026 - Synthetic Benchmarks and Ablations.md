---
title: "Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/application
  - doc/paper
source: "[[raw/2611.32708 Hong Gao Liu 2026 - Contrastive Proxy Forests.md]]"
source_location: "Secs. 6.1-6.6, Figs. 2-3, Tables 1-4 (pp. 4-7); App. C Table 6 (p. 18); App. D Tables 7-20 (pp. 19-23); App. E Table 21 and computing cost (pp. 22-24); App. F (p. 24)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Hong Gao Liu 2026 - Contrastive Proxy Forests"
doc_type: paper
status: ingested
depends_on:
  - "[[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]]"
  - "[[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]]"
  - "[[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]]"
used_by:
  - "[[Hong Gao Liu 2026 - MIMIC-IV and NHANES Trial Benchmarks]]"
aliases:
  - CPF synthetic benchmark
  - CPF style sweep
  - raw records versus learned proxies
---

# Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations

> [!summary]
> Synthetic survival data replace the tabular proxies of the NC-CSF design with two records: a token sequence (notes) and a waveform (ECG). As style grows from 0 to 16 times the shared signal, PCA proxies lose the confounder as Proposition 2 predicts while CPF keeps it: linear $R^2$ for $U$ falls from .85 to .61 for PCA but only to .72 for CPF. In the strong-style group CPF lowers RMST CATE RMSE by 17.3% and survival-probability RMSE by 12.5% against NC-CSF with PCA proxies, and it is never significantly worse in any of 102 setting-level comparisons. Raw uncompressed dictionaries (about 2,200 columns) are less accurate in all eight comparisons and about 870 times slower to fit. Each CPF component matters: CCA over PCA, the raw-input dictionary over embeddings, the closed form over InfoNCE heads, and bridges over covariate adjustment.

## Overview

The results test the theory of [[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]] and [[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]] using the algorithm in [[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]]. Differences are judged by paired $z$ statistics across datasets.

## Main Content

### Design (Sec. 6, App. C)

- **Base model.** The NC-CSF data-generating process of Gao et al. (2026). $X\sim N(0,I_5)$, $U\sim N(0,1)$, and a shared non-confounder $V\sim N(0,1)$ that enters both modalities only. Treatment logit linear or nonlinear, calibrated to $P(A=1)=0.5$. Weibull proportional-hazards event times (shape 1.5, scale 0.4); Weibull censoring calibrated to 35%. True unit-level RMST and survival-probability effects in closed form at $t_0=0.75$.
- **Records.** Treatment side: a continuous signal of length 64 tokenized into 32 global quantile bins, with $U$ entering through nonlinear features. Outcome side: a waveform of length 500 whose amplitude, frequency and landmarks depend on $U$, with random phase. A linear index of $X$ enters both records. The base embedding is a per-modality 64-dimensional autoencoder trained on the pool only and frozen.
- **Sizes.** Pool 10,000 units; analysis sample 3,000; test set 20,000.
- **Group A (strong style, 260 datasets).** Three independent style factors per modality. S8: style at eight times the shared signal. HT3S: $t_3$ noise plus style ×8. HBIS: binarization (2-symbol tokens, 1-bit waveform) plus style ×2. HALL: $t_3$ noise, SNR ×0.25, style ×8 and $V$ ×2.
- **Group B (no style, 440 datasets).** D (base), HV ($V$ loading ×3, so the strongest shared signal is a non-confounder), HLOW (SNR ×0.05), RARE (10%-25% events before the horizon), EMOD (effect modification by $U$), MULTI (extra medication tokens and a 12-value lab panel), MISS (40% of the outcome-side modality missing completely at random).
- **Metrics.** RMSE and absolute mean bias of the CATE against the true unit-level effect. Three sweeps (style 0-16 on D; pool 500-10,000 on S8; proxy dimension 2-32 on S8 and D) were declared before the runs.

### The predicted transition (Sec. 6.1, Fig. 2, Table 18)

| Style multiplier | CPF RMSE | NC-CSF (PCA) RMSE | Δ (%) | Gap closed CPF / PCA (%) | Linear $R^2$ of $U$, CPF / PCA |
|---|---|---|---|---|---|
| ×0 | .0318 | .0317 | +0.5 (n.s.) | 87 / 87 | 0.85 / 0.85 |
| ×0.25 | .0296 | .0306 | −3.3 | 90 / 89 | 0.85 / 0.84 |
| ×0.5 | .0300 | .0324 | −7.5 | 90 / 86 | 0.85 / 0.82 |
| ×1 | .0302 | .0343 | −12.1 | 89 / 82 | 0.84 / 0.80 |
| ×2 | .0303 | .0376 | −19.2 | 90 / 78 | 0.82 / 0.77 |
| ×4 | .0333 | .0420 | −20.7 | 85 / 71 | 0.79 / 0.71 |
| ×8 | .0333 | .0442 | −24.8 | 84 / 66 | 0.75 / 0.66 |
| ×16 | .0361 | .0468 | −22.8 | 80 / 62 | 0.72 / 0.61 |

Without style the two coincide. As style grows, NC-CSF with PCA proxies loses 48% in accuracy and its share of the gap between $X$-only adjustment and the oracle falls from 87% to 62%; CPF loses only 13% and keeps 80%. The paired difference is significant for both targets from style ×0.25 on.

### Main benchmark (Sec. 6.2, Table 1)

RMST CATE error of NC-CSF with proxies from different learners, same pool and dictionaries; Δ is RMSE relative to CPF.

| Proxies | Group A RMSE | Group A abs. bias | Δ (%) | Group B RMSE | Group B abs. bias | Δ (%) |
|---|---|---|---|---|---|---|
| True $U$ (oracle) | .0232 | .0076 | | .0226 | .0069 | |
| CPF | .0374 | .0221 | | .0346 | .0178 | |
| PCA (NC-CSF) | .0452 | .0319 | +20.8 | .0356 | .0191 | +2.9 |
| PLS | .0438 | .0299 | +17.1 | .0345 | .0177 | −0.2 (n.s.) |
| Deep CCA | .0430 | .0286 | +14.9 | .0356 | .0189 | +2.8 |
| Embedding, uncompressed | .0562 | .0438 | +50.1 | .0377 | .0199 | +9.0 |
| GRF, all features | .0487 | .0349 | +30.1 | .0424 | .0254 | +22.4 |
| $X$ only (CSF-X) | .0799 | .0694 | +114 | .0777 | .0655 | +125 |

Table 1 comes from a separate run, so its last digits can differ from Tables 3 and 4 (group B CPF is .0346 here and .0347 there).

- **Group A.** CPF beat PCA in all 24 combinations of four settings, two targets and three metrics ($|z|\ge5.1$). It lowered RMSE by 17.3% (RMST) and 12.5% (survival probability) and mean bias by 30.9% and 23.5%, closing 71%-77% of the oracle gap against 59%-63% for PCA. Bias fell about twice as much as RMSE, which is what incompleteness predicts: PCA proxies leave part of the confounder unadjusted. Per setting (Table 9), RMST RMSE was .0294 vs .0372 (S8), .0371 vs .0475 (HT3S), .0337 vs .0394 (HBIS) and .0520 vs .0594 (HALL).
- **Group B.** CPF is on par with PCA, PLS and Deep CCA, as predicted. Without style PLS ties CPF ($z=-0.5$): the whitening that separates CCA from PLS changes little.
- **External baselines (Table 14).** CPF was significantly more accurate than every external baseline in both groups. In group A, RMST RMSE was .0374 for CPF vs .0492 for causal survival forests adjusting for $X$ and the PCA proxies as covariates (GRF-cov), .0672 and .0734 for T- and S-learners with random survival forests, .0799 for CSF-X and .0782 for GRF-X. CPF's RMST error was 24%-40% (group A) and 14%-22% (group B) lower than GRF-cov.

### Raw records versus learned proxies (Sec. 6.3, Table 21)

CATE RMSE with 8 proxies per modality for CPF and PCA; the raw arm feeds the full dictionary (2,103 token and 112 waveform columns on S8) to the same estimator.

| Outcome (estimator), setting | CPF | PCA | Raw | True $U$ | Raw vs CPF |
|---|---|---|---|---|---|
| RMST (NC-CSF), S8 | .0341 | .0440 | .0987 | .0248 | +189.7% |
| RMST (NC-CSF), D | .0295 | .0301 | .0911 | .0234 | +208.7% |
| Survival prob. (NC-CSF), S8 | .0648 | .0782 | .2702 | .0485 | +317.1% |
| Survival prob. (NC-CSF), D | .0587 | .0585 | .2579 | .0480 | +339.5% |
| Continuous (NC-CF), S8 | .1250 | .1846 | .1679 | .0770 | +34.3% |
| Continuous (NC-CF), D | .0922 | .0958 | .1115 | .0816 | +20.9% |
| Binary (NC-CF), S8 | .0438 | .0498 | .0517 | .0404 | +18.0% |
| Binary (NC-CF), D | .0415 | .0423 | .0454 | .0418 | +9.3% |

The raw dictionary was less accurate in all eight comparisons ($|z|\ge2.1$), in D as well as S8, so the cause is dimension, not style. By Proposition 1(a) raw records are never less complete; the loss is in estimation. With NC-CSF the arm-specific and censoring Cox models, each fitted to about 1,000 units (about 650 events) or 2,000 units on about 2,200 columns with a light ridge of 0.01, overfit and make the weighted scores unstable: absolute mean bias was four to five times CPF's for RMST and the sign of the error varied (positive in 56 of 120 RMST datasets vs 29 for CPF). NC-CF has no Cox models and loses less.

**Computing cost.** A median NC-CSF fit took about 20 seconds with CPF proxies and 5.0 hours (RMST) or 4.7 hours (survival probability) with the raw dictionary, about 870 times as long; individual raw fits took 3.0 to 29.3 hours. NC-CF took a median 15 seconds with CPF vs 6.6 minutes raw, about 26 times. Supervised screening (lasso Cox, say) would cut the dimension but uses the analysis sample's treatment and outcome, with none of the Section 5 guarantees.

### How much to compress and how much unlabeled data (Sec. 6.4, Tables 19-20)

Proxy dimension $d$ (RMST RMSE, S8, CPF vs PCA-$d$):

| $d$ | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|
| CPF | .0364 | .0336 | .0339 | .0355 | .0376 |
| PCA-$d$ | .0807 | .0674 | .0441 | .0440 | .0450 |
| Δ (%) | −54.9 | −50.2 | −23.2 | −19.4 | −16.6 |

Under style CPF's error barely depends on $d$ and is lowest at $d=4$ to 8; PCA stops improving only at $d=8$ and its best (.0440 at $d=16$) is still 31% above CPF at $d=4$, because the leading PCA directions are style. Without style (D) the two coincide from $d=8$ on.

Pool size (S8, analysis sample fixed at 3,000):

| Pool rows | 500 | 1,000 | 2,500 | 5,000 | 10,000 |
|---|---|---|---|---|---|
| CPF RMST RMSE | .0463 | .0430 | .0404 | .0371 | .0350 |
| NC-CSF (PCA) | .0481 | .0453 | .0440 | .0443 | .0435 |
| Δ (%) | −3.8 | −5.1 | −8.2 | −16.2 | −19.6 |

CPF's advantage grew with the pool (from 2.5% to 17.3% for survival probability), consistent with the $O_p((\lambda+m^{-1/2})^2)$ cost of Theorem 3(c).

### Ablations (Sec. 6.5, Table 3)

RMST CATE error when one component of CPF is changed.

| Variant | Group A RMSE | Abs. bias | Δ (%) | Group B RMSE | Abs. bias | Δ (%) |
|---|---|---|---|---|---|---|
| CPF | .0374 | .0221 | | .0347 | .0179 | |
| No $X$-conditioning | .0376 | .0223 | +0.4 | .0349 | .0180 | +0.5 |
| No bridges (proxies as covariates) | .0377 | .0205 | +0.8 | .0371 | .0174 | +6.9 |
| InfoNCE heads instead of closed form | .0483 | .0350 | +29.1 | .0547 | .0403 | +57.8 |
| PCA, not CCA (same dictionary) | .0452 | .0320 | +20.9 | .0356 | .0191 | +2.7 |
| Pretrained embeddings, CCA | .0473 | .0330 | +23.3 | .0402 | .0240 | +14.5 |
| Pretrained embeddings, PCA (common practice) | .0624 | .0508 | +62.8 | .0388 | .0227 | +10.7 |

Against common practice (NC-CSF on PCA of pretrained embeddings) CPF as a whole lowered RMSE by 38.6% and mean bias by 55.3% in group A. The closed form matters in both groups. Bridges matter where adjustment falls short: proxies as covariates raised RMSE by 7% in group B and by 17%-20% for survival probability (Proposition 4). Removing $X$-conditioning changed RMSE by under 1%, as Corollary 1 predicts when $X$ enters each modality through one linear index.

### One set of proxies, three outcome types (Sec. 6.6, Table 4, App. F)

The same Stage-1 fit was reused; continuous and binary outcomes were redrawn from each case's linear predictor.

| Outcome (estimator) | Group A CPF | PCA | Δ (%) | Group B CPF | PCA | Δ (%) |
|---|---|---|---|---|---|---|
| RMST (NC-CSF) | .0374 | .0452 | −17.3 | .0347 | .0356 | −2.6 |
| Survival prob. (NC-CSF) | .0703 | .0804 | −12.5 | .0665 | .0679 | −2.1 |
| Continuous (NC-CF) | .1716 | .2252 | −23.8 | .1887 | .1952 | −3.3 |
| Binary (NC-CF) | .0503 | .0571 | −11.8 | .0521 | .0526 | −1.0 |

All eight differences were significant. Under strong style CPF closed 81% (continuous) and 87% (binary) of the oracle gap against 70% and 78% for PCA. Covariate adjustment for PCA proxies with a causal forest kept 44%-48% more mean bias than NC-CF with CPF in group A.

## Examples

> [!example] Worked reading (computed here from Table 1, not a number printed in the paper): the gap closed
> In group A the $X$-only estimator has RMSE .0799 and the oracle .0232, a gap of .0567. CPF at .0374 removes $.0799-.0374=.0425$ of it, about 75%; PCA at .0452 removes .0347, about 61%. These match Table 7's gap-closed shares for RMST RMSE (75.0 and 61.2).

## Connections

- The external baselines are generalized random forests and causal survival forests ([[Generalized Random Forests - Local Moment Equations]], [[Honest Trees and Causal Forests]]).
- The targets are RMST and survival probability ([[Survival Analysis]]).

## See Also

- [[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]]
- [[Hong Gao Liu 2026 - MIMIC-IV and NHANES Trial Benchmarks]]
