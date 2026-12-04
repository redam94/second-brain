---
title: "Sun Xie Zhang 2025 - Estimation, Asymmetric Asymptotics and Bootstrap"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/synthetic-control
  - type/theorem
  - doc/paper
source: "[[raw/2503.11375 Sun Xie Zhang 2025 - DiD Meets Synthetic Control.md]]"
source_location: "Sec. 3, Eqs. (6)-(14), Theorems 2-4, footnotes 12-18, pp. 15-26"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Sun Xie Zhang 2025 - DiD Meets Synthetic Control"
doc_type: paper
status: ingested
depends_on:
  - "[[Sun Xie Zhang 2025 - Doubly Robust DiD-SC Moment]]"
  - "[[Neyman Orthogonality]]"
  - "[[Cross-Fitting and Sample Splitting]]"
used_by:
  - "[[Sun Xie Zhang 2025 - Repeated Cross-Sections and Staggered Adoption]]"
  - "[[Sun Xie Zhang 2025 - Alaska Minimum Wage and Simulations]]"
aliases:
  - DiD-SC estimator
  - pre-treatment donor-difference matrix
  - V_PT and V_SC
  - DiD-SC multiplier bootstrap
---

# Sun Xie Zhang 2025 - Estimation, Asymmetric Asymptotics and Bootstrap

> [!summary]
> One cross-fitted estimator is analyzed under each assumption. Under **parallel trends** the moment is Neyman orthogonal: the estimator behaves as if the nuisances were known, needs only that the outcome and propensity errors multiply to $o_p(n^{-1/2})$, needs no rate at all for the synthetic control weights, and has variance $V_{PT}$, a weighted mix of the efficient two-group DiD influence functions. Under **synthetic control** the moment is not orthogonal in the propensity ratios and weights, so the paper estimates them by local polynomials with undersmoothing and $o_p(n^{-1/4})$ rates and gets $V_{SC}$, which adds two correction terms proportional to the estimable departures from parallel trends. Because the analytic $V_{SC}$ is complicated and fragile when the weights are poorly identified, inference uses an individual-level multiplier bootstrap that re-estimates all nuisances and is valid under either assumption.

## Overview

Asymptotics hold the number of groups $N_G+1$, periods $\mathcal T$ and folds $L$ fixed and let the number of individuals $n\to\infty$ (micro panels such as households within states). When both assumptions hold the two limiting distributions coincide, reducing to the PT one with the true weights.

## Main Content

### The estimator (Eq. 6)

Units are split at random into $L$ folds; nuisances $\hat m_\Delta^\ell,\hat p^\ell,\hat w^\ell$ are fitted on the other folds, and

$$
\hat\theta=\frac1n\sum_{\ell=1}^L\sum_{i\in I_\ell}\phi\big(S_i;\hat m_\Delta^\ell,\hat p^\ell,\hat w^\ell;\hat\pi_1\big),\qquad \hat\pi_1=\frac1n\sum_i\mathcal G_{1i}.
$$

**Weights.** Drop the last donor as reference, $w_{N_G+1}=1-\mathbf 1'w_0$. The SC condition in pre-periods becomes a linear system:

> [!definition] Definition: pre-treatment donor-difference matrix and weight formula (Sun Xie Zhang 2025, Eqs. 10-12)
> With $m_{g,t}(x)=\mathbb E[Y_t\mid G=g,X=x]$, let $M(x)$ be the $(\mathcal T-1)\times(N_G-1)$ matrix with entries $m_{g,t}(x)-m_{N_G+1,t}(x)$ and $m_1(x)$ the vector of $m_{1,t}(x)-m_{N_G+1,t}(x)$, $t<\mathcal T$. Then $M(x)w_0(x)=m_1(x)$ and, when $M'M$ is invertible,
> $$
> w_0(x)=\big(M(x)'M(x)\big)^{-1}M(x)'m_1(x),
> $$
> estimated by plugging in local polynomial estimates $\hat m_{g,t}$.

^def-sxz-weights

**Propensity ratios.** Only $r_{1,g}=p_1/p_g$ enters, so it is estimated directly as the local polynomial minimizer of $\mathbb E[r(X)^2\mathcal G_g-2r(X)\mathcal G_1]$ (Eq. 9).

### Under parallel trends (Theorem 2)

Without SC, $w$ need not exist, so $\hat w$ is only required to converge to some pseudo-true limit $\omega$ (summing to one, bounded).

> [!theorem] Theorem: asymptotics under PT (Sun Xie Zhang 2025, Theorem 2)
> Under NA, PDS, O and PT, with bounded conditional variances, bounded $1/p_g$ (uniform overlap) and $\omega$, $L_2$-consistent nuisances, and
> $$
> \big\|\hat p_1/\hat p_g-p_1/p_g\big\|\,\big\|\hat m_\Delta-m_\Delta\big\|=o_p(n^{-1/2}),
> $$
> $\sqrt n(\hat\theta-\theta)\to N(0,V_{PT})$ with $V_{PT}=\mathbb E\big[(\sum_g\omega_g\,IF_g)^2\big]$, where $IF_g$ is the efficient influence function of the two-group DiD ATT that uses control group $g$ (Sant'Anna and Zhao 2020).

^thm-sxz-pt-asymptotics

With one control group this is the Sant'Anna-Zhao efficiency bound. Pooling all controls by their shares (Sant'Anna-Zhao doubly robust DiD) gives $V_{pool}$ (Eq. 8), and neither variance dominates: with homoskedastic controls pooling is weakly better; with heteroskedastic controls $V_{PT}$ can be smaller if $\omega$ happens to be near the variance-minimizing weights. Any machine-learning or kernel nuisance estimator meeting the product rate works, as in double machine learning.

### Under synthetic control (Theorem 3)

> [!theorem] Theorem: asymptotics under SC (Sun Xie Zhang 2025, Theorem 3)
> Under NA, PDS, O and SC, if (i) $\hat m_{g,t}$, $\hat r_{1,g}$ and $\hat w_g$ converge at $o_p(n^{-1/4})$; (ii) bandwidths undersmooth, $h=o(n^{-1/(2(\bar s+1))})$ with polynomial order $\bar s$, $X$ is compact, and the local polynomial estimators have Bahadur representations; (iii) $w_g,m_{g,t},p_g$ are $(\bar s+1)$ times continuously differentiable with $\bar s\ge d$ and the smallest eigenvalue of $M(x)'M(x)$ is bounded away from zero, then $\sqrt n(\hat\theta-\theta)\to N(0,V_{SC})$, $V_{SC}=\mathbb E[\psi_{SC}^2]$.

^thm-sxz-sc-asymptotics

- $\psi_{SC}=\psi_{PT}+\psi_1+\psi_2$: the PT influence function plus corrections for estimating the ratios and the weights. Both are linear in $v_\Delta(X)$, the vector of $m_{g,\Delta}-m_\Delta$ (each donor's deviation from the pooled change), with coefficients proportional to $f_{X\mid G=1}/f_X$. If PT also holds, $v_\Delta\equiv0$ and $V_{SC}=V_{PT}$; small departures from PT leave $V_{SC}$ close to $V_{PT}$.
- The local within-group sample size scales like $np_g(x)f_X(x)h^d$, so the method suits few continuous covariates and large groups; the number of observations with positive kernel weight is a useful check (Calonico, Cattaneo and Farrell 2019 suggest at least 21). Discrete covariates are handled by splitting the sample by level.
- **Condition number diagnostic.** Condition (iii) asks that donors' relative pre-period paths carry enough independent variation; near-singular $M(x)$ makes the weights unstable. The scale-free check is $\kappa(M(x))$, the ratio of largest to smallest singular value.

### Multiplier bootstrap (Eqs. 13-14, Theorem 4)

Draw iid weights $W_i$ with mean 1, variance 1 and a finite $2+\delta$ moment (exponential in practice), re-estimate every nuisance and the weights with the weighted empirical measure on the same folds, and recompute $\hat\theta^*$.

> [!theorem] Theorem: bootstrap validity under either assumption (Sun Xie Zhang 2025, Theorem 4)
> Under Theorem 2's conditions (with bootstrap analogues) and $V_{PT}>0$, or under Theorem 3's conditions (with bootstrap rates and Bahadur representations) and $V_{SC}>0$,
> $$
> \sup_a\Big|P^*\big(\sqrt n(\hat\theta^*-\hat\theta)\le a\mid S_n\big)-P\big(\sqrt n(\hat\theta-\theta)\le a\big)\Big|=o_p(1).
> $$

^thm-sxz-bootstrap

The reported interval is symmetric, $\hat\theta\pm q$, with $q$ the $(1-\alpha)$ quantile of $|\hat\theta^*-\hat\theta|$. Under PT alone the nuisances could be held fixed across draws (footnote 18), which saves computation, but that shortcut is invalid under SC, so it should not be used when the identifying assumption is in doubt.

## Examples

> [!example] Worked example: reading the condition number (illustration, not from the paper)
> Four holdout regions, with region D as reference; the pre-period differences of A, B, C from D form the columns of $M$. If A and B have moved almost in lockstep relative to D, two columns are nearly collinear and the smallest singular value is tiny, so $\kappa$ may run into the hundreds: a small change in pre-period means can swing the weights on A and B from $(0.5,0.5)$ to $(1.4,-0.4)$. Dropping B, or choosing donors with more distinct pre-period paths, lowers $\kappa$. The paper's simulations (see [[Sun Xie Zhang 2025 - Alaska Minimum Wage and Simulations]]) show coverage holding near nominal up to $\kappa\approx20$ and falling to about 0.80 at $\kappa=160$.

## Connections

- [[Neyman Orthogonality]], [[Cross-Fitting and Sample Splitting]] — why the PT case tolerates flexible nuisances.
- [[Doubly-Robust Estimands for ATT(g,t)]] — the Sant'Anna-Zhao influence functions that make up $V_{PT}$.
- [[Simultaneous Inference via Multiplier Bootstrap]], [[SDID Inference - Bootstrap, Jackknife and Placebo]] — multiplier and other bootstraps in DiD and SDID.
- [[Synthetic Control Inference and Diagnostics]] — inference for aggregate synthetic control, which needs many periods or donors.
- [[Common Support and Overlap]] — the uniform overlap Theorem 2 assumes.

## See Also

- [[Sun Xie Zhang 2025 - Repeated Cross-Sections and Staggered Adoption]] — the same results for repeated cross-sections.
