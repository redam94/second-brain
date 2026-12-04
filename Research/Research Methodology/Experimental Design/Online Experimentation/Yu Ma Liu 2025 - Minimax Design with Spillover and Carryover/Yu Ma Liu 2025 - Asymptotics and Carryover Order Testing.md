---
title: "Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/theorem
  - doc/paper
source: "[[raw/2501.14602 Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover.md]]"
source_location: "Sec. 4.1 (variances), p. 18; Sec. 4.2 (multi-center estimator, Remark, Assumptions 5-6, Theorems 3-4), pp. 19-22; Sec. 4.3 (order identification), pp. 22-23; Supplement pp. S1-S2 (Theorem S1 statement)"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover"
doc_type: paper
status: ingested
depends_on:
  - "[[Yu Ma Liu 2025 - Minimax Optimal Decision Points]]"
  - "[[Yu Ma Liu 2025 - Two-stage Time-series Design and Effect Definitions]]"
used_by:
  - "[[Yu Ma Liu 2025 - Simulations and Trading Application]]"
aliases:
  - multi-center minimax design
  - testing the order of carryover effects
  - Yu Ma Liu Theorem 3
---

# Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing

> [!summary]
> Under the minimax design, the HT estimators of direct and spillover effects are asymptotically normal as $NT\to\infty$, provided their scaled variances stay positive and no single center holds too many units (Theorem 3). Exact variances depend on unidentifiable covariances, so Cauchy-Schwarz bounds give conservative variance estimators and intervals. Experiments can run in independent centers and be combined with size weights. If the specified carryover order $p$ exceeds the true $m$ the estimators stay unbiased but noisier; if $p<m$ they are biased (Theorem 4). Comparing two designs with orders $p_1<p_2$ gives a Wald test of $H_0:m\le p_1$.

## Overview

These results turn the design into a usable inference procedure and give practical advice: choose $p$ a little above the plausible carryover length, prefer a longer test to more units when there is only one center, and use many independent centers when possible.

## Main Content

### Variances

Under $\mathbb T^*$ with $p>0$ and $T-2a^*$ a multiple of $b^*$, the exact variances are Theorem S1 (supplement): $\mathrm{var}\{\hat\tau^d(q)\}=(A^d+\dots+G^d)/\{N^2(T-p)^2\}$, and similarly for $\hat\tau^s(z)$, with seven quadratic-form terms in the interval sums of potential outcomes. They involve covariances between potential outcomes never observed together, so Theorem S2 gives conservative estimators from Cauchy-Schwarz upper bounds. These apply to every design in Corollary 1.

### Multi-center experiments

> [!definition] Multi-center weighted estimator (Yu Ma Liu 2025, Sec. 4.2)
> With centers $g=1,\dots,G$ holding $N_{[g]}$ units and $\pi_{[g]}=N_{[g]}/N$, run the minimax design independently in each center and combine
> $$
> \hat\tau^*(\dagger)=\sum_{g=1}^G\pi_{[g]}\hat\tau^*_{[g]}(\dagger),\qquad *\in\{d,s\},\ \dagger\in\{q,z\}.
> $$
> If centers are independent (for example far apart), $\mathrm{var}\{\hat\tau^*(\dagger)\}=\sum_g\pi_{[g]}^2\mathrm{var}\{\hat\tau^*_{[g]}(\dagger)\}$, estimated by $\sum_g\pi_{[g]}^2\widehat{\mathrm{var}}^U\{\hat\tau^*_{[g]}(\dagger)\}$. This is partial interference: interference and carryover stay within a center. A single center is $G=1$.

^yuma2025-multicenter

