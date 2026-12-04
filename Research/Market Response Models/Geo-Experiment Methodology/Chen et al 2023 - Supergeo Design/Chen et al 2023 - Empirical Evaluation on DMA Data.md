---
title: "Chen et al 2023 - Empirical Evaluation on DMA Data"
tags:
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
  - type/application
  - doc/paper
source: "[[raw/2301.12044 Chen et al 2023 - Supergeo Design.md]]"
source_location: "Sec. 4 (Empirical results), 4.1-4.2, Tables 1-2, Figure 1, pp. 14-19; Sec. 5 (Future work), pp. 18-19; Appendix A (Figures 2-4), pp. 23-25; Appendix B (Table 3, Figure 5), pp. 26-27"
date_ingested: 2026-12-03
folder: "Market Response Models/Geo-Experiment Methodology/Chen et al 2023 - Supergeo Design"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen et al 2023 - Supergeo Model and the Bias of Trimming]]"
  - "[[Chen et al 2023 - NP-Hardness and MIP Formulation]]"
used_by: []
aliases:
  - supergeo half-synthetic evaluation
  - supergeo vs matched pairs results
  - supergeo future work
---

# Chen et al 2023 - Empirical Evaluation on DMA Data

> [!summary]
> On two real online advertising datasets covering all 210 US DMAs, with artificial "heavy-up" treatment injected and 10,000 random assignments, supergeo design with the plain empirical estimator cuts RMSE sharply relative to matched pairs with the same estimator (dataset A 0.97 to 0.42, B 2.03 to 0.30 under homogeneous iROAS) and is comparable to Trimmed Match on matched pairs without discarding any geo. When iROAS rises with geo size, Trimmed Match buys its lower variance with a large bias (about 0.42-0.51 on a true value near 1), while supergeo with the empirical estimator stays nearly unbiased and gives the most precise estimates. When iROAS heterogeneity is random noise unrelated to size, trimming causes no substantial bias.

## Overview

Section 4 compares four combinations: {matched pairs, supergeo} design times {empirical estimator $\hat\theta$, Trimmed Match $\hat\theta^{\mathrm{trim}}$}. Section 5 lists extensions. Appendices A and B hold the supporting figures and a second heterogeneity model.

## Main Content

### Half-synthetic set-up

For each geo the spend $S_g[1..T]$ and response $R_g[1..T]$ (for example conversions or sales) are observed daily. Time is split into a pretest phase $\{1,\dots,T_0\}$ and a test phase $\{T_0+1,\dots,T\}$, with aggregates $R^{\mathrm{pre}}_g:=\sum_{t=1}^{T_0}R_g[t]$, $R^{\mathrm{test}}_g:=\sum_{t=T_0+1}^TR_g[t]$ and likewise for spend.

> [!definition] Definition: half-synthetic heavy-up evaluation (Chen et al 2023, Sec. 4)
> Real data with artificial treatment "injected". In each iteration a random assignment is drawn; each treated geo's test-period spend is raised ("heavy-up") to $(1+r)\cdot S^{\mathrm{test}}_g$, control spend is unchanged, and the treated geo's response becomes $R^{\mathrm{test}}_g+\theta_g\cdot rS^{\mathrm{test}}_g$, with $\theta_g$ chosen by the researchers. The ratio $r$ is set so the total spend increase equals the fixed budget $B$.

^def-supergeo-half-synthetic

Details:

- Two real datasets, "A" and "B", each the 210 US DMAs with daily data; pretest and test phases are four weeks each.
- $B$ is chosen to roughly match the magnitude of total spend absent treatment; response and spend are scaled to $[0,1]$.
- $R^{\mathrm{pre}}_g$ stands in for $Z_g$; $\ell=2$, $u=4$, $\kappa=1$.
- Each evaluation uses $M=10{,}000$ assignments. Appendix E heuristics run in parallel with different parameters under a 3-hour limit, and the design with the smallest training loss is kept.
- Footnote 12: the methods also apply to "go dark" experiments, where spend in treated geos is set to zero.
- Metrics: RMSE $\sqrt{M^{-1}\sum_m(\hat\theta^{(m)}-\theta)^2}$ and absolute bias $\lvert M^{-1}\sum_m\hat\theta^{(m)}-\theta\rvert$.

**Design-stage versus analysis-stage trimming.** Poorly matched pairs can be trimmed at design, at analysis, or both. In the authors' evaluations the two gave similar results, with analysis-stage trimming generally more effective because it can use not only pretest similarity but also divergence in the test period caused by noise. So the comparison is supergeo design with the empirical estimator versus matched pairs with Trimmed Match, and the authors say the takeaways would be similar with design-stage trimming. Supergeo can also be combined with trimming, performing similarly to or better than Trimmed Match on matched pairs, but it may then still be biased under heterogeneous effects.

### Homogeneous iROAS (Sec. 4.1, $\theta_g=1$)

Table 1: RMSE and absolute bias.

| Estimator | Design | A: RMSE | A: Bias | B: RMSE | B: Bias |
|---|---|---|---|---|---|
| $\hat\theta$ | Pairs | 0.97 | 0.022 | 2.03 | 0.107 |
| $\hat\theta$ | Supergeo | 0.42 | 0.005 | 0.30 | 0.006 |
| $\hat\theta^{\mathrm{trim}}$ | Pairs | 0.33 | 0.006 | 0.42 | 0.003 |
| $\hat\theta^{\mathrm{trim}}$ | Supergeo | 0.34 | 0.006 | 0.37 | 0.016 |

