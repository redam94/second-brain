---
title: "Abadie Zhao 2021 - Synthetic Control Design Formulations"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - topic/geo-experiments
  - type/method
  - doc/paper
source: "[[raw/2108.02196 Abadie Zhao 2021 - Synthetic Controls for Experimental Design.md]]"
source_location: "Sec. 2, Eqs. (1)-(11), Figure 1, pp. 6-15; Online Appendix OA.1 (pp. OA.1-OA.2), OA.4-OA.5 (pp. OA.20-OA.23)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Abadie Zhao 2021 - Synthetic Controls for Experimental Design"
doc_type: paper
status: ingested
depends_on:
  - "[[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]]"
  - "[[Synthetic Control]]"
  - "[[Synthetic Control Extensions]]"
used_by:
  - "[[Abadie Zhao 2021 - Factor Model and Bias Bounds]]"
  - "[[Abadie Zhao 2021 - Walmart Illustration and Simulations]]"
aliases:
  - synthetic treated unit
  - Unconstrained synthetic control design
  - Constrained synthetic control design
  - Weakly-targeted synthetic control design
  - Unit-level synthetic control design
  - Penalized synthetic control design
---

# Abadie Zhao 2021 - Synthetic Control Design Formulations

> [!summary]
> Before the experiment starts, choose treated weights $w$ and control weights $v$ on the $J$ units, with no unit in both, so that the weighted average of the treated units' pre-experiment predictors and the weighted average of the control units' predictors each reproduce the population average $\bar X=\sum_jf_jX_j$. Units with $w_j>0$ are treated; the effect is estimated as the gap between the two weighted outcome averages. Variants add a cap on the number of treated units, trade representativeness against treated-control similarity, give each treated unit its own synthetic control, fit within clusters, or penalize far-away units. The problems are non-convex and are solved by enumeration or as a QCQP.

## Overview

Section 2 sets up the design problem at the end of the pre-experimental period and proposes several objective functions. All share the same constraints on the weights and the same estimator.

## Main Content

### Set-up and estimand

There are $J$ units observed for $T$ periods; periods $1,\dots,T_0$ are pre-experimental ($1\le T_0<T$), and the design is chosen at the end of $T_0$ for the experimental periods $T_0+1,\dots,T$. $Y^I_{jt}$ is unit $j$'s potential outcome if treated from $T_0+1$ on, and $Y^N_{jt}$ the outcome without treatment.

> [!definition] Definition: target treatment effect (Abadie Zhao 2021, Eq. 1)
> $$
> \tau_t=\sum_{j=1}^Jf_j\big(Y^I_{jt}-Y^N_{jt}\big),
> $$
> where $f_1,\dots,f_J$ are known positive weights summing to one, for example each market's share of total size, or $f_j=1/J$ for an equally weighted average.

^def-abadie-zhao-target-effect

Weights $w=(w_1,\dots,w_J)$ and $v=(v_1,\dots,v_J)$ satisfy

$$
\sum_{j=1}^Jw_j=1,\qquad\sum_{j=1}^Jv_j=1,\qquad w_j\ge0,\ v_j\ge0,\ w_jv_j=0\ \text{for all }j. \tag{2}
$$

Units with $w_j>0$ are treated; units with $w_j=0$ form the donor pool, and among them those with $v_j>0$ serve as controls. The design aims at

$$
\sum_jw_jY^I_{jt}=\sum_jf_jY^I_{jt} \tag{3}
$$

$$
\sum_jv_jY^N_{jt}=\sum_jf_jY^N_{jt} \tag{4}
$$

or, as an alternative to (4), $\sum_jv_jY^N_{jt}=\sum_jw_jY^N_{jt}$ (5). One cannot simply set $w=f$, because no units would be left as donors. Since observed outcomes are $Y^I_{jt}$ for treated units in experimental periods and $Y^N_{jt}$ otherwise, the **synthetic treated unit** $\sum_jw_jY_{jt}$ and **synthetic control unit** $\sum_jv_jY_{jt}$ give $\tau_t(w,v)=\sum_jw_jY_{jt}-\sum_jv_jY_{jt}$. If (3) and (4) hold, $\tau_t(w,v)=\tau_t$. If (5) holds instead, it equals the $w$-weighted average treatment effect on the treated, $\tau^T_t=\sum_jw_j(Y^I_{jt}-Y^N_{jt})$, the target of Doudchenko et al. (2021).

### The base design (6)

Let $X_j$ be unit $j$'s vector of pre-intervention features (predictors), $\bar X=\sum_jf_jX_j$, and $\|x\|_0$ the number of non-zero entries of $x$. Fix integers $1\le\underline m\le\overline m\le J-1$.

