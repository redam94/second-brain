---
title: "Hung Chen 2026 - Proxies, Unconfoundedness and Transportability"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/definition
  - doc/paper
source: "[[raw/2601.17712 Hung Chen 2026 - Proximal Surrogate Index.md]]"
source_location: "Sec. 2 with Table 1 and Assumption 1, Eq. (1), pp. 3-4; Sec. 4 Assumptions 2-6, Eqs. (3)-(12), Remark 1 and Fig. 2, pp. 6-8"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Hung Chen 2026 - Proximal Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Hung Chen 2026 - Confounded Surrogates and the Front-Door View]]"
  - "[[Hung Chen 2026 - Proximal Surrogate Index - Overview]]"
  - "[[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]]"
  - "[[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]"
  - "[[Pearl 2014 - S-Admissibility and the Graphical Criterion]]"
used_by:
  - "[[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]]"
aliases:
  - surrogate-aligned proxy
  - outcome-aligned proxy
  - transportability given the unobserved confounder
  - exclusion of direct effects in proximal surrogacy
---

# Hung Chen 2026 - Proxies, Unconfoundedness and Transportability

> [!summary]
> The data are an experiment (treatment $A$, surrogates $S$, covariates $X$, proxy $W$) and an observational sample (long-term outcome $Y$, $S$, $X$, $W$, proxy $Z$); the confounder $U$ is never seen. Identification rests on five structural assumptions: random sampling of the pooled data; **no direct effect** of $A$ on $Y$ other than through $S$; **unconfoundedness given $(X,U)$** for $A$ and for $S$ in each sample (with $A$ also independent of $U$ and $W$ in the experiment); two **proxies**, a surrogate-aligned $Z$ with $Z\perp\!\!\!\perp Y\mid(S,X,U,G)$ and an outcome-aligned $W$ with $W\perp\!\!\!\perp(A,S,Z)\mid(X,U,G)$; and **transportability given $U$**, $Y\perp\!\!\!\perp G\mid(S,X,U)$ and $W\perp\!\!\!\perp G\mid(X,U)$. These replace Surrogacy and Comparability of [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]] by versions that hold only after conditioning on $U$.

## Overview

This note collects the setup and structural assumptions (Sec. 2 and Assumptions 1-6 of Sec. 4). The bridge and completeness assumptions are in [[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]].

## Main Content

### Data (Sec. 2, Table 1)

| Variable | Experimental sample E | Observational sample O |
|---|---|---|
| Treatment $A\in\{0,1\}$ | observed | missing |
| Long-term outcome $Y$ | missing | observed |
| Surrogates $S$ | observed | observed |
| Covariates $X$ | observed | observed |
| Surrogate-aligned proxy $Z$ | missing | observed |
| Outcome-aligned proxy $W$ | observed | observed |
| Unobserved confounder $U$ | missing | missing |

