---
title: "Yu Ma Liu 2025 - Minimax Optimal Decision Points"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/theorem
  - doc/paper
source: "[[raw/2501.14602 Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover.md]]"
source_location: "Sec. 3.2: objective, Assumption 4, notation, Theorem 1, pp. 13-15; Theorem 2, theta-star, Corollary 1, Table 1, pp. 15-18; Supplement Sec. B and Fig. S1, p. S10"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover"
doc_type: paper
status: ingested
depends_on:
  - "[[Yu Ma Liu 2025 - Two-stage Time-series Design and Effect Definitions]]"
used_by:
  - "[[Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing]]"
  - "[[Yu Ma Liu 2025 - Simulations and Trading Application]]"
aliases:
  - minimax design for direct and spillover effects
  - Yu Ma Liu Corollary 1
  - theta-star design rule
---

# Yu Ma Liu 2025 - Minimax Optimal Decision Points

> [!summary]
> The design minimises the worst case, over bounded potential outcomes, of $\psi_d\{\text{risk}^d(q_1)+\text{risk}^d(q_2)\}+\psi_s\{\text{risk}^s(1)+\text{risk}^s(0)\}$. The coin that picks the treated probability should be fair as $N\to\infty$ or when $q_1+q_2=1$ (Theorem 1). With a fair coin the decision points minimise an explicit integer objective (Theorem 2), solvable in $O(T^2)$. A single ratio $\theta^*$ decides the shape (Corollary 1): no carryover means randomize every period; $\theta^*\le1/p$ gives Bojinov et al.'s switchback $\{1,2p+1,3p+1,\dots\}$; $1/p<\theta^*\le(3p+2)/p^2$ gives blocks of $p+1$, $\{1,2p+2,3p+3,\dots\}$.

## Overview

$\theta^*$ grows with $N$ and with the weight on the direct effect: with many units, cross-unit randomization already makes direct-effect estimates precise, so the design can afford longer blocks that protect the carryover window. Spillover effects, identified only from the time series of treated probabilities, keep the design close to the single-unit switchback.

## Main Content

### Objective

The risks are MSEs, $\text{risk}^d(q)=\mathbb E\{\hat\tau^d(q)-\tau^d(q)\}^2$ and $\text{risk}^s(z)=\mathbb E\{\hat\tau^s(z)-\tau^s(z)\}^2$, which equal variances because the HT estimators are unbiased.

> [!definition] Combined risk and bounded outcomes (Yu Ma Liu 2025, Sec. 3.2, Assumption 4)
> $$
> \mathcal L(\psi_d,\psi_s)=\psi_d\{\text{risk}^d(q_1)+\text{risk}^d(q_2)\}+\psi_s\{\text{risk}^s(1)+\text{risk}^s(0)\},\qquad\psi_d,\psi_s\ge0,\ \psi_d+\psi_s=1,
> $$
> an A-optimality-type criterion for $(\hat\tau^d(q_1),\hat\tau^d(q_2),\hat\tau^s(1),\hat\tau^s(0))$. Assumption 4 bounds potential outcomes, $|Y_{i,t}(\cdot)|\le B$, defining the set $\mathcal Y$. The minimax design is $\arg\min_{\mathbb T}\min_{r_{q_1},r_{q_2}}\max_{\mathbb Y\in\mathcal Y}\mathcal L(\psi_d,\psi_s)$, a robust-optimization problem in the sense of Zhao (2024).

^yuma2025-objective

Notation: $\mathcal F_{\mathbb T}(t)$ is the decision point governing time $t$; $\mathcal F^p_{\mathbb T}(t)$ the set of decision points governing the window $[t-p,t]$; $J_t=|\mathcal F^p_{\mathbb T}(t)|$; $J^\circ_{t,t'}=|\mathcal F^p_{\mathbb T}(t)\cap\mathcal F^p_{\mathbb T}(t')|$; $\mathcal J_j$ counts times with $J_t=j$ plus pairs $t\ne t'$ with $J^\circ_{t,t'}=j$; $\bar q=1-q$ and $\zeta_j=r_{q_1}^{-j}q_1^{-j}+r_{q_1}^{-j}\bar q_1^{-j}+r_{q_2}^{-j}q_2^{-j}+r_{q_2}^{-j}\bar q_2^{-j}$.

