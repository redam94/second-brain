---
title: "Chen Lim 2026 - Replicated Simulation Findings"
tags:
  - source/ingested
  - topic/market-response
  - topic/model-validation
  - type/theorem
  - doc/paper
source: "[[raw/2611.06111 Chen Lim 2026 - When Predictive Fit Misleads.md]]"
source_location: "Sec. 5.1-5.3, Table 2, pp. 10-13; Appendix C, Tables C.1-C.7, Figs. C.1-C.3, pp. 27-32"
date_ingested: 2026-12-03
folder: "Market Response Models/Bayesian Media Mix Modeling/Chen Lim 2026 - When Predictive Fit Misleads"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Lim 2026 - RoAS-Focused Evaluation Framework]]"
  - "[[Chen Lim 2026 - MMM Specification and Constrained Estimation]]"
used_by:
  - "[[Chen Lim 2026 - Geo-Holdout Application Two Advertisers]]"
  - "[[Chen Lim 2026 - Discussion and Practitioner Workflow]]"
aliases:
  - R-squared vs RoAS agreement rate
  - noisy experimental benchmark simulation
---

# Chen Lim 2026 - Replicated Simulation Findings

> [!summary]
> Across 320 datasets per condition and three stress tests, the highest-$R^2$ MMM is also the most RoAS-accurate in 75.6% of datasets when the candidate set contains the true adstock and saturation and noise is low, in about half at high noise ($\sigma=0.2$: 52%), and in about a third when every candidate has the wrong carryover (35.0% for a delayed adstock, 32.8% when adstock is omitted). Selecting against noisy experimental benchmarks helps exactly where $R^2$ is weak (high noise, wrong carryover shape) provided the benchmark is precise; in the easy baseline even a 10% CV benchmark does no better than $R^2$. When all candidates omit carryover, no selection rule removes the shared bias.

## Overview

Section 5 turns the motivating example into frequencies. Each replication redraws the generating parameters, spend, controls and noise and refits all four saturation candidates; comparisons are always within dataset, so they do not depend on the overall error level of a design.

## Main Content

### Design (Sec. 5.1, App. C)

- **DGP.** Eq. 1 with geometric adstock and one of four saturation forms (Hill C, Hill S, Weibull C, Weibull S). Scenarios S1 (4 channels, 5 locations) and S2 (6, 8). 156 training and 52 test weeks.
- **Parameters.** Adstock rates from Uniform(0.5, 0.8); shapes from Uniform(0.3, 0.6) (C) or Uniform(2.0, 4.0) (S); scales $K_i$ linearly spaced from 8,000 to 4,000; channel mean coefficients linearly spaced from 1.5 to 0.3, location coefficients $\mathcal N(\text{channel mean},0.1^2)$ floored at 0.01; $\sigma=0.02$. Weekly spend is multivariate normal across channels with pairwise correlation $\rho=0.3$, means linearly spaced from 5,000 to 3,000, coefficient of variation 1, floored at \$100. With $\sigma=0.02$ the media term explains a median 86% of the variance of log sales: a strong signal.
- **Candidates.** *Adstock-included*: candidates contain the DGP's carryover, so exactly one is correct. *Adstock-omitted*: candidates drop adstock, so every one is wrong.
- **Criteria.** Traditional: highest test $R^2$. Benchmark: lowest RoAS-MAE against the known RoAS (an oracle, used to measure how often fit-based ranking departs from RoAS ranking).
- **Noisy benchmarks.** The analyst observes $b_i=\mathrm{RoAS}_i^{\text{true}}(1+cz_i)$, $z_i\sim\mathcal N(0,1)$, with coefficient of variation $c\in\{0.10,0.25,0.50\}$ per channel, picks the candidate closest to $b$ in RoAS-MAE, and is scored against the true RoAS (averaged over 500 benchmark draws per dataset). The noise is unbiased, independent across channels and available for every channel.

Four studies: (1) Monte Carlo replication, 40 datasets per DGP for S1 and S2 and both adstock conditions (320 datasets per condition, 2,560 model fits); (2) spend collinearity $\rho\in\{0,0.3,0.6,0.9\}$; (3) noise $\sigma\in\{0.02,0.05,0.10,0.20\}$; (4) adstock form: sales generated with a delayed adstock peaking one or two weeks after spend (kernel $w_k\propto\alpha^{(k-\theta)^2}$, $\theta\in\{1,2\}$, truncated at 13 lags, scaled to the same total carryover), fitted with geometric-adstock candidates. Studies 2-4 use S2 with 60 datasets per setting and common random seeds.

### Table 2: predictive-fit selection versus RoAS recovery

Pr(agree): share of datasets where the highest-$R^2$ candidate is also the lowest-RoAS-MAE candidate (Wilson 95% interval; random choice gives 0.25). $\tau$: mean Kendall rank correlation of the two rankings. MAE ratio: mean RoAS-MAE of the $R^2$ pick over that of the RoAS-best model. Exp-$c$: mean RoAS-MAE of the noisy-benchmark pick over that of the $R^2$ pick (below one favours the benchmark).

