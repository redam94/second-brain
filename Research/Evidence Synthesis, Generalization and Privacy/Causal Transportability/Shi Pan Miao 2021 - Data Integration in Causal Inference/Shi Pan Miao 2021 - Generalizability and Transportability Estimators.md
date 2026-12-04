---
title: "Shi Pan Miao 2021 - Generalizability and Transportability Estimators"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/method
  - doc/paper
source: "[[raw/2110.01106 Shi Pan Miao 2021 - Data Integration in Causal Inference.md]]"
source_location: "Sec. 3 intro and Secs. 3.1.1-3.1.3, pp. 6-10, eqs. (3)-(8); Table 1 with footnotes 1-9, p. 36"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Shi Pan Miao 2021 - Data Integration in Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]]"
  - "[[Dahabreh 2020 - Trial Participation Process, Designs and Estimands]]"
  - "[[Dahabreh 2020 - Outcome Model, Inverse Odds Weighting and Doubly Robust Estimators]]"
  - "[[Degtiar 2023 - Outcome Regression Methods]]"
  - "[[Degtiar 2023 - Weighting and Matching Methods]]"
  - "[[Degtiar 2023 - Doubly Robust and Combined Methods]]"
  - "[[Q - The Common Structure of Doubly-Robust Estimators]]"
  - "[[Propensity Score and the Balancing Property]]"
used_by:
  - "[[Shi Pan Miao 2021 - Bias Correction and External Controls]]"
  - "[[Shi Pan Miao 2021 - Data Combination Without Complete Data]]"
aliases:
  - generalizability vs transportability (Shi Pan Miao)
  - Table 1 of Shi Pan Miao 2021
  - covariates on a subsample of the target
---

# Shi Pan Miao 2021 - Generalizability and Transportability Estimators

> [!summary]
> Section 3.1 and Table 1 give outcome-regression (OR), inverse-probability-weighting (IPW) and augmented IPW (AIPW) formulas for extending a randomized trial to a target population. **Generalizability** targets $\tau$, when the trial is a subset of the target. **Transportability** targets $\tau_0$, when trial and target are separate or only partly overlap. Three data scenarios are covered. In S1 covariates are seen on every non-trial unit. In S2 they are seen on a simple random subsample of the non-trial units, either with a known sampling fraction (S2.1) or an unknown one (S2.2). The key identification result: under S2.2, $\tau$ cannot be identified by any of the three methods, but $\tau_0$ always can. AIPW comes from the efficient influence function and is doubly robust: because the trial's treatment probabilities are known, it is consistent if either the participation model $P(S=1\mid X)$ or the outcome model $m_a(X)$ is correct.

## Overview

**Data.** The trial ($S=1$) gives $(Y,A,X)$ for $n_1$ units, and its treatment probabilities $P(A=a\mid X,S=1)$ are known by design, so Assumptions 2-3 hold with $X$ the stratification variables. The non-trial sample ($S=0$, $n_0$ units, $n=n_1+n_0$) gives $X$ only. In S2 a further indicator $D$ marks which $S=0$ units had $X$ recorded, with $D\perp(Y,A,X)\mid S$. That is, the subsample is a simple random sample within $S$.

**Two targets.**

- *Generalizability*: the target is, for example, the trial-eligible population, with participants $S=1$ and eligible non-participants $S=0$ together a random sample of it. The aim is $\mathbb E[Y(a)]$ and $\tau$.
- *Transportability*: the target is, for example, a real-world population, and $S=0$ is a random sample of it from an external source such as an administrative database or a survey. The aim is $\mathbb E[Y(a)\mid S=0]$ and $\tau_0$.

The distinction follows Dahabreh and Hernán, and Degtiar & Rose; it matches the nested and non-nested designs in [[Dahabreh 2020 - Trial Participation Process, Designs and Estimands]].

## Main Content

### Outcome regression (Sec. 3.1.1, scenario S1)

With $m_a(x)=\mathbb E[Y\mid A=a,X=x,S=1]$, Assumptions 1-5 give eq. (3):
$$
\mathbb E[Y(a)]=\mathbb E[m_a(X)],\qquad \mathbb E[Y(a)\mid S=0]=\mathbb E[m_a(X)\mid S=0].
$$
The plug-in estimators of eq. (4) average $\hat m_a$ over all $n$ units, or over the $n_0$ non-trial units, which is the same as weighting by $I(S=0)/\hat P(S=0)$ with $\hat P(S=0)=n_0/n$. The paper notes that this is the g-formula, standardization or imputation under other names.

### Inverse probability weighting (Sec. 3.1.2)

The weight factors as $P(S=1,A=a\mid X)=P(A=a\mid S=1,X)\,P(S=1\mid X)$. The first factor is known in a trial; the second, the participation probability, is estimated from the pooled sample. Eq. (5):
$$
\mathbb E[Y(a)]=\mathbb E\Big[\frac{I(S=1,A=a)}{P(S=1,A=a\mid X)}\,Y\Big],\qquad
\mathbb E[Y(a)\mid S=0]=\mathbb E\Big[\frac{I(S=1,A=a)\,P(S=0\mid X)}{P(S=1,A=a\mid X)\,P(S=0)}\,Y\Big].
$$
Reading the weights:

- Generalizing re-weights each trial unit by the inverse of its participation probability.
- Transporting re-weights by the inverse **odds** of participation, $P(S=0\mid X)/P(S=1\mid X)$, scaled by $1/P(S=0)$.

