---
title: "Wang et al 2026 - Minimum Wage Sensitivity Application"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/causal-sensitivity
  - type/example
  - doc/paper
source: "[[raw/2609.19386 Wang et al 2026 - OVB in DiD.md]]"
source_location: "Sec. 2 (pp. 7-10), Sec. 6 (pp. 29-33), Table 1, Figures 1-2, Sec. 7 (pp. 33-34)"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Wang et al 2026 - OVB in DiD"
doc_type: paper
status: ingested
depends_on:
  - "[[Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends]]"
  - "[[Wang et al 2026 - DML Inference and Robustness Values for DiD]]"
used_by: []
aliases:
  - minimum wage teen employment sensitivity analysis
  - Wang et al 2026 application
---

# Wang et al 2026 - Minimum Wage Sensitivity Application

> [!summary]
> Revisiting Callaway and Sant'Anna's (2021) minimum-wage example, the paper estimates the 2007 effect of state minimum-wage rises on county teen employment. Adjusting for covariates moves the estimate from $-2.77\%$ to $-3.66\%$ but leaves a significant 2006 pre-trend of about $-3.8\%$, which under Rambachan-Roth reasoning would overturn the result. The OVB analysis gives a more nuanced answer: $RV=4.38\%$ and $XRV=0.20\%$ do not rule out an explaining-away confounder, but benchmarking shows what it would take: with moderate alignment no confounder as strong as an observed covariate does it, with extreme alignment confounders like region, income or race would, and only regional confounding reproduces the pre-trend.

## Overview

**Data and design.** The federal minimum wage was \$5.15 from 2001 to 2007. Treated: 584 counties in states that raised their minimum wage in 2007. Controls: 1,377 counties in states that did not raise it above the federal floor before the end of 2007. Canonical $2\times2$ comparison for 2007, with the preceding year as base, and the 2006 placebo as pre-trend. The covariates used as benchmarks in Figure 2 are poverty, log median income, the white population share and region.

## Main Content

### Step 1: the conventional analysis (Sec. 2, Figure 1)

| Specification | 2007 ATT | 2006 pre-trend |
|---|---|---|
| Unconditional parallel trends | $-2.77\%$ | $-3.9\%$, significant |
| Conditional parallel trends (random forests + DML) | $-3.66\%$ | $-3.8\%$ |

Treated counties are more populous, whiter, more educated and less poor, concentrated in the Midwest and West with the South under-represented; most standardized differences exceed 0.25 (the paper's Table 6). Yet adjustment hardly changes the estimate, and subtracting a persisting $-3.8\%$ pre-trend overturns it.

**Why so little change?** The exact decomposition of the adjustment is $0.0089=0.194\times0.117\times2.548\times0.154$: large selection ($\chi^2\approx6.5$), little trend explanation (about 1.4%) and weak alignment (see [[Wang et al 2026 - OVB Formula for the ATT]]).

### Step 2: minimal sensitivity reporting (Table 1)

| $\hat\theta_{s,2007}$ | s.e. | 95% CI | $RV_{\theta^*=0,\alpha=0.05}$ | $XRV_{\theta^*=0,\alpha=0.05}$ |
|---|---|---|---|---|
| $-0.0366$ | 0.0105 | $[-0.0572,-0.0160]$ | 4.38% | 0.20% |

- **XRV 0.20%**: confounders explaining at most 0.2% of the variation in treatment odds cannot explain the result away, even if they explain all remaining variation in outcome trends; equivalently, about a 0.2% rise in average treatment odds among the treated. Here that is hard to rule out.
- **RV 4.38%**: confounders explaining less than 4.38% of the residual variation in both treatment odds and untreated trends cannot push the upper confidence bound to zero at the 5% level. It corresponds to a 4.58% relative increase in the treated group's average treatment odds, or, for a single independent binary confounder, a standardized mean difference of about 0.2, which is not implausible given the observed imbalances.

### Step 3: benchmarks and contours (Sec. 6.2, Figure 2)

Contour plots show the upper confidence bound as a function of selection strength ($x$-axis, $1-R^2_{O_{XU}\sim O_X\mid D=0}$) and trend strength ($y$-axis, $\eta^2_{\Delta Y\sim U\mid X,D=0}$) for two alignments. The observed upper bound is $-0.016$. Red diamonds mark confounders "$1\times$" as strong as each covariate.

| Benchmark (1x) | Upper bound, $\lvert\rho_0\rvert=0.3$ | Upper bound, $\lvert\rho_0\rvert=1$ |
|---|---|---|
| poverty | $-0.0143$ | $-0.0027$ |
| log median income | $-0.0122$ | $0.0044$ |
| white share | $-0.0131$ | $0.0015$ |
| region | $-0.0041$ | $0.032$ |

- **Moderate alignment** ($\lvert\rho_0\rvert=0.3$): no benchmark crosses zero, and none reproduces the 2006 pre-trend (the blue pre-trend-extrapolation contour lies far to the right).
- **Extreme alignment** ($\lvert\rho_0\rvert=1$): adversarial confounders like region, income or race would explain the effect away; the 2006 pre-trend can be rationalized by regional confounding but not by race, poverty or income.
- With estimation uncertainty accounted for (the paper's Table 9), confounders comparable to the observed covariates are not strong enough to explain the effect away or to reproduce the pre-trend.

### Conclusion of the application (Secs. 6.2-7)

The finding is not immune to confounding, but overturning it needs confounders stronger than, or more adversarial than, the observed covariates, and reproducing the 2006 pre-trend needs even more. A critic must name omitted variables comparable to regional confounding that are also sufficiently adversarial. If such confounders can be ruled out, anticipation becomes a more credible explanation of the pre-trend (paper's App. G.5, not read).

## Examples

> [!example] Worked example: the same report for a regional sales test (illustration, not from the paper)
> A pricing test in 12 Western regions against 30 holdouts shows a significant negative pre-trend. Rather than drop the study, compute the contour plot with region size, urban share and baseline growth as benchmarks. If only an adversarial confounder as strong as "West vs elsewhere" would erase the effect, the debate becomes concrete: is there a Western-specific shock to demand, aligned with the pricing decision, of that size?

## Connections

- [[Difference-in-Differences with Multiple Time Periods - Overview]] — Callaway and Sant'Anna (2021), whose minimum-wage example is revisited.
- [[Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs]] — the Rambachan-Roth reading of a pre-trend.
- [[Cinelli Hazlett 2020 - Darfur Application and Reporting]] — the same reporting template for regression.

## See Also

- [[Wang et al 2026 - OVB in DiD - Overview]] — the paper on one page.
