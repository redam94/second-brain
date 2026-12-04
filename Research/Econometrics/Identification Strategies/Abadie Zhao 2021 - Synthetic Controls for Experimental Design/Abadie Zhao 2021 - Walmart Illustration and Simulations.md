---
title: "Abadie Zhao 2021 - Walmart Illustration and Simulations"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - topic/geo-experiments
  - type/application
  - doc/paper
source: "[[raw/2108.02196 Abadie Zhao 2021 - Synthetic Controls for Experimental Design.md]]"
source_location: "Sec. 4, Table 1, Figures 2-3, pp. 22-25; Sec. 5, Tables 2-5, Figures 4-5, Eqs. (22)-(23), pp. 25-34; Online Appendix OA.6 (p. OA.24) and OA.7 (pp. OA.27-OA.29)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Abadie Zhao 2021 - Synthetic Controls for Experimental Design"
doc_type: paper
status: ingested
depends_on:
  - "[[Abadie Zhao 2021 - Synthetic Control Design Formulations]]"
  - "[[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]]"
used_by: []
aliases:
  - Abadie Zhao Walmart placebo experiment
  - Abadie Zhao simulation study
---

# Abadie Zhao 2021 - Walmart Illustration and Simulations

> [!summary]
> A placebo experiment on 45 Walmart stores (143 weeks of sales) shows that a design treating at most two stores tracks its synthetic control closely out of sample, gives p-value 0.933 and intervals covering zero, and has out-of-sample error 0.018 against 0.30 for randomized designs. In simulations from a 15-unit factor model, the Unconstrained design estimates every period's effect almost without bias, the Constrained design approaches it as the cap on treated units rises, the test has correct size, and synthetic control designs beat random assignment, stratification, regression adjustment and nearest-neighbour matching for every number of treated units.

## Overview

Section 4 checks the method on real data where the true effect is zero by construction; Section 5 measures bias, error, power and size where the truth is known.

## Main Content

### Walmart placebo experiment (Sec. 4)

**Data.** A balanced panel of weekly sales for $J=45$ Walmart stores over $T=143$ weeks, from the week of February 5, 2010 to the week of October 26, 2012 (Prakash 2023). Units of sales are not disclosed.

**Set-up.** A fictitious experiment starts on July 20, 2012 (week 129), so $T_0=128$. The first $T_E=100$ weeks are fitting periods, the last 28 pre-experiment weeks are blank, and there are $T-T_0=15$ experimental weeks. $f_j=1/J$. Each of the 100 fitting-period outcomes is normalized to unit variance. The design is the Constrained version of (6) with $\overline m=2$: one store alone cannot fit the synthetic treated unit, and $\overline m=3$ improves things only marginally.

**Results.**

- Figure 2: synthetic treated and synthetic control sales track each other closely in the fitting period, and the gap stays small after it, so the fit predicts well out of sample.
- Figure 3: the weekly differences stay near zero; the p-value (19) is 0.933, so the null (17) is not rejected, and the 95% intervals (21) cover zero in every experimental week.
- Online Appendix OA.6: with $\overline m=1$ there is a substantial gap with a clear seasonal pattern between the synthetic units; $\overline m=3$ gives a minor improvement and substantively unchanged estimates.

Table 1 compares the design with randomized alternatives using the out-of-sample RMSE over the experimental weeks, normalized by the post-intervention outcome mean.

| Max treated $\overline m$ | SC | RND | STR | 1-NN | 5-NN |
|---|---|---|---|---|---|
| 1 | 0.052 | 0.452 | 0.452 | 0.096 | 0.082 |
| 2 | 0.018 | 0.312 | 0.299 | 0.070 | 0.063 |
| 3 | 0.019 | 0.254 | 0.173 | 0.059 | 0.053 |
| 4 | 0.027 | 0.223 | 0.181 | 0.052 | 0.048 |
| 5 | 0.012 | 0.202 | 0.164 | 0.047 | 0.043 |