Both extend the usual trial-only IPW of eq. (7). Estimating the treatment probability even when it is known can improve efficiency (Hahn 1998; Lunceford & Davidian 2004).

### AIPW from the efficient influence function (Sec. 3.1.3)

OR and IPW each rely on one nuisance model of no scientific interest. With high-dimensional $X$, nonparametric estimation is infeasible and working models may be wrong. Any regular asymptotically linear estimator behaves like a sample average of its influence function, and the efficient influence function gives the smallest variance.

> [!theorem] AIPW estimating functions (eq. (8)), with $O=(S\times Y,\,S\times A,\,X,\,S)$
> $$
> U(O;\mathbb E[Y(a)])=\frac{I(S=1,A=a)}{P(S=1,A=a\mid X)}\big(Y-m_a(X)\big)+m_a(X)-\mathbb E[Y(a)],
> $$
> $$
> U_0(O;\mathbb E[Y(a)\mid S=0])=\frac{I(S=1,A=a)\,P(S=0\mid X)}{P(S=1,A=a\mid X)\,P(S=0)}\big(Y-m_a(X)\big)+\frac{I(S=0)}{P(S=0)}\,m_a(X)-\mathbb E[Y(a)\mid S=0].
> $$
> The estimator solves $n^{-1}\sum_i\hat U=0$. Since $P(A=a\mid S=1,X)$ is correct in a trial, the product weight is correct exactly when $P(S=1\mid X)$ is. So AIPW is consistent if **either** $P(S=1\mid X)$ **or** $m_a(X)$ is correctly specified. Setting $m_a\equiv0$ gives IPW; setting the first term's weight to zero gives OR.

^thm-aipw-transport-shi

### Table 1: what is identified in each scenario

| Scenario | Generalizability $\mathbb E[Y(a)]$ | Transportability $\mathbb E[Y(a)\mid S=0]$ |
|---|---|---|
| S1: $X$ on all $S=0$ | OR, IPW, AIPW as in eqs. (3), (5), (8) | OR, IPW, AIPW as in eqs. (3), (5), (8) |
| S2.1: $X$ on a subsample, $P(D=1\mid S=0)$ known | identified: OR is $\mathbb E\{I(D=1)m_a(X)/P(D=1\mid S)\}$ with $P(D=1\mid S)=I(S=1)+I(S=0)P(D=1\mid S=0)$; AIPW adds the same term | identified: OR is $\mathbb E\{m_a(X)\mid S=0,D=1\}$; AIPW's second term is $I(S=0,D=1)m_a(X)/P(S=0,D=1)$ |
| S2.2: $X$ on a subsample, fraction unknown | **not identifiable** by OR, IPW or AIPW | identified: OR as in S2.1; IPW uses $P(S=1\mid X,D=1)$, which is identifiable |

Footnotes worth keeping:

- (2) the transport weights average to $P(S=0)$, which gives a normalized (ratio) version of the IPW estimator.
- (4) $\mathbb E\{m_a(X)\mid S=0\}=\mathbb E\{m_a(X)\mid S=0,D=1\}$ because $D\perp X\mid S$.
- (5) under S2.1 the participation probability is recovered through the odds identity
$$
\frac{P(S=1\mid X)}{P(S=0\mid X)}=\frac{P(S=1\mid X,D=1)}{P(S=0\mid X,D=1)}\,P(D=1\mid S=0).
$$
- (7)-(8) when $P(D=1\mid S=0)$ is unknown, neither $P(D=1\mid S)$ nor $P(S=1\mid X)$ is identifiable, which is why $\tau$ is lost.
- (9) transport IPW can be rewritten entirely with $P(S=1\mid X,D=1)$ and $P(S=0,D=1)$, which are identifiable.

The intuition: for $\tau$ the trial and non-trial units must be weighted by their population shares, which needs the unknown sampling fraction. For $\tau_0$ only the covariate distribution of the external population matters, and a random subsample reveals it whatever its size.

## Examples

> [!example] Example: survey-based covariates for a new market
> (Illustration, not from the paper.) A brand has a geo experiment in its home market and wants the effect in a new country, using a consumer survey of 2,000 people there to describe demographics and category usage. The survey's share of the new country's population is not needed for the transported effect $\tau_0$, which is case S2.2, transportability column. The survey must be a random sample of the new country, or be weighted to be one, and the covariates must contain the effect modifiers. If the goal were a combined "home plus new country" effect, Table 1 says the survey's sampling fraction would have to be known.

## Connections

- The same OR, inverse-odds and doubly robust estimators, with asymptotics: [[Dahabreh 2020 - Outcome Model, Inverse Odds Weighting and Doubly Robust Estimators]].
- Method families in the broader review: [[Degtiar 2023 - Outcome Regression Methods]], [[Degtiar 2023 - Weighting and Matching Methods]], [[Degtiar 2023 - Doubly Robust and Combined Methods]].
- The general shape of AIPW (outcome model plus weighted residual): [[Q - The Common Structure of Doubly-Robust Estimators]]; the cross-fitted ML version: [[DML Estimators for ATE and the Interactive Model]].
- Weighting by a density ratio under covariate shift in prediction: [[Conformal Prediction Under Covariate Shift]].

## See Also

- [[Shi Pan Miao 2021 - Bias Correction and External Controls]] — other estimators listed in Sec. 3.1.4.
- [[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]]