| Study | Datasets | Pr(agree) [95% CI] | $\tau$ | MAE ratio | Exp-10 | Exp-25 | Exp-50 |
|---|---|---|---|---|---|---|---|
| Monte Carlo, S1, adstock-included | 160 | 0.71 [0.64, 0.78] | 0.83 | 1.22 | 1.00 | 1.56 | 2.48 |
| Monte Carlo, S2, adstock-included | 160 | 0.80 [0.73, 0.85] | 0.90 | 1.13 | 1.12 | 1.74 | 3.07 |
| Monte Carlo, S1, adstock-omitted | 160 | 0.29 [0.23, 0.37] | 0.14 | 1.05 | 0.95 | 0.96 | 0.97 |
| Monte Carlo, S2, adstock-omitted | 160 | 0.36 [0.29, 0.44] | 0.25 | 1.03 | 0.97 | 0.97 | 0.98 |
| Collinearity, $\rho=0$ | 60 | 0.82 [0.70, 0.89] | 0.89 | 1.07 | 1.14 | 1.76 | 3.00 |
| Collinearity, $\rho=0.3$ | 60 | 0.85 [0.74, 0.92] | 0.92 | 1.09 | 1.17 | 1.78 | 3.21 |
| Collinearity, $\rho=0.6$ | 60 | 0.73 [0.61, 0.83] | 0.87 | 1.10 | 1.11 | 1.62 | 2.77 |
| Collinearity, $\rho=0.9$ | 60 | 0.75 [0.63, 0.84] | 0.83 | 1.08 | 1.02 | 1.38 | 2.42 |
| Noise, $\sigma=0.02$ | 60 | 0.78 [0.66, 0.87] | 0.90 | 1.17 | 1.09 | 1.86 | 3.47 |
| Noise, $\sigma=0.05$ | 60 | 0.73 [0.61, 0.83] | 0.83 | 1.15 | 0.99 | 1.38 | 2.28 |
| Noise, $\sigma=0.1$ | 60 | 0.68 [0.56, 0.79] | 0.71 | 1.22 | 0.88 | 1.11 | 1.63 |
| Noise, $\sigma=0.2$ | 60 | 0.52 [0.39, 0.64] | 0.52 | 1.30 | 0.80 | 0.93 | 1.18 |
| Adstock form, delayed-adstock DGP | 60 | 0.35 [0.24, 0.48] | 0.32 | 1.30 | 0.79 | 0.85 | 0.93 |

### The five findings

> [!theorem] Finding 1: With the correct settings and a strong signal, $R^2$ usually works, but not always (Chen Lim 2026, Sec. 5.2)
> With adstock-included candidates the highest-$R^2$ model is also the best RoAS model in 75.6% of the 320 datasets (95% CI 70.6-80.0%), against 25% for random choice; the mean Kendall correlation is 0.86 and out-of-sample MAPE agrees 76.2% of the time. In the remaining 78 datasets $R^2$ picks another model almost always by a tiny margin: the median $R^2$ difference between the pick and the best RoAS model is 0.00006, below 0.001 in 98.7% of them. The misses are costly: the mean RoAS-MAE of the $R^2$ pick is 1.15 times that of the best RoAS model (95% interval 1.10-1.21).

^thm-chen-lim-finding-1

Table C.4 shows where the misses sit: when the DGP is sigmoidal (Hill S or Weibull S) agreement is 0.97-1.00, while for concave DGPs it is 0.42-0.70, because Hill C and Weibull C fit almost identically.

> [!theorem] Finding 2: When every candidate omits carryover, $R^2$ cannot rank them, and no selection removes the shared bias (Chen Lim 2026, Sec. 5.2)
> With adstock-omitted candidates agreement falls to 32.8% (27.9-38.1%) and the rank correlation to 0.19, but the penalty from $R^2$ selection is small (1.03 times) because all four share the omission. Noisy benchmarks find the best candidate much more often (99%, 95% and 83% of selections at $c=0.10,0.25,0.50$) yet reduce RoAS-MAE by only 2-3%. The shared bias is large: the mean RoAS-MAE of the $R^2$ pick is 7.55, against 0.42 with adstock-included candidates.

^thm-chen-lim-finding-2

Both out-of-sample $R^2$ (0.995 against 0.658 for the best candidate of each set) and the benchmark reveal the omission: with 25% benchmark noise the best-fitting adstock-omitted model deviates from the benchmark by a median 77% of benchmark RoAS, against 20% for the best-fitting adstock-included model. "A large gap to an experiment means the model needs to be revised."

> [!theorem] Finding 3: Benchmarks beat $R^2$ where $R^2$ is weak, if they are precise (Chen Lim 2026, Sec. 5.2)
> In the baseline adstock-included design $R^2$ already selects well and noisy benchmarks do worse: mean RoAS-MAE 1.09, 1.69 and 2.93 times that of $R^2$ selection at benchmark coefficients of variation of 10%, 25% and 50%. Where $R^2$ is weak (Findings 4 and 5) the order reverses. An imprecise benchmark should not override a clear difference in fit.

^thm-chen-lim-finding-3

