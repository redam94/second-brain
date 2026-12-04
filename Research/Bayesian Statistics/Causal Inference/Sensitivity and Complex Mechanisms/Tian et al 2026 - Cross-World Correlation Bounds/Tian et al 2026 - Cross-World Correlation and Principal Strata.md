---
title: "Tian et al 2026 - Cross-World Correlation and Principal Strata"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/bayesian-statistics
  - type/definition
  - doc/paper
source: "[[raw/2611.32615 Tian et al 2026 - Cross-World Correlation Bounds.md]]"
source_location: "Sec. 2 (pp. 4-6), Sec. 3.1 with Eqs. (1)-(2), Assumptions 1-4, Proposition 1 and Table 1 (pp. 6-8)"
date_ingested: 2026-12-03
folder: "Bayesian Statistics/Causal Inference/Sensitivity and Complex Mechanisms/Tian et al 2026 - Cross-World Correlation Bounds"
doc_type: paper
status: ingested
depends_on:
  - "[[Tian et al 2026 - Cross-World Correlation Bounds - Overview]]"
  - "[[Potential Outcomes Framework]]"
  - "[[Instrumental Variables and Principal Stratification]]"
used_by:
  - "[[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]]"
  - "[[Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown]]"
aliases:
  - cross-world correlation of potential treatment statuses
  - strata proportions as functions of rho
  - feasible range of the cross-world correlation
---

# Tian et al 2026 - Cross-World Correlation and Principal Strata

> [!summary]
> With binary instrument $Z$, treatment $T$ and outcome $Y$, the joint law of $(T(0),T(1))$ is unidentified, but its two marginals $\lambda_0=\Pr(T=1\mid Z=0)$ and $\lambda_1=\Pr(T=1\mid Z=1)$ are. A single number, the **cross-world correlation** $\rho=\mathrm{Corr}(T(0),T(1))$, then fixes all four principal-strata shares: each is the independence share plus or minus $\rho\gamma$, with $\gamma=\sqrt{\lambda_0(1-\lambda_0)\lambda_1(1-\lambda_1)}$. Fréchet-Hoeffding bounds give the feasible range $[L_\rho,U_\rho]$, and **monotonicity holds exactly at $\rho=U_\rho$**, where the defier share is zero (Proposition 1). Assumption 4 restricts $\rho$ to a prespecified interval inside this range.

## Overview

This note fixes the paper's notation and the mapping from $\rho$ to compliance types. The bounds that follow from it are in [[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]] and [[Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown]]. The compliance types themselves are the principal strata of [[Instrumental Variables and Principal Stratification]].

## Main Content

### Setup and assumptions (Sec. 2)

$Z\in\{0,1\}$ is the assignment (instrument), $T\in\{0,1\}$ the treatment received and $Y\in\{0,1\}$ a binary outcome. Potential treatments are $T(z)$ and potential outcomes $Y(t,z)$; under SUTVA $T=T(Z)$ and $Y=Y(T,Z)$. Strata by $(T(0),T(1))$: always-takers $(1,1)$, never-takers $(0,0)$, compliers $(0,1)$ and defiers $(1,0)$.

> [!definition] Assumptions 1-3 (Tian et al 2026, Sec. 2 and 3.1)
> **Assumption 1 (Exclusion restriction).** $Y(t,0)=Y(t,1)$ for $t=0,1$, so write $Y(t)$.
>
> **Assumption 2 (Random assignment).** $Z\perp\!\!\!\perp\{T(0),T(1),Y(0),Y(1)\}$ and $0<\Pr(Z=1)<1$.
>
> **Assumption 3 (Monotonicity).** $T(1)\ge T(0)$ almost surely.

^def-iv-assumptions

Assumption 2 rules out confounding between $Z$ and $(T,Y)$ but allows unmeasured confounding between $T$ and $Y$. The targets are the ATE $\tau=E[Y(1)-Y(0)]$ and the LATE $\tau_c=E[Y(1)-Y(0)\mid T(0)=0,T(1)=1]$, assuming compliers exist.

**Notation.** $p_{yt|z}=\Pr(Y=y,T=t\mid Z=z)$, $\lambda_z=\Pr(T=1\mid Z=z)$, $\mu_z=\Pr(Y=1\mid Z=z)$, $\Delta_T=\lambda_1-\lambda_0$, $\Delta_Y=\mu_1-\mu_0$ and
$$
\gamma=\sqrt{\lambda_0(1-\lambda_0)\lambda_1(1-\lambda_1)} .
$$
The instrument is relevant ($\Delta_T\ne0$), and without loss of generality $\Delta_T>0$, since swapping the labels of $Z$ flips the sign. Monotonicity requires $\Delta_T\ge0$ and is incompatible with the data when $\Delta_T<0$. Under Assumptions 1-3 the LATE is the Wald ratio $w=\Delta_Y/\Delta_T$.

### Strata shares as functions of $\rho$

> [!definition] Definition: cross-world correlation and implied strata shares (Tian et al 2026, Eq. 1)
> Let $\rho=\mathrm{Corr}(T(0),T(1))$ and $\pi_{ij}=\Pr(T(0)=i,T(1)=j)$. For a feasible $\rho$,
> $$
> \begin{aligned}
> \pi_n(\rho)&=\pi_{00}(\rho)=(1-\lambda_0)(1-\lambda_1)+\rho\gamma,\\
> \pi_c(\rho)&=\pi_{01}(\rho)=(1-\lambda_0)\lambda_1-\rho\gamma,\\
> \pi_d(\rho)&=\pi_{10}(\rho)=\lambda_0(1-\lambda_1)-\rho\gamma,\\
> \pi_a(\rho)&=\pi_{11}(\rho)=\lambda_0\lambda_1+\rho\gamma,
> \end{aligned}
> $$
> the shares of never-takers, compliers, defiers and always-takers.

