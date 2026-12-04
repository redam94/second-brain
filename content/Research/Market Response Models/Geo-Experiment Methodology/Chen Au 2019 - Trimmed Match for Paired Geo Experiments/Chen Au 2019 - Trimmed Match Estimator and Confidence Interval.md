---
title: "Chen Au 2019 - Trimmed Match Estimator and Confidence Interval"
tags:
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
  - type/method
  - doc/paper
source: "[[raw/1908.02922 Chen Au 2019 - Trimmed Match for Paired Geo Experiments.md]]"
source_location: "Sec. 5.1-5.2, Eqs. (5.1)-(5.7), pp. 8-10; Appendix A, Lemma 2, Algorithm 1, Theorem 1, pp. 17-18"
date_ingested: 2026-12-03
folder: "Market Response Models/Geo-Experiment Methodology/Chen Au 2019 - Trimmed Match for Paired Geo Experiments"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]]"
  - "[[Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives]]"
used_by:
  - "[[Chen Au 2019 - Trim Rate Selection and Simulation Study]]"
  - "[[Chen Au 2019 - Case Studies and Discussion]]"
aliases:
  - Trimmed Match
  - Trimmed Match estimator
  - trimmed match equation
  - studentized trimmed mean confidence interval for iROAS
---

# Chen Au 2019 - Trimmed Match Estimator and Confidence Interval

> [!summary]
> Trimmed Match estimates the iROAS $\theta^*$ of a randomized paired geo experiment by solving "the trimmed mean of $\epsilon_i(\theta)=Y_i-\theta X_i$ equals zero" for a trim rate $\lambda\in[0,1/2)$. The solution is the ratio $\sum_{i\in\mathcal I}Y_i/\sum_{i\in\mathcal I}X_i$ over the untrimmed pairs, so the estimator drops the pairs that are worst matched in uninfluenced response and estimates $\theta^*$ from the rest. A confidence interval comes from inverting a studentized trimmed-mean statistic with winsorized variance, and an $O(n^2\log n)$ algorithm finds all roots.

## Overview

Proposition 2 says that at the true iROAS the paired residuals $\epsilon_i(\theta^*)$ are independent and symmetric about 0 (see [[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]]). The empirical estimator sets their plain mean to zero and is wrecked by heavy tails. Trimmed Match sets their *trimmed* mean to zero instead, a classical robust location idea carried over to a ratio estimand.

## Main Content

### Point estimation (Sec. 5.1)

Order the residuals at a given $\theta$: $\epsilon_{(1)}(\theta)\le\epsilon_{(2)}(\theta)\le\dots\le\epsilon_{(n)}(\theta)$.

> [!definition] Definition: trimmed mean of the paired residuals (Chen Au 2019, Eq. 5.1)
> For a fixed trim rate $\lambda\in[0,1/2)$,
> $$
> \bar\epsilon_{n\lambda}(\theta)\equiv\frac{1}{n-2m}\sum_{i=m+1}^{n-m}\epsilon_{(i)}(\theta),
> $$
> where $m\equiv\lceil n\lambda\rceil$ is the smallest integer at least $n\lambda$, and $\lambda$ must satisfy $n-2m\ge1$ so that trimming does not remove all pairs.

^def-chen-au-trimmed-mean

By Proposition 2, $\bar\epsilon_{n\lambda}(\theta^*)$ has expected value 0, which suggests solving the **Trimmed Match equation**

$$
\bar\epsilon_{n\lambda}(\theta)=0. \tag{5.2}
$$

If there are several roots, choose the one that minimises the symmetric-deviation statistic of Dhar and Chaudhuri (2012),

$$
D_{n\lambda}(\theta)\equiv\frac{1}{n-2m}\sum_{i=m+1}^{n-m}\big|\epsilon_{(i)}(\theta)+\epsilon_{(n-i+1)}(\theta)\big|. \tag{5.3}
$$

> [!definition] Definition: Trimmed Match estimator (Chen Au 2019, Eqs. 5.4-5.5)
> $$
> \hat\theta^{(trim)}_\lambda=\arg\min_\theta\big\{D_{n\lambda}(\theta):\bar\epsilon_{n\lambda}(\theta)=0\big\}.
> $$
> There is no simple closed form for $\lambda>0$, but
> $$
> \hat\theta^{(trim)}_\lambda=\frac{\sum_{i\in\mathcal I}Y_i}{\sum_{i\in\mathcal I}X_i},
> $$
> where $\mathcal I$ is the set of $n-2m$ untrimmed indices used in $\bar\epsilon_{n\lambda}(\hat\theta^{(trim)}_\lambda)$, which itself depends on $\hat\theta^{(trim)}_\lambda$. With $\lambda=0$ there is no trimming and $\hat\theta^{(trim)}_0=\hat\theta^{(emp)}$.

^def-chen-au-trimmed-match

