---
title: "Chen Au 2019 - iROAS Estimand, Interference and Assumptions"
tags:
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
  - type/definition
  - doc/paper
source: "[[raw/1908.02922 Chen Au 2019 - Trimmed Match for Paired Geo Experiments.md]]"
source_location: "Sec. 1, Eqs. (1.1)-(1.3), pp. 1-3; Sec. 3, Lemma 1, Assumptions 0-1, Propositions 1-2, Eqs. (3.1)-(3.3), Table 1, pp. 4-7"
date_ingested: 2026-12-03
folder: "Market Response Models/Geo-Experiment Methodology/Chen Au 2019 - Trimmed Match for Paired Geo Experiments"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]]"
  - "[[Potential Outcomes Framework]]"
used_by:
  - "[[Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives]]"
  - "[[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]]"
  - "[[Chen et al 2023 - Supergeo Model and the Bias of Trimming]]"
aliases:
  - uninfluenced response
  - paired geo experiment iROAS framework
  - Chen Au uninfluenced response assumption
---

# Chen Au 2019 - iROAS Estimand, Interference and Assumptions

> [!summary]
> Chen & Au define the overall iROAS of a geo experiment as the ratio of average incremental response to average incremental ad spend, and show that a geo's "uninfluenced response" $Z_g=R_g-\theta_gS_g$ does not depend on its assignment. Assuming that $Z_g$ is also unaffected by other geos' assignments (Assumption 0, which tolerates budget-driven interference) and that every geo has the same iROAS (Assumption 1), the paired differences $\epsilon_i(\theta^*)=Y_i-\theta^*X_i$ of a randomized matched-pair design are independent and symmetric about zero. That turns iROAS inference into a one-dimensional location problem.

## Overview

A geo experiment measures two causal effects at once: on spend and on response. The quantity advertisers act on is their ratio. The difficulty is that the usual ratio of group differences (Eq. 1.3) is fragile when there are few, very unequal geos, and that ad platforms reallocate a fixed budget across geos, so one geo's spend (and response) depends on which other geos are treated. Section 3 builds a framework in which neither problem has to be modelled away.

## Main Content

### Potential outcomes and the estimand (Sec. 1)

For geo $g\in\mathcal G$ the observed bivariate outcome is $(S_g,R_g)$, ad spend and response. The potential outcomes under control and treatment are $(S_g^{(C)},R_g^{(C)})$ and $(S_g^{(T)},R_g^{(T)})$; only one pair is observed. The two unit-level effects are the incremental spend $S_g^{(T)}-S_g^{(C)}$ and the incremental response $R_g^{(T)}-R_g^{(C)}$.

> [!definition] Definition: Geo-level and overall iROAS (Chen Au 2019, Eqs. 1.1-1.2)
> The unit-level incremental return on ad spend of geo $g$ is
> $$
> \theta_g=\frac{R_g^{(T)}-R_g^{(C)}}{S_g^{(T)}-S_g^{(C)}},
> $$
> and the overall iROAS of the population $\mathcal G$ is the ratio of the average incremental response to the average incremental spend,
> $$
> \theta^*=\frac{\frac{1}{|\mathcal G|}\sum_{g\in\mathcal G}\big(R_g^{(T)}-R_g^{(C)}\big)}{\frac{1}{|\mathcal G|}\sum_{g\in\mathcal G}\big(S_g^{(T)}-S_g^{(C)}\big)}.
> $$
> $\theta^*$ is the parameter of primary interest. This ratio-of-averages definition follows Kerman, Wang and Vaver (2017) and Kalyanam et al. (2018).

^def-chen-au-iroas

With treatment set $\mathcal T$ and control set $\mathcal C$, the empirical estimator replaces each average by a group difference:

