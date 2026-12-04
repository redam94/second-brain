---
title: "Chen et al 2023 - NP-Hardness and MIP Formulation"
tags:
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
  - type/method
  - doc/paper
source: "[[raw/2301.12044 Chen et al 2023 - Supergeo Design.md]]"
source_location: "Sec. 3 (Algorithm), 3.1-3.2, Eq. (7), Theorem 5, pp. 11-14; Appendix E (MIP heuristics), pp. 33-34; Appendix F (proof of Theorem 5), pp. 34-36"
date_ingested: 2026-12-03
folder: "Market Response Models/Geo-Experiment Methodology/Chen et al 2023 - Supergeo Design"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen et al 2023 - Supergeo Model and the Bias of Trimming]]"
used_by:
  - "[[Chen et al 2023 - Empirical Evaluation on DMA Data]]"
  - "[[Chen et al 2023 - Supergeo Size, Robustness and Inference]]"
aliases:
  - supergeo MIP
  - supergeo covering formulation
  - supergeo NP-hardness
  - partition heuristic
  - per-geo heuristic
---

# Chen et al 2023 - NP-Hardness and MIP Formulation

> [!summary]
> The supergeo design minimises $\sum_k(Z_{G_{k,+}}-Z_{G_{k,-}})^2$, where $Z$ is in practice the pretest response, subject to each supergeo pair containing between $\ell$ and $u$ geos (the paper uses $\ell=2$, $u=4$). Each candidate pair's best split is fixed by its union, so the problem is a minimum-score exact cover of the geos. Unlike optimal matched pairs, which is solvable in polynomial time, it is (strongly) NP-hard already for groups of three, by reduction from numerical 3-dimensional matching. The authors solve it as a covering mixed-integer program with SCIP: about an hour for 50 geos, and a few hours for all 210 US DMAs with two heuristics that shrink the candidate set.

## Overview

Section 3 turns the variance in [[Chen et al 2023 - Supergeo Model and the Bias of Trimming]] into an optimisation problem, explains why supergeo sizes must be capped, proves hardness and gives the MIP. Appendix E describes the speed-ups and Appendix F the proof.

## Main Content

### The loss and the matching variables

> [!definition] Definition: supergeo design loss (Chen et al 2023, Eq. 7)
> $$
> \operatorname{loss}\big(\{(G_{k,+},G_{k,-})\}_{k=1}^K\big):=\sum_{k=1}^K\big(Z_{G_{k,+}}-Z_{G_{k,-}}\big)^2.\qquad(7)
> $$
> It equals $B^2$ times the variance of the empirical estimator under homogeneous iROAS (Eq. 3) and corresponds to the variance of $err_1$ under heterogeneous iROAS, the term the paper expects to dominate, especially in online advertising where ad spend is on a much smaller scale than revenue.

^def-supergeo-loss

Uninfluenced responses $Z_g$ are usually unobserved. Following Chen et al. (2021), the paper approximates them by the responses in the pretest phase, and keeps writing $Z_g$ for the matching variables.

### Why cap the size of supergeo pairs

Without a cap, the loss is minimised with $K=1$: all geos in two supergeos. That is undesirable because of:

- **Overfitting.** Observed responses need not follow the linear model and only approximate the unobserved $Z_g$, so large supergeos can overfit the pretest data. The authors observe that raising the maximum supergeo size lowers training loss but can hurt test performance (Appendix C.1). The maximum size can be tuned by splitting the pretest data into a subset for building candidate designs and one for validation, in the spirit of cross-validation.
- **Inference.** Fewer pairs make inference harder. Trimmed Match uses a $t$-distribution approximation for its intervals, which needs at least two pairs and improves as pairs increase; Fisher-style exact tests need many possible assignments, not the two that two large supergeos allow (Appendix D).
- **Robustness.** More supergeo pairs mean more possible assignments, which makes the design more robust to adversarial considerations (Appendix C).
- **Computational efficiency.** A larger maximum size means more candidate pairs and often an intractable problem.