> [!theorem] Finding 4: Noise weakens selection on fit; collinearity matters less (Chen Lim 2026, Sec. 5.2)
> As $\sigma$ rises from 0.02 to 0.20 (mean test $R^2$ of the best candidate from 0.996 to 0.73), agreement falls from 78.3% to 51.7%, the rank correlation from 0.90 to 0.52, and the $R^2$-selection penalty rises from 1.17 to 1.30 times. A 10%-noise benchmark then cuts RoAS-MAE relative to $R^2$ selection by 12% at $\sigma=0.10$ and 20% at $\sigma=0.20$, and a 25%-noise benchmark by 7% at $\sigma=0.20$. As $\rho$ rises from 0 to 0.9, agreement moves only from 81.7% to 75.0% and the penalty stays between 1.07 and 1.10 times; noisy benchmarks do not beat $R^2$ at any $\rho$.

^thm-chen-lim-finding-4

> [!theorem] Finding 5: A wrong carryover shape makes $R^2$ unreliable and benchmarks valuable (Chen Lim 2026, Sec. 5.2)
> With a delayed-adstock DGP and geometric-adstock candidates, the highest-$R^2$ model is the best RoAS model in only 35.0% of datasets (95% CI 24.2-47.6%), the rank correlation is 0.32, and the $R^2$ pick has 1.30 times the RoAS-MAE of the RoAS-best model (1.19-1.43). Unlike omission, a wrong carryover shape leaves the candidates' RoAS errors far enough apart for the choice to matter: noisy benchmarks reduce RoAS-MAE relative to $R^2$ selection by 21%, 15% and 7% at $c=0.10,0.25,0.50$.

^thm-chen-lim-finding-5

The paper ties Finding 5 to Palu (2026), who reports that adstock kernels of different shapes fit the same data almost equally well but imply channel multipliers that differ several-fold. Since the true carryover shape is never known in real data, it calls this "a realistic one".

### Estimation diagnostics (App. C)

- Across 4,720 fits no fit failed, and 4 of 23,600 optimiser starts did not report convergence. At least one adstock or saturation parameter lies at a box bound in 0.9% of fits of the correctly specified candidate and in 76% of fits of the other adstock-included candidates.
- For the correct candidate (Table C.2, 40 diagnostic datasets) the free fit always attains a higher penalised likelihood than the generating parameters. Fixing adstock and saturation at their true values cuts the median RoAS-MAE from 0.34 to 0.08, and starting the optimiser at the truth gives 0.15: the remaining error reflects mainly weak identification of response-curve parameters in finite samples, not the optimiser stopping early.
- Refitting with 20 instead of 5 random starts (Table C.3) leaves the median RoAS-MAE essentially unchanged (0.339 against 0.335). Refitting all S1 Monte Carlo datasets with 20 starts changes the $R^2$ pick in 19% of adstock-included datasets but leaves agreement unchanged (71%); the MAE ratio of the $R^2$ pick rises from 1.22 to 1.29.
- Figure C.3 plots test $R^2$ against relative RoAS error for every candidate: adstock-included candidates crowd near $R^2\approx1$ with RoAS errors spanning orders of magnitude; adstock-omitted candidates have lower $R^2$ and uniformly large errors.

### Discussion (Sec. 5.3)

Fit is a reasonable guide to RoAS when the candidate set contains the correct settings and the signal is strong. It becomes unreliable when the models fit almost equally well, when sales are noisy, or when all candidates share the same misspecification, and in real data the analyst does not know which case applies. Two practical points: RoAS-MAE is on the original RoAS scale, so compare within a dataset, not across scenarios; and because an experiment's value depends on its precision and on how far all candidates are from the truth, report the experimental uncertainty with the calibration result.

## Examples

> [!example] Example: Reading one row of Table 2
> Noise, $\sigma=0.2$: $R^2$ picks the RoAS-best model in 52% of datasets, its pick has 1.30 times the best attainable RoAS-MAE, and a benchmark with 10% CV per channel gives 0.80 times the $R^2$ pick's error (a 20% improvement). A benchmark with 50% CV gives 1.18: worse than $R^2$. A geo test whose RoAS standard error is half its estimate (the paper's 50% CV case) is too noisy to choose between near-equal MMMs even in this hard setting; one with SE about a tenth of the estimate is worth using.

## Connections

- Simulation-based validation of MMM methods as a programme: [[Chan Perry 2017 - Simulation-Based MMM Validation and Transparency]], [[AMSS Ground Truth - Counterfactual Scenarios and Simulated ROAS]].
- Small-sample bias of response-curve parameters in a Bayesian MMM: [[Jin 2017 MMM - Sample Size vs Bias Study (Two vs Sixty Years)]].
- Correlated channels in real MMM data: [[Chan Perry 2017 - MMM Data Limitations (156 Rows, Correlated Channels, Narrow Spend Range)]].

## See Also

- [[Chen Lim 2026 - Geo-Holdout Application Two Advertisers]] — the same pattern on real data.
- [[Chen Lim 2026 - Motivating Example Fit vs RoAS]] — one of the 32 S2 disagreement datasets in detail.
