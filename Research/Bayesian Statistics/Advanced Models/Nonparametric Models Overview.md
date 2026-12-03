---
title: "Nonparametric Models Overview"
tags:
  - source/ingested
  - topic/bayesian-statistics
  - topic/nonparametric
  - topic/gaussian-processes
  - topic/mixture-models
  - topic/dirichlet-process
  - type/overview
  - doc/textbook
source: "[[raw/BDA3.pdf]]"
date_ingested: 2026-04-08
date_updated: 2026-07-27
folder: "Bayesian Statistics/Advanced Models"
aliases:
  - "Gaussian processes"
  - "Mixture models"
  - "Dirichlet process"
  - "Splines"
  - "Basis functions"
doc_type: textbook
source_location: "BDA3 Ch.19:471-486, Ch.20:487-498, Ch.21:501-516, Ch.22:519-543, Ch.23:545-573"
depends_on:
  - "[[Bayesian Linear Regression]]"
  - "[[Model Comparison]]"
  - "[[Efficient MCMC]]"
  - "[[Hierarchical Models]]"
used_by:
  - "[[Hilbert Space Gaussian Processes]]"
  - "[[Nonparametric Causal Inference]]"
  - "[[Factor Analysis and PPCA]]"
  - "[[Spatial Models - BYM]]"
  - "[[Wasserman Zhou 2010 - Orthogonal Series Density Estimation]]"
  - "[[Teh 2010 - Dirichlet Process - Overview]]"
  - "[[De Blasi 2015 - Gibbs-Type Priors - Overview]]"
  - "[[Griffiths 2011 - The Indian Buffet Process - Overview]]"
  - "[[Concept - Latent Class and Dirichlet Process Models for Multiple Systems Estimation]]"
  - "[[Blei 2003 - Latent Dirichlet Allocation - Overview]]"
  - "[[Confirmatory Factor Analysis and SEM]]"
  - "[[Copula Estimation]]"
  - "[[Generalized Linear Models]]"
  - "[[Wasserman Zhou 2010 - A Statistical Framework for Differential Privacy - Overview]]"
---

# Nonparametric Models Overview

> [!summary]
> Part V of BDA3 (Chapters 19-23) covers Bayesian approaches to flexible, nonparametric modeling — from splines and Gaussian processes to mixture models and Dirichlet processes. These allow the data to determine the functional form rather than imposing rigid parametric assumptions.

## Parametric Nonlinear Models (Ch 19)

- Nonlinear regression models (e.g., pharmacokinetics, dose-response)
- Hierarchical structure for population-level inference about nonlinear parameters

## Basis Function Models (Ch 20)

- **Splines**: piecewise polynomial fits with knots — smooth and flexible
- **Basis selection and shrinkage**: regularization over basis coefficients prevents overfitting
- Bayesian approach: prior on coefficients provides automatic smoothing

## Gaussian Process Models (Ch 21)

A **Gaussian process** defines a distribution over functions:

$$
f \sim \mathcal{GP}(m(x), k(x, x'))
$$

- Kernel function $k(x, x')$ encodes assumptions about smoothness and correlation
- Naturally provides uncertainty bands over the entire function
- Computationally $O(n^3)$ — challenging for large datasets

## Finite Mixture Models (Ch 22)

$$
p(y \mid \theta) = \sum_{k=1}^K \lambda_k \, f(y \mid \phi_k)
$$

- **Label switching**: posterior is invariant to permutation of component labels — requires care in interpretation
- Applications: clustering, density estimation, robust regression
- Hierarchical priors on $K$ or component parameters

## Dirichlet Process Models (Ch 23)

The **Dirichlet process** extends finite mixtures to an infinite number of components:

$$
G \sim \text{DP}(\alpha, G_0)
$$

- Concentration parameter $\alpha$ controls the number of clusters
- DP mixtures: nonparametric density estimation with automatic complexity selection
- Hierarchical DP: share clusters across groups

## See Also

- [[Bayesian Linear Regression]] — the parametric starting point
- [[Model Comparison]] — comparing parametric vs. nonparametric fits
- [[Efficient MCMC]] — computation for these complex models
- [[Approximation Methods]] — variational Bayes and Laplace approximations for the intractable posteriors that arise in GP and DP models
- [[Hierarchical Linear Models]] — hierarchical regression as the parametric precursor before moving to GP/nonparametric models
- [[Factor Analysis and PPCA]] — uses this overview as its theoretical foundation (linear Gaussian latent factor model)
- [[Hilbert Space Gaussian Processes]] — scalable GP approximation for time-series settings (addresses the O(n³) bottleneck)
- [[Spatial Models - BYM]] — applies Gaussian Markov Random Fields (a GP on a graph) for spatial smoothing
- [[Monsters and Mixtures]] — covers finite mixture models (Ch. 22) in full detail; the Dirichlet Process extends these to infinite mixtures (Ch. 23)
- [[Nonparametric Causal Inference]] — uses BART (a nonparametric Bayesian tree model) for causal ATE/ATT estimation
- [[Wasserman Zhou 2010 - Orthogonal Series Density Estimation]] — private density estimation rates
- [[Teh 2010 - Dirichlet Process - Overview]] — the Dirichlet process
- [[De Blasi 2015 - Gibbs-Type Priors - Overview]] — Pitman-Yor and Gibbs-type priors
- [[Griffiths 2011 - The Indian Buffet Process - Overview]] — the Indian buffet process
- [[Concept - Latent Class and Dirichlet Process Models for Multiple Systems Estimation]] — DP latent-class population estimation