SC is the Constrained design; RND is random assignment with a difference in means; STR is stratified randomization with differences in means within strata; 1-NN and 5-NN are random assignment followed by nearest-neighbour matching on all pre-experiment outcomes. Randomization-based rows average 1,000 assignments. SC dominates even though it uses only fitting-period outcomes, while STR and the NN methods use all pre-intervention outcomes.

### Simulation design (Sec. 5)

$J=15$ units, $R=7$ observed covariates, $F=11$ unobserved factors; $T=30$ periods with $T_0=25$ and 5 experimental periods; $T_E=20$ fitting periods, so periods 21-25 are blank; $f_j=1/J$. $\delta_t$ and $\upsilon_t$ are the sorted (small to large) values of $T$ i.i.d. Uniform(0, 20) draws; $Z_j$ and $\mu_j$ are i.i.d. Uniform(0, 1); $\theta_t,\gamma_t,\lambda_t,\eta_t$ are i.i.d. Uniform(0, 10); $\epsilon$ and $\xi$ are i.i.d. Normal(0, $\sigma^2$) with $\sigma^2=1$. The effect arises because $Y^N$ and $Y^I$ have different parameters.

**One draw (Sec. 5.1).** The Unconstrained design ($\underline m=1$, $\overline m=14$): synthetic treated and control units track each other closely before the experiment and diverge in it (Figures 4-5), with an estimated effect around $-25$ in period 26 that then shrinks; the p-value for (17) is 0.004.

**1,000 draws (Sec. 5.2).** Five designs: Unconstrained; Constrained with $\overline m=1,\dots,7$; Weakly-targeted with $\beta\in\{0.01,\dots,100\}$; Unit-level with $\xi$ over the same grid; Penalized with $\lambda=\lambda_1=\lambda_2$ over the same grid. Unit-level weights are aggregated by (10); swaps follow the rule in [[Abadie Zhao 2021 - Synthetic Control Design Formulations]]. Metrics:

$$
\text{MAE}=\frac1{T-T_0}\sum_{t=T_0+1}^T|\hat\tau_t-\tau_t|,\qquad\text{RMSE}=\Big(\frac1{T-T_0}\sum_{t=T_0+1}^T(\hat\tau_t-\tau_t)^2\Big)^{1/2}, \tag{22}
$$

plus the p-value (19) and the 5% rejection rate (higher is better here, as the effect is non-zero).

### Table 2: linear factor model, average over 1,000 simulations

True effects: $\tau_{26}=-13.58$, $\tau_{27}=-10.99$, $\tau_{28}=-8.35$, $\tau_{29}=-5.00$, $\tau_{30}=-2.50$.

