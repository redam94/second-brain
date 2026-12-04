---
title: "Yang et al 2025 - Cross-Validated Causal Inference - Overview"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/overview
  - doc/paper
source: "[[raw/2511.00727 Yang et al 2025 - Cross-Validated Causal Inference.md]]"
source_location: "Whole paper, arXiv:2511.00727v2, 61 PDF pages (Sections 1-9 pp. 1-20, references pp. 20-21, Appendices A-G pp. 22-61)"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Yang et al 2025 - Cross-Validated Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Potential Outcomes Framework]]"
  - "[[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]]"
used_by:
  - "[[Yang et al 2025 - CVCI Procedure and ERM Formulation]]"
aliases:
  - "Cross-Validated Causal Inference: a Modern Method to Combine Experimental and Observational Data"
  - Yang et al 2025
  - cross-validated causal inference
  - CVCI
---

# Yang et al 2025 - Cross-Validated Causal Inference - Overview

> [!summary]
> Yang, Lin, Athey, Jordan & Imbens estimate an average treatment effect from a small randomized experiment plus a larger, possibly confounded observational dataset by solving one weighted empirical-risk problem: $(1-\lambda)$ times an experimental loss (how far the causal parameter is from the experimental estimate) plus $\lambda$ times an observational loss (how well a full outcome model fits the observational data). The weight $\lambda$ is chosen by K-fold cross-validation that splits **only the experimental data** and scores each $\lambda$ by how well the combined estimate matches the held-out experimental estimate. Nothing is assumed about the observational data. The estimator keeps the experimental $O(1/N^{\mathrm{exp}})$ error rate whatever the bias, beats both single-source means when the bias is small relative to the standard errors, and in simulations is less biased than six standard combination rules in 93% of design cells.

## Overview

**Research question.** Randomized experiments are internally valid but small; observational data are large but biased by unmeasured confounding. How much should an analyst lean on the observational data when the size of its bias is unknown and no assumption about that bias is acceptable?

**Answer.** Let the experimental data decide. For each candidate $\lambda\in[0,1]$, fit the combined model on $K-1$ experimental folds plus all observational data, extract its treatment-effect parameter, and compare it with a consistent experimental estimate computed on the held-out fold. Pick the $\lambda$ with the smallest average squared discrepancy, then refit on all the data. "If the observational estimate is very biased, then any nonzero $\lambda$ would result in a very different combined estimate than the held-out estimate. So cross-validation would select a $\lambda$ that is close to 0. If the bias is small, cross-validation would favor larger $\lambda$ because the combined estimate would be more stable across different held-out folds."

The paper claims three things existing methods lack: "we do not require additional model specifications or identification assumptions"; the two samples may have different covariates; and the treatment may have a different effect in the two populations. Only estimated treatment effects, not covariates or outcome models, are shared across sources.

## Main Content

### Headline numbers

| Result | Value | Where |
|---|---|---|
| CVCI MSE relative to experiment-only, small / intermediate / high bias (about 0.8 / 1.2 / 2 experimental SEs) | 10-35% lower / about equal / 1.2-1.8 times higher | Sec. 4.1.2, Fig. 3 |
| Share of design cells where CVCI is less biased than the baselines | 93%, by a factor of 1.5 to 5 against fixed- or capped-weight rules | Sec. 4.1.2 |
| CVCI vs adaptive soft threshold (Armstrong, Kline & Sun 2025) | less biased in 51 of 63 cells, typically by 10-25%; the adaptive rule has smaller MSE, by design | Sec. 4.1.2 |
| Runs where CVCI's error is at most the experiment-only error, bias 0.2 / 0.6 / 1.0 SE | 81% / 69% / 57% (MSE ratios 0.52 / 0.67 / 0.98) | Fig. 2 |
| LaLonde: experiment-only ATE on 1978 earnings, treatment-only regression | \$1794 ± 658 | Table 1A |
| LaLonde: CVCI with PSID-1 controls, columns 1 / 3 / 8 | \$1761 / \$1511 / \$1282 ($\hat\lambda$ = 0.0 / 0.6 / 0.8) | Table 1A |
| LaLonde: observational-only with PSID-1 controls, column 1 | \$-15205 | Table 1A |
| CVCI more reliable than observational-only / than pooling | all configurations / 30 of 48 configurations | Sec. 5.2 |
| Improvement over both sample means (no covariates, equal SEs $s$, $K=5$) | holds if $\lvert\epsilon\rvert\le0.14\,s$ | Prop. 6.1 |
| Error rate whatever the bias | $O(1/N^{\mathrm{exp}})$, minimax optimal among robust estimators | Thm. 6.2, Cor. 6.3, Thm. 6.4 |

