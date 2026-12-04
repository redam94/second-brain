---
title: "Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - topic/conformal-prediction
  - type/method
  - doc/paper
source: "[[raw/1712.09089 Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls.md]]"
source_location: "Online Appendix A.1-A.3 (Eqs. A.1-A.3), B (Eqs. B.1-B.2), C (Theorem C.1), pp. 41-46"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls"
doc_type: paper
status: ingested
depends_on:
  - "[[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]]"
  - "[[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]]"
used_by:
  - "[[Chernozhukov Wuthrich Zhu 2017 - Rhode Island Application and Simulations]]"
aliases:
  - CSC placebo specification tests
  - conformal prediction sets for random policy effects
---

# Chernozhukov Wuthrich Zhu 2017 - Extensions, Placebo Tests and Prediction Sets

> [!summary]
> The appendix extends the test in five directions. **Average effects over time:** average the data in non-overlapping blocks of length $T_*$ and run the per-period test on the block averages. **Several treated units:** test each unit separately, or average the treated units and test the average effect. **Placebo tests:** pretend the intervention happened $\tau$ periods early and test for a zero effect on pre-treatment data. **Structural breaks:** if the error distribution may change, the test becomes a test of "no impact of any kind". **Random effects:** Algorithm 1's intervals are valid prediction sets for $\theta_t=Y^I_{1t}-Y^N_{1t}$ even when the effect is random (Theorem C.1).

## Overview

These results let the basic procedure in [[Chernozhukov Wuthrich Zhu 2017 - Counterfactual Model and Permutation Test]] answer the questions applied work usually asks, and they spell out what the test means when the invariance assumption fails.

## Main Content

### A.1 Average effects over time

The target is $\bar\theta=T_*^{-1}\sum_{t=T_0+1}^T\theta_t$ with null

$$
H_0:\bar\theta=\bar\theta^0. \tag{A.1}
$$

Assuming $T/T_*$ is an integer, collapse the data into averages over non-overlapping blocks of $T_*$ periods, $\bar Y^N_{1r}=T_*^{-1}\sum_{t=r}^{r+T_*-1}Y^N_{1t}$ for $r=1,T_*+1,\dots,T_0-T_*+1,T_0+1$, with model $\bar Y^N_{1r}=\bar P^N_r+\bar u_r$ and $\bar Y^I_{1r}=\bar P^N_r+\bar\theta_r+\bar u_r$. Testing (A.1) is then the per-period test on the aggregated data. The key requirement is that the averaged proxy be identified and consistently estimable from aggregated data, which holds for synthetic control and the regression-based proxies when $\mathbb E(\bar u_r\bar Y^N_{jr})=0$ and the Section 4.2 conditions hold for the aggregates, but may fail for nonlinear or dynamic models. The effective sample size is $T/T_*$, so $T$ must be much larger than $T_*$.

### A.2 Multiple treated units

With treated units $j=1,\dots,L$ and controls $j=L+1,\dots,J+L$, Assumption 1 is imposed for each treated unit: $Y^N_{jt}=P^N_{jt}+u_{jt}$, $Y^I_{jt}=P^N_{jt}+\theta_{jt}+u_{jt}$. Unit-specific effects are tested by running the procedure separately for each unit. For the average effect on the treated units, $\bar\theta_t=L^{-1}\sum_{j=1}^L\theta_{jt}$, the null

$$
H_0:(\bar\theta_{T_0+1},\dots,\bar\theta_T)=(\bar\theta^0_{T_0+1},\dots,\bar\theta^0_T) \tag{A.2}
$$

is tested by averaging the treated units' outcomes (and covariates) into one series and applying the procedure to that series with the same controls; the formal properties follow from Section 3.

### A.3 Placebo specification tests

Following Abadie et al. (2015), the paper recommends placebo tests. For $\tau\ge1$, test

$$
H_0:\theta_{T_0-\tau+1}=\dots=\theta_{T_0}=0 \tag{A.3}
$$

using only pre-treatment data $Z=(Z_1,\dots,Z_{T_0})'$, treating $\{1,\dots,T_0-\tau\}$ as the pre-period and $\{T_0-\tau+1,\dots,T_0\}$ as the post-period, and complement it with plots of pre-treatment residuals. A rejection undermines the credibility of the method, but non-rejection does not prove validity, and placebo tests cannot assess some key assumptions, such as invariance of the error distribution under the intervention. Placebo tests can also compare CSC methods; in the application they favour synthetic control and constrained Lasso and suggest caution with DiD.

