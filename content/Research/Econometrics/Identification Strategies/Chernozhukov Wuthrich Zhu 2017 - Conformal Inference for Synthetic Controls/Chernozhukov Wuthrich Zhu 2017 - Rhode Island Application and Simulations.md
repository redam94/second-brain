---
title: "Chernozhukov Wuthrich Zhu 2017 - Rhode Island Application and Simulations"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - type/application
  - doc/paper
source: "[[raw/1712.09089 Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls.md]]"
source_location: "Sec. 5, pp. 29-31; Figures 1-6 and Tables 1-2, pp. 36-40; Appendix G, pp. 53-55; Appendix I, Tables I.1-I.4 and Figures I.1-I.2, pp. 96-101"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]]"
  - "[[Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets]]"
used_by: []
aliases:
  - Rhode Island decriminalization conformal inference
  - CWZ simulation study
---

# Chernozhukov Wuthrich Zhu 2017 - Rhode Island Application and Simulations

> [!summary]
> Re-analysing Cunningham and Shah (2018), the paper tests whether Rhode Island's 2003 decriminalization of indoor prostitution changed log female gonorrhea incidence, using DiD, synthetic control and constrained Lasso with the 49 other states and DC as controls ($T_0=19$, $T_*=6$). Placebo tests favour the constrained Lasso and synthetic control over DiD; the zero-effect null for 2004-2009 is rejected at 10% by all three methods under both permutation schemes; pointwise intervals show a significant decrease from about the fourth year on. In simulations the test has size close to 10% under iid or stationary data whatever the proxy, is distorted when the data trend and the proxy is misspecified, and has power near an oracle bound when the proxy is correct.

## Overview

Section 5 is the application; Figure 1 and Appendix G (with Tables I.1-I.4 and Figures I.1-I.2) are the Monte Carlo evidence. Both use the three proxies the paper recommends for practice: DiD, canonical synthetic control and constrained Lasso with $K=1$ ([[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Proxy Estimators]]).

## Main Content

### The application (Sec. 5)

**Setting.** A Rhode Island judge unexpectedly decriminalized indoor sex work in July 2003; until recriminalization in November 2009 the state had decriminalized indoor prostitution while street prostitution stayed prohibited. Cunningham and Shah (2018) study the effect on female gonorrhea incidence. The outcome is log female gonorrhea cases per 100,000 from the CDC Gonorrhea Surveillance Program, available from 1985, so $T_0=19$ (1985-2003) and $T_*=6$ (2004-2009). The controls are all other US states and DC, $J=50$. Figure 3 plots the raw series: Rhode Island starts near 5 in 1985, falls to about 4 by the mid-1990s and stays there until 2003, then drops to roughly 3.3 by 2009 (read from the figure).

**Implementation.** Statistic $S_1$; p-values from moving-block permutations and from iid permutations, the latter using 10,000 permutations sampled at random with replacement. Computations are in R.

**Placebo tests.** On pre-treatment data, test $H_0:\theta_{2003-\tau+1}=\dots=\theta_{2003}=0$ for $\tau\in\{1,2,3\}$.

Table 1 (p-values of placebo tests):

| $\tau$ | Moving block: DiD | Moving block: SC | Moving block: constrained Lasso | iid: DiD | iid: SC | iid: constrained Lasso |
|---|---|---|---|---|---|---|
| 1 | 0.11 | 0.32 | 1.00 | 0.11 | 0.31 | 1.00 |
| 2 | 0.16 | 0.32 | 0.89 | 0.06 | 0.31 | 0.93 |
| 3 | 0.11 | 0.26 | 1.00 | 0.03 | 0.25 | 0.95 |

Figure 4 plots the pre-treatment residuals: DiD residuals follow a systematic U-shaped pattern (from about $+0.3$ in the late 1980s down to about $-0.6$ around 1993 and up to about $+0.45$ by 2003), synthetic control residuals are smaller, and constrained Lasso residuals are smallest and centred on zero (values read from the figure). The paper concludes the evidence supports the credibility of synthetic control and especially the constrained Lasso, and that DiD results should be read with caution.

**Main test.** Table 2 reports p-values for

$$
H_0:\theta_{2004}=\dots=\theta_{2009}=0. \tag{17}
$$

| Permutations | DiD | SC | Constrained Lasso |
|---|---|---|---|
| Moving block | 0.08 | 0.04 | 0.08 |
| iid | 0.01 | 0.03 | 0.01 |