The paper therefore requires $\ell\le\lvert G_{k,+}\rvert+\lvert G_{k,-}\rvert\le u$ for all $k$, with tunable $\ell,u$. It usually sets $\ell=2$, so supergeo design generalises matched pairs, and limits pair size to $u=4$ in Section 4, a fixed value (not tuned) that gives good matching quality without particularly large supergeos. A "minimum pairs" constraint, at least $\kappa$ pairs, would also address the first three concerns but not computation; since the size cap plus the Appendix E heuristics already yield enough pairs, the empirical work sets $\kappa=1$.

### NP-hardness (Sec. 3.1)

For a pair, let $G_k:=G_{k,+}\cup G_{k,-}$. To minimise (7), $(G_{k,+},G_{k,-})$ must be an optimal split of $G_k$; there may be several optimal splits, but the minimum distance is determined by $G_k$. So for any $G\subseteq\mathcal G$ define

$$
\operatorname{score}(G):=\min_{\substack{G_+\cup G_-=G\\G_+\cap G_-=\emptyset}}\big(Z_{G_+}-Z_{G_-}\big)^2,
$$

and the problem becomes: partition $\mathcal G$ into disjoint subsets $\{G_k\}_{k=1}^K$ minimising $\sum_k\operatorname{score}(G_k)$.

> [!theorem] Theorem 5: supergeo design is NP-hard (Chen et al 2023, Sec. 3.1)
> Given a set $\mathcal G$ of size $3m$ and values $Z_g\in\mathbb Z^+$, deciding whether $\mathcal G$ can be partitioned into $m$ disjoint sets $G_1,\dots,G_m$ with $\lvert G_i\rvert=3$ and $\operatorname{score}(G_i)=0$ for all $i$ is NP-hard. Optimal matched pairs can be found in polynomial time (a minimum-weight matching, Edmonds 1965), but the generalised problem is NP-hard as soon as group size goes from 2 to 3 ($\ell=u=3$). This decision problem is easier than the loss minimisation of interest.

^thm-supergeo-np-hard

**Proof idea (Appendix F).** Reduce from numerical 3-dimensional matching (Garey & Johnson 1990, SP16): disjoint sets $W,X,Y$ of $m$ elements each with sizes $s(a)\in\mathbb Z^+$ and a bound $B$; can $W\cup X\cup Y$ be split into $m$ triples, one element from each set, each summing to $B$? Set $M:=1+B+\sum_{a\in W\cup X\cup Y}s(a)$ and

$$
Z_w=s(w)+M,\qquad Z_x=s(x)+3M,\qquad Z_y=B-s(y)+4M.
$$

A triple $\{w,x,y\}$ summing to $B$ has $\operatorname{score}=(Z_w+Z_x-Z_y)^2=(s(w)+s(x)+s(y)-B)^2=0$. Conversely, for a zero-score triple $\{a,b,c\}$ with split $a+b$ versus $c$, the $M$-multiples $\{1,3,4\}$ cancel only as $1+3-4$, so otherwise $Z_a+Z_b-Z_c=tM+s$ with non-zero integer $t$ and $\lvert s\rvert<M$, which cannot be zero. So zero-score triples are exactly valid matching triples. The values $Z_g$ are polynomially bounded and numerical 3-dimensional matching is strongly NP-hard, so supergeo design is **strongly** NP-hard.

### Covering MIP (Sec. 3.2)

Using MIP for experimental design is not new (the paper cites Zubizarreta 2012, Doudchenko et al. 2021 and [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview|Abadie & Zhao 2021]]), but the covering formulation is.

