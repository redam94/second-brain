---
title: "Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/definition
  - doc/paper
source: "[[raw/2512.24413 Ringlein et al 2025 - Demystifying Proximal Causal Inference.md]]"
source_location: "Secs. 1-3.1, Assumptions 1-7, Figures 1-2, Table 1, Remarks 1-6, pp. 1-6; Appendix I.I-I.II, Figure 5, pp. 22-23"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Ringlein et al 2025 - Demystifying Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]"
  - "[[Potential Outcomes Framework]]"
used_by:
  - "[[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]]"
  - "[[Ringlein et al 2025 - Completeness Conditions in Practice]]"
  - "[[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]]"
aliases:
  - base PCI assumptions
  - latent unconfoundedness and latent positivity
  - disconnected proxy
---

# Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles

> [!summary]
> Proximal causal inference (PCI) drops unconfoundedness given observed covariates $X$ and assumes instead that some unobserved $U$ would restore it (**latent unconfoundedness**), that treatment is possible at every level of $(U,X)$ (**latent positivity**), and that two kinds of observed proxy are available: a **treatment confounding proxy** $Z$ that carries no extra information about the outcome once $(U,A,X)$ are known, and an **outcome confounding proxy** $W$ that carries no extra information about treatment or $Z$ once $(U,X)$ are known. Both proxies must be associated with $U$ (**U-relevance**). Unlike an instrument, a proxy must *not* be independent of $U$. The review lays these out in one table with plain-language restatements, explains the competing names (negative control exposure and outcome, type b and type c, treatment- and outcome-inducing), and recasts the proxy conditions as non-differential measurement error.

## Overview

Ringlein, Nguyen, Zandi, Stuart and Parikh write for applied researchers who find the PCI literature hard to enter. Section 3.1 assembles the assumptions that every PCI method shares, which the paper calls the **base PCI assumptions**; the identification paths that add bridge functions and completeness are in [[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]].

## Main Content

### The starting point: unconfoundedness and its estimators

With binary treatment $A$, outcome $Y$, potential outcomes $Y(a)$ and target $\tau=E[Y(1)-Y(0)]$, standard methods assume consistency $Y=Y(1)A+Y(0)(1-A)$ (A.1), positivity $0<P(A=a\mid X)$ (A.2) and unconfoundedness $Y(a)\perp\!\!\!\perp A\mid X$ (A.3). Then

$$
E[Y(a)]=E\{E[Y\mid X,a]\}=E\left[\frac{I(A=a)}{P(A\mid X)}Y\right]=E\left[\frac{I(A=a)}{P(A\mid X)}\{Y-E[Y\mid X,a]\}+E[Y\mid X,a]\right],
$$

which justify outcome regression, inverse probability weighting and augmented IPW (doubly robust; Bang and Robins). The PCI estimators in [[Ringlein et al 2025 - PCI Estimators Compared]] are built to parallel these three.

### The base assumptions

> [!definition] Definition: base PCI assumptions (Ringlein et al 2025, Assumptions 1, 4-7 and Table 1)
> - **Consistency (A.1).** $Y=AY(1)+(1-A)Y(0)$.
> - **Latent unconfoundedness (A.4).** $Y(a)\perp\!\!\!\perp A\mid U,X$ for $a\in\{0,1\}$: given the unobserved $U$ and observed $X$, treatment is as good as random.
> - **Latent positivity (A.5).** $0<P(A=a\mid U,X)$ for $a\in\{0,1\}$ (Figure 3 also writes $<1$).
> - **Treatment confounding proxy conditional independence (A.6).** $Z\perp\!\!\!\perp Y\mid U,A,X$: once $U$, $X$ and $A$ are known, $Z$ carries no extra information about $Y$.
> - **Outcome confounding proxy conditional independence (A.7).** $W\perp\!\!\!\perp(A,Z)\mid U,X$: once $U$ and $X$ are known, $W$ carries no extra information about $A$ or $Z$.
> - **U-relevance (necessary conditions).** $Z\not\!\perp\!\!\!\perp U\mid A,X$ and $W\not\!\perp\!\!\!\perp U\mid A,X$: for every level of $A$ and $X$, each proxy carries information about $U$.
>
> The paper treats A.1, A.4-A.7 as the base assumptions shared by most PCI methods and counts U-relevance with them, noting that it is technically a necessary condition implied by the formal completeness assumptions rather than an identification assumption of its own.