$$
\hat\theta^{(emp)}=\frac{\frac{1}{|\mathcal T|}\sum_{g\in\mathcal T}R_g-\frac{1}{|\mathcal C|}\sum_{g\in\mathcal C}R_g}{\frac{1}{|\mathcal T|}\sum_{g\in\mathcal T}S_g-\frac{1}{|\mathcal C|}\sum_{g\in\mathcal C}S_g}. \tag{1.3}
$$

The same construction is used for other effect ratios, such as the incremental cost-effectiveness ratio in health economics.

### Two sources of interference (Sec. 1)

1. **Spillover** (shoppers crossing geo borders). Controlled by using large, geographically clustered geos, and assumed ignorable in the paper. The price is a small number of geos whose spend and response distributions are heavy-tailed, which makes Eq. 1.3 unreliable.
2. **Budget constraints.** Ad delivery is decided by platform auctions and real-time optimisation. Given a budget for the treatment group, a platform can shift spend to one geo at the expense of others, so a geo's outcome depends on other geos' assignments, which violates SUTVA (see [[Interference and Marketplace Experiments]]).

### The uninfluenced response (Sec. 3)

> [!theorem] Lemma 1 (Chen Au 2019)
> $R_g^{(T)}-\theta_gS_g^{(T)}=R_g^{(C)}-\theta_gS_g^{(C)}$ for every geo $g\in\mathcal G$.
>
> **Proof.** Rearrange the definition of $\theta_g$ in Eq. 1.1.

^thm-chen-au-lemma-1

So $Z_g\equiv R_g-\theta_gS_g$ is the same whichever arm geo $g$ is in. It is not observable (because $\theta_g$ is unknown) and is read as the part of the geo's baseline response, for example its seasonal demand, that its own ad spend does not influence. Writing $R_g=Z_g+\theta_gS_g$ shows that interference from a budget constraint enters only through the realised spend $S_g$ and the iROAS $\theta_g$: a linear form for how interference reaches the measurements.

With budget interference, each of the $2^n$ assignments of an $n$-pair design has its own potential outcome vector of length $2n$ (Hudgens and Halloran 2008). The paper replaces SUTVA with a weaker condition.

> [!definition] Assumption 0: invariant uninfluenced response (Chen Au 2019)
> The uninfluenced response $Z_g$ of any geo $g$ is invariant to both its own treatment assignment and the treatment assignment of other geos.

^def-chen-au-assumption-0

Under Assumption 0 the parameters $\theta_g$ are well defined. It holds trivially with no interference (no budget, or actual spend below the budget). It can still hold with a binding budget when:

- the potential spend under control is known to be 0 for every geo (show ads versus no ads), or the potential spend under treatment is known to be 0 (a "go dark" test); or
- the advertiser uses the budget to pre-specify each geo's potential spend under control (but not necessarily under treatment), or under treatment (but not necessarily under control).

These cover many geo designs in practice, and the paper assumes Assumption 0 throughout.

> [!theorem] Proposition 1 (Chen Au 2019)
> In a completely randomized geo experiment, under Assumption 0, the distribution of $R_g-\theta_gS_g$ is the same in the treatment group and the control group.

^thm-chen-au-proposition-1

Proposition 1 would allow inference on the whole vector $\{\theta_g\}$ (for example by modelling $\theta_g$ with geo features). To reduce the problem to one dimension the paper assumes, as Vaver and Koehler (2011) do:

> [!definition] Assumption 1: constant iROAS (Chen Au 2019)
> $\theta_g=\theta^*$ for all geos $g\in\mathcal G$.

^def-chen-au-assumption-1

Assumption 1 cannot be verified rigorously. Section 7.2 shows the estimates stay usable under moderate violations, and the Section 8 tests find the real data compatible with it (see [[Chen Au 2019 - Trim Rate Selection and Simulation Study]] and [[Chen Au 2019 - Case Studies and Discussion]]).

### The randomized paired design (Sec. 3)

