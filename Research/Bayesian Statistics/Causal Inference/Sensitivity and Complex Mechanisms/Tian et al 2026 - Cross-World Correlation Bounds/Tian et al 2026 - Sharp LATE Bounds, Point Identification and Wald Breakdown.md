---
title: "Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/bayesian-statistics
  - type/theorem
  - doc/paper
source: "[[raw/2611.32615 Tian et al 2026 - Cross-World Correlation Bounds.md]]"
source_location: "Sec. 3.3, Theorem 2, Remark 1, Theorem 3, Corollaries 2-3 (pp. 10-13); Sec. 3.4, Propositions 3-4 (p. 14)"
date_ingested: 2026-12-03
folder: "Bayesian Statistics/Causal Inference/Sensitivity and Complex Mechanisms/Tian et al 2026 - Cross-World Correlation Bounds"
doc_type: paper
status: ingested
depends_on:
  - "[[Tian et al 2026 - Cross-World Correlation and Principal Strata]]"
  - "[[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]]"
  - "[[Local Average Treatment Effects]]"
used_by:
  - "[[Tian et al 2026 - Four Randomized Encouragement Applications]]"
aliases:
  - sharp LATE bounds at fixed cross-world correlation
  - Wald ratio breakdown point
  - point identification of complier means without monotonicity
---

# Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown

> [!summary]
> At a fixed $\rho$ the sharp LATE bounds are nine-term max and min expressions divided by the complier share $\pi_c(\rho)=\Delta_T+\pi_d(\rho)$ (Theorem 2). At $\rho=U_\rho$ they collapse to the Wald ratio $w=\Delta_Y/\Delta_T$; below it, defiers are possible and the bounds always lie inside $[(\Delta_Y-\pi_d)/(\Delta_T+\pi_d),(\Delta_Y+\pi_d)/(\Delta_T+\pi_d)]$, so the LATE has the sign of $\Delta_Y$ whenever $\pi_d<|\Delta_Y|$. Unlike the ATE bounds, the LATE bounds **need not be monotone in $\rho$** (Remark 1), so the identified sets are not nested. The treated complier mean is point identified at a given $\rho$ exactly when an observed cell is empty, there are no always-takers, or the defier share hits a data-determined value (Theorem 3). Below a **breakdown point** $\bar\rho_{\tau_c}$ the Wald ratio is no longer a possible LATE value (Proposition 3), and $\bar\rho_{\tau_c}\le\bar\rho_\tau$ (Proposition 4).

## Overview

Notation and the strata mapping are in [[Tian et al 2026 - Cross-World Correlation and Principal Strata]]; the ATE side and Lemma 1's compatibility condition (4) are in [[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]]. The econometric background on the LATE and the Wald ratio is in [[Local Average Treatment Effects]].

## Main Content

### Sharp bounds at a fixed $\rho$

> [!theorem] Theorem 2: sharp bounds for the LATE at a fixed correlation (Tian et al 2026, Sec. 3.3)
> Under Assumptions 1-2 and Assumption 4 with $\rho=\rho_l=\rho_u$, the sharp identified set for $\tau_c$ is $[L_{\tau_c}(\rho),U_{\tau_c}(\rho)]$, where, writing $\pi_d=\pi_d(\rho)$,
> $$
> L_{\tau_c}(\rho)=\frac{1}{\Delta_T+\pi_d}\max\left\{\begin{array}{l}
> -p_{01|1}\\
> -p_{10|0}\\
> p_{00|0}-p_{00|1}-p_{01|1}\\
> p_{00|0}+p_{01|0}+p_{11|1}-1\\
> -\Delta_T-\pi_d\\
> \Delta_T+\pi_d-p_{10|0}-p_{01|1}\\
> -\Delta_T-\pi_d+p_{00|0}-p_{00|1}\\
> -\Delta_T-\pi_d+p_{11|1}-p_{11|0}\\
> -\pi_d+\Delta_Y
> \end{array}\right\},
> $$
> $$
> U_{\tau_c}(\rho)=\frac{1}{\Delta_T+\pi_d}\min\left\{\begin{array}{l}
> p_{00|0}\\
> p_{11|1}\\
> p_{00|0}+p_{01|0}-p_{01|1}\\
> p_{11|1}+p_{10|1}-p_{10|0}\\
> \Delta_T+\pi_d\\
> \Delta_T+\pi_d+p_{01|0}-p_{01|1}\\
> \Delta_T+\pi_d+p_{10|1}-p_{10|0}\\
> -\Delta_T-\pi_d+p_{00|0}+p_{11|1}\\
> \pi_d+\Delta_Y
> \end{array}\right\}.
> $$

