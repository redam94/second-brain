---
title: "Chen Au 2019 - Case Studies and Discussion"
tags:
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
  - type/application
  - doc/paper
source: "[[raw/1908.02922 Chen Au 2019 - Trimmed Match for Paired Geo Experiments.md]]"
source_location: "Sec. 8, Table 4, Figures 2-4, pp. 14-16; Sec. 9, pp. 16-17"
date_ingested: 2026-12-03
folder: "Market Response Models/Geo-Experiment Methodology/Chen Au 2019 - Trimmed Match for Paired Geo Experiments"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Au 2019 - Trim Rate Selection and Simulation Study]]"
used_by: []
aliases:
  - Trimmed Match real case studies
  - Chen Au 2019 discussion
---

# Chen Au 2019 - Case Studies and Discussion

> [!summary]
> Three real randomized matched-pair geo experiments (60 to 105 pairs, in the United States or Canada) have heavy-tailed paired differences, with kurtosis from 10 to 80. Trimmed Match and the rank-test estimator agree except in one study, where the rank interval is almost 74% wider; the sign-test intervals are wider still, and in one study the empirical estimator is pulled far off by outliers. Signed-rank tests of residual symmetry give p-values 0.66, 0.55 and 0.85, so the data are not incompatible with the constant-iROAS assumption. Open problems: matched-pair design, covariates, geo-level iROAS, and trim-rate asymptotics.

## Overview

Section 8 shows what heavy tails look like in practice and how much the estimator choice matters on real data; Section 9 lists what is left to do.

## Main Content

### The three experiments (Sec. 8)

Experiments "A", "B" and "C" each focused on a different business vertical and were designed as randomized matched geo pairs. Each ran a few weeks, split into a test period and a cooldown period (treated geos back on control, to capture lagged effects). $S_g$ and $R_g$ are spend and response aggregated over both periods.

- **A and B:** the advertisers measured the iROAS of an improved ad format. Control geos ran business as usual with the existing format, treated geos adopted the improved one. Actual spend in either group was much lower than the pre-specified budget, so no interference was expected and Assumption 0 holds.
- **C:** the iROAS of a new ad shown only in treated geos, with a pre-specified budget for total spend. Control spend was 0 and treatment spend equalled the budget, which implies strong interference. Because potential control spend is 0 for every geo, Assumption 0 still holds (the first scenario listed in [[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]]).

Figure 2 (anonymised scatter plots of $(X,Y)$) shows a few extreme pairs far from the bulk in each study.

### Table 4: estimates and intervals

Kurtosis is rounded to the nearest 10; point estimates and intervals are rescaled by $\hat\theta^{(trim)}_{\hat\lambda}$ to anonymise the experiments, so Trimmed Match reads 1.00 in every row.

| Case | Kurt($X$) | Kurt($Y$) | Kurt($\hat\epsilon$) | emp | binom | rank | trim | $\hat\lambda$ |
|---|---|---|---|---|---|---|---|---|
| A | 30 | 80 | 80 | 2.79 [-1.26, 5.69] | 0.84 [0.23, 1.81] | 1.09 [0.31, 1.85] | 1.00 [0.25, 1.74] | 0.22 |
| B | 50 | 40 | 10 | 1.00 [0.81, 1.12] | 0.81 [0.01, 1.06] | 0.87 [0.56, 1.10] | 1.00 [0.81, 1.12] | 0.00 |
| C | 10 | 10 | 10 | 1.17 [0.14, 2.18] | 0.52 [-1.50, 2.69] | 0.87 [-0.32, 1.97] | 1.00 [-0.22, 1.94] | 0.02 |

Here $\hat\epsilon$ are the residuals $Y_i-\hat\theta^{(trim)}_{\hat\lambda}X_i$. All kurtoses are far above 3, the kurtosis of a normal distribution.

