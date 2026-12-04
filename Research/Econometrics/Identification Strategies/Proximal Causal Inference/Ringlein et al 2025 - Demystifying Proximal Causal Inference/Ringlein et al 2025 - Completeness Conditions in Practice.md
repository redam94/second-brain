---
title: "Ringlein et al 2025 - Completeness Conditions in Practice"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/concept
  - doc/paper
source: "[[raw/2512.24413 Ringlein et al 2025 - Demystifying Proximal Causal Inference.md]]"
source_location: "Sec. 3.4, Remarks 10-11, p. 10; Sec. 6.2, p. 18; Appendix I.II-I.III, pp. 23-24; Appendix II.V, p. 29"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Ringlein et al 2025 - Demystifying Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]]"
  - "[[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles]]"
used_by:
  - "[[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]]"
  - "[[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]]"
  - "[[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]]"
aliases:
  - relative dimensionality and component-wise relevance
  - completeness checklist for proxies
---

# Ringlein et al 2025 - Completeness Conditions in Practice

> [!summary]
> PCI uses four completeness conditions, all of the form $E[g(\cdot)\mid\ast,a,x]=0\Leftrightarrow g(\cdot)=0$. Two ($Z$ complete for $U$; $W$ complete for $U$) are needed for identification and are untestable because they involve $U$; two ($W$ complete for $Z$; $Z$ complete for $W$) involve only observed variables and, with regularity conditions, give existence of the bridges, but are still not testable without extra structure. Following Andrews, $Z$ is complete for $U$ when every non-constant square-integrable function of $U$ is correlated with some function of $Z$. The authors turn this into two practical questions: does the proxy set have **at least as many dimensions as $U$**, and is **every dimension of $U$ associated with some proxy**? A definite "no" to either makes completeness unlikely. A one-dimensional proxy for a two-dimensional normal $U$ is a worked failure.

## Overview

The authors see completeness as the least familiar part of PCI and the one most often waved through. Section 3.4 explains what the conditions do and how to think about them; Section 6.2 turns that into criteria for choosing proxies; the appendix gives a case where completeness holds and one where it fails.

## Main Content

### The four conditions and their roles

| Condition | Statement | Role |
|---|---|---|
| A.9 | $Z$ complete for $U$ given $(A,X)$ | promotes the outcome-bridge equation to the $U$-level property (identification) |
| A.11 | $W$ complete for $U$ given $(A,X)$ | the same for the treatment bridge |
| A.8\* | $W$ complete for $Z$ given $(A,X)$ | with regularity conditions, existence and uniqueness of the outcome bridge |
| A.10\* | $Z$ complete for $W$ given $(A,X)$ | with regularity conditions, existence and uniqueness of the treatment bridge |

Uniqueness of the bridges is not needed to identify the potential outcome means. A.9 and A.11 are fundamentally untestable because they involve $U$. A.8\* and A.10\* involve only observed data but are not empirically testable without additional assumptions such as linear structural models (Canay, Santos and Shaikh 2013); some of their implications can be checked if A.6 and A.7 hold (see [[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]]).

### What completeness means

Tchetgen Tchetgen et al. describe A.9 as requiring "sufficient variability" in $Z$ relative to $U$. Andrews (2017) makes this precise by connecting completeness to correlation:

> [!definition] Definition: completeness as correlation (Ringlein et al 2025, Sec. 3.4, after Andrews 2017)
> $Z$ is ($L^2$-)complete for $U$ given $(A,X)$ when, for any $a,x$ and any square-integrable $g$, $E[g(U)\mid Z,a,x]=0$ almost surely implies $g(U)=0$ almost surely. Equivalently, every non-constant square-integrable function of $U$ is correlated with some square-integrable function of $Z$. In the outcome-bridge setting this means $Z$ carries enough information about $U$ for the bridge, which depends on $U$ through conditional distributions, to be recovered from observed data.

^def-ringlein-completeness-as-correlation

### Two practical questions

> [!definition] Definition: practical completeness checks (Ringlein et al 2025, Sec. 3.4 and Sec. 6.2)
> 1. **Relative dimensionality.** Does $Z$ (respectively $W$) have at least as many dimensions as $U$, that is, capture at least as many meaningful dimensions as $U$ is believed to have?
> 2. **Component-wise relevance.** Is each dimension of $U$ reasonably thought to be associated with some component of $Z$ (respectively $W$), given $A$ and $X$? Equivalently for the whole set: every proxy is $U$-relevant, associated with some component of $U$ given $(A,X)$.
>
> A definite "no" to either makes the proxy set unlikely to be complete for $U$.

^def-ringlein-practical-completeness-checks

These are not sufficient conditions. The authors recommend them because they are more intuitive than the formal definition; because failing them means the formal conditions will almost surely fail; and because when they plausibly hold one can invoke the arguments, common in the PCI literature, that completeness holds broadly, for example in exponential families (Newey and Powell; Hu and Shiu).