| Design | $\hat\tau_{26}$ | $\hat\tau_{27}$ | $\hat\tau_{28}$ | $\hat\tau_{29}$ | $\hat\tau_{30}$ | MAE | RMSE | $\hat p$ | $\Pr(\hat p<0.05)$ |
|---|---|---|---|---|---|---|---|---|---|
| Unconstrained | -13.57 | -10.97 | -8.37 | -5.06 | -2.52 | 0.83 | 0.97 | 0.014 | 0.946 |
| Constrained $\overline m=1$ | -13.61 | -10.97 | -8.39 | -4.86 | -2.41 | 2.93 | 3.45 | 0.057 | 0.668 |
| Constrained $\overline m=2$ | -13.58 | -10.90 | -8.43 | -5.01 | -2.40 | 1.69 | 2.00 | 0.028 | 0.854 |
| Constrained $\overline m=3$ | -13.56 | -11.00 | -8.38 | -5.05 | -2.52 | 1.26 | 1.49 | 0.019 | 0.916 |
| Constrained $\overline m=4$ | -13.59 | -11.06 | -8.40 | -4.99 | -2.50 | 1.06 | 1.25 | 0.016 | 0.935 |
| Constrained $\overline m=5$ | -13.57 | -11.01 | -8.37 | -5.02 | -2.48 | 0.93 | 1.09 | 0.015 | 0.933 |
| Constrained $\overline m=6$ | -13.51 | -10.95 | -8.29 | -5.01 | -2.47 | 0.87 | 1.02 | 0.015 | 0.942 |
| Constrained $\overline m=7$ | -13.57 | -10.96 | -8.37 | -5.06 | -2.52 | 0.83 | 0.97 | 0.014 | 0.946 |
| Weakly-targeted $\beta=0.01$ | -13.58 | -10.95 | -8.38 | -4.99 | -2.53 | 1.18 | 1.38 | 0.018 | 0.920 |
| Weakly-targeted $\beta=0.1$ | -13.57 | -11.00 | -8.34 | -4.98 | -2.52 | 0.93 | 1.08 | 0.014 | 0.949 |
| Weakly-targeted $\beta=1$ | -13.56 | -10.98 | -8.32 | -4.93 | -2.44 | 0.86 | 1.01 | 0.013 | 0.951 |
| Weakly-targeted $\beta=10$ | -13.57 | -10.98 | -8.38 | -5.01 | -2.51 | 0.94 | 1.10 | 0.013 | 0.955 |
| Weakly-targeted $\beta=100$ | -13.60 | -10.98 | -8.39 | -5.07 | -2.52 | 1.01 | 1.18 | 0.013 | 0.951 |
| Unit-level $\xi=0.01$ | -13.60 | -10.95 | -8.39 | -5.04 | -2.53 | 0.95 | 1.13 | 0.014 | 0.938 |
| Unit-level $\xi=0.1$ | -13.58 | -10.97 | -8.35 | -4.97 | -2.47 | 0.91 | 1.07 | 0.015 | 0.942 |
| Unit-level $\xi=1$ | -13.57 | -10.99 | -8.39 | -4.99 | -2.49 | 1.34 | 1.58 | 0.020 | 0.899 |
| Unit-level $\xi=10$ | -13.60 | -10.93 | -8.45 | -5.05 | -2.52 | 2.16 | 2.57 | 0.030 | 0.829 |
| Unit-level $\xi=100$ | -13.61 | -10.86 | -8.48 | -5.02 | -2.54 | 2.76 | 3.27 | 0.040 | 0.770 |
| Penalized $\lambda=0.01$ | -13.59 | -10.98 | -8.35 | -5.05 | -2.48 | 0.88 | 1.02 | 0.014 | 0.950 |
| Penalized $\lambda=0.1$ | -13.64 | -11.03 | -8.43 | -5.03 | -2.50 | 1.21 | 1.43 | 0.019 | 0.904 |
| Penalized $\lambda=1$ | -13.67 | -10.96 | -8.41 | -4.87 | -2.45 | 2.08 | 2.46 | 0.037 | 0.791 |
| Penalized $\lambda=10$ | -13.68 | -11.04 | -8.37 | -4.79 | -2.45 | 3.72 | 4.40 | 0.091 | 0.542 |
| Penalized $\lambda=100$ | -13.64 | -10.94 | -8.42 | -4.86 | -2.50 | 4.17 | 4.93 | 0.111 | 0.490 |

Unless noted, $\underline m=1$ and $\overline m=14$. The Unconstrained design performs strongly; the Constrained design improves with $\overline m$ and is almost identical to it at $\overline m=7$; the Weakly-targeted and Unit-level designs do best at intermediate $\beta$ and $\xi$; the Penalized design resembles the Unconstrained one for small $\lambda$.

### Table 3: nonlinear model (Sec. 5.2.2)

The outcomes become

$$
Y^N_{jt}=\delta_t+\exp(\theta_t'Z_j)+\exp(\lambda_t'\mu_j)+\epsilon_{jt},\qquad Y^I_{jt}=\upsilon_t+\exp(\gamma_t'Z_j)+\exp(\eta_t'\mu_j)+\xi_{jt}, \tag{23}
$$

with $\theta_t,\gamma_t,\lambda_t,\eta_t$ now i.i.d. Uniform(0, 3), since nonlinearities may induce interpolation biases. True effects: $-13.18$, $-10.72$, $-7.96$, $-5.47$, $-2.43$.