- With the same estimator, supergeo almost uniformly beats matched pairs in RMSE; the only exception is Trimmed Match on dataset A, where supergeo is very slightly worse (0.34 vs 0.33).
- Supergeo with the empirical estimator is comparable to Trimmed Match on matched pairs: better on B (0.30 vs 0.42), worse on A (0.42 vs 0.33), without discarding data.
- **Matching quality (Figure 1, Figure 2).** In the pretest period on dataset A, supergeo pairs line up far better than matched pairs, whose largest geos are joined to much smaller partners; supergeos of 2 and 3 geos appear among the large units. In the test period supergeo matching quality declines because of temporal noise, more so in A than B, which the authors conjecture explains supergeo's weaker showing on A.
- Figure 3 shows the histograms; the empirical estimator on matched pairs is visibly far more dispersed than the other three combinations.

### Heterogeneous iROAS proportional to geo size (Sec. 4.2)

$\theta_g=1+c\cdot Z_g/(N^{-1}\sum_gZ_g)$, with $c=0.2$ on A and $c=0.07$ on B. Following Eq. (4) of the model, the target is $\theta=\sum_g\theta_gS^{\mathrm{test}}_g/\sum_gS^{\mathrm{test}}_g$. This models advertising that is more effective in densely populated, higher-revenue areas; the authors say it may or may not fit a given setting, and what matters is that trimming poorly matched pairs is likely to be non-random with respect to $\theta_g$.

Table 2: RMSE and absolute bias.

| Estimator | Design | A: RMSE | A: Bias | B: RMSE | B: Bias |
|---|---|---|---|---|---|
| $\hat\theta$ | Pairs | 1.01 | 0.040 | 2.17 | 0.140 |
| $\hat\theta$ | Supergeo | 0.38 | 0.003 | 0.47 | 0.004 |
| $\hat\theta^{\mathrm{trim}}$ | Pairs | 0.58 | 0.429 | 0.65 | 0.507 |
| $\hat\theta^{\mathrm{trim}}$ | Supergeo | 0.54 | 0.442 | 0.52 | 0.420 |

- Supergeo with the empirical estimator reduces variance without introducing bias and gives the most precise estimates across the board.
- Trimmed Match reduces matched-pairs RMSE through variance, but at the cost of a bias that may be substantial.
- On supergeo, Trimmed Match does not improve on the empirical estimator: the variance reduction is not worth the added bias.

### Heterogeneous iROAS as random noise (Appendix B)

$\theta_g=1+u_g$ with $u_g$ independent uniform on $[-0.25,0.25]$. Table 3:

| Estimator | Design | A: RMSE | A: Bias | B: RMSE | B: Bias |
|---|---|---|---|---|---|
| $\hat\theta$ | Pairs | 0.96 | 0.032 | 2.04 | 0.119 |
| $\hat\theta$ | Supergeo | 0.41 | 0.001 | 0.29 | 0.006 |
| $\hat\theta^{\mathrm{trim}}$ | Pairs | 0.32 | 0.002 | 0.43 | 0.057 |
| $\hat\theta^{\mathrm{trim}}$ | Supergeo | 0.32 | 0.012 | 0.41 | 0.025 |

Results resemble the homogeneous case: trimming shrinks the sample, but the geos it removes are random with respect to $\theta_g$, so there is no substantial bias. The authors read this as confirming the intuition of Section 2.2 ([[Chen et al 2023 - Supergeo Model and the Bias of Trimming]]). Figure 5 shows the histograms.

### Future work (Sec. 5)

- **Smaller treatment fractions.** Treating half the population is expensive; supergeo triplets, quadruplets and so on with only one supergeo per group treated could save costs that often outweigh the loss in power.
- **More matching variables**, such as socio-demographic characteristics or distance between geos, with geo aggregation adjusted accordingly.
- **Proximity and travel patterns.** The design does not yet account for interference or contamination between nearby regions; this could be built into supergeo construction.

## Examples

> [!example] Example: reading Table 2 for a planning decision
> On dataset B with size-dependent iROAS, Trimmed Match on matched pairs has RMSE 0.65 of which the bias alone is 0.507 against a true iROAS near 1: about half the effect is systematic error that no amount of additional test time would remove. Supergeo with the empirical estimator has RMSE 0.47 and bias 0.004, so its error is almost all noise. A team that suspects large markets respond differently should prefer the design that keeps every geo.

## Connections

- The Trimmed Match estimator being compared: [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]]; its own heterogeneous-iROAS simulation, where it degraded gracefully under a different, size-unrelated heterogeneity model, is in [[Chen Au 2019 - Trim Rate Selection and Simulation Study]].
- The 210-DMA setting and heavy-up/go-dark tests: [[Geo-Experiment Design and Power Analysis]], [[Time-Based Regression Estimator for Geo Experiments]].
- Choosing among geo-test estimators more broadly: [[Q - Comparing Geo-Test Estimators from TBR to Synthetic DiD]].
- Treating only some units, picked by optimisation, is the design question of [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]].

## See Also

- [[Chen et al 2023 - Supergeo Size, Robustness and Inference]] — how the maximum supergeo size was chosen and how to test.
- [[Chen et al 2023 - Supergeo Design - Overview]] — the paper on one page.
