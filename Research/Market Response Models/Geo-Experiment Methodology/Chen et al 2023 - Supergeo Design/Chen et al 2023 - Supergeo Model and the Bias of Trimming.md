---
title: "Chen et al 2023 - Supergeo Model and the Bias of Trimming"
tags:
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
  - type/theorem
  - doc/paper
source: "[[raw/2301.12044 Chen et al 2023 - Supergeo Design.md]]"
source_location: "Sec. 2 (Model), 2.1-2.2, Eqs. (1)-(6), Assumptions 1-4, pp. 5-10"
date_ingested: 2026-12-03
folder: "Market Response Models/Geo-Experiment Methodology/Chen et al 2023 - Supergeo Design"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen et al 2023 - Supergeo Design - Overview]]"
  - "[[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]]"
used_by:
  - "[[Chen et al 2023 - NP-Hardness and MIP Formulation]]"
  - "[[Chen et al 2023 - Empirical Evaluation on DMA Data]]"
aliases:
  - supergeo pair
  - supergeo model
  - err3 trimming bias
  - bias of trimming under heterogeneous iROAS
---

# Chen et al 2023 - Supergeo Model and the Bias of Trimming

> [!summary]
> Supergeo design pairs **groups** of geos ("supergeos") and randomises treatment within each pair; with supergeos of size one it is the classical matched pairs design. Under a linear response model with an assignment-independent uninfluenced response and a fixed budget, the empirical iROAS estimator is unbiased when all geos share one iROAS, and its variance is $B^{-2}\sum_k(Z_{G_{k,+}}-Z_{G_{k,-}})^2$, which becomes the design loss. When iROAS differs across geos and treatment spend scales with each geo's baseline spend, the estimator's error splits into three terms. The third, $err_3$, has mean approximately zero only when **all** geos are kept; dropping geos, by design-stage or analysis-stage trimming, can bias the estimate when the dropped geos have unusual iROAS.

## Overview

Section 2 sets up the quantities the rest of the paper optimises and argues why supergeos are preferable to trimming. It reuses the iROAS framework of [[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]] (Chen & Au 2022 in the paper's citations), but adds an explicit budget assumption and a model for how iROAS heterogeneity interacts with spend.

## Main Content

### Set-up and estimators

Let $\mathcal G$ be the set of geos with $N:=\lvert\mathcal G\rvert$ (210 for US DMAs). For each $g$, $S_g$ is the controlled variable (ad spend) and $R_g$ the response (returns), with potential outcomes $(R^{(t)}_g,S^{(t)}_g)$ and $(R^{(c)}_g,S^{(c)}_g)$.

> [!definition] Definition: unit-level and global iROAS (Chen et al 2023, Sec. 2)
> $$
> \theta_g:=\frac{R^{(t)}_g-R^{(c)}_g}{S^{(t)}_g-S^{(c)}_g},\qquad
> \theta:=\frac{\sum_gR^{(t)}_g-\sum_gR^{(c)}_g}{\sum_gS^{(t)}_g-\sum_gS^{(c)}_g}.
> $$
> $\theta$, the global causal response rate, is the incremental return on ad spend (iROAS). With response and spend in the same currency, $\theta>1$ means an extra dollar of advertising pays for itself.

^def-supergeo-iroas

With treatment and control groups $\mathcal T,\mathcal C\subseteq\mathcal G$, the **empirical estimator** is

$$
\hat\theta:=\frac{\sum_{g\in\mathcal T}R_g-\sum_{g\in\mathcal C}R_g}{\sum_{g\in\mathcal T}S_g-\sum_{g\in\mathcal C}S_g}.\qquad(1)
$$

The **trimmed match estimator** of Chen & Au instead picks subsets $\mathcal T'\subseteq\mathcal T$ and $\mathcal C'\subseteq\mathcal C$ to obtain the most precise estimate of the same ratio form,

$$
\hat\theta^{\mathrm{trim}}:=\frac{\sum_{g\in\mathcal T'}R_g-\sum_{g\in\mathcal C'}R_g}{\sum_{g\in\mathcal T'}S_g-\sum_{g\in\mathcal C'}S_g}.\qquad(2)
$$

(see [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]] for how the subsets are chosen). The paper calls the design stage the *pretest* phase and the stage when treatment is applied and data are collected the *test* phase.

### Assumptions

