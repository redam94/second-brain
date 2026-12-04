---
title: "Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/definition
  - doc/paper
source: "[[raw/1603.09326 Athey Chetty Imbens Kang 2016 - Surrogate Index.md]]"
source_location: "Sec. 2 (Assumption 1, Eq. 2.1, Tables 1-2), pp. 5-8; Sec. 3.1-3.3 (Assumptions 2-4, Remarks 1-3, Definitions 1-3, Propositions 1-2, Eq. 3.1, Figs. 1.a-1.d), pp. 8-15; proofs of Propositions 1-2, App. C, p. 49"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Athey Chetty Imbens Kang 2016 - Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]]"
  - "[[Potential Outcomes Framework]]"
  - "[[Propensity Score and the Balancing Property]]"
used_by:
  - "[[Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data]]"
  - "[[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]]"
  - "[[Zhang et al 2023 - Surrogate Index at Netflix - Overview]]"
  - "[[Zhang et al 2023 - Auto-Surrogate Index and Training Designs]]"
  - "[[Hung Chen 2026 - Proximal Surrogate Index - Overview]]"
  - "[[Hung Chen 2026 - Confounded Surrogates and the Front-Door View]]"
  - "[[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]]"
aliases:
  - surrogate index
  - surrogate score
  - Prentice surrogacy criterion
  - surrogacy assumption
  - comparability assumption for surrogates
  - sampling score
---

# Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index

> [!summary]
> The surrogate index is the conditional mean of the long-term outcome given the short-term surrogates and pre-treatment covariates, $\mu(s,x,p)=\mathbb E[Y_i\mid S_i=s,X_i=x,P_i=p]$, and the surrogate score is the probability of treatment given the surrogates and covariates in the experiment, $\rho(s,x)$. Three assumptions make the index estimated in the observational sample a valid imputation of the missing long-term outcome in the experiment: Unconfoundedness of treatment, Surrogacy ($W\perp\!\!\!\perp Y\mid S,X$, Prentice 1989) and Comparability ($P\perp\!\!\!\perp Y\mid S,X$). Under Surrogacy and Comparability $\mu(s,w,x,\mathrm E)=\mu(s,x,\mathrm O)$ (Proposition 2). Multiple surrogates make Surrogacy more plausible, as several covariates make unconfoundedness more plausible.

## Overview

This note carries the vocabulary the other surrogate notes in the vault build on: the two-sample data structure, the estimand, the three critical assumptions and the two scalar summaries of the surrogates.

## Main Content

### Two samples, one estimand (Sec. 2)

There is an experimental sample (E) of size $N_{\mathrm E}$ and an observational sample (O) of size $N_{\mathrm O}$, viewed as one sample of size $N=N_{\mathrm E}+N_{\mathrm O}$ with sample indicator $P_i\in\{\mathrm O,\mathrm E\}$. Each unit has a binary treatment $W_i$, a scalar primary (long-term) outcome $Y_i$, a usually vector-valued surrogate $S_i$ and pre-treatment covariates $X_i$. Potential outcomes come in two pairs, $(Y_i(0),Y_i(1))$ and $(S_i(0),S_i(1))$, with $Y_i=Y_i(W_i)$ and $S_i=S_i(W_i)$.

| Units | $P_i$ | $W_i$ | $Y_i$ | $S_i$ | $X_i$ |
|---|---|---|---|---|---|
| $1$ to $N_{\mathrm E}$ | E | observed | missing | observed | observed |
| $N_{\mathrm E}+1$ to $N_{\mathrm E}+N_{\mathrm O}$ | O | missing | observed | observed | observed |

The table is the paper's Table 1. The setup differs from Athey, Chetty and Imbens (2020) and Kallus and Mao (2020), where the treatment is also observed in the observational sample.

> [!definition] Assumption 1: random sampling (Athey Chetty Imbens Kang 2016)
> There is a single random sample of size $N$ from the joint distribution of $(P_i,X_i,S_i,W_i,Y_i)$, and for each unit one observes $(P_i,X_i,S_i,\mathbf 1_{P_i=\mathrm E}W_i,\mathbf 1_{P_i=\mathrm O}Y_i)$.

^def-acik-assumption-1

The estimand is the average treatment effect in the population the experiment was drawn from,

$$
\tau\equiv\mathbb E\big[Y_i(1)-Y_i(0)\mid P_i=\mathrm E\big]. \tag{2.1}
$$

The same issues arise for the effect on the treated or the average over the observational population. The paper notes two practical caveats: the shared variables $S_i,X_i$ must measure the same things in both samples (a coarser measurement in one sample forces stronger assumptions), and the unit of observation must match (individuals versus zip codes).

### Notation (Table 2)

