---
title: "Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/bayesian-statistics
  - type/theorem
  - doc/paper
source: "[[raw/2611.32615 Tian et al 2026 - Cross-World Correlation Bounds.md]]"
source_location: "Sec. 3.2, Theorem 1 and Corollary 1 (pp. 8-10); Sec. 3.4, Lemma 1 and Proposition 2 (pp. 13-14)"
date_ingested: 2026-12-03
folder: "Bayesian Statistics/Causal Inference/Sensitivity and Complex Mechanisms/Tian et al 2026 - Cross-World Correlation Bounds"
doc_type: paper
status: ingested
depends_on:
  - "[[Tian et al 2026 - Cross-World Correlation and Principal Strata]]"
used_by:
  - "[[Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown]]"
  - "[[Tian et al 2026 - Four Randomized Encouragement Applications]]"
aliases:
  - Balke-Pearl bounds
  - sharp ATE bounds at fixed cross-world correlation
  - ATE tightening threshold for correlation restrictions
---

# Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold

> [!summary]
> At a fixed cross-world correlation $\rho$, the sharp ATE bounds are a max and a min of nine linear expressions in the cell probabilities $p_{yt|z}$ (Theorem 1). Four of the nine terms do not involve $\rho$; the rest depend on it only through the defier share $\pi_d(\rho)$, which falls as $\rho$ rises. So **the lower bound decreases and the upper bound increases in $\rho$**, and an interval restriction $\rho\in[\rho_l,\rho_u]$ gives the bounds at $\rho_u$ (Corollary 1). At $\rho=U_\rho$ (monotonicity) the formula returns the **Balke-Pearl bounds**, which are therefore the widest over the feasible range. Restricting $\rho$ strictly tightens them exactly when $\rho<\bar\rho_\tau=U_\rho-d_\tau/\gamma$, with $d_\tau=\min\{p_{00|1},p_{01|0},p_{10|1},p_{11|0}\}$, the minimum defier share needed for any gain (Proposition 2).

## Overview

Strata shares as functions of $\rho$, the feasible range and Assumption 4 are in [[Tian et al 2026 - Cross-World Correlation and Principal Strata]]. A fixed $\rho$ identifies the strata shares but not the outcome distributions within strata, so the ATE remains partially identified.

## Main Content

### Sharp bounds at a fixed $\rho$

> [!theorem] Theorem 1: sharp bounds for the ATE at a fixed correlation (Tian et al 2026, Sec. 3.2)
> Under Assumptions 1-2 and Assumption 4 with $\rho=\rho_l=\rho_u$, the sharp identified set for $\tau$ is $[L_\tau(\rho),U_\tau(\rho)]$, where, writing $\pi_d=\pi_d(\rho)$,
> $$
> L_\tau(\rho)=\max\left\{\begin{array}{l}
> -p_{10|0}-p_{01|0}\\
> -p_{10|1}-p_{01|1}\\
> p_{00|0}+p_{11|1}-1\\
> p_{11|0}+p_{00|1}-1\\
> \pi_d-p_{00|1}-p_{10|1}+p_{00|0}-p_{01|0}-p_{01|1}\\
> \pi_d-p_{10|1}-p_{01|0}-p_{01|1}\\
> \pi_d-p_{10|1}-p_{10|0}-p_{01|0}\\
> \pi_d-p_{00|1}+p_{00|0}-2p_{10|1}-p_{01|1}\\
> 2\pi_d-p_{00|1}-2p_{10|1}+p_{00|0}-p_{01|0}-p_{01|1}
> \end{array}\right\},
> $$
> $$
> U_\tau(\rho)=\min\left\{\begin{array}{l}
> p_{00|1}+p_{11|1}\\
> p_{00|0}+p_{11|0}\\
> 1-p_{10|0}-p_{01|1}\\
> 1-p_{01|0}-p_{10|1}\\
> -\pi_d+p_{00|1}+p_{10|1}+p_{11|0}+p_{11|1}-p_{10|0}\\
> -\pi_d+p_{00|1}+p_{11|0}+p_{11|1}\\
> -\pi_d+p_{00|1}+p_{00|0}+p_{11|0}\\
> -\pi_d+2p_{00|1}+p_{10|1}+p_{11|1}-p_{10|0}\\
> -2\pi_d+2p_{00|1}+p_{10|1}+p_{11|0}+p_{11|1}-p_{10|0}
> \end{array}\right\}.
> $$

^thm-ate-bounds-fixed-rho

**Why smaller $\rho$ helps.** As $\rho$ decreases, never-takers and always-takers shrink and compliers and defiers grow. For never-takers $Y(1)$ is never observed, and for always-takers $Y(0)$ is never observed, so these strata carry the most uncertainty. For compliers and defiers treatment changes with the instrument, so outcomes observed under the two assignments inform both potential outcomes. Hence fewer never- and always-takers, tighter ATE bounds.

> [!theorem] Corollary 1: interval restriction (Tian et al 2026, Sec. 3.2)
> Under Assumptions 1, 2 and 4 with $\rho_l\ne\rho_u$, the sharp identified set for the ATE is $[L_\tau(\rho_u),U_\tau(\rho_u)]$.

