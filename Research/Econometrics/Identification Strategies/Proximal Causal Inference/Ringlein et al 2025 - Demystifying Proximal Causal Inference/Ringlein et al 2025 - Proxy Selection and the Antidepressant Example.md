---
title: "Ringlein et al 2025 - Proxy Selection and the Antidepressant Example"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/application
  - doc/paper
source: "[[raw/2512.24413 Ringlein et al 2025 - Demystifying Proximal Causal Inference.md]]"
source_location: "Sec. 6.1-6.4, Figure 4, Remark 16, pp. 16-21; Sec. 7, pp. 21-22; Appendix I.I, Figure 5, p. 22"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Ringlein et al 2025 - Demystifying Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles]]"
  - "[[Ringlein et al 2025 - Completeness Conditions in Practice]]"
used_by: []
aliases:
  - choosing treatment and outcome proxies
  - antidepressant comparative effectiveness example
  - empirical proxy association checks
---

# Ringlein et al 2025 - Proxy Selection and the Antidepressant Example

> [!summary]
> Finding proxies starts with a clear statement of what $U$ is. The review offers three ways to generate candidates: think of proxies as **error-prone measurements** of $U$, borrow the **negative-control** idea, or use **temporal order** to rule out causal links. It then lists the observable associations that valid, relevant proxies should produce, and which of them are informative. A conceptual antidepressant example shows the central tension: defining $U$ narrowly makes completeness easy but breaks the independence assumptions, while defining it broadly repairs independence but leaves two binary proxies unable to span a four-category $U$. The authors favour the broad definition and more proxies.

## Overview

Section 6 is the applied core of the review. It assumes the target population, treatment, outcome, time frame, estimand and data source are already well defined, then asks where $Z$ and $W$ come from, how to check them against data, and how the choice of $U$ shapes which assumptions look plausible. Section 7 condenses this into three requirements for clear reasoning.

## Main Content

### Three ways to find candidate proxies

**1. Error-prone measurements of $U$ (Sec. 6.1.1).** Treat $U$ as a latent factor and look for its indicators. In the right heart catheterization example, blood-test biomarkers are measurements of an underlying "physiological state". Two questions follow.

- *Is there unmeasured confounding at all, given the measurements?* If a physician decides purely from lab results and history, adjusting for those could already give unconfoundedness. PCI is motivated when treatment also follows the clinician's **perception** of health and the patient's preferences.
- *Can a measurement be $Z$, $W$, either or neither?* A measurement used directly in the treatment decision (the lab results) may be a reasonable $Z$, if it touches the outcome only through $U$, $A$ and $X$, but is a poor $W$ because of its direct link to treatment. A measurement known not to be used in the decision is a good $W$ candidate: a self-reported health survey the physician never sees, provided the patient's own influence on treatment runs only through $U$ or $X$. Embeddings from clinical text are another option, under the assumption that they carry confounding information without feeding the treatment decision or the outcome directly.