| Object | Definition |
|---|---|
| Outcome regressions | $\mu(s,w,x,p)\equiv\mathbb E[Y_i\mid S_i=s,W_i=w,X_i=x,P_i=p]$; $\mu(s,x,p)\equiv\mathbb E[Y_i\mid S_i=s,X_i=x,P_i=p]$; $\mu(w,x)\equiv\mathbb E[\mu(S_i,X_i,\mathrm O)\mid W_i=w,X_i=x,P_i=\mathrm E]$ |
| Conditional variances | $\sigma^2(s,w,x,p)$, $\sigma^2(s,x,p)$, $\sigma^2(w,x)$, defined the same way with $\mathbb V$ |
| Surrogate score | $\rho(s,x)\equiv\mathrm{pr}(W_i=1\mid S_i=s,X_i=x,P_i=\mathrm E)$ |
| Propensity score | $\rho(x)\equiv\mathrm{pr}(W_i=1\mid X_i=x,P_i=\mathrm E)$; $\rho\equiv\mathrm{pr}(W_i=1\mid P_i=\mathrm E)$ |
| Sampling score | $\varphi(s,x)\equiv\mathrm{pr}(P_i=\mathrm E\mid S_i=s,X_i=x)$; $\varphi(x)$; $\varphi\equiv\mathrm{pr}(P_i=\mathrm E)$ |
| Surrogate densities | $\pi(s\mid w,x)\equiv f_{S\mid W,X,P}(s\mid w,x,\mathrm E)$; $\pi(s\mid x)$ |

### The three critical assumptions (Sec. 3)

> [!definition] Assumption 2: unconfounded treatment assignment (Athey Chetty Imbens Kang 2016)
> (i) $W_i\perp\!\!\!\perp\big(Y_i(0),Y_i(1),S_i(0),S_i(1)\big)\mid X_i,P_i=\mathrm E$; (ii) $0<\rho(x)<1$ for all $x\in\mathbb X$.

^def-acik-unconfoundedness

Complete randomization in the experiment satisfies it by design, but unconfoundedness is all that is needed.

> [!definition] Assumption 3: Surrogacy, the Prentice criterion (Athey Chetty Imbens Kang 2016)
> (i) $W_i\perp\!\!\!\perp Y_i\mid S_i,X_i,P_i=\mathrm E$; (ii) $0<\rho(s,x)<1$ for all $s\in\mathbb S$, $x\in\mathbb X$, and $0<\mathrm{pr}(P_i=\mathrm E)<1$.
>
> Prentice (1989) defines a surrogate as a post-treatment variable that, once conditioned on, makes the outcome and the treatment independent.

^def-acik-surrogacy

- **Remark 1.** If $(Y_i,S_i,W_i,X_i)$ were observed for everyone, Surrogacy would be testable. With $(S,W,X)$ in one sample and $(Y,S,X)$ in the other it has no testable implications.
- **Remark 2.** Surrogacy is stated on realised values, Unconfoundedness on potential outcomes, to match the surrogacy literature (Prentice; Day and Duffy).
- Surrogacy is often disputed: the surrogate may not carry the full effect (Freedman, Graubard and Schatzkin 1992). Class size may raise earnings through non-cognitive skills that test scores miss.

> [!definition] Definition 3 and Assumption 4: sampling score and Comparability (Athey Chetty Imbens Kang 2016)
> The **sampling score** is $\varphi(s,x)\equiv\mathrm{pr}(P_i=\mathrm E\mid S_i=s,X_i=x)$. **Comparability of samples:** (i) $P_i\perp\!\!\!\perp Y_i\mid S_i,X_i$; (ii) $\varphi(s,x)<1$ for all $s\in\mathbb S$ and $x\in\mathbb X$.
>
> The outcome distribution given surrogates and covariates is the same in both samples, and the support of $(S,X)$ in the experiment lies inside that of the observational sample.

^def-acik-comparability

Comparability is as strong as the other two but "rarely discussed explicitly"; the earlier surrogacy literature had one sample, so the assumption was implicit in how a known surrogate-outcome relation was used. Related transfer assumptions appear in Hotz, Imbens and Mortimer (2005) and in the transportability literature ([[Pearl 2014 - Motivating Examples and Transport Formulas]]). It becomes harder to defend the more the two samples differ in covariates and surrogates.

### The surrogate index and the surrogate score

> [!definition] Definition 1: the surrogate index (Athey Chetty Imbens Kang 2016)
> The surrogate index is the conditional expectation of the primary outcome given the surrogates and the pre-treatment variables, conditional on the sample:
> $$
> \mu(s,x,p)\equiv\mathbb E\big[Y_i\mid S_i=s,X_i=x,P_i=p\big].
> $$
> In the observational sample, $\mu(s,x,\mathrm O)$ is identified because $(Y_i,S_i,X_i)$ is observed there (Remark 3).

^def-acik-surrogate-index

> [!definition] Definition 2: the surrogate score (Athey Chetty Imbens Kang 2016)
> The surrogate score is the probability of having received the treatment given the surrogates and covariates in the experimental sample:
> $$
> \rho(s,x)\equiv\mathrm{pr}\big(W_i=1\mid S_i=s,X_i=x,P_i=\mathrm E\big).
> $$

