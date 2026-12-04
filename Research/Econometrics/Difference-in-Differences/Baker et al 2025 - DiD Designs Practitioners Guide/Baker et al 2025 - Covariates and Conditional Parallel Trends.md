---
title: "Baker et al 2025 - Covariates and Conditional Parallel Trends"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - type/theorem
  - doc/paper
source: "[[raw/2503.13323 Baker et al 2025 - DiD Designs Practitioners Guide.md]]"
source_location: "Secs. 4.1-4.3, Table 4, Assumptions CPT and SO, Eqs. (4.1)-(4.4), Table 5, pp. 15-22"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Baker et al 2025 - DiD Designs Practitioners Guide"
doc_type: paper
status: ingested
depends_on:
  - "[[Baker et al 2025 - The 2x2 Building Block, Weights and Inference]]"
  - "[[Covariate Balance Diagnostics]]"
used_by:
  - "[[Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD]]"
  - "[[Wang et al 2026 - OVB in DiD - Overview]]"
  - "[[Wang et al 2026 - Long and Short DiD Estimands]]"
  - "[[Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview]]"
  - "[[Sun Xie Zhang 2025 - Parallel Trends and Group-Level Synthetic Control]]"
aliases:
  - conditional parallel trends (Baker et al)
  - TWFE with covariates pitfalls
  - covariate balance in DiD
---

# Baker et al 2025 - Covariates and Conditional Parallel Trends

> [!summary]
> Covariates enter a DiD because unconditional parallel trends may fail when treated and comparison groups differ in characteristics that drive outcome **trends**. The guide checks balance in levels and in changes with normalized differences, states **conditional parallel trends** (CPT) and **strong overlap** (SO), and shows that under them $ATT(2)$ is the treated group's outcome change minus the comparison group's change **at the same covariate values**, averaged over the treated group's covariates. The popular fix, adding covariates to a TWFE regression, does not deliver this: time-invariant covariates drop out, time-varying ones may be "bad controls", and even with the right covariates the coefficient is a weighted average of covariate-specific effects with possibly negative weights, unless effects are homogeneous across covariate strata.

## Overview

Section 4 opens by distinguishing several uses of covariates in DiD and concentrates on the main one, making parallel trends plausible; heterogeneity by covariates comes at the end of the section (Sec. 4.5). This note covers diagnosis and identification and the trouble with the regression shortcut; the estimators built from the identification result are in [[Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD]].

## Main Content

### Checking balance (Sec. 4.1, Table 4)

The covariates are county shares female, white and Hispanic, the unemployment rate, the poverty rate and median household income (the authors follow Borgschulte and Vogler 2020, who choose covariates by LASSO). Imbalance is measured by the normalized difference (Imbens and Rubin 2015, ch. 14):

$$
\text{Norm. Diff.}_\omega=\frac{\bar X_{\omega,T}-\bar X_{\omega,C}}{\sqrt{(S^2_{\omega,T}+S^2_{\omega,C})/2}},
$$