### Source Map

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1, Fig. 1 (pp. 1-4) | question, no-covariate illustration (Eqs. 1-2), LaLonde preview, contributions | this note; [[Yang et al 2025 - CVCI Procedure and ERM Formulation]] |
| Sec. 2-3 (pp. 4-9); App. F (pp. 42-44) | assumptions, three cases (no covariates, linear, general parametric), Eqs. 3-11, derivations, Lemma F.1 | [[Yang et al 2025 - CVCI Procedure and ERM Formulation]] |
| Sec. 4, Figs. 2-5 (pp. 9-14); App. B-D, Figs. 7-13 (pp. 23-35) | baselines, bias designs, semi-synthetic IHDP and STAR, no-covariate and linear experiments | [[Yang et al 2025 - Simulation Comparisons]] |
| Sec. 5, Table 1 (pp. 14-16); App. A and E, Tables 2-5, Figs. 6 and 14 (pp. 22-23, 35-41) | LaLonde / Dehejia-Wahba case study, real and semi-synthetic | [[Yang et al 2025 - LaLonde Case Study]] |
| Sec. 6 (pp. 15-18); App. G (pp. 44-61) | Prop. 6.1, Assumptions (LinATE) and (OBS), Thm. 6.2, Cor. 6.3, Thm. 6.4, proofs | [[Yang et al 2025 - Finite-Sample and Robustness Guarantees]] |
| Sec. 7-9 (pp. 19-20) | related work, discussion, acknowledgments | [[Yang et al 2025 - Related Work and Discussion]] |
| References (pp. 20-21) | bibliography | selected entries in [[Yang et al 2025 - Related Work and Discussion]] |

### Relevance to marketing measurement

- **The setting is the everyday one.** A marketer typically has a small lift or geo experiment and a much larger body of observational evidence: an MMM's channel coefficient, a regression on user logs, an attribution model. The question "how far should the experiment pull the model?" is exactly the choice of $\lambda$ here. CVCI answers it with the experiment itself, by checking whether the combined estimate reproduces held-out experimental estimates.
- **The scoring rule is causal, not predictive.** The cross-validation objective evaluates only the treatment-effect parameter against experimental estimates, not the model's predictive fit. That is the same lesson as [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]], which shows that MMMs chosen by out-of-sample fit can recover RoAS badly, and recommends choosing by agreement with experimental RoAS.
- **No bias model is needed.** Calibration methods that put experimental results into an MMM as priors, or that shrink toward the experiment, require a view on how biased the model is. CVCI requires none, and in the worst case it reverts to the experiment.
- **The limits.** The method needs repeated access to the experimental units (to split them into folds) and an experimental estimator that is $\sqrt{N}$-consistent. With a very small experiment and a badly biased observational source, occasional small positive $\hat\lambda$ can produce large errors (Sec. 4.3.2). The paper's estimand is the ATE in the experimental population; transporting it elsewhere is a separate step.
- **Advertising precedent.** Large observational-vs-RCT comparisons in advertising found observational methods often far off ([[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]]); CVCI is a way to use such observational estimates only to the extent the experiment vouches for them.

## Examples

See [[Yang et al 2025 - CVCI Procedure and ERM Formulation]] for a worked no-covariate calculation of the CVCI weight, and [[Yang et al 2025 - LaLonde Case Study]] for the full LaLonde tables.

## Connections

- Sister paper in the same folder, which uses an experiment to correct a confounded observational estimate of a different (long-run) outcome: [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]].
- Shrinkage combination of experimental and observational estimates, one of the baselines the paper positions against (published as Rosenman et al. 2023, Biometrics): [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]].
- Sensitivity analysis for fused data: [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]]; graphical data fusion: [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]].
- Combined and doubly robust transport estimators: [[Degtiar 2023 - Doubly Robust and Combined Methods]].
- MMM calibration from experiments: [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]], [[Geo-Experiment Methodology - Overview]].

## See Also

- [[Yang et al 2025 - Finite-Sample and Robustness Guarantees]] — the theory.
- [[Stacking and Predictive Model Averaging]] — the predictive-aggregation tradition the paper adapts to a causal objective.
