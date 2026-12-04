---
title: "Yang et al 2024 - Simulations and Didi Subsidy Experiment"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/application
  - doc/paper
source: "[[raw/2403.11400 Yang et al 2024 - Spatially Randomized Designs.md]]"
source_location: "Sec. 4.1 (nondynamic simulation, Fig. 3, Table 1, Fig. 4), pp. 15-17; Sec. 4.2 (dynamic simulation, Table 2, Fig. 5), pp. 17-18; Sec. 4.3 (ride-hailing simulator, Table 3), pp. 18-19; Sec. 4.4 (Didi Chuxing experiment, Fig. 6), p. 19; Sec. 5, p. 20"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Yang et al 2024 - Spatially Randomized Designs"
doc_type: paper
status: ingested
depends_on:
  - "[[Yang et al 2024 - MSE, Power and Optimal Cluster Size]]"
  - "[[Yang et al 2024 - Dynamic Setting with Carryover]]"
used_by: []
aliases:
  - Yang et al 2024 Table 1
  - Didi Chuxing customer subsidy switchback
---

# Yang et al 2024 - Simulations and Didi Subsidy Experiment

> [!summary]
> On triangular, square and hexagonal grids ($r=3,4,6$; $R=36,81,144$; clusters of 9), both spatial designs beat the global design in MSE in almost every cell, with ratios falling as $R$ and the noise correlation $\rho$ grow (for example 0.062 for the DR estimator under unit-level randomization at $R=144$, $r=3$, $\rho=0.9$). Both keep type I error near 0.05 and have more power. In a ride-hailing simulator with 64 squares, unit-level randomization cut MSE to 1-4% of the global design's without interference and 13-16% with it. A Didi Chuxing customer-subsidy switchback across 17 regions found a significant increase in driver income.

## Overview

Interference neighbours are the adjacent units throughout, motivated by ride-hailing, where a policy in one area moves drivers to neighbouring areas. Ratios below 1 mean the spatial design beats the global design.

## Main Content

### Nondynamic simulation (Sec. 4.1)

**Layouts.** $R=36,81,144$ units arranged as tilings whose units have $r=3,4,6$ neighbours (triangles, squares, hexagons), clusters of $|\mathcal C_j|=9$, so $m=4,9,16$ (Fig. 3).

**Parametric DGP.** $O_{\iota}\sim N(4,1)$; $\alpha_\iota=8+2\{f_1(\iota_x)+g_1(\iota_y)\}$ and $\beta_\iota=f_2(\iota_x)+g_2(\iota_y)$ from random Fourier series ($K=3$, coefficients $U(0,1)$) in the normalised coordinates; $\gamma_\iota=s_y\alpha_\iota/\sum\alpha$ and $\theta_\iota=0.6s_y\beta_\iota/\sum\beta$, where $s_y$ is an $s\%$ improvement, $s\in\{0,0.25,\dots,2\}$.

**Semiparametric DGP.** $Y=5+3(O+\bar O)\sin\{\frac\pi8(\iota_x+\iota_y)\}+sA+0.5s\bar A+0.5e$, $O\sim N(4,1)$ truncated to $(3,5)$, $s$ from 0 to 0.015 in steps of 0.0025.

**Noise.** $\mathrm{cov}(e_\iota,e_{\iota'})=\rho^{d_{\iota\iota'}}$ with $d$ the scaled distance, $\rho\in\{0.3,0.6,0.9\}$; $N=30$ days, 500 replications.

**Table 1 (MSE ratios to global; $r_1$ individual, $r_2$ cluster).** The table labels the middle layout $R=64$; the text says 81.