> [!definition] Definition: Assumptions 1-2, linear response and fixed budget (Chen et al 2023, Sec. 2)
> **Assumption 1 (linear response model).** For each $g\in\mathcal G$ the uninfluenced response $Z_g$ (the response under zero advertising spend) does not depend on treatment assignment, and $R_g=Z_g+\theta_g\cdot S_g$.
>
> **Assumption 2 (fixed budget).** There is a fixed experimental budget $B$ with $\sum_{g\in\mathcal T}S_g-\sum_{g\in\mathcal C}S_g=B$.
>
> Assumption 2 reflects the budget constraint a researcher faces, and it simplifies the variance of $\hat\theta$.

^def-supergeo-assumptions-1-2

### The supergeo design

> [!definition] Definition: supergeo design (Chen et al 2023, Sec. 2)
> A supergeo design is a set of $K$ **supergeo pairs** $\{(G_{k,+},G_{k,-})\}_{k=1}^K$, where $G_{k,+},G_{k,-}\subset\mathcal G$ are nonempty sets of geos called supergeos. In each pair one supergeo is randomly treated and the other is control: $A_k\in\{\pm1\}$ are i.i.d. random signs independent of the data, with $A_k=1$ (probability $1/2$) meaning $G_{k,+}$ is treated and $A_k=-1$ meaning $G_{k,-}$ is treated. For a supergeo $G$, $S_G:=\sum_{g\in G}S_g$, $R_G:=\sum_{g\in G}R_g$ and $Z_G:=\sum_{g\in G}Z_g$. Restricting every supergeo to size one recovers the standard matched pairs design.

^def-supergeo-design

The paper notes (footnote 5) that summing units into a superunit may not make sense in every setting, for example pairing two patients with three in medical science, and that other aggregation rules could be considered. It currently assumes that matching covariates add up, which fits when the covariate is total sales in a geo and well-matched past sales series are taken to imply similar response to treatment.

### Homogeneous iROAS (Sec. 2.1)

**Assumption 3 (homogeneous $\theta_g$).** For all $g$, $\theta_g=\theta$.

The treatment-minus-control response difference of pair $k$ is $A_k(R_{G_{k,+}}-R_{G_{k,-}})$, and Assumptions 1-2 give

$$
\hat\theta=\theta+\frac1B\sum_kA_k\big(Z_{G_{k,+}}-Z_{G_{k,-}}\big).
$$

> [!theorem] Result: unbiasedness and variance under homogeneous iROAS (Chen et al 2023, Sec. 2.1, Eq. 3)
> Under Assumptions 1-3, since the $A_k$ are i.i.d. zero-mean signs independent of everything else, $\mathbb E[\hat\theta]=\theta$, and with randomness over the $A_k$ only,
> $$
> \operatorname{Var}[\hat\theta]=\frac1{B^2}\sum_k\big(Z_{G_{k,+}}-Z_{G_{k,-}}\big)^2.\qquad(3)
> $$
> The design goal is therefore to choose supergeo pairs minimising $\sum_k(Z_{G_{k,+}}-Z_{G_{k,-}})^2$.

^thm-supergeo-variance-homogeneous

Without a cap on supergeo size the minimum is reached by one pair $(G_+,G_-)$ splitting all geos with minimal $\lvert Z_{G_+}-Z_{G_-}\rvert$. Section 3 adds a size constraint; see [[Chen et al 2023 - NP-Hardness and MIP Formulation]].

### Heterogeneous iROAS (Sec. 2.2)

Dropping Assumption 3, linearity gives

$$
\theta=\frac{\sum_g\theta_g\cdot\big(S^{(t)}_g-S^{(c)}_g\big)}{\sum_g\big(S^{(t)}_g-S^{(c)}_g\big)},
$$

so $\theta$ depends on how spend is changed. A natural choice is to raise treatment spend in proportion to pre-experimental spend.

> [!definition] Definition: Assumption 4, proportional spend (Chen et al 2023, Sec. 2.2)
> Each geo has initial spend $\overline S_g$. A control geo has $S^{(c)}_g=\overline S_g$; a treated geo has $S^{(t)}_g=\overline S_g+\Delta S_g$ with $\Delta S_g=r\cdot\overline S_g$, and the total increase satisfies the fixed budget: $r\cdot\sum_{g\in\mathcal T}\overline S_g=B$.

^def-supergeo-proportional-spend

Then

$$
\theta=\frac{\sum_g\theta_g\cdot\overline S_g}{\sum_g\overline S_g},\qquad(4)
$$

