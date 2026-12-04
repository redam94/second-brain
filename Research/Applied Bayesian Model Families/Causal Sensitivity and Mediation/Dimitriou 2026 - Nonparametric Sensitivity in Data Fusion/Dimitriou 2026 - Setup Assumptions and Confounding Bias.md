---
title: "Dimitriou 2026 - Setup Assumptions and Confounding Bias"
tags:
  - source/ingested
  - topic/causal-sensitivity
  - type/definition
  - doc/paper
source: "[[raw/2611.37514 Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion.md]]"
source_location: "Sec. 2, Fig. 1, pp. 3-5"
date_ingested: 2026-12-03
folder: "Applied Bayesian Model Families/Causal Sensitivity and Mediation/Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion"
doc_type: paper
status: ingested
depends_on:
  - "[[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]]"
  - "[[Potential Outcomes Framework]]"
used_by:
  - "[[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]]"
  - "[[Dimitriou 2026 - Bias Identification and Tipping Points]]"
aliases:
  - arm-specific observational confounding bias
  - observational treatment contrast
---

# Dimitriou 2026 - Setup Assumptions and Confounding Bias

> [!summary]
> Two studies, an RCT $\mathcal D_{\mathrm e}$ and an observational study $\mathcal D_{\mathrm o}$, share covariates $X$; a latent $U$ confounds only the observational study. Under seven assumptions (SUTVA, trial exchangeability and positivity, latent exchangeability and positivity in the observational study, exchangeability over study $S$, and positivity of trial participation) the trial identifies the observational population's causal surface, so the gap $d(x,a)=\mu_{\mathrm o}(x,a)-\mu_{\mathrm e}(x,a)$ is the arm-specific confounding bias and $D(x)=d(x,1)-d(x,0)$ is the bias in the treatment contrast. Pooling assumes $d\equiv0$; the trial-only analysis discards $\mathcal D_{\mathrm o}$.

## Overview

The paper needs a precise statement of what "the observational data are biased" means before it can put a prior on it. Section 2 supplies that: it separates the *causal* response surface $\nu_s$, the *experimental* outcome surface $\mu_{\mathrm e}$ and the *observational regression* $\mu_{\mathrm o}$, and shows that under its assumptions the trial pins down the causal surface for the observational population, so the difference between what the observational regression says and what the trial says is exactly confounding.

## Main Content

### Notation

- Study indicator $S\in\{\mathrm e,\mathrm o\}$, sizes $n_{\mathrm e}$ and $n_{\mathrm o}$; binary treatment $A\in\{0,1\}$; baseline covariates $X\in\mathcal X$; potential outcomes $Y(a)$; continuous observed outcome $Y\in\mathbb R$.
- $U$: a (set of) latent variable(s) such that $(X,U)$ would suffice to control confounding of $A\to Y$ in $S=\mathrm o$ if $U$ were observed.
- Figure 1: in the RCT, $U\to Y$ only (an $X\to A$ edge is drawn for stratified randomisation); in the observational study, $U\to A$ and $U\to Y$.

> [!definition] Definition: Response surfaces (Dimitriou 2026, Sec. 2)
> For $s\in\{\mathrm e,\mathrm o\}$ and $a\in\{0,1\}$:
> - study-specific causal response surface $\nu_s(x,a)=\mathbb E[Y(a)\mid X=x,S=s]$, with study CATE $\tau_s(x)=\nu_s(x,1)-\nu_s(x,0)$;
> - experimental outcome surface $\mu_{\mathrm e}(x,a)=\mathbb E[Y\mid X=x,A=a,S=\mathrm e]$;
> - observational outcome regression $\mu_{\mathrm o}(x,a)=\mathbb E[Y\mid X=x,A=a,S=\mathrm o]$;
> - latent $U$-conditional causal surface $\mu_{\mathrm o}(x,u,a)=\mathbb E[Y(a)\mid X=x,U=u,S=\mathrm o]$.

^def-dimitriou-response-surfaces

### Assumptions

> [!definition] Definition: Identifying assumptions A1-A7 (Dimitriou 2026, Sec. 2)
> - **A1 SUTVA**: no interference, no relevant hidden treatment versions, and consistency $A=a\Rightarrow Y=Y(a)$.
> - **A2 Mean conditional exchangeability over $A$ given $X$ in the RCT**: $\mathbb E[Y(a)\mid X=x,A=a,S=\mathrm e]=\mathbb E[Y(a)\mid X=x,S=\mathrm e]$.
> - **A3 Positivity in the RCT**: $0<\mathbb P(A=a\mid X=x,S=\mathrm e)<1$ on the support of $X\mid S=\mathrm e$.
> - **A4 Latent mean conditional exchangeability over $A$ in the observational study**: $\mathbb E[Y(a)\mid X=x,U=u,S=\mathrm o]=\mathbb E[Y(a)\mid X=x,U=u,A=a,S=\mathrm o]$; it is *not* assumed given $X$ alone.
> - **A5 Positivity in the observational study**: $0<\mathbb P(A=a\mid X,U,S=\mathrm o)<1$ almost surely.
> - **A6 Mean conditional exchangeability over $S$**: $\mathbb E[Y(a)\mid X=x,S=\mathrm e]=\mathbb E[Y(a)\mid X=x,S=\mathrm o]$, marginal over $U$ (equal marginal causal surfaces, not equal $U$-conditional ones).
> - **A7 Positivity of RCT participation**: $0<\mathbb P(S=\mathrm e\mid X=x)<1$ on the support of $X$.