^cor-ate-interval-restriction

Only the upper endpoint of a plausible range matters, which is convenient because a range is easier to defend than an exact value.

### Recovering the Balke-Pearl bounds

At $\rho=U_\rho$ the defier share is zero and Theorem 1 reproduces the Balke-Pearl bounds (Supplementary Material S1). This agrees with earlier findings that imposing monotonicity does not tighten the Balke-Pearl bounds obtained under Assumptions 1-2 alone (Richardson et al. 2014; Bai et al. 2026). Because both bounds are monotone in $\rho$ and widest at $U_\rho$, the Balke-Pearl bounds are an outer bound for the identified sets over the whole feasible range; a restriction with $\rho_u<U_\rho$ can only help, but need not help strictly.

### When does restricting $\rho$ strictly help?

Both the ATE bounds at $U_\rho$ and the Wald ratio rely on monotonicity, so the comparison is meaningful only if the data are compatible with it.

> [!theorem] Lemma 1: compatibility with monotonicity (Tian et al 2026, Sec. 3.4, after Kitagawa 2015)
> Under Assumptions 1-2, the observed distribution is compatible with monotonicity if and only if
> $$
> p_{00|0}\ge p_{00|1},\qquad p_{10|0}\ge p_{10|1},\qquad p_{01|1}\ge p_{01|0},\qquad p_{11|1}\ge p_{11|0}. \qquad (4)
> $$

^lem-monotonicity-compatibility

If any inequality fails, no joint distribution satisfies monotonicity while reproducing the data, and comparisons with monotonicity-based bounds are not meaningful. When (4) holds, the Balke-Pearl bounds under Assumptions 1-2 coincide with those under Assumptions 1-3 (Bai et al. 2026; Kitagawa 2021).

> [!theorem] Proposition 2: correlation threshold for tightening the Balke-Pearl bounds (Tian et al 2026, Sec. 3.4)
> Under Assumptions 1-2 and (4),
> $$
> [L_\tau(\rho),U_\tau(\rho)]\subsetneq[L_\tau(U_\rho),U_\tau(U_\rho)]\iff\rho<\bar\rho_\tau,\qquad \bar\rho_\tau=U_\rho-\frac{d_\tau}{\gamma},\quad d_\tau=\min\{p_{00|1},p_{01|0},p_{10|1},p_{11|0}\}.
> $$

^prop-ate-threshold

Since $\pi_d(\rho)=\lambda_0(1-\lambda_1)-\gamma\rho=\gamma(U_\rho-\rho)$, the condition $\rho<\bar\rho_\tau$ is the same as $\pi_d(\rho)>d_\tau$: $d_\tau$ is the minimum share of defiers that must be allowed for the bounds to improve strictly on those under monotonicity. The counterintuitive point the authors stress is that a correlation restriction, which still allows defiers and is weaker than monotonicity, can give strictly tighter ATE bounds than monotonicity does. If any of the four cells in $d_\tau$ is empty, $d_\tau=0$ and every $\rho<U_\rho$ tightens the bounds (the Head example in [[Tian et al 2026 - Four Randomized Encouragement Applications]]).

## Examples

> [!example] Worked check (computed here, not from the paper): Theorem 1 on the Head data
> Reconstructing the Head cross-tabulation from the paper's margins (epidural receipt 53/56 vs 2/60, cesarean 10/56 vs 7/60) and its statement that $\hat p_{11|0}=\hat p_{10|1}=0$ gives $\hat p_{11|1}=10/56$, $\hat p_{01|1}=43/56$, $\hat p_{00|1}=3/56$, $\hat p_{01|0}=2/60$, $\hat p_{10|0}=7/60$, $\hat p_{00|0}=51/60$. Plugging into Theorem 1:
>
> - at $\rho=U_\rho\approx0.044$ ($\pi_d=0$): $[0.029, 0.116]$, width 0.087; the binding upper term is $1-p_{10|0}-p_{01|1}$;
> - at $\rho=L_\rho\approx-0.781$ ($\pi_d\approx0.033$): $[0.062, 0.082]$, width 0.020.
>
> The widths match the paper's 0.087 and 0.020, and the lower Balke-Pearl bound matches its 0.029. The paper prints the baseline upper bound as 0.112, which does not match this reconstruction (0.116) or its own width of 0.087; the cross-tabulation was reconstructed, not printed, so the discrepancy is unresolved. Here $d_\tau=\min\{3/56,2/60,0,0\}=0$, so $\bar\rho_\tau=U_\rho$ and every $\rho<U_\rho$ strictly tightens the bounds, as the paper reports.

## Connections

- The Balke-Pearl bounds are the classical sharp ATE bounds for the binary IV model; [[Instrumental Variables]] covers the IV setup, and [[Unidentified Parameters - Partial Identification and Bayesian Updating]] the general logic of identified sets.
- Lemma 1's inequalities are Kitagawa's (2015) testable implications of instrument validity under monotonicity.

## See Also

- [[Tian et al 2026 - Cross-World Correlation Bounds - Overview]]
- [[Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown]] — Proposition 4 orders $\bar\rho_\tau$ against the Wald breakdown point.