and the empirical estimator is no longer unbiased:

$$
\hat\theta=\theta
+\underbrace{\frac1B\sum_kA_k\big(Z_{G_{k,+}}-Z_{G_{k,-}}\big)}_{err_1}
+\underbrace{\frac1B\Big(\sum_{g\in\mathcal T}(\theta_g-\theta)\overline S_g-\sum_{g\in\mathcal C}(\theta_g-\theta)\overline S_g\Big)}_{err_2}
+\underbrace{\frac1B\sum_{g\in\mathcal T}(\theta_g-\theta)\Delta S_g}_{err_3}.\qquad(5)
$$

(The braces label the three terms; the paper writes them on separate lines and names them $err_1,err_2,err_3$.)

> [!theorem] Result: the three error terms (Chen et al 2023, Sec. 2.2)
> - **$err_1$**, the "training error", is the same as in the homogeneous model and has mean zero because each $A_k$ is uniform on $\{-1,1\}$. It is small when pairs are well matched and can be reduced further by trimming poorly matched pairs.
> - **$err_2$** measures the treatment-control difference in within-group iROAS heterogeneity. Since each geo is treated or control with probability $1/2$, $\mathbb E[err_2]=\sum_g\mathbb E\big[\mathbf 1_{g\in\mathcal T}(\theta_g-\theta)\overline S_g-\mathbf 1_{g\in\mathcal C}(\theta_g-\theta)\overline S_g\big]=0$, for both supergeo and matched pairs designs, and it stays zero whether all pairs are used or some are removed.
> - **$err_3$** measures iROAS heterogeneity inside the treatment group. By Assumption 2, $err_3=\sum_{g\in\mathcal T}(\theta_g-\theta)\Delta S_g=r\sum_{g\in\mathcal T}(\theta_g-\theta)\overline S_g$ (as printed, without the $1/B$), where $r$ is random because it depends on the assignment through the budget.
>   - **All geos included:** Eq. (4) implies $\sum_g(\theta_g-\theta)\overline S_g=0$ (Eq. 6). With all geos in, $\sum_{g\in\mathcal T}\overline S_g\approx0.5\sum_{g\in\mathcal G}\overline S_g$, so $r\approx r_0:=2B/\sum_g\overline S_g$, and $\mathbb E[err_3]\approx r_0\sum_g\mathbb E[\mathbf 1_{g\in\mathcal T}(\theta_g-\theta)\overline S_g]=0$.
>   - **Some geos excluded:** excluded geos have zero probability of treatment, so $\mathbb E[\sum_{g\in\mathcal T}(\theta_g-\theta)\overline S_g]\ne0$ in general. The bias is largest when the excluded geos have extra large or extra small $\theta_g$, since those differ most from the weighted average $\theta$.

^thm-supergeo-three-error-terms

The conclusion: trimming poorly matched pairs reduces variance but can induce substantial bias when the removed geos' $\theta_g$ differ from $\theta$. Supergeo design keeps every geo and so avoids that bias. Section 4 illustrates it ([[Chen et al 2023 - Empirical Evaluation on DMA Data]]).

## Examples

> [!example] Example: why trimming a big geo can bias the answer
> Suppose the largest DMA has unusually low iROAS because the brand is already saturated there, and it is hard to match, so Trimmed Match (or a design that excludes it) drops it. The estimand in Eq. (4) weights each geo's $\theta_g$ by its baseline spend $\overline S_g$, so that DMA carries a large weight in $\theta$. Removing it leaves the treatment group's spend-weighted iROAS above $\theta$, which is exactly the non-zero mean of $err_3$. A supergeo design would instead pair that DMA with a group of smaller DMAs whose combined pretest response matches it.

## Connections

- The estimand and the uninfluenced response come from [[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]]; the trimming procedure being critiqued is [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]], whose own simulations of heterogeneous iROAS are in [[Chen Au 2019 - Trim Rate Selection and Simulation Study]].
- Unbiasedness here is over the random signs $A_k$, the design-based view of [[Randomization Inference - Overview]].
- Matched pairs design in the vault: [[Geo-Experiment Design and Power Analysis]].

## See Also

- [[Chen et al 2023 - Supergeo Design - Overview]] — the paper on one page.
- [[Chen et al 2023 - NP-Hardness and MIP Formulation]] — minimising the loss in Eq. (3).
