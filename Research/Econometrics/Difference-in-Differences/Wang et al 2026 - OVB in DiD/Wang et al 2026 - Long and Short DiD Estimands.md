---
title: "Wang et al 2026 - Long and Short DiD Estimands"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/causal-sensitivity
  - type/definition
  - doc/paper
source: "[[raw/2609.19386 Wang et al 2026 - OVB in DiD.md]]"
source_location: "Sec. 3.1 and start of Sec. 3.2, Eqs. (1)-(6), Assumption 1, Lemma 1, pp. 11-14"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Wang et al 2026 - OVB in DiD"
doc_type: paper
status: ingested
depends_on:
  - "[[Wang et al 2026 - OVB in DiD - Overview]]"
  - "[[Baker et al 2025 - Covariates and Conditional Parallel Trends]]"
  - "[[Cinelli Hazlett 2020 - Traditional OVB and Sensitivity Contours]]"
used_by:
  - "[[Wang et al 2026 - OVB Formula for the ATT]]"
aliases:
  - long DiD estimand
  - short DiD estimand
  - latent parallel trends
---

# Wang et al 2026 - Long and Short DiD Estimands

> [!summary]
> The setup is the canonical two-period DiD with observed covariates $X$ and an unobserved $U$. Parallel trends is assumed to hold once one conditions on **both** $X$ and $U$, which defines a "long" estimand $\theta$ equal to the ATT. The analyst can only compute the "short" estimand $\theta_s$ that conditions on $X$. Their difference is minus the average failure of $X$-conditional parallel trends among the treated, and equivalently minus the error made when the untreated trend among controls is carried over to the treated. Reweighting by treatment odds (Lemma 1) turns both pieces into averages over the control group, which is what makes the later OVB formula possible.

## Overview

The point of the setup is to separate what can be estimated ($\theta_s$) from what one wants ($\theta$), as in the regression OVB story of [[Cinelli Hazlett 2020 - Traditional OVB and Sensitivity Contours]], but with DiD's identification logic: what matters is not the confounder's link to outcome **levels** but to outcome **changes** among the untreated.

## Main Content

### Setup (Sec. 3.1)

Two periods $t\in\{1,2\}$, treatment $D\in\{0,1\}$ received only in period 2, potential outcomes $Y_t(1),Y_t(0)$ with $Y_t=DY_t(1)+(1-D)Y_t(0)$ (Eq. 1), and $\Delta Y=Y_2-Y_1$. The target is

$$
ATT:=\mathbb E[Y_2(1)\mid D=1]-\mathbb E[Y_2(0)\mid D=1]\quad\text{(Eq. 2)}.
$$