### B. Reading the test as a structural break test

When invariance may fail, the procedure, following end-of-sample tests (Andrews 2003), tests the null that the policy has no impact whatsoever:

$$
H_0:\ Y^N_{1t}=P^N_t+u_t,\ \mathbb E(u_t)=0,\ t=1,\dots,T,\ \theta=0,\ \{u_t\}\text{ stationary and weakly dependent}, \tag{B.1}
$$

against the alternative that $\theta\ne0$ and/or the distribution of $\{u_t\}_{t=T_0+1}^T$ differs from that of $\{u_t\}_{t=s}^{s+T_*-1}$ for $s=1,\dots,T_0-T_*+1$ (B.2). One applies the procedure with $Y^N_{1t}=Y^I_{1t}=Y_{1t}$; size follows from Section 3. The test has power against location shifts and against changes in the error distribution that raise the quantiles of $S(u)$, such as scale shifts (Andrews 2003, Sec. 2.5).

### C. Prediction sets for random policy effects

Following Cattaneo et al. (2021), and using the "prediction set" terminology of Lei and Wasserman (2014) and Lei et al. (2018), the effect $\theta_t=Y^I_{1t}-Y^N_{1t}$ may be random.

> [!theorem] Theorem: prediction sets (Chernozhukov Wuthrich Zhu 2017, Theorem C.1)
> Let $T_*$ be fixed, $Y^N_{1t}=P^N_t+u_t$ with $\{u_t\}$ centered and stationary, and $\theta_t:=Y^I_{1t}-Y^N_{1t}$ random. Suppose Assumption 3 holds for $\hat P^N_t$ computed from the true counterfactual data $Z^*$, Assumption 2.1 holds if $\Pi=\Pi_{\text{all}}$ and 2.2 if $\Pi=\Pi_{\to}$, and the density of $S(u)$ is bounded by $D$. Then the set $C_{1-\alpha}(t)$ from Algorithm 1 satisfies
> $$
> \big|\Pr\big(\theta_t\in C_{1-\alpha}(t)\big)-(1-\alpha)\big|\le C\big(\tilde\delta_T+\delta_T+\sqrt{\delta_T}+\gamma_T\big),\qquad\tilde\delta_T=(T_*/T_0)^{1/4}\log T,
> $$
> with $C$ depending on $T_*$, $M$ and $D$.

^thm-cwz-prediction-sets

Writing $Y^I_{1t}=P^I_t+u^I_t$ and $Y^N_{1t}=P^N_t+u^N_t$, the effect is $\theta_t=\Delta^P_t+\Delta^u_t$ with $\Delta^P_t=P^I_t-P^N_t$ and $\Delta^u_t=u^I_t-u^N_t$, so it captures both a mean shift and a change in the error, such as a scale shift. Only $\{u^N_t\}$ need be stationary; every change caused by the policy is absorbed into $\theta_t$. The procedure then gives a prediction set for the policy effect defined as a difference of potential outcomes.

## Examples

> [!example] Example: block averaging in the Rhode Island panel (vault arithmetic)
> The application has $T=25$ annual observations and $T_*=6$. Testing the average effect by A.1 would need $T/T_*$ to be an integer; 25 is not a multiple of 6, and even after trimming to 24 years the aggregated series has only $24/6=4$ block averages, one of them post-treatment. With moving blocks that gives at most 4 permutations, so the smallest p-value would be $1/4$. That illustrates the paper's warning that $T$ must be much larger than $T_*$. The application itself tests the joint null on all six years with $S_1$.

## Connections

- Placebo logic in the vault's synthetic control notes: [[Synthetic Control Inference and Diagnostics]], [[SDID Inference - Bootstrap, Jackknife and Placebo]].
- Prediction sets versus confidence intervals, and what coverage means: [[Conformal Inference for Counterfactuals and ITEs]], [[Marginal vs Conditional Coverage]].
- The placebo tests run in the application: [[Chernozhukov Wuthrich Zhu 2017 - Rhode Island Application and Simulations]].

## See Also

- [[Chernozhukov Wuthrich Zhu 2017 - Validity under Consistency and Stability]] — the bounds these extensions reuse.
- [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]] — the paper on one page.
