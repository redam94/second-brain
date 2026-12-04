---
title: "Chen Au 2019 - Trim Rate Selection and Simulation Study"
tags:
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
  - type/application
  - doc/paper
source: "[[raw/1908.02922 Chen Au 2019 - Trimmed Match for Paired Geo Experiments.md]]"
source_location: "Sec. 6, p. 10; Sec. 7, 7.1-7.2, Tables 2-3, Figure 1, pp. 10-14"
date_ingested: 2026-12-03
folder: "Market Response Models/Geo-Experiment Methodology/Chen Au 2019 - Trimmed Match for Paired Geo Experiments"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]]"
  - "[[Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives]]"
used_by:
  - "[[Chen Au 2019 - Case Studies and Discussion]]"
aliases:
  - data-driven trim rate
  - Trimmed Match trim rate selection
  - Trimmed Match simulation study
---

# Chen Au 2019 - Trim Rate Selection and Simulation Study

> [!summary]
> The trim rate is chosen by minimising the width of a two-sided $100(1-\alpha_0)\%$ Trimmed Match interval with $\alpha_0=0.5$, an extension of Jaeckel's variance-minimising rule that also works under budget constraints. In simulations with 50 geo pairs whose sizes follow half-normal, log-normal or half-Cauchy laws and a binding budget, Trimmed Match with the data-driven trim rate is the most robust of the five estimators compared: it is never far from the best RMSE, while the empirical, sign-test and rank-test estimators each fail badly in some scenario. Its intervals undercover slightly (86-92% for nominal 90%), and it stays useful when geo-level iROAS differ.

## Overview

Section 6 removes the tuning parameter, and Section 7 asks two questions: how good is Trimmed Match when its assumptions hold, and how badly does it degrade when the constant-iROAS assumption fails?

## Main Content

### Choosing the trim rate (Sec. 6)

For the location problem, Jaeckel (1971) proposed choosing a trimmed mean's trim rate by minimising an empirical estimate of its asymptotic variance, and Hall (1981) proved the approach is generally consistent. The same could be done for Trimmed Match by estimating the asymptotic variance of $\hat\theta^{(trim)}_\lambda$ assuming independent samples of $(X,Y)$; this fits the no-budget case but not budget constraints. (Some asymptotic analysis is reported in the earlier arXiv version v2.)

> [!definition] Definition: data-driven trim rate (Chen Au 2019, Sec. 6)
> Keep Jaeckel's idea of minimising the uncertainty of the point estimate, but measure that uncertainty by the **width of the two-sided $100(1-\alpha_0)\%$ Trimmed Match confidence interval** of Section 5.2, for a pre-specified $\alpha_0\in(0,1)$. The authors' numerical studies suggest $\alpha_0=0.5$ is reliable in mean squared error for both light- and heavy-tailed data; $\hat\lambda$ denotes the trim rate chosen this way with $\alpha_0=0.5$.

^def-chen-au-data-driven-trim-rate

### Simulation design (Sec. 7)

Budget-constrained scenarios meet Assumption 0 by pre-specifying each geo's potential control spend; the potential treatment spend depends on the assignment.

1. **Geo sizes.** $z_g=F^{-1}\big(g/(2n+1)\big)$ for $g=1,\dots,2n$, with $F$ half-normal, log-normal or half-Cauchy (increasing heterogeneity). Geos are paired by size (the two largest form a pair, and so on) and randomised within pairs.
2. **Control outcomes.** $S_g^{(C)}=0.01\times z_g\times(1+0.25\times(-1)^g)$ and $R_g^{(C)}=z_g$, a nonlinear spend-response relationship unaffected by assignment.
3. **Budget.** $B=0.25\times r\times\sum_{g=1}^{2n}S_g^{(C)}$ for total incremental spend, with $r>0$ the intensity of incremental spend. For a treated geo, $\Delta_g^S=S_g^{(C)}\times B/\sum_{g'\in\mathcal T}S_{g'}^{(C)}$: incremental spend is proportional to potential control spend and depends on which geos are treated.
4. **Observed outcomes.** Control geos: $S_g=S_g^{(C)}$, $R_g=R_g^{(C)}$. Treated geos: $S_g=S_g^{(C)}+\Delta_g^S$, $R_g=R_g^{(C)}+\theta_g\times\Delta_g^S$, with $\theta_g=\theta_0\times(1+\delta\times(-1)^g)$ and $\delta\in[0,1]$ the deviation from Assumption 1.

When $\delta>0$ the overall iROAS depends on the assignment and is ill-defined. The paper uses as truth a virtual experiment that treats all $2n$ geos with doubled budget $2B$, giving $\Delta_g^S=0.5\times r\times S_g^{(C)}$ and the static quantity

$$
\theta^*=\theta_0+\delta\times\theta_0\times\frac{\sum_gz_g\cdot\big(0.25+(-1)^g\big)}{\sum_gz_g\cdot\big(1+0.25\times(-1)^g\big)}.
$$

Each scenario simulates $K=10{,}000$ random assignments, the only source of randomness. Results are reported for $n=50$ pairs and $\theta_0=10$ (other settings such as $n=25$ gave similar conclusions). Metrics: RMSE and bias of the point estimate over replicates; one-sided power $K^{-1}\sum_kI(\hat\theta^{(k)}_{\alpha/2}>0)$, the share of replicates whose interval lower bound is above zero; and two-sided empirical coverage of $\theta^*$.

### Results when Assumption 1 holds (Sec. 7.1, $\delta=0$)

Table 2: RMSE (bias) for $r\in\{0.5,1,2\}$. Entries more than twice the best RMSE in the scenario are flagged red in the paper.