### The coin

> [!theorem] Theorem 1: optimal probability of choosing q1 and q2 (Yu Ma Liu 2025)
> Under Assumptions 1-4, for any design $\mathbb T$:
> 1. if $N\ge(1-\max\{r_{q_1},r_{q_2}\})^{-1}$, the minimax $(r_{q_1},r_{q_2})$ minimises $\sum_{j=1}^{p+1}\mathcal J_j\{(4\psi_d+2\psi_s)(r_{q_1}^{-j}+r_{q_2}^{-j})(1-N^{-1})-8\psi_d+\zeta_jN^{-1}\}$;
> 2. if $N\le(1-\min\{r_{q_1}^{p+1},r_{q_2}^{p+1}\})^{-1}$, it minimises $\sum_{j=1}^{p+1}\mathcal J_j\{2\psi_s(r_{q_1}^{-j}+r_{q_2}^{-j})(1-N^{-1})+\zeta_jN^{-1}\}$.
>
> When $N\to\infty$ or $q_1+q_2=1$, both give $r_{q_1}=r_{q_2}=0.5$.

^yuma2025-thm1

For finite $N$ and $q_1+q_2\ne1$ the optimum is messier, unlike in Bojinov et al., because of the spillover terms. Figure S1 ($q_1=0.8$, $q_2=0.5$; three objectives; $\mathcal J$ ratios 2:1, 3:2:1, 4:3:2:1) shows optima of roughly 0.56-0.62 at $N=1$ falling to 0.5 by $N$ of about $10^3$-$10^4$. The paper uses $r=0.5$ from here on.

### The decision points

> [!theorem] Theorem 2: minimax optimal design (Yu Ma Liu 2025)
> Under Assumptions 1-4 and $r_{q_1}=r_{q_2}=0.5$, the minimax design minimises
> $$
> \Big\{\sum_{l=0}^L(t_{l+1}-t_l)^2+(L-1)p^2+2p(t_L-t_1)\Big\}\gamma_1^*+Lp^2\gamma_2^*+\Big(\sum_{l=2}^L\big[\{(p-t_l+t_{l-1})^+\}^2\big]\Big)\gamma_3^*,
> $$
> with $\gamma_J^*=\psi_d\gamma^d_J+\psi_s\gamma^s_J$ defined in the supplement (S8)-(S10). With $\theta^*=\gamma_2^*/\gamma_1^*$, the objective is $\{\sum_l(t_{l+1}-t_l)^2+(\theta^*L+L-1)p^2+2p(t_L-t_1)\}\gamma_1^*+\sum_{l\ge2}[\{(p-t_l+t_{l-1})^+\}^2]\gamma_3^*$, and
> $$
> \theta^*=\frac{4N\psi_dI(N\ge2)+(2q_1^{-2}+2\bar q_1^{-2}-2q_1^{-1}-2\bar q_1^{-1}+2q_2^{-2}+2\bar q_2^{-2}-2q_2^{-1}-2\bar q_2^{-1})}{(4N-4-4\psi_d)I(N\ge2)+(q_1^{-1}+\bar q_1^{-1}+q_2^{-1}+\bar q_2^{-1})}.
> $$

^yuma2025-thm2

The first term rewards evenly spaced decision points, the second penalises many of them (each new draw breaks carryover windows), and the third penalises intervals shorter than $p$. The general integer problem is solved by an $O(T^2)$ algorithm (Algorithm S1, supplement; not read here).