In measurement-error language (Appendix I.I), a valid $Z$ is a measurement of $U$ with error non-differential with respect to $Y$, and a valid $W$ one with error non-differential with respect to $A$; see [[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles#^def-ringlein-proxy-measurement-error]]. With several such measurements, any split into a $Z$ set and a $W$ set satisfies the independence assumptions, and completeness is more plausible when each set has more members.

**2. Negative controls (Sec. 6.1.2).** A negative-control exposure has the independence structure of $Z$, a negative-control outcome that of $W$, and the terms are used interchangeably in PCI. Two differences matter. Negative controls are usually other exposures or outcomes sharing the same $U$, which may not feel like "measurements", hence the more general word "proxy". And they are often used for **bias detection**, which may need only one type of control and weaker conditions (U-relevance, called "U-comparability" there) but no completeness. Bias **correction** by PCI needs both types, except for partial identification.

**3. Temporal reasoning (Sec. 6.1.3).** The future cannot cause the past. Pre-treatment measurements are suggested as $W$ because treatment cannot cause them, but only if they were not used in assigning treatment. Post-outcome variables are suggested as $Z$, but that rests on the outcome not affecting them, which the authors call a strong assumption in many settings.

### Completeness criteria for selection (Sec. 6.2)

Every proxy should be U-relevant, and each of the $Z$ and $W$ sets should cover at least as many meaningful dimensions as $U$. A warning sign is a complex $U$ (health seeking, access to care and underlying health status) paired with one binary $Z$ and one binary $W$. Details in [[Ringlein et al 2025 - Completeness Conditions in Practice]].

### Empirical checks (Sec. 6.3)

If $U$ confounds $A$ and $Y$ and both proxies are relevant to it, one expects:

| Association | Informative about U-relevance? |
|---|---|
| $Z$ with $Y$ given $(A,X)$ | yes, under A.6 the link must run through $U$ |
| $W$ with $A$ given $X$ | yes, under A.7 |
| $Z$ with $W$ given $(A,X)$ | yes, under A.6 and A.7 |
| $Z$ with $A$ given $X$ | weak: $Z$ may cause $A$ directly without being U-relevant |
| $W$ with $Y$ given $(A,X)$ | weak: $W$ may cause $Y$ directly |

Tchetgen Tchetgen et al. and Cui et al. keep only proxies significantly associated with both treatment and outcome; Cui et al. also test pairwise partial correlation of $Z$ and $W$. These checks can **support**, never confirm. Associations can also come from violations of A.6 or A.7, and their absence can mean weak proxies or little confounding. Algorithms exist: Kummerfeld et al. (DANCE) find disconnected proxies and allocate them by association strength, and Xie et al. extend selection using covariance structure or non-Gaussian latent factors; both assume linear structural equation models, and Xie et al. do not handle observed covariates. Open questions the authors flag: the effect of using one dataset for both selection and estimation, and false negatives when proxies are weak or samples small. Empirical tests should not replace domain reasoning. Weak proxies are discussed in Remark 16 (see the completeness note).

### The antidepressant example (Sec. 6.4, Figure 4)

**Setting.** Observational EHR data on patients with depression; $A\in\{0,1\}$ is which of two antidepressants is prescribed, $Y$ the reduction in depressive symptoms. Covariates are omitted for the example.

- $U_1$, **treatment resistance** (binary, time-invariant): patients who tried and failed an antidepressant may be more likely to get $A=1$ and less likely to improve.
- $Z$: recorded history of antidepressant use before the index encounter. The EHR record is imperfect (care elsewhere), and $Z$ is assumed to affect $Y$ only through $U$.
- $W$: diagnosis of recurrent major depressive disorder versus a single episode, linked to treatment resistance.

A collaborator points out a second binary confounder $U_2$, **depression recurrence**, related to but distinct from resistance and a common cause of $A$, $W$, $Z$ and $Y$. $W$ is an imperfect measure of it (coding errors, a recurrence that has not yet happened).

| | Researcher 1: $U=U_1$ | Researcher 2: $U=(U_1,U_2)$ |
|---|---|---|
| Latent unconfoundedness A.4 | doubtful: $U_2$ still links $A$ and $Y$ | believed to hold |
| Proxy independence A.6, A.7 | doubtful: $W$, $Z$, $A$, $Y$ all linked through $U_2$ | believed to hold |
| Completeness | plausible: binary $U$, binary proxies (necessary, not sufficient) | problematic: $U$ has four categories, $Z$ and $W$ are binary |

Both researchers have correctly spotted a violated assumption, and an estimate built on the simple DAG may be biased if the richer one is true. Proxy independence violations are often seen as more serious than completeness violations, but the example shows they are connected through the definition of $U$. The authors recommend Researcher 2's view and look for more proxies to make completeness plausible. They admit this is hard: in the antidepressant setting most pre-treatment EHR variables related to $(U_1,U_2)$ could feed the prescribing decision, and most post-treatment variables could be affected by treatment, so a valid $W$ is especially scarce.

### Discussion (Sec. 7)

Three requirements for clear reasoning about PCI:

1. Define the unobserved confounder or confounders.
2. Think through the pathways that link each candidate proxy to treatment and outcome.
3. Compare the complexity of $U$ with that of the proxies, and avoid a rich, multidimensional $U$ paired with very simple proxies.

On estimation, regression-based PCI and parametric bridges are the most accessible entry point, but closed-form bridges need distributional assumptions that may be unrealistic. On the alternative of assuming unconfoundedness, the practical question is whether residual bias from imperfectly measured confounders is large enough to change conclusions. Traditional sensitivity-analysis formulas (VanderWeele and Arah) need adapting to PCI, much as for differential measurement error; Huang and McCartan make a start. Bayesian methods, latent variable models and calibration are alternatives that may need more data and parametric assumptions, and comparative work is needed.

## Examples

> [!example] A proxy audit for a paid-social lift estimate (illustrative, not from the paper)
> A subscription app wants the effect of seeing a paid-social campaign ($A$) on trial starts ($Y$), using observational exposure logs because no holdout was run. The worry is "in-market intent": the ad platform targets people who look ready to buy, and those people would start trials anyway. The team's first plan is to call recent site visits $W$. Then someone asks whether the platform's targeting model reads site visits through the pixel. It does, so visits feed the treatment decision directly and fail as $W$; they may still serve as $Z$ if visits affect trial starts only through intent. The search for $W$ moves to signals the platform never sees, such as answers to an onboarding survey taken on a different surface, or app-store search impressions from a separate data feed. Before fitting anything, the team checks the three informative associations in the table: $Z$ with trial starts given exposure, $W$ with exposure, and $Z$ with $W$. Last comes the uncomfortable conversation about whether intent is one thing or two, category intent and brand preference, because two dimensions would need at least two proxies of each type.

## Connections

- The assumptions being argued over: [[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles]].
- Proxy types and the RHC example in the founding paper: [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]], [[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]].
- Targeting as a source of confounding in ad measurement: [[Activity Bias in Advertising]], [[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]].
- Sensitivity analysis as the alternative route: [[Sensitivity Analysis in Observational Studies]], [[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]].
- Measurement models for latent constructs: [[Confirmatory Factor Analysis and SEM]].

## See Also

- [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]] — the paper on one page.
- [[Ringlein et al 2025 - PCI Estimators Compared]] — what to do once proxies are chosen.
