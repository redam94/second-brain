---
title: "Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/theorem
  - doc/paper
source: "[[raw/1603.09326 Athey Chetty Imbens Kang 2016 - Surrogate Index.md]]"
source_location: "Sec. 5.1 (Theorem 4, Remarks 10-12), pp. 23-25; Sec. 5.2 (Lemmas 1-2, Remark 13), pp. 25-27; proofs of Theorem 4 and Lemma 2, pp. 67-68 and 73-74; App. C bias-bounds illustration (Tables 9-10), pp. 74-75"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Athey Chetty Imbens Kang 2016 - Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]]"
  - "[[Unidentified Parameters - Partial Identification and Bayesian Updating]]"
used_by: []
aliases:
  - surrogacy bias formula
  - comparability bias formula
  - surrogate index bounds
---

# Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail

> [!summary]
> With only Unconfoundedness, every surrogate-based estimator converges to the average effect of treatment on the surrogate index, $\underline\tau=\mathbb E[\mu(S(1),X,\mathrm O)-\mu(S(0),X,\mathrm O)\mid P=\mathrm E]$, which is still a causal effect on a principled aggregate of the short-term outcomes. The gap to the long-term effect splits into a surrogacy bias (the direct effect of treatment given surrogates, weighted by $\rho(S,X)(1-\rho(S,X))$) and a comparability bias (the difference in outcome regressions between samples, weighted by $\rho(S,X)-\rho(X)$) (Theorem 4). For unbounded outcomes no value of $\tau$ can be ruled out; for binary outcomes, or with an assumed cap $c$ on the violation, the paper gives sharp bounds (Lemmas 1-2).

## Overview

Sensitivity analysis is well developed for unconfoundedness ([[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]]; Rosenbaum and Rubin 1983; Imbens 2003; Manski 1990) but, the paper notes, surrogacy had been criticised without formal bias formulas or bounds, and comparability had not been explored. This section keeps Random Sampling and Unconfoundedness and lets the other two fail. In the theorem, $\mu(S,1,X,\mathrm E)$ means $\mu(s,w,x,p)$ evaluated at $w=1$, $p=\mathrm E$.

## Main Content

### What the estimators converge to

> [!theorem] Theorem 4: limits and biases (Athey Chetty Imbens Kang 2016)
> Let $\underline\tau$ be the common probability limit of the surrogate estimators.
> (i) Under Assumption 2 only,
> $$
> \underline\tau=\tau^{\mathrm O}=\tau^{\mathrm E}=\tau^{\mathrm{E,O}}=\mathbb E\big[\mu(S_i(1),X_i,\mathrm O)-\mu(S_i(0),X_i,\mathrm O)\mid P_i=\mathrm E\big].
> $$
> (ii) Under Assumptions 2 and 4 but not 3, the **surrogacy bias** is
> $$
> \tau-\underline\tau=\mathbb E\left[\big\{\mu(S,1,X,\mathrm E)-\mu(S,0,X,\mathrm E)\big\}\frac{\rho(S,X)(1-\rho(S,X))}{\rho(X)(1-\rho(X))}\;\middle|\;P=\mathrm E\right].
> $$
> (iii) Under Assumptions 2 and 3 but not 4, the **comparability bias** is
> $$
> \tau-\underline\tau=\mathbb E\left[\big\{\mu(S,X,\mathrm E)-\mu(S,X,\mathrm O)\big\}\frac{\rho(S,X)-\rho(X)}{\rho(X)(1-\rho(X))}\;\middle|\;P=\mathrm E\right].
> $$
> (iv) Under Assumption 2 only, the total bias is the sum of the two expressions in (ii) and (iii).

^thm-acik-theorem-4

The proof (pp. 67-68) is an add-and-subtract decomposition.