$G\in\{\mathrm E,\mathrm O\}$ marks the sample, with $\pi_0=P(G=\mathrm E)\in(0,1)$. Potential outcomes are $V(a)$, $V(s)$, $V(a,s)$ and nested $V(a,S(a'))$, with the usual consistency (SUTVA) conditions.

> [!definition] Assumption 1: random sampling (Hung Chen 2026)
> The observed data $D_i=\{\mathbf 1_{\{G=\mathrm O\}}Y,\;W,\;\mathbf 1_{\{G=\mathrm O\}}Z,\;S,\;\mathbf 1_{\{G=\mathrm E\}}A,\;X,\;G\}$ are i.i.d. draws from a superpopulation. The estimand is
> $$
> \tau_0=\mathbb E[Y(1)-Y(0)\mid G=\mathrm E]. \tag{1}
> $$

^def-hc-random-sampling

### Structural assumptions (Sec. 4)

> [!definition] Assumption 2: no direct effect (Hung Chen 2026)
> $Y(a,s)=Y(a',s)$ for all $a,a',s$ (Eq. 3). In the SWIG, there is no edge from $a$ to $Y(a,s)$: treatment affects the long-term outcome only through the surrogates. It is an exclusion restriction, as in IV.

^def-hc-no-direct-effect

> [!definition] Assumptions 3-4: unconfoundedness given the latent confounder (Hung Chen 2026)
> **Observational sample.** For all $a,s$: $A\perp\!\!\!\perp\big((Y(a))_a,(S(a))_a\big)\mid(X,U,G=\mathrm O)$ (Eq. 4); $S\perp\!\!\!\perp(Y(s))_s\mid(A,X,U,G=\mathrm O)$ (Eq. 5); $0<P(A=1\mid X,U,G=\mathrm O)<1$.
>
> **Experimental sample.** $A\perp\!\!\!\perp\big((Y(a))_a,(S(a))_a,U,W\big)\mid(X,G=\mathrm E)$ (Eq. 6); $S\perp\!\!\!\perp(Y(s))_s\mid(A,X,U,G=\mathrm E)$ (Eq. 7); $0<e_0(X)<1$ with $e_0(X)=P(A=1\mid X,G=\mathrm E)$.

^def-hc-unconfoundedness

$U$ and $X$ are the only sources of confounding. In the experiment $A$ is randomised but $S$ is not: motivation or ability still affects both $S$ and $Y$ within the experiment, which is why Eq. (7) conditions on $U$. **Remark 1:** the SWIG (Fig. 2) is a pooled representation; it draws $U\to A$ because treatment is confounded in the observational sample, while randomisation (the edge $G\to A$) breaks that link within $G=\mathrm E$.

> [!definition] Assumption 5: proxies (Hung Chen 2026)
> $W$ is observed in both samples and $Z$ only in the observational sample, with
> $$
> Z\perp\!\!\!\perp Y\mid(S,X,U,G), \tag{8}
> $$
> $$
> W\perp\!\!\!\perp(A,S,Z)\mid(X,U,G). \tag{9}
> $$
> $Z$ is the **surrogate-aligned proxy** and $W$ the **outcome-aligned proxy**.

^def-hc-proxies

- $Z$ may be post-treatment (the paper's figure shows a post-programme survey); the formal requirement is only (8), whatever its timing.
- $W$ acts like a noisy pre-treatment measure of $U$: informative about $U$ but structurally independent of $(A,S,Z)$ given $(X,U)$.
- **Paper's examples (job training).** $W$: pre-training test scores, which reflect ability and neither affect nor are affected by treatment or surrogates. $Z$: post-training surveys on job-search self-efficacy or soft skills, which capture latent motivation and the immediate psychological effect of training but do not directly determine long-term earnings once employment history $S$ is accounted for.

Mapped to the proxy types of [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]], with $S$ as the "treatment": $Z$ is the treatment-inducing proxy (allowed to relate to $S$, excluded from $Y$) and $W$ the outcome-inducing proxy (allowed to relate to $Y$, excluded from $S$ and $Z$).

> [!definition] Assumption 6: transportability (Hung Chen 2026)
> $$
> Y\perp\!\!\!\perp G\mid(S,X,U), \tag{10}
> $$
> $$
> W\perp\!\!\!\perp G\mid(X,U), \tag{11}
> $$
> and $P(G=\mathrm E\mid U,X)/P(G=\mathrm O\mid U,X)<\infty$ almost surely (Eq. 12).

^def-hc-transportability

(10) is Comparability with $U$ added to the conditioning set; (11) is new and says that the proxy relates to $U$ the same way in both samples. In graph terms, $G$ has no directed edge into $Y$ or $W$, which the paper relates to S-admissibility ([[Pearl 2014 - S-Admissibility and the Graphical Criterion]]). No transportability is required for $Z$: $G$ may affect $Z$ arbitrarily, which is convenient since $Z$ is only measured in one sample.

### The SWIG (Fig. 2)

Nodes $A\mid a$, $Z(a)$, $S(a)\mid s$, $Y(a,s)$, $W$, $U$, $G$, $X$. $U$ points into $A$, $Z(a)$, $S(a)$, $Y(a,s)$, $W$ and $G$; $G$ points into $A$, $Z(a)$ and $S(a)$ only. (Some arrow directions in the figure were hard to read; the text above follows the assumptions, not the figure.)

## Examples

> [!example] Example: choosing proxies for a subscription test (illustrative, not from the paper)
> **Setup.** A 30-day free-trial test (treatment $A$) with 30-day usage $S$; 12-month retention $Y$ is only in historical data where trial assignment was not logged. Latent "need for the product" $U$ drives usage and retention.
>
> **Candidate $W$.** Pre-signup engagement signals (site visits before the trial), seen in both data sets. Must not be affected by the trial and must not change usage except through $U$.
>
> **Candidate $Z$.** A day-30 satisfaction survey in the historical data. Must not affect retention once usage and $U$ are fixed. If the survey itself prompts cancellations, (8) fails.
>
> **Transportability.** Historical customers and test customers with the same $U$ and usage must have the same retention distribution, and the pre-signup signal must mean the same thing in both periods.

## Connections

- The assumptions these generalise: [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]].
- Why each is needed: [[Hung Chen 2026 - Confounded Surrogates and the Front-Door View]].
- Transportability across populations: [[Pearl 2014 - S-Admissibility and the Graphical Criterion]], [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]].
- How the assumptions are used: [[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]].

## See Also

- [[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles]] — a practical guide to proxy roles in the one-sample proximal setting.