**Categorical case.** With categorical $U$, $Z$ (within each $(a,x)$), relative dimensionality means $Z$ has at least as many categories as $U$, and completeness is equivalent to the matrix $\phi_{ij}=P(U=u_i\mid Z=z_j,a,x)$ having full row rank (Miao, Hu, Ogburn and Zhou 2023). For fully binary data the bridge equation becomes a $2\times2$ linear system $y_{ax}=\psi_{ax}h_{ax}$, where $y_{ax}=(E[Y\mid Z=0,a,x],E[Y\mid Z=1,a,x])^\top$, $\psi_{ax}$ has rows $(P(W=0\mid Z=z,x,a),P(W=1\mid Z=z,x,a))$ for $z=0,1$, and $h_{ax}=(h(0,a,x),h(1,a,x))^\top$. Invertibility of $\psi_{ax}$ is the completeness condition, and $h_{ax}=\psi_{ax}^{-1}y_{ax}$ can be estimated from sample proportions (Appendix II.V).

### Dimensionality of $U$ (Remark 10)

Because $U$ is unobserved, its dimension must come from substantive knowledge. Confounding by education might be a binary indicator for high-school graduation, a categorical highest degree or continuous years of schooling, each with different requirements on the proxies. $U$ may also bundle several related but distinct mechanisms, such as "health seeking" and "physical health". Counting dimensions is close to asking how many latent factors explain observed correlations in factor analysis. Even for the proxy-to-proxy conditions A.8\* and A.10\*, $U$ is the link between the two proxy sets, so its dimension still matters. The authors' advice is to develop a working "conceptualization" of $U$ before judging whether proxies have enough dimensions and relevance, and before judging A.4, A.6 and A.7.

### A completeness failure (Appendix I.III)

Let $U=(U_1,U_2)^\top\mid A,X\sim N(0,I_2)$ and $Z\mid U,A,X\sim N(\theta_1U_1+\theta_2U_2,\sigma^2)$ with $\theta_1,\theta_2\ne0$. $Z$ is associated with both components but is one-dimensional. Take $g(U)=\theta_2U_1-\theta_1U_2$. Since $(U,Z)$ is jointly normal,

$$
E[U\mid Z,A,X]=\frac{(\theta_1,\theta_2)^\top}{\theta_1^2+\theta_2^2+\sigma^2}Z,\qquad E[g(U)\mid Z,A,X]=\frac{\theta_2\theta_1-\theta_1\theta_2}{\theta_1^2+\theta_2^2+\sigma^2}Z=0,
$$

yet $\operatorname{Var}(g(U)\mid A,X)=\theta_1^2+\theta_2^2>0$, so $g\ne0$. Completeness fails because $\dim(Z)<\dim(U)$: $Z$ only sees the combination $\theta_1U_1+\theta_2U_2$ and is blind to the orthogonal direction.

By contrast, in the univariate normal model of Appendix I.II ($Z$, $W$, $U$ each scalar, $\theta_u\ne0$, $\omega_u\ne0$) the dimensions match and completeness follows from exponential-family results.

### Weak proxies (Remark 16)

Proxies only weakly associated with $U$ can in principle still satisfy completeness, much as a weak instrument still identifies an IV estimand. Practical IV guidance insists on strong instruments to avoid weak-IV bias (Bound, Jaeger and Baker 1995), and instrument strength can be tested because instrument and treatment are both observed. Proxy strength relative to $U$ cannot be tested the same way, and methods to assess and address weak proxies are, the authors write, an open direction.

## Examples

> [!example] Counting dimensions for an ad-exposure confounder (illustrative, not from the paper)
> Suppose the unmeasured confounder of ad exposure and purchase is "in-market intent", which the analyst believes has two separate parts: category interest and brand preference. One candidate $Z$, the number of category-page visits before the campaign, speaks to category interest only. Relative dimensionality fails for $Z$ alone, exactly as in the two-dimensional normal example: two people with the same visits can differ in brand preference in a way no function of visits detects. Adding a second treatment proxy that reflects brand preference, such as prior visits to the brand's own help pages, gives the $Z$ set two dimensions, and each dimension of $U$ now has a proxy associated with it. The same count must be repeated for the $W$ set.

## Connections

- Where the four conditions enter: [[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]].
- The founding paper's statement of completeness, including the categorical rank condition: [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]].
- Completeness in the synthetic-control setting: [[Shi et al 2021 - Nonparametric Confounding Bridge for SC]].
- The weak-instrument comparison: [[Instrumental Variables]].
- Latent factor counting: [[Confirmatory Factor Analysis and SEM]].

## See Also

- [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]] — the paper on one page.
- [[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]] — completeness traded against the independence assumptions.