> [!definition] Definition: supergeo covering MIP (Chen et al 2023, Sec. 3.2)
> Let $\mathcal F:=\{G\subseteq\mathcal G\mid\ell\le\lvert G\rvert\le u\}$ be the candidate supergeo pairs and $x\in\{0,1\}^{\lvert\mathcal F\rvert}$ indicate which are selected. For each geo $g$, $M^{(g)}\in\{0,1\}^{\lvert\mathcal F\rvert}$ has $M^{(g)}_G=1$ iff $g\in G$, and $M:=[M^{(g_1)}\cdots M^{(g_N)}]\in\{0,1\}^{\lvert\mathcal F\rvert\times N}$. Then
> $$
> \begin{aligned}
> \min_x\ &\sum_{G\subseteq\mathcal G:\ \ell\le\lvert G\rvert\le u}\operatorname{score}(G)\cdot x_G\\
> \text{s.t.}\ &M^\top x=\mathbf 1_N &&\text{(exact cover: every geo in exactly one pair)}\\
> &\mathbf 1_{\lvert\mathcal F\rvert}^\top x\ge\kappa &&\text{(minimum pairs)}\\
> &x\in\{0,1\}^{\lvert\mathcal F\rvert} &&\text{(Boolean selection)}
> \end{aligned}
> $$

^def-supergeo-covering-mip

The authors solve it with the SCIP solver (Bestuzheva et al. 2021) in under an hour for about $N=50$ geos with maximum pair size 4. The straightforward alternative MIP uses $O(N^2)$ variables, $(i,j)$ meaning geo $i$ is in supergeo $j$; the covering formulation has $O(N^u)$ variables but is much easier to solve because the alternative has many intrinsic symmetries between variables (footnote 11).

### Heuristics for $N=210$ (Appendix E)

Solving the covering MIP directly for all 210 US DMAs could take weeks. Two heuristics shrink the candidate set $\mathcal F$, and hence the dimension of $x$:

- **Partition heuristic.** Randomly divide the geos into several partitions (the number is tunable) and keep only candidate pairs whose geos lie in one partition. It is randomised and suits running many instances in parallel, but it never considers pairs spanning partitions.
- **Per-geo heuristic.** Sort geos by pretest response (the stand-in for $Z_g$). For each of the $\beta$ largest geos, among all candidate subsets containing it, keep the fraction $\alpha$ with the smallest score; $\alpha$ and $\beta$ trade statistical performance against computation. It matches the largest geos well, which are the hardest to match and cause the largest errors, and it preserves the one-to-one pairs of small geos that are already well matched, which increases the number of pairs. The drawback is that pairs larger than 2 made only of small geos are never considered.

The heuristics are not mutually exclusive. The authors run several designs in parallel with different hyper-parameters and random seeds and keep the best; this solves the MIP approximately for $N=210$ and $u=4$ within a few hours on one machine.

## Examples

> [!example] Example: the reduction on one triple
> Take $W=\{w\}$, $X=\{x\}$, $Y=\{y\}$ with $s(w)=2$, $s(x)=3$, $s(y)=5$ and $B=10$, so $M=1+10+10=21$. Then $Z_w=23$, $Z_x=66$, $Z_y=10-5+84=89$. The split $\{w,x\}$ versus $\{y\}$ gives $23+66-89=0$, so the triple has score 0, matching $2+3+5=10=B$. Had $s(y)$ been 4, the sum would be 9 and $M=20$, giving $Z_w=22$, $Z_x=63$, $Z_y=86$: the split $\{w,x\}$ versus $\{y\}$ now differs by 1, so the best score is 1 and no zero-score triple exists.

## Connections

- Optimal matched pairs as a minimum-weight matching, and design by optimisation more generally: [[Geo-Experiment Design and Power Analysis]].
- MIP-based design of synthetic control experiments, cited here as prior work: [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]].
- Why fewer, bigger supergeos hurt Trimmed Match's intervals: the studentized interval in [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]].

## See Also

- [[Chen et al 2023 - Supergeo Size, Robustness and Inference]] — Appendix C and D evidence for the size cap.
- [[Chen et al 2023 - Empirical Evaluation on DMA Data]] — what the MIP designs achieve.