| $F$ | $r$ | emp | binom | rank | trim (0.10) | trim ($\hat\lambda$) |
|---|---|---|---|---|---|---|
| Half-Normal | 0.5 | 2.54 (0.29) | 688.47 (1.20) | 27.82 (0.64) | 40.40 (0.78) | 1.09 (-0.07) |
| Half-Normal | 1.0 | 0.35 (0.05) | 490.91 (19.51) | 5.30 (0.31) | 0.51 (0.12) | 0.38 (-0.00) |
| Half-Normal | 2.0 | 0.16 (0.01) | 1.59 (0.94) | 0.24 (0.04) | 0.19 (0.03) | 0.19 (-0.01) |
| Log-Normal | 0.5 | 20.09 (0.64) | 224.89 (-26.62) | 111.33 (-0.16) | 114.92 (1.07) | 1.96 (0.10) |
| Log-Normal | 1.0 | 0.86 (0.11) | 219.46 (-2.93) | 7.84 (0.35) | 0.60 (0.14) | 0.54 (0.04) |
| Log-Normal | 2.0 | 0.41 (0.03) | 1.65 (0.99) | 0.28 (0.05) | 0.23 (0.03) | 0.24 (0.00) |
| Half-Cauchy | 0.5 | 10.26 (-1.92) | 2143.22 (-6.85) | 446.95 (6.96) | 222.86 (-0.73) | 5.20 (1.02) |
| Half-Cauchy | 1.0 | 4.49 (-0.37) | 299.33 (9.33) | 2.25 (0.63) | 1.03 (0.27) | 1.27 (0.21) |
| Half-Cauchy | 2.0 | 2.20 (-0.08) | 1.80 (1.06) | 0.47 (0.12) | 0.34 (0.06) | 0.36 (0.02) |

- Every estimator improves as $r$ (incremental spend intensity) increases.
- The rank-test estimator is generally more efficient than the sign-test estimator, but both do poorly relative to Trimmed Match.
- Some trimming helps when geo sizes come from the heavier-tailed log-normal and half-Cauchy laws.
- The data-driven $\hat\lambda$ generally beats a fixed $\lambda\in\{0,0.10\}$, even in the half-normal case at $r=0.5$.
- Trimmed Match with $\hat\lambda$ is the most robust estimator across all three distributions.

Table 3: power, with empirical coverage of the nominal 90% interval in parentheses (%).

| $F$ | $r$ | emp | binom | rank | trim (0.10) | trim ($\hat\lambda$) |
|---|---|---|---|---|---|---|
| Half-Normal | 0.5 | 86 (95) | 3 (95) | 52 (95) | 55 (95) | 88 (92) |
| Half-Normal | 1.0 | 100 (89) | 9 (97) | 91 (93) | 99 (90) | 100 (87) |
| Half-Normal | 2.0 | 100 (89) | 100 (93) | 100 (90) | 100 (89) | 100 (86) |
| Log-Normal | 0.5 | 16 (96) | 1 (94) | 50 (95) | 52 (95) | 60 (92) |
| Log-Normal | 1.0 | 47 (93) | 9 (96) | 97 (92) | 100 (90) | 99 (88) |
| Log-Normal | 2.0 | 100 (93) | 100 (93) | 100 (90) | 100 (90) | 100 (87) |
| Half-Cauchy | 0.5 | 0 (100) | 0 (96) | 7 (95) | 9 (96) | 13 (92) |
| Half-Cauchy | 1.0 | 0 (100) | 28 (97) | 98 (91) | 98 (93) | 94 (92) |
| Half-Cauchy | 2.0 | 0 (100) | 100 (93) | 100 (90) | 100 (93) | 100 (89) |

Trimmed Match with $\hat\lambda$ can undercover slightly, as anticipated in Section 5.2, but has considerably more power than the empirical and sign-test estimators at low ($r=0.5$) or moderate ($r=1.0$) spend intensity, more power than the rank-test estimator at $r=0.5$, and is competitive elsewhere. The empirical estimator's power collapses to 0 under half-Cauchy geo sizes.

### Results when Assumption 1 is violated (Sec. 7.2)

With $r=1.0$ fixed, half the geos have iROAS $\theta_0(1-\delta)$ and half $\theta_0(1+\delta)$. Figure 1 plots RMSE$/\theta^*$ against $\delta\in[0,1]$ on a log scale:

- Trimmed Match significantly outperforms the sign-test and rank-test estimators in all scenarios.
- The empirical estimator slightly outperforms Trimmed Match for half-normal geo sizes; Trimmed Match significantly outperforms it for the heavier-tailed log-normal and half-Cauchy cases.
- Trimmed Match still gives a useful estimate of $\theta^*$ when Assumption 1 is heavily violated at $\delta=1$.

## Examples

> [!example] Example: reading Table 2 as a practitioner
> Take log-normal geo sizes at low spend intensity ($r=0.5$). The no-trimming empirical estimator has RMSE 20.09 against a true iROAS of $\theta_0=10$: its typical error is about twice the effect. A fixed 10% trim does worse (114.92), because the wrong pairs get trimmed when spend is thin. The data-driven trim rate brings RMSE to 1.96, roughly a 20% error. The lesson is less "trim" than "let the data choose how much to trim".

## Connections

- The design pairs geos by size and randomises within pairs, the classical matched design of [[Geo-Experiment Design and Power Analysis]]; [[Chen et al 2023 - Supergeo Design - Overview]] later generalises how units are grouped and compares against Trimmed Match.
- The heavy-tailed geo-size laws (half-Cauchy especially) are the regime where TBR-style aggregation also struggles; compare [[TBR Design Sensitivity and the Stationarity Assumption]].

## See Also

- [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]] — the estimator and interval being evaluated.
- [[Chen Au 2019 - Case Studies and Discussion]] — the same comparison on real experiments.