| Model | $R$ | Ratio | (3,0.9) | (3,0.6) | (3,0.3) | (4,0.9) | (4,0.6) | (4,0.3) | (6,0.9) | (6,0.6) | (6,0.3) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Parametric | 36 | $r_1$ | 0.360 | 0.379 | 0.421 | 0.544 | 0.582 | 0.661 | 0.982 | 1.042 | 1.171 |
| | | $r_2$ | 0.522 | 0.554 | 0.593 | 0.641 | 0.690 | 0.759 | 0.674 | 0.724 | 0.795 |
| | 64 | $r_1$ | 0.214 | 0.200 | 0.195 | 0.316 | 0.306 | 0.319 | 0.577 | 0.557 | 0.577 |
| | | $r_2$ | 0.370 | 0.361 | 0.361 | 0.457 | 0.460 | 0.485 | 0.493 | 0.497 | 0.524 |
| | 144 | $r_1$ | 0.117 | 0.130 | 0.155 | 0.187 | 0.219 | 0.259 | 0.357 | 0.413 | 0.485 |
| | | $r_2$ | 0.185 | 0.196 | 0.212 | 0.246 | 0.272 | 0.090 | 0.271 | 0.298 | 0.339 |
| Semiparametric | 36 | $r_1$ | 0.186 | 0.202 | 0.239 | 0.352 | 0.382 | 0.459 | 0.286 | 0.316 | 0.385 |
| | | $r_2$ | 0.306 | 0.331 | 0.378 | 0.438 | 0.484 | 0.576 | 0.363 | 0.399 | 0.466 |
| | 64 | $r_1$ | 0.103 | 0.106 | 0.118 | 0.165 | 0.175 | 0.204 | 0.138 | 0.153 | 0.185 |
| | | $r_2$ | 0.163 | 0.173 | 0.192 | 0.199 | 0.214 | 0.244 | 0.190 | 0.203 | 0.231 |
| | 144 | $r_1$ | 0.062 | 0.068 | 0.079 | 0.096 | 0.107 | 0.127 | 0.080 | 0.090 | 0.107 |
| | | $r_2$ | 0.089 | 0.095 | 0.107 | 0.102 | 0.111 | 0.129 | 0.102 | 0.111 | 0.129 |

The authors read it as: spatial designs consistently reduce MSE, more so as $\rho$ or $R$ rises; unit-level randomization is generally better for $r=3,4$ and clustering for $r=6$. In the table the $r=6$ reversal shows under the parametric model (for example 0.357 vs 0.271 at $R=144$, $\rho=0.9$) but not under the semiparametric one, where $r_1<r_2$ in every cell. The one parametric $r_1$ above 1 (1.042 and 1.171 at $R=36$, $r=6$) is the small-city, wide-interference case. The 0.090 entry is out of line with its row and may be a misprint.

**Power (Fig. 4).** With $s=0$ both spatial designs keep type I error near 0.05; as the effect grows they have higher power than the global design under both models, and power improves with larger $R$ or smaller $r$.

### Dynamic simulation (Sec. 4.2)

Same layouts; $M=12$ intervals, $N=30$ days. The parametric DGP lets $\alpha,\beta,\Lambda$ vary over time through Fourier functions $h_k(t)$, sets $B$ to a normalised spatial surface in $[0.3,0.8]$, state noise $E=0.1e$, and scales $\gamma,\theta,\Gamma,\Theta$ to give $s\%$ improvements. The nonparametric DGP is $Y=5+2O\sin\{\frac\pi8(\iota_x+\iota_y+t/M)+s(A+\bar A)\}+0.5e$ with states drawn around $2+A$ under a low-rank covariance governed by $\rho$.

**Table 2 (MSE ratios; seven columns printed).**

| Model | $R$ | Ratio | (3,0.9) | (3,0.6) | (3,0.3) | (4,0.9) | (4,0.6) | (4,0.3) | (6,0.9) |
|---|---|---|---|---|---|---|---|---|---|
| Parametric | 36 | $r_1$ | 0.315 | 0.350 | 0.410 | 0.551 | 0.603 | 0.694 | 1.067 |
| | | $r_2$ | 0.495 | 0.513 | 0.543 | 0.693 | 0.738 | 0.808 | 0.726 |
| | 64 | $r_1$ | 0.249 | 0.252 | 0.267 | 0.434 | 0.444 | 0.475 | 0.709 |
| | | $r_2$ | 0.291 | 0.302 | 0.326 | 0.388 | 0.416 | 0.471 | 0.428 |
| | 144 | $r_1$ | 0.116 | 0.126 | 0.142 | 0.196 | 0.211 | 0.238 | 0.366 |
| | | $r_2$ | 0.103 | 0.114 | 0.138 | 0.158 | 0.179 | 0.224 | 0.165 |
| Semiparametric | 36 | $r_1$ | 0.139 | 0.135 | 0.152 | 0.181 | 0.156 | 0.181 | 0.193 |
| | | $r_2$ | 0.641 | 0.713 | 0.809 | 0.666 | 0.757 | 0.871 | 0.705 |
| | 64 | $r_1$ | 0.073 | 0.070 | 0.075 | 0.084 | 0.082 | 0.085 | 0.089 |
| | | $r_2$ | 0.425 | 0.474 | 0.587 | 0.355 | 0.409 | 0.503 | 0.352 |
| | 144 | $r_1$ | 0.033 | 0.032 | 0.033 | 0.037 | 0.035 | 0.038 | 0.043 |
| | | $r_2$ | 0.224 | 0.250 | 0.296 | 0.218 | 0.245 | 0.291 | 0.221 |

