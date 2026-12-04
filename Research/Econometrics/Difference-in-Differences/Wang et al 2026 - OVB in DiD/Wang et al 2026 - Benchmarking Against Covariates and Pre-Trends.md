---
title: "Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/causal-sensitivity
  - type/method
  - doc/paper
source: "[[raw/2609.19386 Wang et al 2026 - OVB in DiD.md]]"
source_location: "Sec. 4 (4.1-4.2), pp. 21-24; inference for benchmarks Sec. 5.2, pp. 27-28"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Wang et al 2026 - OVB in DiD"
doc_type: paper
status: ingested
depends_on:
  - "[[Wang et al 2026 - OVB Formula for the ATT]]"
  - "[[Wang et al 2026 - Selection Strength via Treatment Odds and Imbalance]]"
  - "[[Cinelli Hazlett 2020 - Bounding Confounder Strength with Observed Covariates]]"
  - "[[Honest DiD - Sensitivity to Parallel Trends Violations]]"
used_by:
  - "[[Wang et al 2026 - DML Inference and Robustness Values for DiD]]"
  - "[[Wang et al 2026 - Minimum Wage Sensitivity Application]]"
aliases:
  - covariate benchmarking for DiD
  - pre-trend benchmarking of confounding
  - bias-factor extrapolation
---

# Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends

> [!summary]
> Absolute statements about $U$ are hard; relative ones are easier. The paper offers two anchors. **Covariate benchmarks**: "$U$ adds no more explanatory power, for trends and for treatment odds, than observed covariate $X_j$ adds on top of the others", with multipliers $k_{0\Delta Y,j}$, $k_{0D,j}$ and a benchmark alignment $\rho_{0,j}$. **Pre-trend benchmarks**: with one extra pre-period, the pre-period placebo is a pure bias, so assuming post-period bias is at most $k$ times it gives either Rambachan-Roth-style **magnitude extrapolation**, or, when the confounders are the same before and after, **bias-factor extrapolation** that transports $\rho_0$, $C_{0\Delta Y}$, $C_{0D}$ but re-estimates the scale.

## Overview

Benchmarking ties the abstract sensitivity parameters to quantities a reader can inspect: a balance table and the trend-explaining power of each covariate, or a pre-period placebo. It mirrors [[Cinelli Hazlett 2020 - Bounding Confounder Strength with Observed Covariates]], adapted to DiD's odds-based selection factor, and connects to [[Honest DiD - Sensitivity to Parallel Trends Violations]].

## Main Content

### Benchmarking against an observed covariate (Sec. 4.1)

Split $X=(X_j,X_{-j})$ and define

> [!definition] Definition: covariate benchmark multipliers (Wang et al 2026, Sec. 4.1)
> $$
> k_{0\Delta Y,j}:=\frac{\eta^2_{\Delta Y\sim U,X_j\mid X_{-j},D=0}-\eta^2_{\Delta Y\sim X_j\mid X_{-j},D=0}}{\eta^2_{\Delta Y\sim X_j\mid X_{-j},D=0}},
> $$
> $$
> k_{0D,j}:=\frac{R^2_{O_X\sim O_{X_{-j}}\mid D=0}-R^2_{O_{XU}\sim O_{X_{-j}}\mid D=0}}{1-R^2_{O_X\sim O_{X_{-j}}\mid D=0}}.
> $$
> $k=1$ means that adding $U$ brings roughly the same additional explanatory power as adding $X_j$. The trend and selection factors can then be written as
> $$
> \eta^2_{\Delta Y\sim U\mid X,D=0}=k_{0\Delta Y,j}\,\frac{\eta^2_{\Delta Y\sim X_j\mid X_{-j},D=0}}{1-\eta^2_{\Delta Y\sim X_j\mid X_{-j},D=0}},\qquad 1-R^2_{O_{XU}\sim O_X\mid D=0}=k_{0D,j}\,\frac{1-R^2_{O_X\sim O_{X_{-j}}\mid D=0}}{R^2_{O_X\sim O_{X_{-j}}\mid D=0}}.
> $$

^def-wang-covariate-benchmarks

**Alignment.** $\rho_0$ is not a measure of explanatory power but of how systematically $U$ pushes treatment odds and outcome trends the same way (different functional forms attenuate it). Its benchmark is

$$
\rho_{0,j}:=\operatorname{Cor}\big(g_{0s}-g_{0s,-j},\;O_X-O_{X_{-j}}\mid D=0\big),
$$