with a rule of thumb that absolute values above 0.25 signal problematic imbalance; a footnote notes other cut-offs (0.1, or Cohen's 0.2/0.5/0.8) and that no threshold is universal.

| Covariate | 2013 level, unweighted | 2013 level, weighted | 2013-2014 change, unweighted | change, weighted |
|---|---|---|---|---|
| % female | $-0.03$ | $-0.24$ | 0.00 | $-0.09$ |
| % white | 0.59 | 0.11 | 0.01 | $-0.04$ |
| % Hispanic | $-0.10$ | 0.11 | 0.04 | 0.29 |
| Unemployment rate | 0.16 | 0.50 | $-0.21$ | $-0.55$ |
| Poverty rate | $-0.42$ | $-0.37$ | 0.14 | 0.05 |
| Median income | 0.43 | 0.68 | 0.06 | 0.32 |

(Normalized differences, expansion minus non-expansion.) Expansion counties were whiter, had higher unemployment, lower poverty and higher income in 2013. Differencing does **not** remove these gaps' influence if the covariates are related to the trend in untreated outcomes. Balance in **changes** is informative too: unemployment was higher in expansion states in 2013 but fell faster.

A covariate's change is only diagnostic if treatment cannot have caused it. Unemployment is plausibly unaffected by Medicaid; demographic or income composition might be. Whether a variable is a covariate or a mechanism "is not a data question": it needs knowledge of how the treatment works. (Comparing mean covariate changes across groups is itself a $2\times2$ DiD with $X$ as the outcome.)

### Identification under conditional parallel trends (Sec. 4.2)

> [!definition] Definition: Assumption CPT, 2×2 conditional parallel trends (Baker et al 2025, Eq. 4.1)
> $$
> \mathbb E_\omega\big[Y_{i,t=2}(0)-Y_{i,t=1}(0)\mid X_i,D_i=1\big]=\mathbb E_\omega\big[Y_{i,t=2}(0)-Y_{i,t=1}(0)\mid X_i,D_i=0\big].
> $$
> Parallel trends holds within each covariate stratum, not necessarily across the whole population. $X_i$ may be time-invariant, a baseline value $X_{i,t=1}$, or include $X_{i,t=2}$.

^def-baker-cpt

> [!definition] Definition: Assumption SO, strong overlap (Baker et al 2025, Sec. 4.2)
> For some $\epsilon>0$, $\epsilon<P_\omega[D_i=1\mid X_i]<1-\epsilon$. Every covariate value has both treated and untreated units in the population.

^def-baker-strong-overlap

> [!theorem] Theorem: identification of ATT(2) under CPT (Baker et al 2025, Eq. 4.2)
> Under Assumptions NA, CPT and SO,
> $$
> ATT(2)=\mathbb E_\omega[\Delta Y_{i,t=2}\mid D_i=1]-\mathbb E_\omega\Big[\mathbb E_\omega[\Delta Y_{i,t=2}\mid X_i,D_i=0]\,\Big|\,D_i=1\Big].
> $$
> The treated group's path minus the comparison group's path at each covariate value, averaged over the treated group's covariate distribution.

^thm-baker-cpt-identification

A footnote adds that $ATT(2)$ remains identified if some covariate values have only untreated units; the overlap bound is imposed to avoid irregular inference (Khan and Tamer 2010).

### Why TWFE with covariates misses the target (Sec. 4.3)

The common regressions are

$$
Y_{i,t}=\theta_t+\eta_i+\beta_{treat}D_{i,t}+X_{i,t}'\beta_{covs}+e_{i,t}\quad(4.3),\qquad Y_{i,t}=\theta_t+\eta_i+\beta_{treat,2}D_{i,t}+\big(\mathbf 1\{t=2\}X_{i,t=1}\big)'\beta_{covs,2}+e_{i,t}\quad(4.4).
$$

With two periods they are first-difference regressions of $\Delta Y_{i,t=2}$ on $D_i$ and on $\Delta X_{i,t=2}$ or $X_{i,t=1}$ respectively. Three problems follow.

1. **What is controlled for.** In (4.3) time-invariant covariates drop out; baseline levels matter only if interacted with the post dummy as in (4.4). Controlling for annual poverty rates means controlling for poverty **changes**, and areas that are poor are not the same as areas that are becoming poor.
2. **Bad controls.** If treatment affects $X_{i,t=2}$ (Medicaid lowering poverty, say), conditioning on it in any form biases the estimate (Caetano, Callaway, Payne and Rodrigues 2022).
3. **Weighting.** Even with the right covariates, Caetano and Callaway (2024) show $\beta_{treat}$ equals a weighted average of conditional effects $ATT_{X}(2)$ with weights that need not be convex, plus three bias terms from misspecification. It can be negative when every $ATT_X(2)$ is positive, and it overweights covariate values that are rare among the treated relative to the untreated (as in Słoczyński 2022). $\beta_{treat}$ recovers $ATT(2)$ only if effects are constant across covariate strata, which Medicaid research on mortality by income contradicts (Miller et al. 2021; Wyse and Meyer 2024).

In the application (Table 5) the specification matters: unweighted, the estimate is 0.12 (3.75) without covariates, $-2.35$ (4.29) with 2013 covariates and $-0.49$ (3.83) with time-varying covariates; weighted, $-2.56$ (1.49), $-2.56$ (1.78) and $-1.37$ (1.62). Only one covariate-adjusted estimate is (marginally) significant, but the point estimates move noticeably.

The fix is either a much more flexible regression (covariates interacted with group, time and group-by-time) or forward engineering an estimator from (4.2) directly.

## Examples

> [!example] Worked example: a baseline covariate drops out of TWFE (illustration, not from the paper)
> Test markets are disproportionately urban, and urban markets' sales grow 3 points faster per year regardless of advertising. With two periods, adding "urban" (time-invariant) to a TWFE regression does nothing: it is absorbed by the market fixed effect and the 3-point gap stays in the "campaign effect". Interacting urban with the post dummy (Eq. 4.4) removes the gap only if the lift itself does not differ by urbanicity; otherwise the coefficient weights urban and rural lifts in a way that need not match the share of test markets in each. Comparing test and holdout markets **within** urban and rural strata and averaging over the test markets' mix is what (4.2) prescribes.

## Connections

- [[Identifying Assumptions for Staggered DiD]] — conditional parallel trends with many groups.
- [[Covariate Balance Diagnostics]] and [[Covariate Balance and Matching Diagnostics]] — standardized differences in the matching literature.
- [[Common Support and Overlap]] — the overlap condition behind SO.
- [[Omitted Variables Bias]] — what leaving a trend-relevant covariate out does to a regression coefficient.
- [[Wang et al 2026 - OVB in DiD - Overview]] — sensitivity analysis when CPT holds only after conditioning on an unobserved variable.

## See Also

- [[Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD]] — the estimators that target (4.2).
- [[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]] — the same "weights you did not choose" problem with a continuous treatment.