- **Rank vs Trimmed Match:** similar except in B, where the rank-based interval is almost 74% wider.
- **Sign test:** intervals wider than the others in all experiments, by a considerable amount.
- **B, no trimming:** $\hat\lambda=0$ despite heavy tails, probably because $X$ and $Y$ are close to linearly related (Figure 2), so trimming a pair with large $|\epsilon_i(\theta^*)|$ need not reduce variance. Trimmed Match then equals the empirical estimator.
- **A, outliers:** the empirical estimator is heavily affected by outliers (point 2.79, interval from -1.26 to 5.69), while Trimmed Match at $\hat\lambda=0.22$ gives a much tighter interval. Figure 3 shows the Trimmed Match estimate and interval as functions of $\lambda$: in A the interval shrinks markedly relative to $\lambda=0$.

### Checking the constant-iROAS assumption

By Proposition 2, $\{\epsilon_i(\theta^*)\}$ is symmetric about zero, so the fitted residuals $\{\epsilon_i(\hat\theta^{(trim)}_{\hat\lambda})\}$ should be roughly symmetric too, which a Wilcoxon signed-rank test can check. The p-values are 0.66, 0.55 and 0.85 for A, B and C, suggesting the data are not incompatible with Assumption 1. A footnote warns these p-values use the estimated $\theta^*$, not the true value, and may not be accurate. Figure 4's boxplots of rescaled residuals show the heavy tails and approximate symmetry.

### Discussion (Sec. 9)

The paper's contributions, restated: a statistical framework for iROAS in randomized paired geo designs that handles small samples, geo heterogeneity and budget interference; the robust, distribution-free and interpretable Trimmed Match estimator, which adaptively trims poorly matched pairs; a data-driven trim rate that extends Jaeckel's idea without asymptotic variance approximation; and numerical evidence that Trimmed Match is often more efficient than alternatives even when some assumptions are violated.

Open questions named by the authors:

1. using Trimmed Match to improve the **design** of matched-pairs experiments;
2. using **covariates** to further improve precision (Rosenbaum 2002);
3. estimating **geo-level iROAS**;
4. the choice of trim rate and its **asymptotics**, e.g. by sample splitting (Klaassen 1987; Nie and Wager 2017).

Beyond advertising, Trimmed Match applies to matched-pairs experiments whenever the ratio of two causal estimands is the target, such as the incremental cost-effectiveness ratio (Chaudhary and Stearns 1996; Bang and Zhao 2014; Rosenbaum 2020, Ch. 5.3).

### Practical guidance (vault reading)

- **When to reach for it.** A randomized matched-pair geo test with tens of pairs and a few very large or oddly behaving geos, where the analysis should rest on the randomization and not on a pre-period model.
- **Check Assumption 0 against the budget mechanics.** It is safe when spend is well under budget, when one arm's spend is known to be zero (ads on vs off, or go-dark), or when per-geo spend in one arm is pre-specified. It is not automatic when a shared budget is freely reallocated in both arms.
- **Report $\hat\lambda$ and the $\lambda$ path** (Figure 3 style): a large $\hat\lambda$ says a few pairs dominate the naive answer.
- **Run the symmetry check** on fitted residuals as a cheap diagnostic of heterogeneous iROAS, remembering it is only approximate.
- **Mind the slight undercoverage** of plug-in intervals (86-92% at nominal 90% in Table 3).

## Examples

> [!example] Example: what "74% wider" means for case B
> The rescaled rank interval is $[0.56,1.10]$, width $0.54$; the Trimmed Match interval is $[0.81,1.12]$, width $0.31$. The ratio $0.54/0.31\approx1.74$. For a geo test planned to detect an iROAS above a break-even threshold, that difference in width can decide whether the test is conclusive.

## Connections

- Real geo tests in the vault: the 210-DMA examples in [[Geo-Experiment Design and Power Analysis]] and [[Time-Based Regression Estimator for Geo Experiments]].
- Using geo-test results downstream: [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]] (selecting MMMs against experimental RoAS) and [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]], which lists Trimmed Match among estimators that yield total effects rather than structural parameters.
- Design question 1 is taken up by [[Chen et al 2023 - Supergeo Design - Overview]].

## See Also

- [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]] — the paper on one page.
- [[Q - Using Experiment Results as Priors in a Bayesian MMM]] — turning a geo-test iROAS into an MMM prior.