^def-ringlein-base-pci-assumptions

Figure 1 draws a DAG that satisfies them: $U$ and $X$ point into $Z$, $A$, $W$ and $Y$; $Z\to A$ and $W\to Y$ are allowed; there is no edge between $Z$ and $Y$ or between $W$ and $A$. The authors stress it is one of many such DAGs and point to the supplement of Tchetgen Tchetgen et al. for others. Under A.1, A.4 and A.5 alone the ATE is not identified, because $U$ is unobserved; the proxies are what close the gap. These are the same conditions as in [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]].

### Remarks on $U$ and the proxies

- **What is $U$? (Figure 2, Remark 1).** Several sets can satisfy A.4: with three unobserved causes $U_1,U_2,U_3$ of $A$, $X$ and $Y$, any single one, any pair or all three might work, depending on the graph. Existence of *some* $U$ is easy to accept, since $U$ could be very large; the difficulty is that every later assumption is stated in terms of $U$, and completeness gets harder as $U$ gets more complex. A specific conceptualization of $U$, such as "health-seeking behaviour", is integral to reasoning about the rest.
- **Both proxy types are needed (Remark 2)** for point identification in most methods; with one type, bounds or a different estimand may still be available.
- **Allowed, not required, dependence (Remark 3).** $Z$ may, but need not, affect $A$; $W$ may, but need not, affect $Y$. A **disconnected proxy** is independent of both $A$ and $Y$ given $(U,X)$ and can be used as either type. With several disconnected proxies, the estimate should not depend on which are labelled $Z$ and which $W$, provided the other assumptions hold.
- **Misclassification biases (Remark 4).** Using a variable as $Z$ or $W$ when it violates A.6 or A.7 can bias the estimate; deciding which variables qualify rests on domain knowledge.
- **Names (Remark 5).** $Z$ and $W$ are also called negative control exposures and outcomes, type b and type c variables ($X$ being type a) in Tchetgen Tchetgen et al., or treatment- and outcome-*inducing* proxies, which the authors note only fits when $Z$ and $W$ cause $A$ and $Y$. The standard names describe the dependence each proxy is *allowed*; the authors observe that "outcome-independent" for $Z$ and "treatment-independent" for $W$ would describe the restrictions instead, but keep the standard names.
- **Proxies versus instruments (Remark 6).** A.6 and A.7 resemble the IV exclusion restriction, and some papers call them that. The key difference: an instrument $V$ must satisfy $V\perp\!\!\!\perp U\mid X$, whereas a PCI proxy must *not* be independent of $U$ given $(A,X)$. When an instrument causes $A$, conditioning on $A$ opens a collider path between $V$ and $U$, so an instrument might be complete for $U$ given $(A,X)$; the practical implications of using a valid instrument as $Z$ are, the authors write, not yet well explored.

**Example from the literature.** For adverse event risk $Y$ after a new vaccine $A$, Shi et al. (2020) used ringworm-related visits as $Z$ and post-vaccination injury visits as $W$, with health-seeking behaviour as $U$: injury visits should relate to vaccine choice only through health-seeking, and vaccine choice should relate to ringworm diagnoses only through health-seeking.

### Proxies as measurements (Appendix I.I)

> [!definition] Definition: proxies in the language of measurement error (Ringlein et al 2025, Appendix I.I)
> A valid treatment confounding proxy ($Z\perp\!\!\!\perp Y\mid U,A,X$) is a measurement of $U$ whose error is non-differential with respect to $Y$, conditional on $A$ and $X$. A valid outcome confounding proxy ($W\perp\!\!\!\perp A\mid U,X$) is a measurement of $U$ whose error is non-differential with respect to $A$, conditional on $X$.