> [!theorem] Corollary 1: explicit minimax designs (Yu Ma Liu 2025)
> Under Assumptions 1-4 and $r_{q_1}=r_{q_2}=0.5$:
> 1. if $p=0$, the minimax design is $\mathbb T^1=\{1,2,\dots,T\}$;
> 2. if $p>0$, take integers $b^*\in\big[\{-1+\sqrt{1+4(\theta^*+1)p^2}\}/2,\{1+\sqrt{1+4(\theta^*+1)p^2}\}/2\big]$ and $a^*\in\big[\{2p+b^*+(\theta^*+1)p^2/b^*-1\}/2,\{2p+b^*+(\theta^*+1)p^2/b^*+1\}/2\big]$; when $(T-2a^*)/b^*=K-4\ge0$ is an integer, $\mathbb T^*=\{1,a^*+1,a^*+b^*+1,\dots,a^*+(K-4)b^*+1\}$. In particular:
>    - if $\theta^*\le1/p$: $a^*=2p$, $b^*=p$, and when $(T-4p)/p=K-4\ge0$, $\mathbb T_1^*=\{1,2p+1,3p+1,\dots,(K-2)p+1\}$;
>    - if $1/p<\theta^*\le(3p+2)/p^2$: $a^*=2p+1$, $b^*=p+1$, and when $(T-4p-2)/(p+1)=K-4\ge0$, $\mathbb T_2^*=\{1,2p+2,3p+3,\dots,(K-2)(p+1)\}$.

^yuma2025-cor1

$\mathbb T_1^*$ is exactly Bojinov et al.'s single-unit design. $\theta^*>1/p$ arises with high-order carryover or when the direct effect is prioritised, because $\gamma^d_2/\gamma^d_1$ exceeds $\gamma^s_2/\gamma^s_1$ for large $N$.

**Table 1 ($T=16$, $p=2$; decision points).**

| Design | Decision points |
|---|---|
| $\mathbb T_1^*$ | 1, 5, 7, 9, 11, 13 |
| $\mathbb T_2^*$ | 1, 6, 9, 12 |
| $\mathbb T^1$ | 1, 2, ..., 16 |
| $\mathbb T^2$ | 1, 4, 7, 10, 13, 16 |

## Examples

**Computing $\theta^*$ (check against the paper).** With $q_1=0.6$, $q_2=0.4$, $N=20$, $\psi_d=1$: the bracket in the numerator is $2(q^{-2}+\bar q^{-2}-q^{-1}-\bar q^{-1})$ summed over $q_1$ and $q_2$; each contributes $2(2.778+6.25-1.667-2.5)\approx9.72$, so the bracket is about 19.44 and the numerator is $80+19.44=99.44$; the denominator is $72+8.33=80.33$; $\theta^*\approx1.238$, as in Table 2. With $p=1$, $1/p=1<1.238\le5$, so $\mathbb T_2^*$ (blocks of 2) is optimal for the direct-effect objective, and Table 2 confirms it. With $\psi_d=\psi_s=0.5$ the same formula gives 0.722, also as printed; for $\psi_d=0$ it gives about 0.231 where Table 2 prints 0.296, a discrepancy that does not change the chosen design ($\le1/p$ either way).

*Interpretive illustration, not from the paper.* For a weekly flighting test across many users with adstock of about two weeks ($p=2$) and a 16-week budget, the spillover-focused design re-randomizes at weeks 1, 5, 7, 9, 11 and 13 (four-week first and last blocks, two-week blocks between); a direct-lift-focused design with many users re-randomizes at weeks 1, 6, 9 and 12 (five-week first and last blocks, three-week blocks between).

## Connections

- Reduces to the minimax switchback of [[Switchback Experiment Design and Analysis]] when $\theta^*\le1/p$; that note's Theorem 2 is the single-unit case.
- The variance trade-off between few and many re-randomizations mirrors the block-length trade-off in [[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]].
- Used by [[Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing]] and checked in [[Yu Ma Liu 2025 - Simulations and Trading Application]].

## See Also

- [[Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover - Overview]]
- [[Q - How Adstock Breaks Switchback and Sequential Test Assumptions]]