^thm-late-bounds-fixed-rho

The denominator is the complier share, since $\pi_c(\rho)=\pi_d(\rho)+\Delta_T$. The first four numerator terms depend only on the cell probabilities; the other five also depend on $\rho$ through $\pi_d$.

**Collapse to Wald.** At $\rho=U_\rho$, $\pi_d=0$ and both bounds reduce to $w=\Delta_Y/\Delta_T$ through their ninth terms. For $\rho<U_\rho$ the ninth terms give outer bounds
$$
\frac{\Delta_Y-\pi_d(\rho)}{\Delta_T+\pi_d(\rho)}\le L_{\tau_c}(\rho)\le U_{\tau_c}(\rho)\le\frac{\Delta_Y+\pi_d(\rho)}{\Delta_T+\pi_d(\rho)} ,
$$
so if $\pi_d(\rho)<|\Delta_Y|$ the sharp set excludes zero and the LATE has the sign of $\Delta_Y$.

**Ranges.** For $\rho\in[\rho_l,\rho_u]$ with $\rho_l<\rho_u$, the sharp bounds are $\min_{\rho\in[\rho_l,\rho_u]}L_{\tau_c}(\rho)$ and $\max_{\rho\in[\rho_l,\rho_u]}U_{\tau_c}(\rho)$. Unlike the ATE, the whole interval matters, not just its upper end.

### How the LATE bounds move with $\rho$

> [!theorem] Remark 1: variation of the LATE bounds with $\rho$ (Tian et al 2026, Sec. 3.3; proofs in Supplementary Material S3)
> Let $v=1/\pi_c(\rho)$, which increases with $\rho$. Each term of Theorem 2 has the form
> $$
> \frac{a+b\,\pi_c(\rho)}{\pi_c(\rho)}=av+b
> $$
> with $a,b$ free of $\rho$, so the lower bound is a maximum and the upper bound a minimum of finitely many affine functions of $v$. The lower bound may first decrease and then increase, or move monotonically, but cannot go from increasing to decreasing; the upper bound may first increase and then decrease, or move monotonically, but cannot go from decreasing to increasing. Raising $\rho$ therefore need not tighten or widen the LATE interval uniformly, and intervals for different $\rho$ need not be nested.

^rem-late-nonmonotone

### Point identification at a fixed $\rho$

Let $\mu_{t,c}=E[Y(t)\mid T(0)=0,T(1)=1]$, so $\tau_c=\mu_{1,c}-\mu_{0,c}$.

> [!theorem] Theorem 3: point identification of $\mu_{1,c}$ at fixed $\rho$ (Tian et al 2026, Sec. 3.3)
> Under Assumptions 1-2 and Assumption 4 with $\rho=\rho_l=\rho_u$, for any feasible $\rho$, $\mu_{1,c}$ is point identified if and only if at least one of the following holds:
> (i) at least one of the four observed probabilities $p_{01|0}$, $p_{11|0}$, $p_{01|1}$, $p_{11|1}$ is zero;
> (ii) $\pi_a(\rho)=0$;
> (iii) $\pi_d(\rho)=\max\{0,\ p_{01|0}-p_{01|1},\ p_{11|0}-p_{11|1}\}$.

^thm-complier-mean-point-id

A symmetric result for $\mu_{0,c}$ is in Supplementary Material S2. The classical Wald result is the special case $\rho=U_\rho$: $\pi_d=0$ satisfies (iii) when the data are compatible with monotonicity.

> [!theorem] Corollaries 2-3: LATE point identification and an explicit formula (Tian et al 2026, Sec. 3.3)
> **Corollary 2.** Under the assumptions of Theorem 3, $\tau_c$ is point identified if and only if both $\mu_{1,c}$ and $\mu_{0,c}$ are.
>
> **Corollary 3.** If, in addition, condition (i) holds, then for any feasible $\rho$
> $$
> \mu_{1,c}=\begin{cases}1, & p_{01|1}=0,\\ 0, & p_{11|1}=0,\\ 1-\dfrac{p_{01|1}}{\pi_c(\rho)}, & p_{01|0}=0,\\ \dfrac{p_{11|1}}{\pi_c(\rho)}, & p_{11|0}=0.\end{cases}\qquad (3)
> $$

^cor-late-point-id