- **Remark 10.** Even without Surrogacy or Comparability, $\underline\tau$ is a valid average causal effect: the effect on the surrogate index, a data-driven aggregate of short-term outcomes. It has the same interpretation across the estimators.
- **Remark 11 (surrogacy bias).** It is the product of two factors and is small when either is small: (a) the treatment explains little of $Y$ once the surrogates are known, $\mu(s,1,x,\mathrm E)\approx\mu(s,0,x,\mathrm E)$; or (b) the surrogates explain most of the variation in treatment, so $\rho(S,X)$ is near 0 or 1 and $\mathbb E[\rho(S,X)(1-\rho(S,X))]$ is near zero.
- **Remark 12 (comparability bias).** It is the difference in outcome regressions between samples times the deviation $\rho(S,X)-\rho(X)$; if treatment barely moves the surrogates, comparability violations cause little bias.

There is a tension between the two remarks: strong treatment effects on the surrogates shrink the surrogacy bias but magnify the comparability bias.

### Bounds (Sec. 5.2)

Bounds are generally uninformative but become informative for bounded outcomes or for an assumed range of violations.

> [!theorem] Lemma 1: bounds without Surrogacy (Athey Chetty Imbens Kang 2016)
> Under Assumptions 2 and 4, without Assumption 3:
> (i) For a real-valued outcome, no value of $\tau$ can be ruled out.
> (ii) For a binary outcome, $\tau$ lies in
> $$
> \left[\underline\tau+\mathbb E\left[\Delta^{\mathrm L}_S(S,X)\frac{\rho(S,X)(1-\rho(S,X))}{\rho(X)(1-\rho(X))}\middle|P=\mathrm E\right],\;\underline\tau+\mathbb E\left[\Delta^{\mathrm U}_S(S,X)\frac{\rho(S,X)(1-\rho(S,X))}{\rho(X)(1-\rho(X))}\middle|P=\mathrm E\right]\right],
> $$
> with $\Delta^{\mathrm L}_S(s,x)=-\min\!\big(\tfrac{1-\mu(s,x,\mathrm O)}{\rho(s,x)},\tfrac{\mu(s,x,\mathrm O)}{1-\rho(s,x)}\big)$ and $\Delta^{\mathrm U}_S(s,x)=\min\!\big(\tfrac{\mu(s,x,\mathrm O)}{\rho(s,x)},\tfrac{1-\mu(s,x,\mathrm O)}{1-\rho(s,x)}\big)$. The bounds are sharp.
> (iii) If the direct effect satisfies $|\mu(S,1,X,\mathrm E)-\mu(S,0,X,\mathrm E)|\le c$, then $\tau\in\underline\tau\pm c\,\mathbb E\big[\rho(S,X)(1-\rho(S,X))/(\rho(X)(1-\rho(X)))\mid P=\mathrm E\big]$, sharp.

^thm-acik-lemma-1

**Remark 13.** Sharpness follows because the data only pin down the mixture $\rho\,\mu(S,1,X,\mathrm E)+(1-\rho)\,\mu(S,0,X,\mathrm E)=\mu(S,X,\mathrm O)$; any split of the two arm-specific regressions consistent with it and with $[0,1]$ is possible.