> [!definition] Definition: latent parallel trends (Wang et al 2026, Eq. 3)
> With observed covariates $X$ and unobserved $U$,
> $$
> \mathbb E[\Delta Y(0)\mid D=1,X,U]=\mathbb E[\Delta Y(0)\mid D=0,X,U],
> $$
> together with no anticipation and weak overlap (the standard DiD assumptions, listed in the paper's App. A.4).

^def-wang-latent-pt

> [!definition] Definition: long and short DiD estimands (Wang et al 2026, Eqs. 4-5)
> $$
> \theta:=\mathbb E\big[\mathbb E[\Delta Y\mid D=1,X,U]-\mathbb E[\Delta Y\mid D=0,X,U]\,\big|\,D=1\big],
> $$
> $$
> \theta_s:=\mathbb E\big[\mathbb E[\Delta Y\mid D=1,X]-\mathbb E[\Delta Y\mid D=0,X]\,\big|\,D=1\big].
> $$
> Under Eq. (3), $\theta=ATT$. Assumption 1 (regularity) asks for $\mathbb E[\Delta Y^2]<\infty$ and weak overlap, $\mathbb E\big[P(D=1)^{-1}P(D=0\mid X,U)^{-1}\mid D=1\big]<\infty$.

^def-wang-long-short

Remark 1 notes that the analysis only uses the generic form (4), so it covers other formulations, such as the group-time parameters of Callaway and Sant'Anna (2021) or an unconfoundedness design in which $\Delta Y$ is replaced by $Y$.

### The bias as a failure of parallel trends (Eq. 5)

$$
\theta-\theta_s=-\mathbb E\Big[\mathbb E[\Delta Y(0)\mid X,D=1]-\mathbb E[\Delta Y(0)\mid X,D=0]\,\Big|\,D=1\Big],
$$

the average departure from parallel trends among the treated when one conditions on $X$ alone. Statements about plausible parallel-trends violations are therefore statements about omitted confounding.

### The bias as extrapolation error (Sec. 3.2, Eq. 6)

Write the controls' trend regressions $g_0:=\mathbb E[\Delta Y\mid D=0,X,U]$ and $g_{0s}:=\mathbb E[\Delta Y\mid D=0,X]$. Then $\theta=\mathbb E[\Delta Y-g_0\mid D=1]$ and $\theta_s=\mathbb E[\Delta Y-g_{0s}\mid D=1]$, so

$$
\theta-\theta_s=-(\theta_0-\theta_{0s}),\qquad \theta_0:=\mathbb E[g_0\mid D=1],\quad \theta_{0s}:=\mathbb E[g_{0s}\mid D=1].
$$

The bias is entirely about predicting the treated group's untreated trend from the controls: $\theta_0$ is the right prediction, $\theta_{0s}$ the one available.

### Odds reweighting (Lemma 1)

Define the treatment odds $O:=P(D=1)/P(D=0)$, $O_{XU}:=P(D=1\mid X,U)/P(D=0\mid X,U)$ and $O_X:=P(D=1\mid X)/P(D=0\mid X)$.

> [!theorem] Theorem: Lemma 1, control-group representation (Wang et al 2026, Lemma 1)
> Under Assumption 1,
> $$
> \theta_0=\mathbb E\Big[g_0\,\frac{O_{XU}}{O}\,\Big|\,D=0\Big],\qquad \theta_{0s}=\mathbb E\Big[g_{0s}\,\frac{O_X}{O}\,\Big|\,D=0\Big],
> $$
> and by Bayes' rule $g_{0s}=\mathbb E[g_0\mid D=0,X]$ and $O_X=\mathbb E[O_{XU}\mid D=0,X]$.

^thm-wang-lemma1

Both predictions are odds-weighted averages over control units; the long one uses the "long" odds, the short one their projection on $X$. The difference between them is a covariance among the controls, which is Theorem 1.

## Examples

> [!example] Worked example: two kinds of control market (illustration, not from the paper)
> A brand runs a promotion in 20 markets and holds out 80. An unrecorded trait $U$ (a fast-growing competitor nearby) is present in half of the holdout markets and in 18 of the 20 promoted markets, because the brand promoted where it felt threatened. Among holdouts, sales fell 4% where $U=1$ and rose 2% where $U=0$. Conditioning on $X$ only, the short estimand predicts the promoted markets' untreated trend as the plain holdout average, about $-1\%$; conditioning on $U$ as well reweights the holdouts to the promoted markets' mix and predicts $0.9\times(-4\%)+0.1\times2\%=-3.4\%$. The difference, 2.4 points, is $\theta_0-\theta_{0s}$, and the short DiD understates the promotion's lift by that much.

## Connections

- [[Baker et al 2025 - Covariates and Conditional Parallel Trends]] — the $X$-conditional parallel trends that $\theta_s$ identifies under.
- [[Baker et al 2025 - Regression Adjustment, IPW and Doubly Robust DiD]] — the odds weights $p(X)/(1-p(X))$ of IPW DiD are $O_X$.
- [[Propensity Score and the Balancing Property]] — the odds are a monotone transform of the propensity score.

## See Also

- [[Wang et al 2026 - OVB Formula for the ATT]] — the factorization of $\theta-\theta_s$.