| Design | MAE | RMSE | $\hat p$ | $\Pr(\hat p<0.05)$ |
|---|---|---|---|---|
| Unconstrained | 1.99 | 2.54 | 0.059 | 0.741 |
| Constrained $\overline m=1$ / 2 / 3 / 4 | 3.51 / 2.64 / 2.23 / 2.10 | 4.27 / 3.29 / 2.83 / 2.67 | 0.061 / 0.061 / 0.058 / 0.058 | 0.717 / 0.725 / 0.745 / 0.754 |
| Constrained $\overline m=5$ / 6 / 7 | 2.05 / 2.00 / 1.98 | 2.61 / 2.56 / 2.53 | 0.060 / 0.060 / 0.058 | 0.747 / 0.738 / 0.743 |
| Weakly-targeted $\beta=0.01$ / 0.1 / 1 / 10 / 100 | 2.59 / 2.15 / 1.97 / 2.19 / 2.45 | 3.24 / 2.74 / 2.51 / 2.76 / 3.11 | 0.116 / 0.083 / 0.057 / 0.031 / 0.024 | 0.604 / 0.680 / 0.761 / 0.854 / 0.886 |
| Unit-level $\xi=0.01$ / 0.1 / 1 / 10 / 100 | 2.57 / 2.06 / 2.37 / 3.02 / 3.20 | 3.22 / 2.64 / 3.02 / 3.77 / 4.00 | 0.118 / 0.060 / 0.029 / 0.028 / 0.029 | 0.593 / 0.754 / 0.850 / 0.866 / 0.863 |
| Penalized $\lambda=0.01$ / 0.1 / 1 / 10 / 100 | 1.97 / 2.07 / 3.08 / 3.85 / 4.10 | 2.53 / 2.65 / 3.84 / 4.80 / 5.11 | 0.055 / 0.045 / 0.056 / 0.103 / 0.117 | 0.759 / 0.779 / 0.738 / 0.595 / 0.562 |

The Unit-level and Penalized designs can match and sometimes improve on the Unconstrained design: the Unit-level design ameliorates interpolation biases from aggregating the $X_j$, and the Penalized design selects units close to $\bar X$, reducing interpolation bias at the potential cost of precision when a large $\lambda$ leaves few units.

### Table 4: test size under the null (Sec. 5.2.3)

Data generated under (17), with common factors and error distributions unaffected by treatment. Average p-values and rejection rates should be near 0.5 and 0.05.

| Design | MAE | RMSE | $\hat p$ | $\Pr(\hat p<0.05)$ |
|---|---|---|---|---|
| Unconstrained | 0.97 | 1.13 | 0.495 | 0.060 |
| Constrained $\overline m=1$ / 2 / 3 / 4 | 3.00 / 1.80 / 1.37 / 1.19 | 3.55 / 2.13 / 1.62 / 1.41 | 0.495 / 0.497 / 0.505 / 0.494 | 0.056 / 0.038 / 0.048 / 0.054 |
| Constrained $\overline m=5$ / 6 / 7 | 1.07 / 0.99 / 0.96 | 1.25 / 1.17 / 1.13 | 0.496 / 0.484 / 0.495 | 0.057 / 0.054 / 0.059 |
| Weakly-targeted $\beta=0.01$ / 0.1 / 1 / 10 / 100 | 1.27 / 1.03 / 0.95 / 0.94 / 0.95 | 1.50 / 1.21 / 1.11 / 1.09 / 1.11 | 0.503 / 0.498 / 0.501 / 0.485 / 0.493 | 0.042 / 0.055 / 0.044 / 0.061 / 0.051 |
| Unit-level $\xi=0.01$ / 0.1 / 1 / 10 / 100 | 1.05 / 1.05 / 1.38 / 1.97 / 2.34 | 1.25 / 1.24 / 1.63 / 2.33 / 2.77 | 0.511 / 0.500 / 0.499 / 0.496 / 0.502 | 0.053 / 0.049 / 0.046 / 0.038 / 0.053 |
| Penalized $\lambda=0.01$ / 0.1 / 1 / 10 / 100 | 1.01 / 1.32 / 2.17 / 3.79 / 4.22 | 1.18 / 1.56 / 2.57 / 4.48 / 5.00 | 0.494 / 0.505 / 0.495 / 0.514 / 0.515 | 0.051 / 0.041 / 0.045 / 0.045 / 0.041 |