Condition (i) does not depend on $\rho$ and can be checked directly in data (the Head application); (ii) and (iii) depend on $\rho$. In the last two cases of (3), $\rho$ enters only through $\pi_c(\rho)$, so different feasible values of $\rho$ give different identified values.

### When does the Wald ratio break down?

> [!theorem] Proposition 3: compatibility of the Wald ratio (Tian et al 2026, Sec. 3.4)
> Under Assumptions 1-2 and (4),
> $$
> w\notin[L_{\tau_c}(\rho),U_{\tau_c}(\rho)]\iff\rho<\bar\rho_{\tau_c},\qquad \bar\rho_{\tau_c}=U_\rho-\frac{d_{\tau_c}}{\gamma},
> $$
> $$
> d_{\tau_c}=\min\left\{\lambda_0,\ 1-\lambda_1,\ \frac{p_{00|1}+p_{11|0}}{1+w},\ \frac{p_{01|0}+p_{10|1}}{1-w},\ \frac{\min\{p_{00|1},p_{11|0}\}}{(w)_+},\ \frac{\min\{p_{01|0},p_{10|1}\}}{(-w)_+}\right\},
> $$
> with $x_+=\max\{x,0\}$ and any ratio with zero denominator, including $0/0$, set to $+\infty$.

^prop-wald-breakdown

$\bar\rho_{\tau_c}$ is the breakdown point below which the Wald ratio is no longer in the sharp LATE set, and $d_{\tau_c}$ is the largest defier share for which it stays in.

> [!theorem] Proposition 4: comparison of the thresholds (Tian et al 2026, Sec. 3.4)
> $$
> \bar\rho_{\tau_c}\le\bar\rho_\tau,\qquad \bar\rho_\tau-\bar\rho_{\tau_c}\ge\frac{d_\tau}{\gamma}\cdot\frac{1-|w|}{1+|w|}.
> $$
> In particular, if $d_\tau>0$ and $|w|<1$, then $\bar\rho_{\tau_c}<\bar\rho_\tau$.

^prop-threshold-order

Necessary and sufficient conditions for the strict inequality are in Supplementary Material S2. Three regimes follow:

| Range of $\rho$ | Wald ratio as a LATE value | ATE bounds vs Balke-Pearl |
|---|---|---|
| $\rho<\bar\rho_{\tau_c}$ | excluded from the identified set | strictly tighter |
| $\bar\rho_{\tau_c}\le\rho<\bar\rho_\tau$ | still a valid value | strictly tighter |
| $\rho\ge\bar\rho_\tau$ | still a valid value | no improvement |

A correlation restriction can thus first sharpen the ATE while keeping the Wald ratio, and only a more stringent one rules the Wald ratio out.

## Examples

> [!example] Worked check (computed here, not from the paper): point identification in the Head data
> With the reconstructed Head cells ($\hat p_{11|0}=\hat p_{10|1}=0$; see [[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]]), $\Delta_Y=10/56-7/60\approx0.0619$ and $\Delta_T=53/56-2/60\approx0.9131$. At every $\rho$ both bounds of Theorem 2 equal $\Delta_Y/(\Delta_T+\pi_d(\rho))$. At $\rho=U_\rho$ this is $0.0619/0.9131\approx0.068$ (the Wald ratio); at $\rho=L_\rho$, where $\pi_d\approx0.033$, it is $0.0619/0.9464\approx0.065$. These reproduce the paper's baseline LATE interval $[0.065, 0.069]$ to rounding: the interval is the union of point-identified values over the feasible range.

> [!example] Illustration (not from the paper): reading the breakdown point for an ad-lift number
> Suppose a holdout test reports an ITT lift and a Wald (treatment-on-the-treated) lift, and the analyst computes $\bar\rho_{\tau_c}=0.15$ from Proposition 3 with feasible range $[-0.4, 0.3]$. Then anyone who believes $\rho\ge0.15$ can keep the Wald lift as a possible LATE; anyone who thinks the correlation could be lower, for instance because exposure in the holdout comes from a different mechanism than exposure in the treated arm, must replace it by the Theorem 2 interval.

## Connections

- Under monotonicity this reduces to the familiar CACE/LATE identification in [[Instrumental Variables and Principal Stratification]] and [[Local Average Treatment Effects]].
- The ITT-to-TOT rescaling used in ad experiments is the Wald ratio ([[From ITT to Treatment-on-the-Treated in Ad Experiments]]); Proposition 3 says when it stops being defensible.

## See Also

- [[Tian et al 2026 - Cross-World Correlation Bounds - Overview]]
- [[Tian et al 2026 - Four Randomized Encouragement Applications]]