> [!theorem] Lemma 2: bounds without Comparability (Athey Chetty Imbens Kang 2016)
> Under Assumptions 2 and 3, without Assumption 4:
> (i) For a real-valued outcome, no value of $\tau$ can be ruled out.
> (ii) For a binary outcome, $\tau$ lies in
> $$
> \left[\underline\tau+\mathbb E\left[\big\{\mathbf 1_{\rho(S,X)<\rho(X)}-\mu(S,X,\mathrm O)\big\}\frac{\rho(S,X)-\rho(X)}{\rho(X)(1-\rho(X))}\middle|P=\mathrm E\right],\;\underline\tau+\mathbb E\left[\big\{\mathbf 1_{\rho(S,X)>\rho(X)}-\mu(S,X,\mathrm O)\big\}\frac{\rho(S,X)-\rho(X)}{\rho(X)(1-\rho(X))}\middle|P=\mathrm E\right]\right],
> $$
> of width $2\,\mathbb E\big[\mathbf 1_{\rho(S,X)>\rho(X)}(\rho(S,X)-\rho(X))/(\rho(X)(1-\rho(X)))\mid P=\mathrm E\big]$, sharp. The upper bound imputes $\mu(s,x,\mathrm E)=1$ where $\rho(s,x)>\rho(x)$ and 0 elsewhere.
> (iii) If $|\mu(S,X,\mathrm E)-\mu(S,X,\mathrm O)|\le c$, then $\tau\in\underline\tau\pm c\,\mathbb E\big[|\rho(S,X)-\rho(X)|/(\rho(X)(1-\rho(X)))\mid P=\mathrm E\big]$, sharp, attained at $\mu(s,x,\mathrm E)=\mu(s,x,\mathrm O)\pm c$.

^thm-acik-lemma-2

Inference on partially identified bounds follows Imbens and Manski (2004) and Molinari (2020); see [[Unidentified Parameters - Partial Identification and Bayesian Updating]].

### The bounds in GAIN (App. C, Tables 9-10)

Influence-function estimator, binary employment outcome, surrogates are the first $t$ quarters; experimental benchmark 0.064.

| $t$ | No Surrogacy: lower | upper | No Comparability: lower | upper |
|---|---|---|---|---|
| 1 | -0.791 | 0.369 | -0.031 | 0.029 |
| 3 | -0.417 | 0.163 | -0.077 | 0.143 |
| 6 | -0.186 | 0.124 | -0.076 | 0.194 |
| 12 | -0.058 | 0.102 | -0.078 | 0.212 |
| 24 | 0.001 | 0.081 | -0.089 | 0.231 |
| 36 | 0.026 | 0.076 | -0.104 | 0.236 |

- Without Surrogacy the bounds shrink as more quarters enter the index, and from about $t=24$ the sign is identified.
- Without Comparability the bounds widen with $t$, as Lemma 2 predicts when treatment strongly moves the surrogates. The paper attributes part of the comparability problem to Riverside having been chosen for its distinct "jobs first" programme, unlike the "human capital" programmes elsewhere.
- At six quarters neither set of bounds is informative on its own; the paper calls for further work on cases where comparability bias is small, and suggests a user-chosen $c$ (case iii) for earnings.

## Examples

> [!example] Example: reading the surrogacy-bias formula (illustrative, not from the paper)
> **Setup.** An ad test with $\rho(X)=1/2$. Suppose the direct effect of exposure on 90-day purchase given week-one behaviour is at most $c=0.01$.
>
> **Weight.** If week-one behaviour barely reveals the arm, $\rho(S,X)\approx 1/2$ and the weight $\rho(1-\rho)/(\rho(X)(1-\rho(X)))\approx 1$, so the bound is $\underline\tau\pm 0.01$.
>
> **Contrast.** If week-one behaviour nearly reveals the arm (say $\rho(S,X)\in\{0.1,0.9\}$), the weight is $0.09/0.25=0.36$ and the bound shrinks to $\underline\tau\pm 0.0036$.
>
> **Interpretation.** Richer surrogates protect against a direct effect, but the same separation of arms enlarges $|\rho(S,X)-\rho(X)|$ and with it the comparability term.

## Connections

- The estimand and the four representations: [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]].
- The causal meaning of the violated assumptions: [[Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data]].
- Sensitivity parameters for omitted confounding: [[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]].
- Partial identification: [[Unidentified Parameters - Partial Identification and Bayesian Updating]].
- [[Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work]] uses held-out outcomes as a related check.

## See Also

- [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] — the direct tests of Surrogacy and Comparability in the same data.
- [[Hung Chen 2026 - Proximal Surrogate Index - Overview]] — identifies the effect when Surrogacy fails through an unobserved confounder, given proxies.