the alignment that $X_j$ itself shows. Each factor may be benchmarked separately (details in the paper's App. C.1, not read). For inference, the plug-in bound (Sec. 5.2) uses $G_{0\Delta Y,j}:=(\sigma^2_{0s,-j}-\sigma^2_{0s})/\sigma^2_{0s}$, $G_{0D,j}:=(\nu^2_{0s}-\nu^2_{0s,-j})/\nu^2_{0s,-j}$ and an estimate of $\rho_{0,j}$ built from $\theta_s-\theta_{s,-j}$, where $\theta_{s,-j}$ is the short ATT that conditions on $X_{-j}$ only:

$$
\theta_\pm=\theta_s\pm\lvert\rho_{0,j}\rvert\sqrt{k_{0\Delta Y,j}G_{0\Delta Y,j}\,\frac{k_{0D,j}G_{0D,j}}{1-k_{0D,j}G_{0D,j}}}\;\sqrt{\sigma^2_{0s}\nu^2_{0s}}.
$$

### Benchmarking against a pre-period (Sec. 4.2)

Add a period $t=0$, treatment after $t=1$, and the placebo comparison of $t=1$ with $t=0$ using $\Delta Y^{pre}:=Y_1-Y_0$. If $(X^{pre},U^{pre})$ make parallel trends hold before treatment, then $\theta^{pre}=0$, so the estimated placebo $\theta_s^{pre}$ **is** the pre-period bias, and Theorem 1 gives

$$
\lvert\rho_0^{pre}\rvert\,C^{pre}_{0\Delta Y}\,C^{pre}_{0D}\,S_0^{pre}=\lvert\theta_s^{pre}\rvert,
$$

which pins down the product of the pre-period factors, not each one. If the same variables confound in both periods, $(X^{pre},U^{pre})=(X,U)$, as in the application, then the selection factor and $\nu^2_{0s}$ carry over exactly, since $D$ is unchanged.

> [!definition] Definition: two pre-trend extrapolations (Wang et al 2026, Sec. 4.2)
> **Magnitude extrapolation** (the Rambachan-Roth logic): $\lvert\theta-\theta_s\rvert\le k\lvert\theta_s^{pre}\rvert$, giving $\theta_\pm=\theta_s\pm k\lvert\theta_s^{pre}\rvert$. This is equivalent to $k=k_\rho\,k_{\Delta Y}\,k_D\,k_S$ with $k_\rho:=\lvert\rho_0\rvert/\lvert\rho_0^{pre}\rvert$, the analogous ratios for trend and selection, and the estimable $k_S:=S_0/S_0^{pre}$.
> **Bias-factor extrapolation**: transport only the non-identified factors and re-estimate the scale,
> $$
> \theta_\pm=\theta_s\pm k\,\frac{S_0}{S_0^{pre}}\,\lvert\theta_s^{pre}\rvert,\qquad k=k_\rho\,k_{\Delta Y}\,k_D.
> $$

^def-wang-pretrend-extrapolation

Read through the decomposition, magnitude extrapolation folds the estimable scale ratio $k_S$ into the multiplier $k$, while bias-factor extrapolation estimates it and asks for a judgment only on the non-identified factors. The paper also notes that pre-trend scenarios can be combined with covariate benchmarks, which translates a pre-trend into multiples of an observed covariate's strength.

## Examples

> [!example] Worked example: pre-period placebo in a store test (illustration, not from the paper)
> A retailer's DiD of a loyalty launch finds a pre-period placebo of $-1.0$ point and a post estimate of $-3.0$ points (a fall in churn). Magnitude extrapolation with $k=1$ gives $[-4.0,-2.0]$. Suppose the estimated scale is 20% larger after launch, because more variation in churn is left unexplained by store covariates. Bias-factor extrapolation with $k=1$ then uses $1.2\times1.0$, giving $[-4.2,-1.8]$: the same confounder, acting through a noisier outcome, produces a larger bias.

## Connections

- [[Honest DiD - Sensitivity to Parallel Trends Violations]], [[Baker et al 2025 - Event Studies and Pre-Trends in 2xT Designs]] — magnitude-based bounds from pre-trends.
- [[Pre-Trend Testing and Its Pitfalls]] — why a pre-trend is not a test of parallel trends, but can be a benchmark.
- [[Cinelli Hazlett 2020 - Informal Benchmarking Pitfalls and Related Methods]] — why informal benchmarks can mislead and formal ones are needed.

## See Also

- [[Wang et al 2026 - Minimum Wage Sensitivity Application]] — benchmarks against poverty, income, race and region, and the 2006 pre-trend.