The null is rejected at the 10% level for both schemes and all three methods.

**Intervals.** Figure 5 shows pointwise 90% intervals from Algorithm 1 for 2004-2009. They are similar across methods: the effect is not, or only marginally, significant in the first three years, after which legalizing indoor prostitution significantly decreased female gonorrhea incidence, corroborating Cunningham and Shah. Read from the figure, the gaps in later years lie roughly between $-0.4$ and $-1.1$ log points.

**Leave-one-out robustness.** Following Abadie et al. (2015), each control state with a non-zero synthetic control or constrained Lasso weight is dropped in turn and the p-value for (17) recomputed. Figure 6 shows the results are not driven by any single state; except for one specification, all p-values are significant at 10% (read from the figure, the exception is a synthetic control moving-block p-value near 0.20).

### Size: Figure 1 and Figure I.1

The design: $Y^N_{1t}=\sum_{j=2}^{J+1}w_jY^N_{jt}+u_t$ with $Y^N_{jt}\sim N(0,1)$ iid across $(j,t)$, $\{u_t\}$ Gaussian AR(1), $w=(1/3,1/3,1/3,0,\dots,0)'$, $T_0=19$, $J=50$, weights by canonical synthetic control, null $H_0:\theta_{T_0+1}=0$ at nominal 10%. Across AR(1) coefficients from 0 to about 0.95, imposing the null keeps rejection near 0.10 (rising to about 0.12 at the highest persistence), while fitting on pre-periods only rejects about 27-35% of the time. Figure I.1 adds $T=100$: not imposing the null still over-rejects (about 0.13-0.16), while imposing it stays near 0.10 (values read from the figures).

### Appendix G simulation design

The treated outcome is

$$
Y_{1t}=\begin{cases}\sum_{j=2}^{J+1}w_jY^N_{jt}+u_t, & t\le T_0,\\ \theta_t+\sum_{j=2}^{J+1}w_jY^N_{jt}+u_t, & t>T_0,\end{cases}
$$

with $u_t=\rho_uu_{t-1}+v_t$, $v_t\overset{iid}{\sim}N(0,1-\rho_u^2)$. Similar to Hahn and Shi (2017), the controls follow a factor model $Y^N_{jt}=\lambda_{1j}+F_{1t}+\lambda_{2j}F_{2t}+\epsilon_{jt}$ with $\lambda_{1j}=\lambda_{2j}=(j-1)/J$, $F_{1t}\overset{iid}{\sim}N(0,1)$ and $\epsilon_{jt}=\rho_\epsilon\epsilon_{j,t-1}+\xi_{jt}$, $\xi_{jt}\overset{iid}{\sim}N(0,1-\rho_\epsilon^2)$. The designs differ in the weights:

| DGP | Weights $w$ | Correctly specified models |
|---|---|---|
| 1 | $(1/J,\dots,1/J)'$ | DiD, SC, constrained Lasso |
| 2 | $(1/3,1/3,1/3,0,\dots,0)'$ | SC, constrained Lasso |
| 3 | $-1\cdot(1/J,\dots,1/J)'$ | constrained Lasso |
| 4 | $(1,-1,0,\dots,0)'$ | none |

$T_*=1$, the null is $H_0:\theta_T=0$, p-values use moving blocks $\Pi_{\to}$, $\alpha=0.1$, and each cell uses 5,000 repetitions. $\rho_u$, $\rho_\epsilon$, $T_0\in\{20,50,100\}$, $J\in\{20,50,100\}$ and $F_{2t}$ vary.

### Appendix G results

- **Stationary, iid** ($F_{2t}\overset{iid}{\sim}N(0,1)$, $\rho_u=\rho_\epsilon=0$, Table I.1): every cell lies between 0.09 and 0.11. "As expected, our procedure achieves exact size control, irrespective of whether or not the model for $P^N_t$ is correctly specified."
- **Stationary, dependent** ($\rho_u=\rho_\epsilon=0.6$, Table I.2): cells between 0.09 and 0.13, close to correct size under correct specification and under misspecification.
- **Trending factor** ($F_{2t}\sim N(t,1)$, Tables I.3-I.4): under correct specification size is excellent, but misspecification can cause size distortions, as the Section 3.2 discussion predicts. The distorted cells (rows $T_0$, columns $J$):

Table I.3 ($\rho_u=\rho_\epsilon=0$), misspecified cells:

| Design, method | $T_0$ | $J=20$ | $J=50$ | $J=100$ |
|---|---|---|---|---|
| DGP2, DiD | 20 / 50 / 100 | 0.42 / 0.71 / 0.94 | 0.43 / 0.75 / 0.96 | 0.43 / 0.76 / 0.96 |
| DGP3, DiD | 20 / 50 / 100 | 0.45 / 0.78 / 0.97 | 0.43 / 0.75 / 0.97 | 0.44 / 0.78 / 0.97 |
| DGP3, SC | 20 / 50 / 100 | 0.51 / 0.82 / 0.98 | 0.48 / 0.80 / 0.97 | 0.49 / 0.80 / 0.98 |
| DGP4, DiD | 20 / 50 / 100 | 0.35 / 0.65 / 0.89 | 0.34 / 0.61 / 0.86 | 0.33 / 0.60 / 0.86 |
| DGP4, SC | 20 / 50 / 100 | 0.20 / 0.39 / 0.61 | 0.13 / 0.19 / 0.33 | 0.12 / 0.14 / 0.21 |

The other cells of Table I.3 lie between 0.07 and 0.11, including constrained Lasso in DGP4 (0.07-0.10).

Table I.4 ($\rho_u=\rho_\epsilon=0.6$), misspecified cells:

| Design, method | $T_0$ | $J=20$ | $J=50$ | $J=100$ |
|---|---|---|---|---|
| DGP2, DiD | 20 / 50 / 100 | 0.44 / 0.74 / 0.95 | 0.47 / 0.77 / 0.96 | 0.49 / 0.77 / 0.96 |
| DGP3, DiD | 20 / 50 / 100 | 0.45 / 0.78 / 0.97 | 0.45 / 0.78 / 0.97 | 0.45 / 0.78 / 0.97 |
| DGP3, SC | 20 / 50 / 100 | 0.53 / 0.83 / 0.98 | 0.51 / 0.82 / 0.97 | 0.53 / 0.81 / 0.97 |
| DGP4, DiD | 20 / 50 / 100 | 0.38 / 0.66 / 0.89 | 0.37 / 0.63 / 0.86 | 0.36 / 0.63 / 0.86 |
| DGP4, SC | 20 / 50 / 100 | 0.21 / 0.39 / 0.62 | 0.14 / 0.20 / 0.34 | 0.12 / 0.14 / 0.20 |

The other cells of Table I.4 lie between 0.08 and 0.13, including constrained Lasso in DGP4 (0.10-0.12).

- **Power** (Figure I.2, $T_0=19$, $J=50$, $\rho_u=\rho_\epsilon=0.6$, stationary $F_{2t}$): "Under correct specification, our method exhibits excellent small sample power properties and comes close to achieving the oracle power bound based on the true marginal distribution of $u_t$. Moreover, we find that imposing additional constraints when estimating $P^N_t$ (e.g., using SC instead of the more general constrained Lasso) does not improve power when these additional restrictions are correct but can cause power losses when they are not." Read from the figure: in DGP3 the constrained Lasso tracks the oracle while DiD and SC reach only about 0.65-0.72 at the largest alternative; in DGP4 all methods fall below the oracle, with the constrained Lasso closest.

## Examples

> [!example] Example: why 0.04 is the floor in Table 2 (vault arithmetic)
> The panel has $T=19+6=25$ years, so the moving-block set has $|\Pi_{\to}|=25$ cyclic shifts and the smallest possible p-value is $1/25=0.04$. Synthetic control's 0.04 therefore means the observed post-period statistic beat every one of the 24 shifted versions; DiD's and the constrained Lasso's 0.08 $=2/25$ mean exactly one shift did at least as well. The iid scheme samples 10,000 of the $25!$ orderings and can go much lower, which is why its p-values of 0.01-0.03 are smaller. With few periods, the moving-block p-value is coarse, so a "just significant" moving-block result can be the most extreme value the scheme allows.

## Connections

- The method behind every number here: [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]], with the placebo design from [[Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets]].
- Why misspecification hurts only with trending data: [[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]].
- A comparable simulation comparison for an experimental design: [[Abadie Zhao 2021 - Walmart Illustration and Simulations]].

## See Also

- [[Synthetic Control Inference and Diagnostics]] — leave-one-out and placebo diagnostics in the standard synthetic control workflow.
- [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]] — the paper on one page.
