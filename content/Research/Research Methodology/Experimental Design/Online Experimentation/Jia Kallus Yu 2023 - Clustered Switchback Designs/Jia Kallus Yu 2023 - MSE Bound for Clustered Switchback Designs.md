---
title: "Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/theorem
  - doc/paper
source: "[[raw/2312.15574 Jia Kallus Yu 2023 - Clustered Switchback Designs.md]]"
source_location: "Sec. 3: Theorem 1 (Eq. 10), Eq. (11), Remark 4 (Eqs. 12-13), Corollary 1, Propositions 2-3, Remark 5, pp. 11-13; Remark 6 (Eqs. 15-16), Remark 7, pp. 14-15; Appendix A (Lemmas 2-3, proof of Prop. 2) and Appendix B (Lemmas 4-6, Remark 10), pp. 31-35"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Jia Kallus Yu 2023 - Clustered Switchback Designs"
doc_type: paper
status: ingested
depends_on:
  - "[[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator]]"
used_by:
  - "[[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]]"
aliases:
  - clustered switchback MSE bound
  - Jia Kallus Yu Theorem 1
---

# Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs

> [!summary]
> Theorem 1 bounds the MSE of the radius-$r$ truncated HT estimator under a Bernoulli clustered switchback design by a squared-bias term $4e^{-2r/t_{\text{mix}}}$ plus a variance term $8(1+\sigma^2)\frac{r+\ell}{T}\cdot\frac{1}{N^2}\sum_{i\not\perp\!\!\!\perp i'}(p^{\min}_ip^{\min}_{i'})^{-1/2}$. Choosing $r=\ell\approx\frac{t_{\text{mix}}}{2}\log(\cdot)$ to balance the two gives Corollary 1: MSE $=\tilde O\big(\frac{t_{\text{mix}}}{T}\cdot\frac{|\{(i,i'):i\not\perp\!\!\!\perp i'\}|}{2^{-2d^{\max}_\Pi}N^2}\big)$, the product of the rate of a pure switchback and the rate of pure graph cluster randomization.

## Overview

The bound separates what time buys from what space buys. The time factor $(r+\ell)/T\approx t_{\text{mix}}/T$ counts roughly how many effectively independent time blocks there are. The space factor counts the pairs of units whose estimates are correlated because their neighbourhoods share a cluster, inflated by the inverse exposure probabilities, which shrink exponentially in the number of clusters a neighbourhood touches.

## Main Content

> [!theorem] Theorem 1: MSE upper bound (Jia Kallus Yu 2023, Eq. 10)
> Fix a clustering $\Pi$ of $U$, $r\ge t_{\text{mix}}$ and $\ell\ge0$, and let $p^{\min}_i=\min_{t,a}p^r_{ita}$. Under Assumptions 1-4 and the Bernoulli clustered switchback design induced by $\Pi,\ell$,
> $$
> \mathrm{MSE}\big(\hat\Delta^r\big)\le4e^{-2r/t_{\text{mix}}}+8(1+\sigma^2)\Big(\frac{r+\ell}{T}\Big)\Bigg(\frac{1}{N^2}\sum_{(i,i'):\,i\not\perp\!\!\!\perp i'}\frac{1}{\sqrt{p^{\min}_ip^{\min}_{i'}}}\Bigg).
> $$
> The first term bounds the squared bias (Proposition 2), the second the variance (Proposition 3).

^thm-jky-theorem-1

The minimum exposure probabilities depend exponentially on the cluster degree:

$$
p^{\min}_i=2^{-d_\Pi(i)\,(1+\lceil r/\ell\rceil)}, \tag{11}
$$

so each dependent pair contributes about $2^{(d_\Pi(i)+d_\Pi(i'))(1+\lceil r/\ell\rceil)}$. Good clusterings keep cluster degrees small while keeping clusters small enough that few pairs are dependent.

### Bias

> [!theorem] Proposition 2: bias of the truncated HT estimator (Jia Kallus Yu 2023)
> For any $r\ge0$,
> $$
> \big|\mathbb E[\hat\Delta^r]-\Delta\big|\le2e^{-r/t_{\text{mix}}}.
> $$
>
> **Proof sketch (App. A).** Conditioning on $X^r_{ita}$ gives $\mathbb E[\hat Y^r_{ita}]=\mathbb E[Y_{it}\mid X^r_{ita}=1]$. The event $X^r_{ita}=1$ fixes the neighbourhood's treatments to $\mathbf a$ on $[t-r,t]$, so by [[Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE#^thm-jky-lemma-2|Lemma 2]] with $m=r$ the outcome distribution is within total variation $e^{-r/t_{\text{mix}}}$ of its law under $W=a\cdot\mathbf 1$; since $\mu_{it}\in[0,1]$ the per-unit bias is at most $e^{-r/t_{\text{mix}}}$ (Lemma 3). Summing over the two arms and averaging gives $2e^{-r/t_{\text{mix}}}$.

^thm-jky-prop-2

The bias comes only from ignoring treatments more than $r$ rounds back, so one should take $r\gg t_{\text{mix}}$.

### Variance

> [!theorem] Proposition 3: variance of the truncated HT estimator (Jia Kallus Yu 2023)
> Fix $\Pi$, $r\ge t_{\text{mix}}$ and $\ell\ge0$. Under the Bernoulli clustered switchback design,
> $$
> \mathrm{Var}\big(\hat\Delta^r\big)\le8(1+\sigma^2)\Big(\frac{r+\ell}{T}\Big)\Bigg(\frac{1}{N^2}\sum_{(i,i'):\,i\not\perp\!\!\!\perp i'}\frac{1}{\sqrt{p^{\min}_ip^{\min}_{i'}}}\Bigg).
> $$

^thm-jky-prop-3

The proof bounds every pairwise covariance $\mathrm{Cov}(\hat\Delta^r_{it},\hat\Delta^r_{i't'})$ in three regimes:

1. **Far apart in space.** If $i\perp\!\!\!\perp i'$ in the dependence graph the covariance is zero ([[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator#^thm-jky-lemma-1|Lemma 1]]).
2. **Close in time.** For any pair, Cauchy-Schwarz plus $\mathrm{Var}[X^r_{ita}Y_{it}]\le p^r_{ita}(1+\sigma^2)$ gives $\mathrm{Cov}\le4(1+\sigma^2)/\sqrt{p^r_{it}p^r_{i't'}}$ (Lemma 4; $p^r_{it0}=p^r_{it1}$ because both arms have probability one half).
3. **Far apart in time.** If $t+\ell<t'-r$ and the two times lie in different blocks, rapid mixing gives $\mathrm{Cov}\le8e^{-|t'-t|/t_{\text{mix}}}$ (Lemma 7). The route is Lemma 5 (if the conditional law of $U$ given $V$ is within $\delta$ of its marginal, $|\mathrm{Cov}(g(U),h(V))|\le2\delta\lVert h(V)\rVert_1\lVert g(U)\rVert_\infty$) and Lemma 6 ($|\mathrm{Cov}(Y_{it},Y_{i't'}\mid W\in A)|\le e^{-|t-t'|/t_{\text{mix}}}$).

With $r\ge t_{\text{mix}}$ the geometric tail from step 3 is dominated by step 2, so only the "close in time" terms survive: about $(r+\ell)$ neighbouring rounds per round, which is where $(r+\ell)/T$ comes from.

**Remark 10 (why the block structure matters).** The exponential covariance decay needs $t,t'$ more than $2r$ apart *and* in different blocks. If both windows sit in the same block $\mathcal T$, the exposures coincide; taking $Y_{i,\mathcal T}\equiv1$ when the block is treated and $0$ otherwise gives $\mathrm{Cov}(\hat\Delta^r_{it},\hat\Delta^r_{it'})=1/4$, no matter how large $r$ is.

**Remark 5 (scope).** Theorem 1 holds for any fixed cluster randomization with independent assignments across clusters. Designs that break that independence, such as the conflict-graph design, are outside it (see [[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]]).

### Tuning $r$ and $\ell$

> [!theorem] Remark 4 and Corollary 1: balanced radius and block length (Jia Kallus Yu 2023, Eqs. 12-13)
> For $\ell=r$, the bound of Theorem 1 is minimised at
> $$
> r^*=\frac{t_{\text{mix}}}{2}\cdot\log\Bigg(\frac{1}{2(1+\sigma^2)}\Big(\frac{T}{t_{\text{mix}}}\Big)\Big(\frac{2^{-2d^{\max}_\Pi}N^2}{|\{(i,i'):i\not\perp\!\!\!\perp i'\}|}\Big)\Bigg)=\tilde\Theta(t_{\text{mix}}/2),
> $$
> which comes from equating the bias and variance terms and still grows logarithmically in $T$ and $N^2$. Because $p^{\min}_i$ falls exponentially in $\lceil r/\ell\rceil$, $\ell$ should scale as $\Theta(r)$; with $\ell\ge r$ and cluster degrees at most $d^{\max}_\Pi$, $p^{\min}_i\ge2^{-2d^{\max}_\Pi}$. Plugging in $\ell=r=r^*$ (Corollary 1):
> $$
> \mathrm{MSE}\big(\hat\Delta^r\big)\le8(1+\sigma^2)\Big(\frac{t_{\text{mix}}}{T}\Big)\Big(\frac{|\{(i,i'):i\not\perp\!\!\!\perp i'\}|}{2^{-2d^{\max}_\Pi}N^2}\Big)\cdot\log\Bigg(\frac{e}{2(1+\sigma^2)}\Big(\frac{T}{t_{\text{mix}}}\Big)\Big(\frac{2^{-2d^{\max}_\Pi}N^2}{|\{(i,i'):i\not\perp\!\!\!\perp i'\}|}\Big)\Bigg)
> $$
> $$
> =\tilde O\Bigg(\frac{t_{\text{mix}}}{T}\cdot\frac{|\{(i,i'):i\not\perp\!\!\!\perp i'\}|}{2^{-2d^{\max}_\Pi}N^2}\Bigg).
> $$

^thm-jky-corollary-1

**When the block length is imposed (Remark 6).** A platform, regulator or nature may fix $\ell$. For a given $\ell$ the optimal radius solves

$$
r^*=\frac{t_{\text{mix}}}{2}\log\Bigg(\frac{2^{-d^{\max}_\Pi}}{2(1+\sigma^2)}\Big(\frac{T}{r^*+\ell}\Big)\Big(\frac{N^2}{|\{(i,i'):i\not\perp\!\!\!\perp i'\}|}\Big)\Bigg)-\frac{t_{\text{mix}}d^{\max}_\Pi\log 2}{2}\Big\lceil\frac{r^*}{\ell}\Big\rceil, \tag{15}
$$

whose leading term, ignoring the ceiling and logarithms, is $r^*=\tilde\Theta\big(\ell t_{\text{mix}}/(\ell+t_{\text{mix}}d^{\max}_\Pi)\big)$ (Eq. 16). For $N=1$ this is $r^*\approx\min(\ell,t_{\text{mix}})$.

**Relation to Leung (Remark 7).** Proposition 2 resembles Leung's decaying-interference assumption, but Leung's potential outcomes are deterministic and his analysis needs $Y_{it}\perp\!\!\!\perp Y_{i't'}\mid W$ for all pairs. Here outcomes of the same unit are dependent over time given $W$ (only weakly, through mixing), while outcomes of different units are independent given $W$.

## Examples

> [!example] Reading the bound for a pure switchback
> With one cluster containing all $N$ units, every pair is dependent ($|\{i\not\perp\!\!\!\perp i'\}|=N^2$) and $d^{\max}_\Pi=1$, so the space factor is $2^{2}=4$ and Corollary 1 reduces to $O\big(\frac{t_{\text{mix}}}{T}\log\frac{T}{t_{\text{mix}}}\big)$: adding units buys nothing, because they all move together. With singleton clusters and no interference, the dependent pairs are only the $N$ diagonal ones, and the bound becomes $O\big(\frac{t_{\text{mix}}}{TN}\log\frac{TN}{t_{\text{mix}}}\big)$. These are Corollaries 3 and 2 in [[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]].

## Connections

- The minimax switchback design of [[Switchback Experiment Design and Analysis]] gives exact unbiasedness under a hard $m$-carryover window; here the window is soft, so the estimator is biased and the analysis is an MSE bound rather than a minimax variance.
- The variance proof's three regimes (spatial independence, Cauchy-Schwarz nearby, mixing far away) are the standard route for dependent-data HT estimators; the spatial step is the graph-cluster-randomization argument of Ugander et al. summarized in [[Interference and Marketplace Experiments]].
- In MMM language, $t_{\text{mix}}$ plays the role of the adstock half-life ([[Carryover (Adstock) Functional Forms]]): the radius and block length should be a few multiples of it.

## See Also

- [[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]] — the bound evaluated for specific graphs and clusterings.
- [[Jia Kallus Yu 2023 - Hotel Network Simulations]] — whether the predicted trade-offs appear in finite samples.