The trends match the static case and Theorems 3.2 and 3.4; in all scenarios spatial designs outperform the global design in power (Fig. 5).

### Ride-hailing simulator (Sec. 4.3)

The simulator of Zhou et al. (2021) draws demand from historical data and initial driver supply from early-day data, then evolves supply through order dispatch; its driver earnings, response rates and idle times are within 2% of real figures. The largest square region of a city is split into $R=64$ equal squares; $N=20$ days of $M=24$ hourly intervals; policies with true ATE improvements of 0%, 1%, 2%, 5%; 300 Monte Carlo runs. The parametric dynamic model is fitted under the global design (benchmark) and an individual-randomized design with temporal randomization (proposed).

**Table 3.**

| Effect | Power, no interference: benchmark | proposed | Power, interference: benchmark | proposed | MSE ratio, no interference | MSE ratio, interference |
|---|---|---|---|---|---|---|
| 0% | 0.07 | 0.06 | 0.07 | 0.05 | 0.010 | 0.129 |
| 1% | 0.16 | 1.00 | 0.16 | 0.32 | 0.013 | 0.134 |
| 2% | 0.33 | 1.00 | 0.33 | 0.89 | 0.016 | 0.128 |
| 5% | 0.87 | 1.00 | 0.87 | 1.00 | 0.037 | 0.158 |

Both designs hold type I error; the spatial design has lower MSE and higher power with or without interference.

### Didi Chuxing customer-subsidy experiment (Sec. 4.4)

> [!definition] Real-data design (Yang et al 2024, Sec. 4.4)
> A customer subsidy was tested on the Didi Chuxing platform in a metropolitan area split into $R=17$ regions, using an individual-randomized switchback over $N=24$ days (2020-02-19 to 2020-03-13) with 30-minute intervals ($M=48$). Adjacent regions are interference neighbours; over 90% of requests were served by drivers in the same region. State: number of requests; outcome: drivers' total income.

^yang2024-didi

The parametric dynamic model found a significant effect ($p=1.0158\times10^{-5}$): the subsidy raised overall driver income. Fitted values track observed daily income for the two regions that dominate city revenue, with no systematic residual pattern (Fig. 6); low-income regions with sparse requests have noisier residuals. With few units and many intervals, the example illustrates feasibility rather than comparing designs.

## Examples

*Interpretive illustration, not from the paper.* For a geo test with about 36 regional clusters where spillover reaches about six neighbours, the parametric Table 1 row ($R=36$, $r=6$) says randomizing single regions can be worse than switching everything together (ratio above 1), while clusters of 9 still cut MSE by 20-33%. With 144 regions the same spillover leaves both spatial designs at roughly a quarter to a half of the global design's MSE (0.27-0.34 for clusters, 0.36-0.49 for single regions).

## Connections

- Theory being checked: [[Yang et al 2024 - MSE, Power and Optimal Cluster Size]] and [[Yang et al 2024 - Dynamic Setting with Carryover]].
- Compare the hotel-network simulations of [[Jia Kallus Yu 2023 - Hotel Network Simulations]], which test a design-based estimator on the same spatial-plus-carryover problem.
- The Didi experiment is a switchback in the sense of [[Switchback Experiment Design and Analysis]], run unit by unit.

## See Also

- [[Yang et al 2024 - Spatially Randomized Designs - Overview]]
- [[Geo-Experiment Methodology - Overview]]