^def-ringlein-proxy-measurement-error

In a classical latent variable model (Figure 5) with measurements $D_1,\dots,D_J$ of $U$ whose errors are non-differential ($D_j\perp\!\!\!\perp Y\mid A,U$ and $D_j\perp\!\!\!\perp A\mid U$) and mutually independent given $(A,U)$, every $D_j$ is a disconnected proxy, so A.6 and A.7 hold for any split into a non-empty $Z$ set and a non-empty $W$ set, say $Z=\{D_1,D_2\}$ and $W=\{D_3,D_4\}$. Completeness still depends on the split: $Z=\{D_1,D_2\}$ is more plausibly complete for $U$ than $Z=\{D_1\}$. General PCI allows more dependence than this case. "Measurement" suggests $Z$ and $W$ try to quantify $U$; "proxy" is broader and also covers negative controls.

### The assumptions as parameter restrictions (Appendix I.II)

In a fully parametric model like the one Cui et al. simulate ($X\sim N(0,1)$; $A\mid X$ logistic; $U\mid X,A$ normal with mean $\mu_0+\mu_aA+\mu_xX$; $(Z,W)\mid U,A,X$ bivariate normal with means $\theta_0+\theta_aA+\theta_uU+\theta_xX$ and $\omega_0+\omega_aA+\omega_uU+\omega_xX$ and covariance $\sigma_{zw}$; $Y$ normal with mean $\beta_0+\beta_aA+\beta_uU+\beta_xX+\beta_zZ+\beta_wW$):

| Assumption | Parameter condition |
|---|---|
| Consistency | holds by construction |
| Latent positivity | $\alpha_0,\alpha_x,\mu_0,\mu_a,\mu_x$ finite and $\sigma^2_{u\mid xa}>0$ |
| A.6 and A.7 | $\sigma_{zw\mid uax}=0$, $\omega_a=0$, $\beta_z=0$ |
| Unconfoundedness fails | $\mu_a\ne0$ and $\beta_u\ne0$ ($U$ is a common cause of $A$ and $Y$) |
| Latent unconfoundedness | holds given A.6-A.7, since $U$ and $X$ are the only common causes |
| U-relevance | $\omega_u\ne0$ for $W$, $\theta_u\ne0$ for $Z$ |

With $Z$, $W$ and $U$ all univariate, they have the same dimension, and completeness can be argued from exponential-family results.

## Examples

> [!example] Sorting candidate proxies for a loyalty-programme study (illustrative, not from the paper)
> Effect of joining a loyalty programme ($A$) on 90-day spend ($Y$), with unmeasured price sensitivity $U$. Candidate $Z$: whether the customer used a discount code before the sign-up window. It reflects price sensitivity and may push customers to join, which is allowed, but it must not affect future spend except through price sensitivity, so A.6 needs that past coupon use has no habit effect on spend. Candidate $W$: share of purchases in clearance categories, measured over the same 90 days but in categories the programme gives no benefit on. It reflects price sensitivity and may itself be part of spend, which is allowed, but A.7 needs that joining does not change clearance shopping, which is doubtful if the programme emails promote clearance items. Both candidates are U-relevant by design; the restrictions are where the argument has to be made.

## Connections

- The same assumptions in the founding paper: [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]].
- Unconfoundedness and the estimators it supports: [[Conditional Independence Assumption]], [[Potential Outcomes Framework]], [[Q - The Common Structure of Doubly-Robust Estimators]].
- The instrument comparison: [[Instrumental Variables]].
- What the bridge functions add: [[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]].
- Latent variable models with multiple indicators: [[Confirmatory Factor Analysis and SEM]].

## See Also

- [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]] — the paper on one page.
- [[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]] — how to choose variables that satisfy A.6 and A.7.