^def-dimitriou-assumptions

Under A1-A3, $\nu_{\mathrm e}(x,a)=\mu_{\mathrm e}(x,a)$, so $\tau_{\mathrm e}(x)=\mu_{\mathrm e}(x,1)-\mu_{\mathrm e}(x,0)$. A6 gives $\nu_{\mathrm e}=\nu_{\mathrm o}$ and $\tau_{\mathrm e}=\tau_{\mathrm o}$ on the common covariate support, hence $\nu_{\mathrm o}(x,a)=\mu_{\mathrm e}(x,a)$: the trial identifies the observational population's causal surface without requiring $\mu_{\mathrm o}$ to be causal. The paper notes A6 can fail through effects that differ between populations or through trial-engagement effects.

### Why the observational regression is not causal

By A1, iterated expectation and A4,

$$
\mu_{\mathrm o}(x,a)=\int \mu_{\mathrm o}(x,u,a)\,dP(u\mid X=x,A=a,S=\mathrm o),
\qquad
\nu_{\mathrm o}(x,a)=\int \mu_{\mathrm o}(x,u,a)\,dP(u\mid X=x,S=\mathrm o).
$$

The regression averages the latent causal response over the *arm-specific* distribution of $U$; the causal surface averages it over the *marginal* distribution of $U$ given $X$. They differ whenever $U$ predicts treatment.

> [!definition] Definition: Arm-specific confounding bias (Dimitriou 2026, Sec. 2)
> $$
> d(x,a)=\mu_{\mathrm o}(x,a)-\nu_{\mathrm o}(x,a)
> =\int \mu_{\mathrm o}(x,u,a)\,dP(u\mid x,a,S=\mathrm o)-\int \mu_{\mathrm o}(x,u,a)\,dP(u\mid x,S=\mathrm o),
> $$
> which by A6 equals $d(x,a)=\mu_{\mathrm o}(x,a)-\mu_{\mathrm e}(x,a)$. With the observational treatment contrast $\omega_{\mathrm o}(x)=\mu_{\mathrm o}(x,1)-\mu_{\mathrm o}(x,0)$,
> $$
> \omega_{\mathrm o}(x)-\tau_{\mathrm e}(x)=d(x,1)-d(x,0)=:D(x).
> $$
> Under A1-A3 and A6, on the common support, $d(x,a)=0$ for both arms is equivalent to mean conditional exchangeability over treatment in the observational study given $X$.

^def-dimitriou-confounding-bias

### Estimands

For a target covariate distribution $P$, the ATE is $\tau_P=\int\tau_{\mathrm e}(x)\,dP(x)$; for a baseline-defined subgroup $G$, $\tau_G=\int\tau_{\mathrm e}(x)\,dP(x\mid X\in G)$. Both average the same function $\tau_{\mathrm e}$ under different weights.

### The modelling gap

Pooling amounts to assuming $d\equiv0$; a trial-only analysis throws $\mathcal D_{\mathrm o}$ away. The paper seeks a joint model for $\mu_{\mathrm e}$ and $\mu_{\mathrm o}$ that allows $d\neq0$ and says how close the two surfaces are a priori. That model is [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior|Causal-ICM]].

## Examples

> [!example] Example: A binary confounder making $d(x,1)\ne0$
> Suppose (within one $x$) $U\in\{0,1\}$ with $P(U=1)=0.5$, $\mu_{\mathrm o}(x,u,1)=1+2u$, and treated units have $P(U=1\mid A=1)=0.8$. Then $\nu_{\mathrm o}(x,1)=1+2(0.5)=2$ while $\mu_{\mathrm o}(x,1)=1+2(0.8)=2.6$, so $d(x,1)=0.6$. If control units have $P(U=1\mid A=0)=0.2$ and $\mu_{\mathrm o}(x,u,0)=2u$, then $\nu_{\mathrm o}(x,0)=1$, $\mu_{\mathrm o}(x,0)=0.4$ and $d(x,0)=-0.6$, so the observational contrast overstates the effect by $D(x)=1.2$: it reads $2.2$ against a true $\tau=1$.

## Connections

- The decomposition $\omega_{\mathrm o}-\tau_{\mathrm e}=D$ is the response-surface version of the bias term $\xi_k$ in [[Rosenman 2020 - Setup Assumptions and Bias Structure]].
- A6 is the mean-exchangeability-over-$S$ condition used for transporting trial results in [[Dahabreh 2020 - Identifiability Conditions and Identification]] and [[Degtiar 2023 - Identifying Assumptions]].
- Graphical counterpart: [[Bareinboim 2016 - Transportability and Data Fusion]].

## See Also

- [[Causal Estimands]] — ATE, CATE and subgroup estimands.
- [[Dimitriou 2026 - Bias Identification and Tipping Points]] — the posterior of $d(x,a)$ once a trial is available.