> [!definition] Definition: synthetic control design (Abadie Zhao 2021, Eq. 6)
> $$
> \min_{w,v}\ \Big\|\bar X-\sum_jw_jX_j\Big\|^2+\Big\|\bar X-\sum_jv_jX_j\Big\|^2
> $$
> subject to (2) and $\underline m\le\|w\|_0\le\overline m$. It is called **Unconstrained** when $\underline m=1$ and $\overline m=J-1$, and **Constrained** otherwise. A budget constraint $c'd\le B$ can replace the cardinality limit, where $c_j$ is the cost of treating unit $j$ and $d_j$ indicates $w_j>0$.

^def-abadie-zhao-sc-design

The solution $(w^*,v^*)$ need not be optimal: any feasible pair with $\bar X-\sum_jw^*_jX_j\approx0$ and $\bar X-\sum_jv^*_jX_j\approx0$ will do. The estimator is

$$
\hat\tau_t=\sum_jw^*_jY_{jt}-\sum_jv^*_jY_{jt}. \tag{7}
$$

For every solution of (6) whose $v$ also satisfies $\underline m\le\|v\|_0\le\overline m$, swapping the roles of treated and control units gives another solution with the same objective.

### Weakly-targeted design (8)

Built on goals (3) and (5):

$$
\min_{w,v}\ \Big\|\bar X-\sum_jw_jX_j\Big\|^2+\beta\Big\|\sum_jw_jX_j-\sum_jv_jX_j\Big\|^2, \tag{8}
$$

with the same constraints. A small $\beta>0$ favours treated units close to $\bar X$ (prioritising the ATE); a large $\beta$ favours treated and control units that match each other, targeting the $w$-weighted ATT $\tau^T_t$ of Doudchenko et al. (2021). The paper's rule of thumb is $\beta=1$.

### Unit-level design (9)

With $\mathcal J_w=\{j:w_j>0\}$, each treated unit gets its own synthetic control $v_{\cdot j}$:

$$
\min_{w,v}\ \Big\|\bar X-\sum_jw_jX_j\Big\|^2+\xi\sum_jw_j\Big\|X_j-\sum_iv_{ij}X_i\Big\|^2 \tag{9}
$$

subject to $\sum_jw_j=1$, $w_j\ge0$, $\sum_iv_{ij}=1$ and $v_{ij}\ge0$ for $j\in\mathcal J_w$, $v_{ij}=0$ for $i\in\mathcal J_w$, $v_{ij}=0$ for $j\notin\mathcal J_w$, and $\underline m\le\|w\|_0\le\overline m$. A small $\xi>0$ prioritises matching $\bar X$; a large $\xi$ prioritises a close synthetic control for each treated unit. The aggregate control weights are $v^*_j=\sum_iw^*_iv^*_{ij}$ (10), and the estimator is $\hat\tau_t=\sum_jw^*_j\big(Y_{jt}-\sum_iv^*_{ij}Y_{it}\big)$.

### Clustered design

Figure 1 shows the motivation: with one cluster, three treated units can reproduce $\bar X$ while all lying in a central region far from most units; with three clusters and one treated unit per cluster, the treated units better approximate the whole distribution, which ameliorates interpolation biases. The example given is weather or region (Northeast, Midwest) driving seasonality in ride-sharing demand. With clusters $\mathcal I_1,\dots,\mathcal I_K$ and $\bar X_k=\sum_{j\in\mathcal I_k}f_jX_j/\sum_{j\in\mathcal I_k}f_j$, the objective is

$$
\sum_{k=1}^K\Big(\sum_{j\in\mathcal I_k}f_j\Big)\Big\{\Big\|\bar X_k-\sum_{j\in\mathcal I_k}w_jX_j\Big\|^2+\xi\sum_{j\in\mathcal I_k}w_j\Big\|X_j-\sum_{i\in\mathcal I_k}v_{ij}X_i\Big\|^2\Big\},
$$

with $\sum_{j\in\mathcal I_k}w_j=1$ for every cluster, the unit-level constraints on $v$, and $v_{ij}=0$ whenever $i$ and $j$ are in different clusters.

### Penalized design (11)

Solutions are not unique when $\bar X$ (in (6)) or $X_j$ (in (9)) lies inside the convex hull of the donors' predictors. Adapting the penalized estimator of Abadie and L'Hour (2021), which is unique when donor predictors are in general quadratic position and favours units similar to the target:

$$
\min_{w,v}\ \Big\|\bar X-\sum_jw_jX_j\Big\|^2+\Big\|\bar X-\sum_jv_jX_j\Big\|^2+\lambda_1\sum_jw_j\|\bar X-X_j\|^2+\lambda_2\sum_jv_j\|\bar X-X_j\|^2, \tag{11}
$$

with $\lambda_1,\lambda_2>0$ and the constraints of (6). Online Appendix OA.1 applies the same penalty to the unit-level design (adding $\lambda_1\sum_jw_j\|\bar X-X_j\|^2$ and $\lambda_2\sum_iv_{ij}\|X_j-X_i\|^2$) and proposes a bias-corrected estimator