^def-cross-world-correlation

The term "cross-world" follows Bodik et al. (2026): $T(0)$ and $T(1)$ live in two hypothetical worlds and are never observed together. At $\rho=0$ the two statuses are independent and each share is the product of marginals. Raising $\rho$ moves mass from compliers and defiers to never-takers and always-takers. Two identities follow directly: $\pi_c(\rho)=\pi_d(\rho)+\Delta_T$ and $\pi_d(\rho)=\gamma(U_\rho-\rho)$.

### Feasible range and monotonicity

> [!theorem] Feasible range and Proposition 1 (Tian et al 2026, Eq. 2 and Prop. 1)
> Under Assumption 1 and $\Delta_T>0$, the Fréchet-Hoeffding bounds give $\rho\in[L_\rho,U_\rho]$ with
> $$
> L_\rho=-\frac{\min\{(1-\lambda_0)(1-\lambda_1),\ \lambda_0\lambda_1\}}{\gamma},\qquad U_\rho=\frac{\lambda_0(1-\lambda_1)}{\gamma}.
> $$
> Both endpoints are attainable: $\rho=L_\rho$ if and only if $\pi_n=0$ or $\pi_a=0$, and $\rho=U_\rho$ if and only if $\pi_d=0$. **Proposition 1:** Assumption 3 holds if and only if $\rho=U_\rho$.

^thm-feasible-range-monotonicity

As Wu et al. (2026) note, the feasible range for binary treatment need not be $[-1,1]$.

> [!definition] Assumption 4: cross-world correlation restriction (Tian et al 2026, Sec. 3.1)
> $\rho\in[\rho_l,\rho_u]$ for prespecified thresholds with $L_\rho\le\rho_l\le\rho_u\le U_\rho$.

^def-correlation-restriction

Requiring the interval to lie inside $[L_\rho,U_\rho]$ loses nothing, since any wider interval can be intersected with the feasible range. With $\rho_l=L_\rho$ and $\rho_u=U_\rho$ Assumption 4 adds nothing; with $\rho_l>L_\rho$ or $\rho_u<U_\rho$ it restricts the strata shares.

### Why a positive $\rho$ is often plausible

The authors argue that domain experts can often state a plausible range, or at least the sign, of $\rho$ (Wu et al. 2026; Bodik et al. 2026). In returns-to-schooling studies with college proximity as $Z$, people with a strong underlying propensity to attend college are likely to enrol under either assignment, which makes $T(0)$ and $T(1)$ positively associated. In medical studies with a physician's recommendation as $Z$, greater access to treatment or stronger adherence works the same way. Monotonicity, by contrast, can be doubtful (Diegert et al. 2026): proximity changes not only the opportunity cost of college but also enrolment costs, including psychological effort and tuition, so all four strata can occur (Kédagni et al. 2024). Restricting $\rho$ lets prior knowledge enter while defiers remain possible.

## Examples

> [!example] Worked example (computed here from the FLU margins printed in the paper): strata shares across $\rho$
> In the FLU study, vaccination rates are $\lambda_0=18.93\%$ without the letter and $\lambda_1=30.77\%$ with it. Then $\gamma\approx0.1808$, $L_\rho\approx-0.322$ and $U_\rho\approx0.725$, matching the paper's estimates. The implied shares:
>
> | $\rho$ | never-takers | compliers | defiers | always-takers |
> |---|---|---|---|---|
> | $-0.322$ ($L_\rho$) | 0.503 | 0.308 | 0.189 | 0.000 |
> | $0$ | 0.561 | 0.250 | 0.131 | 0.058 |
> | $0.362$ | 0.627 | 0.184 | 0.066 | 0.124 |
> | $0.725$ ($U_\rho$, monotonicity) | 0.692 | 0.118 | 0.000 | 0.189 |
>
> The complier share always exceeds the defier share by $\Delta_T\approx0.118$. Under independence ($\rho=0$) about 13% of patients would be defiers, which shows how strong an assumption "no defiers" is when the instrument moves uptake by only twelve points.

> [!example] Illustration (not from the paper): exposure in a leaky ad holdout
> Let $Z$ be holdout assignment ($Z=1$ eligible) and $T$ whether a user saw the ad. If 5% of holdout users see it anyway (cross-device or another campaign) and 60% of eligible users see it, then $\lambda_0=0.05$ and $\lambda_1=0.60$. Here $U_\rho=0.05\times0.40/\gamma$ with $\gamma=\sqrt{0.05\cdot0.95\cdot0.60\cdot0.40}\approx0.107$, so $U_\rho\approx0.19$. Stating $\rho\ge0.1$ caps the defier share at $\gamma(U_\rho-0.1)\approx0.01$ without assuming it is zero.

## Connections

- The strata are those of [[Instrumental Variables and Principal Stratification]]; the paper replaces "no defiers" by a continuous parameter.
- $\rho$ is a textbook unidentified parameter ([[Unidentified Parameters - Partial Identification and Bayesian Updating]]): the data identify $(\lambda_0,\lambda_1)$ and leave $\rho$ to assumption.

## See Also

- [[Tian et al 2026 - Cross-World Correlation Bounds - Overview]]
- [[Local Average Treatment Effects]]