^def-acik-surrogate-score

> [!theorem] Proposition 1: the surrogate score is a balancing score for surrogacy (Athey Chetty Imbens Kang 2016)
> If Surrogacy (Assumption 3) holds, then
> $$
> W_i\perp\!\!\!\perp Y_i\mid\rho(S_i,X_i),\;P_i=\mathrm E.
> $$
>
> **Proof (App. C, p. 49).** $\mathrm{pr}(W_i=1\mid Y_i=y,\rho(S_i,X_i)=r,P_i=\mathrm E)$ is, by iterated expectations, the mean of $\mathbb E[W_i\mid Y_i,S_i,X_i,P_i=\mathrm E]$, which Surrogacy reduces to $\mathbb E[W_i\mid S_i,X_i,P_i=\mathrm E]=\rho(S_i,X_i)=r$.

^thm-acik-prop-1

The role parallels that of the propensity score under unconfoundedness ([[Propensity Score and the Balancing Property]]): one scalar summary of a high-dimensional surrogate vector is enough.

Write the outcome regression that also conditions on treatment as $\mu(s,w,x,p)\equiv\mathbb E[Y_i\mid S_i=s,X_i=x,W_i=w,P_i=p]$ (Eq. 3.1).

> [!theorem] Proposition 2: the surrogate index imputes the missing outcome (Athey Chetty Imbens Kang 2016)
> (i) Under Surrogacy, $\mu(s,w,x,\mathrm E)=\mu(s,x,\mathrm E)$ for all $s,x,w$.
> (ii) Under Comparability, $\mu(s,x,\mathrm E)=\mu(s,x,\mathrm O)$ for all $s,x$.
> (iii) Under both, $\mu(s,w,x,\mathrm E)=\mu(s,x,\mathrm O)$ for all $s,x,w$.
>
> Parts (i) and (ii) follow from the definitions and the respective assumption; (iii) combines them. So the missing $Y_i$ in the experimental sample can be imputed as $\mu(S_i,X_i,\mathrm O)$, estimated from the observational sample.

^thm-acik-prop-2

### Why several surrogates (Sec. 3.2.3, Figs. 1.a-1.d)

Having many short-term variables can make Surrogacy more plausible, much as many pre-treatment variables make unconfoundedness more plausible. The paper's four cases:

| Figure | Causal story | Lesson |
|---|---|---|
| 1.a | education raises maths, language and social skills, each of which raises wages | any one skill as the surrogate is biased (it ignores the other paths); the three together satisfy Surrogacy |
| 1.b | an unobserved "skills" variable is the true surrogate; written and oral exams are noisy measures of it | the pair may still fail Surrogacy (skills affect earnings beyond the exams) but has less bias than either exam |
| 1.c | an informative ad raises interest in an item, which raises engagement with the website, which drives purchase; one observes clicks on the ad and time on site | neither observed variable is valid alone; together they remove more of the bias |
| 1.d | a clickbait ad causes clicks directly without raising interest | "click on ad" fitted on informative ads predicts purchases that the clickbait ad never produces; adding time on site reduces the bias; the same logic covers "teaching to the test" |

## Examples

> [!example] Example: the linear surrogate index (Sec. 1 and Sec. 6.1)
> **Setup.** A class-size experiment measures maths and reading scores; an observational dataset links the two scores to high-school graduation.
>
> **Index.** Regress graduation on the two scores (and covariates) in the observational data: $\mu(s,x,\mathrm O)=\gamma_0+\gamma_S^\top s+\gamma_X^\top x$.
>
> **Effect.** With random assignment and no covariates, $\hat\tau=\hat\gamma_S^\top(\bar S_1-\bar S_0)$: the experiment's effects on each score, weighted by how strongly each score predicts graduation.
>
> **Interpretation.** The weights are chosen by predictive power for the long-term outcome rather than by a subjective view of which short-term metric matters, and an insignificant short-term effect still contributes in proportion to its predictive weight.

## Connections

- The surrogate score is to Surrogacy what [[Propensity Score and the Balancing Property]] is to unconfoundedness.
- Comparability is a transportability assumption: [[Pearl 2014 - Motivating Examples and Transport Formulas]], [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]].
- What the assumptions buy is stated in [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]]; what their failure costs in [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]].
- Their structural (DAG and mediation) reading is in [[Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data]].
- [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]] replaces Surrogacy with latent unconfoundedness when the observational sample records treatment.

## See Also

- [[Zhang et al 2023 - Surrogate Index at Netflix - Overview]] — an index built from the first 14 days of a daily metric and judged against its 63-day average.
- [[Hung Chen 2026 - Proximal Surrogate Index - Overview]] — keeps the index idea when Surrogacy fails because of an unobserved confounder.
