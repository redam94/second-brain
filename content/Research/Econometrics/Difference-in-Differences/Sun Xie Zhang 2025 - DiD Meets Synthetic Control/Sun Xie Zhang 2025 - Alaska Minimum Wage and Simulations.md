---
title: "Sun Xie Zhang 2025 - Alaska Minimum Wage and Simulations"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/synthetic-control
  - type/example
  - doc/paper
source: "[[raw/2503.11375 Sun Xie Zhang 2025 - DiD Meets Synthetic Control.md]]"
source_location: "Secs. 6-7, Tables 1-7, footnotes 19-25, pp. 35-48"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Sun Xie Zhang 2025 - DiD Meets Synthetic Control"
doc_type: paper
status: ingested
depends_on:
  - "[[Sun Xie Zhang 2025 - Estimation, Asymmetric Asymptotics and Bootstrap]]"
  - "[[Sun Xie Zhang 2025 - Repeated Cross-Sections and Staggered Adoption]]"
used_by: []
aliases:
  - Alaska 2003 minimum wage DiD-SC
  - DiD-SC Monte Carlo evidence
---

# Sun Xie Zhang 2025 - Alaska Minimum Wage and Simulations

> [!summary]
> Applied to Alaska's 2003 minimum wage rise, with CPS households treated as repeated cross-sections and four donor states, DiD-SC finds no statistically significant immediate effect on family income in any of nine education-by-children subgroups, in line with doubly robust DiD, distributional synthetic control and Gunsilius (2023). Simulations calibrated to that application show near-nominal coverage whether only synthetic control, only parallel trends, or both hold; coverage erodes as the donor-difference matrix becomes ill-conditioned or when both assumptions fail locally; DRDiD breaks when parallel trends fails but DiD-SC does not; and aggregate SC and SDID pick up bias when the identifying relationships depend on individual covariates.

## Overview

Section 6 is the application (replication code is public, footnote 19), Section 7 the Monte Carlo study.

## Main Content

### Application (Sec. 6)