Following Vaver and Koehler (2011), $2n$ geos are matched into $n$ pairs before the experiment and one geo per pair is randomly treated. Let $A_i=\pm1$ with probability $\tfrac12$ each, $A_i=1$ meaning the first geo of pair $i$ is treated.

| Notation | Meaning (Table 1) |
|---|---|
| $S_{i_1},R_{i_1}$ / $S_{i_2},R_{i_2}$ | observed spend and response of the 1st / 2nd geo |
| $A_i$ | which geo is treated |
| $X_i=(S_{i_1}-S_{i_2})\cdot A_i$ | treatment-minus-control spend difference (Eq. 3.1) |
| $Y_i=(R_{i_1}-R_{i_2})\cdot A_i$ | treatment-minus-control response difference (Eq. 3.1) |
| $\epsilon_i(\theta)=Y_i-\theta X_i$ | difference in "uninfluenced responses" at $\theta$ (Eq. 3.2) |

> [!theorem] Proposition 2: symmetry of paired residuals (Chen Au 2019)
> With a randomized paired design for geo experiments, under Assumptions 0 and 1, $\{\epsilon_i(\theta^*):i=1,\dots,n\}$ are mutually independent and the distribution of $\epsilon_i(\theta^*)$ is symmetric about 0 for $i=1,\dots,n$.
>
> **Proof.** With $Z_{i_j}=R_{i_j}-\theta^*S_{i_j}$,
> $\epsilon_i(\theta^*)=(R_{i_1}-R_{i_2})A_i-\theta^*(S_{i_1}-S_{i_2})A_i=(Z_{i_1}-Z_{i_2})A_i$.
> Under Assumption 0 the $Z$'s are fixed, invariant to every assignment of the $2n$ geos, so the result follows because the $A_i$ are i.i.d. and each is symmetric about 0.

^thm-chen-au-proposition-2

However complicated the joint distribution of $\{(R_g,S_g)\}$ is, inference on $\theta^*$ becomes a univariate "location" problem on the symmetric $\epsilon_i(\theta^*)$. Setting their average to zero gives

$$
\hat\theta^{(emp)}=\frac{\sum_{i=1}^nY_i}{\sum_{i=1}^nX_i}, \tag{3.3}
$$

which coincides with Eq. 1.3 when $|\mathcal T|=|\mathcal C|$, and inherits its fragility under heavy tails. The symmetry is what lets robust location methods (sign test, signed-rank test, trimmed mean) be brought in.

## Examples

> [!example] Example: what $\epsilon_i(\theta^*)$ measures
> Suppose a pair has uninfluenced responses $Z_{i_1}=100$ and $Z_{i_2}=96$ and the first geo is treated ($A_i=1$). Then $\epsilon_i(\theta^*)=4$ whatever the spends were. Had the coin flipped, it would be $-4$. A perfectly matched pair ($Z_{i_1}=Z_{i_2}$) gives $\epsilon_i(\theta^*)=0$, and a badly matched pair gives a large $|\epsilon_i(\theta^*)|$ of random sign. This is the quantity Trimmed Match trims on. (Illustrative numbers, not from the paper.)

## Connections

- The estimand and empirical estimator are the paired-design counterparts of the GBR and TBR iROAS in [[Geo-Experiment Design and Power Analysis]] and [[Time-Based Regression Estimator for Geo Experiments]].
- The statistic $Y_i-\theta X_i$ is the one Rosenbaum (1996, 2002) used to extend the instrumental-variable argument of Angrist, Imbens and Rubin (1996): the assignment $A_i$ acts as an instrument for spend (see [[Instrumental Variables]]).
- Assumption 0 is a structured relaxation of SUTVA; compare the marketplace-interference designs in [[Interference and Marketplace Experiments]].
- Symmetry about zero under randomization is the basis of the exact tests in [[Fisher Randomization Test and the Sharp Null]].

## See Also

- [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]] — the estimator built on Proposition 2.
- [[Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives]] — sign and signed-rank estimators that use the same symmetry.