**Interpretation.** If the two geos of pair $i$ were perfectly matched in uninfluenced response, $\epsilon_i(\theta^*)=0$. The estimator therefore trims the pairs that are poorly matched in terms of $\epsilon_i(\theta^*)$ and estimates $\theta^*$ from the well-matched remainder, hence the name.

Three properties the authors stress:

1. **It targets $\theta^*$ directly**, without estimating incremental response or incremental spend separately.
2. **It trims on the residual, not on raw differences.** A tempting alternative trims $Y$ and $X$ separately and takes the ratio of the two trimmed means, $\big(\sum_{i\in\mathcal I_Y}Y_i/|\mathcal I_Y|\big)/\big(\sum_{i\in\mathcal I_X}X_i/|\mathcal I_X|\big)$, with in general different untrimmed sets. This is not desirable: neither $\{Y_i\}$ nor $\{X_i\}$ is expected to be symmetric even when every pair is perfectly matched in uninfluenced response, so neither trimmed mean need be unbiased for its target.
3. **It echoes the "stronger instrument" argument.** Small and Rosenbaum (2008) showed that a smaller study with a stronger instrument can be more powerful and less sensitive to bias than a larger study with a weaker one, and Baiocchi et al. (2010), studying an effect ratio like Eq. 1.2, found that removing about half of the data to form fewer, better-matched pairs gave shorter intervals. Trimmed Match also identifies and trims poorly matched pairs, but does not need pre-treatment covariates to do so.

### Confidence interval (Sec. 5.2)

Define the studentized trimmed mean statistic (Tukey and McLaughlin 1963)

$$
T_{n\lambda}(\theta)=\frac{\bar\epsilon_{n\lambda}(\theta)}{\hat\sigma_{n\lambda}(\theta)/\sqrt{n-2m-1}}, \tag{5.6}
$$

with the winsorized mean and variance

$$
\bar w_{n\lambda}(\theta)=\frac{m\cdot\epsilon_{(m+1)}(\theta)+\sum_{i=m+1}^{n-m}\epsilon_{(i)}(\theta)+m\cdot\epsilon_{(n-m)}(\theta)}{n},
$$

$$
\hat\sigma^2_{n\lambda}(\theta)=\frac{m\big[\epsilon_{(m+1)}(\theta)\big]^2+\sum_{i=m+1}^{n-m}\big[\epsilon_{(i)}(\theta)\big]^2+m\big[\epsilon_{(n-m)}(\theta)\big]^2-n\big[\bar w_{n\lambda}(\theta)\big]^2}{n-2m}.
$$

> [!definition] Definition: Trimmed Match confidence interval (Chen Au 2019, Eq. 5.7)
> The interval is the minimal interval containing all $\theta\in\mathbb R$ with
> $$
> |T_{n\lambda}(\theta)|\le c,
> $$
> where $c$ satisfies $\mathbb P\big(|T_{n\lambda}(\theta^*)|\le c\big)=1-\alpha$. Under mild conditions $T_{n\lambda}(\theta^*)$ is approximately Student-$t$ with $n-2m-1$ degrees of freedom, so $c$ is its $(1-\alpha/2)$ quantile. Alternatively $c$ can be set by Fisher's randomization approach (Rosenbaum 2002; Ding, Feller and Miratrix 2016), using that $\epsilon_i(\theta^*)$ is symmetric about zero for each $i$.

^def-chen-au-trimmed-match-ci

**Plug-in caveat.** In practice $\lambda$ is replaced by the data-driven $\hat\lambda$ of Section 6. The plug-in interval ignores the uncertainty in $\hat\lambda$ and may undercover in finite samples (Ding, Feller and Miratrix 2016). The numerical studies nonetheless find coverage often close to nominal even for small $n$, consistent with the studentized trimmed mean being among the "less vulnerable confidence and significance procedures" for location (Tukey and McLaughlin 1963).

### Fast computation (Appendix A)

Checking every subset of size $n-2m$ would need $\binom{n}{2m}$ evaluations. Instead, track how the ordering of $\{\epsilon_i(\theta)\}$ changes as $\theta$ moves along the real line. Order the pairs so that $x_1<x_2<\dots<x_n$ (ties are rare and can be broken with small random noise).

> [!theorem] Lemma 2 (Chen Au 2019, Appendix A)
> For any two pairs of geos $i$ and $j$ with $1\le i<j\le n$, let $\theta_{ij}=\dfrac{y_j-y_i}{x_j-x_i}$. Then $\epsilon_i(\theta)<\epsilon_j(\theta)$ if and only if $\theta<\theta_{ij}$.

^thm-chen-au-lemma-2