- **Policy and data.** CPS household data, 1998-2003; Alaska raised its minimum wage from \$5.65 to \$7.15 in 2003, while 33 states made no change. Because of the CPS rotation design, the data are treated as repeated cross-sections.
- **Donors.** Virginia, New Hampshire, Maryland and Utah, the states with the largest weights in Gunsilius (2023). The pool is kept small on purpose, since many donors make the weights unstable; the 95% quantile of $\kappa(\hat M_{rc}(x))$ across covariate values is 13.07.
- **Outcome and covariates.** Equivalized family income as a multiple of the federal poverty threshold (Dube 2019); age (continuous) plus number of household members with some college (0, 1, 2+) and number of children (0, 1, 2+), giving nine subgroups of about 1,500 to 4,200 households.
- **Checking time invariance.** Net migration in Alaska in 2002-2003 was 0.08% of the population; minimum wages show little evidence of drawing in migrants (Minton and Wheaton 2023); and a multinomial logit of survey year on state and covariates has McFadden pseudo-$R^2$ of 0.01.
- **Implementation.** Local-linear regressions in age with undersmoothed bandwidths ($n^{1/5-1/3.5}$ times an MSE-optimal bandwidth), two folds, 500 bootstrap draws. Comparators: DRDiD (Sant'Anna and Zhao 2020) with analytic SEs, and distributional SC (Gunsilius 2023) using 1,000 quantiles and omitting age.

**Table 1 (ATT on equivalized family income, 95% CIs).**

| Some college / children | $n$ | DiD-SC | DRDiD | Distributional SC |
|---|---|---|---|---|
| 0 / 0 | 4,097 | $-0.604$ $[-2.286,1.078]$ | $-0.825$ $[-1.701,0.052]$ | $-0.269$ $[-0.791,0.253]$ |
| 0 / 1 | 1,459 | $1.200$ $[-1.136,3.535]$ | $0.860$ $[-0.186,1.905]$ | $0.589$ $[-0.370,1.548]$ |
| 0 / 2+ | 1,866 | $0.045$ $[-1.349,1.439]$ | $0.292$ $[-0.363,0.947]$ | $0.357$ $[-0.209,0.923]$ |
| 1 / 0 | 4,207 | $0.181$ $[-1.555,1.917]$ | $-0.500$ $[-1.395,0.396]$ | $-0.622$ $[-1.365,0.122]$ |
| 1 / 1 | 1,678 | $0.356$ $[-2.343,3.056]$ | $0.748$ $[-0.207,1.704]$ | $-0.233$ $[-1.086,0.620]$ |
| 1 / 2+ | 2,055 | $0.088$ $[-1.645,1.821]$ | $-0.271$ $[-0.870,0.327]$ | $-0.173$ $[-0.631,0.286]$ |
| 2+ / 0 | 2,567 | $0.723$ $[-3.410,4.856]$ | $-0.625$ $[-2.213,0.963]$ | $-1.317$ $[-2.704,0.071]$ |
| 2+ / 1 | 2,068 | $-0.850$ $[-4.495,2.794]$ | $0.303$ $[-1.004,1.610]$ | $-0.193$ $[-1.330,0.944]$ |
| 2+ / 2+ | 3,418 | $-1.015$ $[-3.114,1.084]$ | $-0.454$ $[-1.460,0.552]$ | $-0.387$ $[-1.221,0.447]$ |

Every interval includes zero; each comparator agrees in sign with DiD-SC in five of nine subgroups. DiD-SC intervals are the widest in every subgroup; the authors read the agreement as a robustness check and note that DiD-SC, unlike the comparators, is valid under either assumption and uses continuous age. Suggested reasons for a null include adjustment on hours or non-wage benefits and substitution toward experienced workers. A point estimate takes a median 0.22 s per subgroup; all nine subgroups with 500 bootstrap draws take 224.2 s on eight parallel workers.

### Simulations (Sec. 7)

Calibrated to Alaska and the four donors: $\mathcal T=6$, $N_G=4$, $X$ uniform on a 101-point grid in $[0,1]$, effect $0.7\sin(2\pi X)+1$ (true ATT 1.0119), condition number 13.07. **DGP1**: SC holds exactly, PT fails. **DGP2**: PT holds, SC fails. **DGP3**: both hold. Local-linear Epanechnikov nuisances with $h=c\,n^{-2/7}$, $c=2.5$; 500 replications by 500 bootstrap draws.

**Baseline (Table 2, $n=4000$, $c=2.5$).**

| DGP | Bias | SD | Coverage | CI length |
|---|---|---|---|---|
| 1 (SC only) | 0.0021 | 0.0392 | 0.964 | 0.1588 |
| 2 (PT only) | $-0.0012$ | 0.0277 | 0.952 | 0.1098 |
| 3 (both) | $-0.0012$ | 0.0277 | 0.950 | 0.1097 |

Results barely move across $c\in[1,3.5]$; the SD falls at roughly $1/\sqrt n$.

**Weak identification of weights (Table 3, DGP1, $n=4000$).** Coverage is 0.954, 0.958, 0.966, 0.942, 0.884 and 0.804 for $\kappa=1,10,20,40,80,160$; bias rises from 0.0040 to 0.1107. The application's 13.07 lies in the well-behaved range.

**Both assumptions failing locally (Table 4).** Shifting the treated group's untreated post-period mean by $a/\sqrt n$ standard deviations raises bias smoothly while SD and CI length are nearly unchanged; at $n=4000$ coverage is 0.950, 0.814 and 0.430 for $a=0,1,2$ in DGP1 and 0.946, 0.818 and 0.478 in DGP2. Double robustness covers the union of the two models, not their failure.

**Analytic versus bootstrap SEs (Table 5).** The plug-in $\hat\psi_{SC}$ undercovers slightly when $M$ is well conditioned (0.930 at $\kappa=1$, $n=4000$) and becomes wildly conservative when it is not: at $\kappa=80$, $n=2000$, the analytic SE is 10.986 times the Monte Carlo SD against 1.049 for the bootstrap.

**Against DRDiD (Table 6, SC holds, PT violated at rate $n^{-1/2}$, $n=4000$).**

| | $a=0$ | $a=1$ | $a=2$ | $a=-2$ |
|---|---|---|---|---|
| DRDiD coverage | 0.958 | 0.822 | 0.510 | 0.506 |
| DiD-SC coverage | 0.952 | 0.952 | 0.956 | 0.954 |

At $a=0$ DRDiD is slightly more efficient (SD 0.0271 against 0.0278).

**Against aggregate SC and SDID (Table 7, both assumptions hold, covariate dependence grows with $a$, $n=4000$).** Bias for SC, SDID and DiD-SC is 0.0051, 0.0071 and $-0.0012$ at $a=0$, and 0.0223, 0.0235 and $-0.0014$ at $a=1.5$; SDs are 0.0540, 0.0587 and 0.0286 at $a=1.5$. Averaging to state level discards the individual covariate information that the assumptions condition on. Inference is not compared: with four donors a permutation test has five assignments and a smallest p-value of 0.2 (footnote 25).

## Examples

> [!example] Worked example: the permutation floor in a small geo test (illustration, not from the paper)
> A geo test with one test region and four holdouts has five possible "treated" assignments, so the smallest permutation p-value is $1/5=0.2$: no lift, however large, can reach 5% significance. DiD-SC instead draws its uncertainty from many individual customers within each region, so a multiplier bootstrap gives informative intervals with only four holdouts, provided each region has many customers and the parallel-trends or synthetic control condition holds conditional on customer covariates.

## Connections

- [[Wang et al 2026 - Minimum Wage Sensitivity Application]] — a different sensitivity lens on minimum-wage DiD.
- [[SDID vs DiD vs Synthetic Control]], [[Synthetic Control Inference and Diagnostics]] — aggregate estimators DiD-SC is compared with.
- [[SDID for Geo Experiments and Marketing Panels]] — geo applications with few donor regions.

## See Also

- [[Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview]] — the paper on one page.