> [!definition] Assumptions 5-6: non-degenerate variance and growth rates (Yu Ma Liu 2025)
> 5. As $NT\to\infty$, $\mathrm{var}\{\sqrt{N(T-p)}\hat\tau^d(q)\}\to\sigma^2_d(q)>0$ and $\mathrm{var}\{\sqrt{N(T-p)}\hat\tau^s(z)\}\to\sigma^2_s(z)>0$ (no variance driven by a few time points).
> 6. With $N_{\max}=\max_gN_{[g]}$, there are constants $(\alpha,\beta)$ with $N^{-\alpha}T^{-\beta}\to0$ and $N^{\alpha-1}T^{\beta-1}N_{\max}\to0$. This holds if (i) $N$ is fixed and $T\to\infty$ (Bojinov et al.'s single unit is a case), (ii) $T$ is fixed and $N\to\infty$ with $N_{\max}=o(N^{1-\alpha})$, $\alpha>0$, or (iii) both grow.

^yuma2025-assump56

With $T$ fixed and $N$ growing, a single center does not satisfy Assumption 6, so the authors recommend lengthening the test or adding independent centers when $N$ is large.

### Asymptotic normality

> [!theorem] Theorem 3: asymptotic normality (Yu Ma Liu 2025)
> With $p$ fixed, Assumptions 1-6, the minimax design $\mathbb T^*$ with $r_{q_1}=r_{q_2}=0.5$, and $NT\to\infty$,
> $$
> \frac{\hat\tau^d(q)-\tau^d(q)}{\sqrt{\mathrm{var}\{\hat\tau^d(q)\}}}\xrightarrow{d}\mathcal N(0,1),\qquad\frac{\hat\tau^s(z)-\tau^s(z)}{\sqrt{\mathrm{var}\{\hat\tau^s(z)\}}}\xrightarrow{d}\mathcal N(0,1),
> $$
> for $q\in\{q_1,q_2\}$, $z\in\{0,1\}$, and for every design in Corollary 1. With the Theorem S2 upper-bound estimators this gives asymptotically conservative $1-\alpha$ intervals.

^yuma2025-thm3

> [!theorem] Theorem 4: misspecified carryover order (Yu Ma Liu 2025)
> With $p$ and $m$ fixed, $p\ne m$, Assumptions 1-6 and $\mathbb T^*$ with $r=0.5$, the estimators are still asymptotically normal around their own means: $\{\hat\tau-\mathbb E(\hat\tau)\}/\sqrt{\mathrm{var}(\hat\tau)}\xrightarrow{d}\mathcal N(0,1)$.
> - If $p>m$: $\mathbb E\{\hat\tau^d(q)\}=\tau^d(q)$ and $\mathbb E\{\hat\tau^s(z)\}=\tau^s(z)$, the variance formulas are unchanged, but the variance can exceed that of the design optimal for $m$.
> - If $p<m$: a non-negligible asymptotic bias appears and conservative variance estimation becomes hard (expectations in the supplement).

^yuma2025-thm4

A larger $p$ cuts the effective sample size; a smaller one risks bias. Advice: choose $p$ above $m$ but as close as possible, using domain knowledge and prior data.

### Identifying the carryover order

> [!definition] Two-design test of the carryover order (Yu Ma Liu 2025, Sec. 4.3)
> Run minimax designs with orders $p_1<p_2$ on comparable populations, or on the same population at times far enough apart to avoid interference and carryover. Under $H_0:m\le p_1$ both designs' estimators are unbiased for the same effects and
> $$
> T_d(q)=\frac{\hat\tau^d_{[p_1]}(q)-\hat\tau^d_{[p_2]}(q)}{\sqrt{\widehat{\mathrm{var}}^U\{\hat\tau^d_{[p_1]}(q)\}+\widehat{\mathrm{var}}^U\{\hat\tau^d_{[p_2]}(q)\}}},\qquad T_s(z)\ \text{analogously};
> $$
> reject $H_0$ (carryover longer than $p_1$) if $|T_d|$ or $|T_s|$ exceeds $\Phi^{-1}(1-\alpha/2)$.

^yuma2025-order-test

If $m>p_1$ the $p_1$ design is biased and the two estimates diverge. The method follows Bojinov et al.

## Examples

*Interpretive illustration, not from the paper.* A retailer suspects promotional carryover lasts one week but fears two. It runs the $p_1=1$ minimax schedule in one half of its regions and the $p_2=2$ schedule in the other, months apart from any other test. If the direct-effect estimates differ by more than about two combined conservative standard errors, carryover exceeds one week, and the $p_2=2$ estimates are the ones to report. Section 5.3's simulations suggest this works far better with many independent regions than in one large region.

## Connections

- Same structure as the order test and misspecification results of [[Switchback Experiment Design and Analysis]] (Bojinov et al.), now for direct and spillover effects.
- Conservative variances from unidentifiable covariances are standard in design-based inference: [[Randomization Inference - Overview]].
- The multi-center version is the geo-experiment setting of [[Geo-Experiment Methodology - Overview]], with spillover assumed to stay inside each geo.
- Results checked in [[Yu Ma Liu 2025 - Simulations and Trading Application]].

## See Also

- [[Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover - Overview]]
- [[Yu Ma Liu 2025 - Minimax Optimal Decision Points]]