$$
\hat\tau^{BC}_t=\sum_jw^*_j\big(Y_{jt}-\hat\mu_{0t}(X_j)\big)-\sum_jv^*_j\big(Y_{jt}-\hat\mu_{0t}(X_j)\big),
$$

where $\hat\mu_{0t}$ is a regression of untreated outcomes on $X_j$, cross-fitted for untreated units to avoid overfitting. Other regularisers (ridge, elastic net) and bias corrections (Abadie and L'Hour 2021; Arkhangelsky et al. 2021; Ben-Michael, Feller and Rothstein 2021) are mentioned as alternatives.

### How each variant induces sparsity (Sec. 5.2)

- **Constrained:** hard cardinality limit $\overline m$.
- **Weakly-targeted:** ATE-oriented for small $\beta$, weighted-ATT-oriented for large $\beta$.
- **Unit-level:** a large $\xi$ makes the treated weights sparse; with $\xi$ large enough only a single treated unit, closely fitted by a convex combination of the others, is chosen.
- **Penalized:** a large $\lambda$ behaves like one-to-one matching, with all weight on one treated and one control unit.

### Choosing which side is "treated" (OA.4)

In the Unconstrained and Penalized designs, and in the Constrained design when $\|v^*\|_0\le\overline m$, treated and control weights can be swapped without changing the objective. The paper's rule: treat the group with fewer positive weights; on a tie, for the Unconstrained design take the group containing the smallest unit index among positive-weight units (the same for Constrained with $\overline m=7$ and Penalized with $\lambda=0.01$), and for smaller $\overline m$ (or larger $\lambda$) choose the set most similar to the weights at $\overline m+1$, breaking ties by smallest index.

### Computation (OA.5)

The base design is non-convex because of the complementarity $w_jv_j=0$. Two methods:

1. **Enumeration.** The objective is separable in $w$ and $v$, so once the treated and control sets are fixed it splits into two classical synthetic control problems. Enumerate all treated sets no larger than their control sets. Each step solves two problems with `lsei` from the R package `limSolve`.
2. **Non-convex QCQP.** With $W=(w,v)\in\mathbb R^{2J}$, minimise $W'P^0W+q^{0\prime}W$ subject to $e_1'W=1$, $e_2'W=1$, $W'P^1W=0$ and $W\ge0$, where $P^0$ is block diagonal in $X'X$, $e_1$ and $e_2$ select the first and last $J$ entries, and $P^1$ has identity off-diagonal blocks so that $W'P^1W=0$ encodes $\sum_jw_jv_j=0$. Solved with Gurobi 9.0.2 in R 4.0.2; numerical errors reach 0.001, so weights are rounded to two digits and weights at or below 0.01 are set to zero.

Both methods give the same weights up to rounding; enumeration is slower. The paper uses enumeration for the Constrained design (efficient when $\overline m$ is small) and the Unit-level design, and the QCQP for the Weakly-targeted and Penalized designs (each with its own $P^0$ or $q^0$).

## Examples

> [!example] Example: four markets, one predictor (vault illustration, not from the paper)
> Take $J=4$ markets with a single predictor $X=(1,2,4,7)$ and equal weights $f_j=1/4$, so $\bar X=3.5$.
>
> **Unconstrained (6).** Treat markets 1 and 4 with $w=(0.5833,0,0,0.4167)$, since $0.5833\cdot1+0.4167\cdot7=3.5$; use markets 2 and 3 as controls with $v=(0,0.25,0.75,0)$, since $0.25\cdot2+0.75\cdot4=3.5$. The objective is 0. Treating markets 2 and 4 with controls 1 and 3 also gives 0, and so does swapping treated and control sets: this is the non-uniqueness that the Penalized design and the swapping rule address.
>
> **Constrained with $\overline m=1$.** A single treated market must sit near 3.5 on its own. Treating market 3 ($X=4$) costs $(3.5-4)^2=0.25$, and markets 1, 2 and 4 can still reproduce 3.5 exactly as controls; treating market 2 costs 2.25, market 1 costs 6.25 and market 4 costs 12.25. The design treats market 3, the most representative single unit, and builds its control from the rest.

## Connections

- The observational synthetic control these designs generalise: [[Synthetic Control]], [[Synthetic Control Requirements]].
- The Abadie and L'Hour penalty in its original setting: [[Synthetic Control Extensions]].
- Why the predictors should include pre-period outcomes and observed covariates, and how much fit is enough: [[Abadie Zhao 2021 - Factor Model and Bias Bounds]].
- Matched-pair designs that group geos by optimisation but keep randomization: [[Chen et al 2023 - Supergeo Design - Overview]].

## See Also

- [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]] — the paper on one page.
- [[Abadie Zhao 2021 - Walmart Illustration and Simulations]] — how the variants compare in practice.