### Table 5: against randomized designs (Sec. 5.2.4)

Randomized designs are unbiased ex ante but can have large ex-post biases, especially with few treated units. With $\overline m$ treated units and the Table 2 data-generating process, the comparators are: **RND**, $\overline m$ units at random and a difference in means; **STR**, $\overline m$ strata of at least two units each, chosen to minimise the maximal within-stratum discrepancy in $Z_j$ and pre-experiment outcomes (normalized to unit variance), one unit per stratum treated at random, with stratum-size-weighted differences in means; **REG**, random assignment with OLS adjustment for the covariates $Z_j$ only (regressing on all pre-treatment outcomes is infeasible because they outnumber the units); and **1-NN / 5-NN**, random assignment followed by nearest-neighbour matching on all pre-experiment outcomes and covariates rescaled to unit variance.

| $\overline m$ | SC | RND | STR | REG | 1-NN | 5-NN |
|---|---|---|---|---|---|---|
| 1 | 3.45 | 6.35 | 6.35 | 8.14 | 5.28 | 4.40 |
| 2 | 2.00 | 4.70 | 3.53 | 6.00 | 3.69 | 3.20 |
| 3 | 1.49 | 3.91 | 2.75 | 5.11 | 3.02 | 2.66 |
| 4 | 1.25 | 3.49 | 2.44 | 4.49 | 2.67 | 2.40 |
| 5 | 1.09 | 3.22 | 2.07 | 4.12 | 2.38 | 2.28 |
| 6 | 1.02 | 3.04 | 1.95 | 3.87 | 2.24 | 2.23 |
| 7 | 0.97 | 3.01 | 1.85 | 3.90 | 2.18 | 2.32 |

Entries are RMSE averaged over 1,000 simulations. SC uses fitting-period outcomes and covariates; STR, 1-NN and 5-NN use all pre-intervention outcomes and covariates. For every $\overline m$ the synthetic control design outperforms random assignment with pre-stratification, post-stratification (matching) or regression adjustment. With Table 1, the authors read this as underscoring the potential of synthetic controls as a design strategy when units are aggregate and treated units few.

### Noisier outcomes (Online Appendix OA.7)

With $\sigma^2=5$ and $\sigma^2=10$ (Figures OA.5-OA.8), estimation and inference deteriorate and the p-value for the null rises (0.071 at $\sigma^2=5$ and 0.056 at $\sigma^2=10$ in the single draws shown). The worse pre-treatment fit signals the loss of accuracy, so the fit itself is a diagnostic.

## Examples

> [!example] Example: what the Walmart Table 1 means for a two-store test
> With at most two treated stores, random assignment leaves an out-of-sample error of about 31% of average weekly sales (0.312), large enough to swamp most promotional lifts. Stratifying on pre-period sales barely helps (0.299). Matching after randomization cuts it to 6-7%. Choosing the two stores and their weights by the synthetic control design cuts it to 1.8%, about seventeen times smaller than random assignment ($0.312/0.018\approx17$).

## Connections

- Real-data geo designs with many more treated units: [[Chen et al 2023 - Empirical Evaluation on DMA Data]], [[Chen Au 2019 - Trim Rate Selection and Simulation Study]].
- Placebo evaluation of panel estimators in marketing data: [[SDID for Geo Experiments and Marketing Panels]], [[SDID vs DiD vs Synthetic Control]].
- How stratified and matched randomization are usually done for geo tests: [[Geo-Experiment Design and Power Analysis]].

## See Also

- [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]] — the paper on one page.
- [[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]] — the p-values and intervals reported here.