Sort the $N=n(n-1)/2$ crossing points $\theta_{ij}$. Between consecutive crossing points the ordering, and therefore the untrimmed set $\mathcal I(\theta)=\{i:\epsilon_{(m+1)}(\theta)\le\epsilon_i(\theta)\le\epsilon_{(n-m)}(\theta)\}$, is constant, so on each interval the root of Eq. 5.2 is the ratio $a/b=\sum_{\mathcal I}y_i/\sum_{\mathcal I}x_i$. Crossing $\theta_{i_kj_k}$ swaps $i_k$ and $j_k$, and $\mathcal I$ changes only when exactly one of them is in it. This gives an $O(n^2\log n)$ algorithm.

> [!definition] Algorithm 1: solving the Trimmed Match equation (Chen Au 2019)
> **Input:** $\{(x_i,y_i)\}_{i=1}^n$ and trim rate $\lambda>0$; $m\equiv\lceil n\lambda\rceil$. **Output:** roots of Eq. 5.2.
> 1. Sort the pairs so that $x_1<\dots<x_n$; compute all $\theta_{ij}$ ($i<j$) and order them $\theta_{i_1j_1}<\dots<\theta_{i_Nj_N}$ (ties broken by small random perturbation).
> 2. Initialise the untrimmed set $\mathcal I=\{i:m<i\le n-m\}$, $a=\sum_{i\in\mathcal I}y_i$, $b=\sum_{i\in\mathcal I}x_i$, and empty ordered sets $\Theta_1,\Theta_2$.
> 3. For $k=1,\dots,N$: if $i_k\in\mathcal I$ and $j_k\notin\mathcal I$, set $\mathcal I\leftarrow\mathcal I+\{j_k\}-\{i_k\}$, $a\leftarrow a+y_{j_k}-y_{i_k}$, $b\leftarrow b+x_{j_k}-x_{i_k}$, and append $a/b$ to $\Theta_1$ and $\theta_{i_kj_k}$ to $\Theta_2$; if $j_k\in\mathcal I$ and $i_k\notin\mathcal I$, update symmetrically and append likewise; otherwise continue.
> 4. Append $\infty$ to $\Theta_2$ and output each $\Theta_1[k]$ with $\Theta_2[k]\le\Theta_1[k]\le\Theta_2[k+1]$.

^def-chen-au-algorithm-1

Lemma 2 also reduces the interval condition (5.7) to a quadratic inequality; the details are omitted in the paper and available from the authors.

> [!theorem] Theorem 1: existence of the Trimmed Match estimate (Chen Au 2019, Appendix A.3)
> Suppose $\{(x_i,y_i):1\le i\le n\}$ is ordered so that $x_1\le x_2\le\dots\le x_n$. Then
> 1. $\bar\epsilon_{n\lambda}(\theta)$ is a continuous function of $\theta\in\mathbb R$;
> 2. if $\sum_{i=m+1}^{n-m}x_i\neq0$, then $\bar\epsilon_{n\lambda}(\theta)=0$ has at least one root.
>
> The proof is omitted in the paper. In words: the estimate always exists as long as the trimmed mean of the $x_i$'s is nonzero.

^thm-chen-au-theorem-1

An open-source Python implementation is cited as Chen, Longfils and Best (2020), the `trimmed_match` library on GitHub, and the method has been used for advertiser studies at Google.

## Examples

> [!example] Example: trimming one bad pair
> Five pairs have spend differences $X=(10,10,10,10,10)$ and response differences $Y=(30,32,28,31,120)$. The empirical estimate is $\sum Y/\sum X=241/50=4.82$. With $\lambda=0.2$, $m=\lceil 1\rceil=1$ and three pairs are kept. Near $\theta=3$ the residuals $Y_i-3X_i$ are $(0,2,-2,1,90)$, so the smallest ($-2$, pair 3) and largest ($90$, pair 5) are trimmed and $\mathcal I=\{1,2,4\}$. The root is $\hat\theta^{(trim)}_{0.2}=(30+32+31)/30=3.10$, and at that value the residuals $(-1,1,-3,0,89)$ keep the same untrimmed set, so the root is self-consistent. Pair 5, whose uninfluenced responses were badly mismatched, no longer drives the estimate. (Illustrative numbers, not from the paper.)

## Connections

- Robust location estimation (trimmed mean, Jaeckel's adaptive trimming) imported into a ratio estimand; compare the randomization-based intervals in [[Studentized Randomization Tests]].
- Unlike [[Time-Based Regression Estimator for Geo Experiments]], no time-series model and no stability assumption is needed: the design (pairing plus randomization) carries the inference.
- Pair trimming resembles discarding units outside common support in matching ([[Common Support and Overlap]]), but trims on post-treatment residuals at the candidate $\theta$, not on covariates.

## See Also

- [[Chen Au 2019 - Trim Rate Selection and Simulation Study]] — choosing $\lambda$ and how the estimator performs.
- [[Chen Au 2019 - Case Studies and Discussion]] — the estimator on three real experiments.
- [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]] — the paper on one page.
