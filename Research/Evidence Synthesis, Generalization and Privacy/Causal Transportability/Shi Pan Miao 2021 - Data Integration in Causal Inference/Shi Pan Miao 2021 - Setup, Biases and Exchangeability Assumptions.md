---
title: "Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/definition
  - doc/paper
source: "[[raw/2110.01106 Shi Pan Miao 2021 - Data Integration in Causal Inference.md]]"
source_location: "Sec. 2, pp. 3-5: notation, Assumptions 1-5, eqs. (1)-(2)"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Shi Pan Miao 2021 - Data Integration in Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview]]"
  - "[[Potential Outcomes Framework]]"
  - "[[Conditional Independence Assumption]]"
  - "[[Common Support and Overlap]]"
  - "[[Degtiar 2023 - Identifying Assumptions]]"
  - "[[Bareinboim 2016 - Sample Selection Bias and Recoverability]]"
used_by:
  - "[[Shi Pan Miao 2021 - Bias Correction and External Controls]]"
  - "[[Shi Pan Miao 2021 - Data Combination Without Complete Data]]"
  - "[[Shi Pan Miao 2021 - Distributed, Bayesian and Causal Discovery Settings]]"
  - "[[Shi Pan Miao 2021 - Generalizability and Transportability Estimators]]"
aliases:
  - selection exchangeability (Shi Pan Miao)
  - selection positivity
  - tau, tau1 and tau0 target effects
---

# Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions

> [!summary]
> Section 2 fixes one notation for every setting in the review. A binary treatment $A$, outcome $Y$, covariates $X$, potential outcomes $Y(1),Y(0)$, and a **selection indicator** $S$ ($S=1$ for the study sample). Three effects are distinguished: in the whole target $\tau$, in the study sample $\tau_1$, outside it $\tau_0$. Three biases threaten inference: **confounding** (internal validity), **selection** (external validity) and **collider stratification** (conditioning on a selection that treatment and outcome both affect). Five assumptions handle them: consistency, treatment exchangeability and positivity within the study sample, and selection exchangeability and positivity across samples. Each exchangeability assumption has a weaker mean version that is all most estimators need.

## Overview

The review's unifying move is to treat data integration as a **missing-data problem**: potential outcomes are missing both because of treatment assignment (each unit shows one arm) and because of selection (units with $S=0$ show no outcome at all in the basic setting). Treatment assumptions fill in the first kind of gap, selection assumptions the second.

## Main Content

### Target effects

> [!definition] Population-specific average treatment effects
> $$
> \tau=\mathbb E[Y(1)-Y(0)],\qquad \tau_1=\mathbb E[Y(1)-Y(0)\mid S=1],\qquad \tau_0=\mathbb E[Y(1)-Y(0)\mid S=0].
> $$
> $\tau$ is the target-population effect when the pooled $S=1$ and $S=0$ samples form a random sample of the target. An analysis of the study sample alone estimates $\tau_1$.

^def-tau-targets-shi

### Three biases

- **Confounding bias** breaks internal validity: within the study, treated and untreated units differ in their potential outcomes, $\mathbb E[Y(a)\mid A=a,S=1]\neq \mathbb E[Y(a)\mid A=a',S=1]$.
- **Selection bias** breaks external validity: the study sample's potential outcomes do not represent the $S=0$ units. A weaker but common form is that the factors driving selection modify the effect, so $\tau_1\neq\tau_0$ (Lesko et al. 2017; Stuart et al. 2011).
- **Collider-stratification bias** (Greenland 2003) arises when selection is a common consequence of treatment (or something predicting it) and of the outcome (or something predicting it). A practical consequence (p. 5): a covariate that affects selection and the outcome but not treatment can turn into a confounder within the study if treatment also affects selection, so the adjustment set $X$ may need more than the usual common causes of $A$ and $Y$.

### Assumptions

> [!definition] Assumptions 1-3: consistency and the treatment assumptions
> 1. **Consistency.** $Y=Y(a)$ when $A=a$.
> 2. **Treatment exchangeability.** $Y(a)\perp A\mid X,S=1$. Its weaker mean version, eq. (1), is enough for most estimators:
> $$
> \mathbb E[Y(a)\mid X,S=1]=\mathbb E[Y(a)\mid A=a,X,S=1]=\mathbb E[Y\mid A=a,X,S=1].
> $$
> 3. **Treatment positivity.** $P(A=a\mid X,S=1)>0$ for every $a$, almost surely; $P(A=a\mid X,S=1)$ is the propensity score.
>
> Both 2 and 3 are stated within the study sample.

^def-treatment-assumptions-shi

> [!definition] Assumptions 4-5: selection exchangeability and positivity
> 4. **Selection exchangeability.** $Y(a)\perp S\mid X$. Two weaker versions:
>    - (I) mean exchangeability, eq. (2):
> $$
> \mathbb E[Y(a)\mid X,S=1]=\mathbb E[Y(a)\mid X,S=0]=\mathbb E[Y(a)\mid X];
> $$
>    - (II) all treatment-effect modifiers are measured: $\mathbb E[Y(1)-Y(0)\mid X]=\mathbb E[Y(1)-Y(0)\mid X,S=1]$.
> 5. **Selection positivity.** $P(S=s\mid X)>0$ for every $s$, almost surely.

^def-selection-assumptions-shi

The paper adds two remarks on what $X$ must contain for Assumption 4.

- Eligibility criteria that rule some units out completely cannot be among the variables used for selection exchangeability, since positivity would then fail.
- A variable that restricts participation but is unrelated to outcomes need not be included. The paper's example is geographic location.

Version (II) is the one that matters when only the effect, not each potential-outcome mean, is to be transported. It is the familiar "no unmeasured effect modifiers" condition.

## Examples

> [!example] Example: why a lift test's audience is not the target audience
> (Illustration, not from the paper.) An in-app lift test is shown only to users who opened the app in the test week ($S=1$). Treatment is randomized among them, so Assumptions 2-3 hold by design and the test estimates $\tau_1$. Heavy users are over-represented among app openers, and if ad response depends on usage intensity then $\tau_1\neq\tau_0$ for the lapsed users. Assumption 4(II) asks that usage intensity, and every other effect modifier that differs between openers and non-openers, be in $X$. Assumption 5 asks that some users at every usage level be openers. A tier of users who never open the app breaks it.

## Connections

- The graphical counterpart of selection exchangeability, s-recoverability, is in [[Bareinboim 2016 - Sample Selection Bias and Recoverability]].
- The same assumptions with different labels: [[Degtiar 2023 - Identifying Assumptions]] and [[Dahabreh 2020 - Identifiability Conditions and Identification]].
- Within-sample versions: [[Conditional Independence Assumption]], [[Common Support and Overlap]].

## See Also

- [[Shi Pan Miao 2021 - Generalizability and Transportability Estimators]] — estimators built on Assumptions 1-5.
- [[Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview]]
