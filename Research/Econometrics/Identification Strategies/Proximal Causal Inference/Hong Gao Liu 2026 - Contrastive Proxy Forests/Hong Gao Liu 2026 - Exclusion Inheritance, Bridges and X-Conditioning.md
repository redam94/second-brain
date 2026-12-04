---
title: "Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/theorem
  - doc/paper
source: "[[raw/2611.32708 Hong Gao Liu 2026 - Contrastive Proxy Forests.md]]"
source_location: "Sec. 5.1 and Thm. 2 (p. 4); App. A proof of Thm. 2 (p. 12); App. B Prop. 4 and Cor. 1 (pp. 16-17); App. H.3, H.11, H.12 (pp. 32-33, 43)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Hong Gao Liu 2026 - Contrastive Proxy Forests"
doc_type: paper
status: ingested
depends_on:
  - "[[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]]"
  - "[[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]]"
  - "[[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]"
used_by:
  - "[[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]]"
aliases:
  - exact inheritance of exclusion
  - disjoint-pool proxy learning
  - why proximal bridges are needed
  - proxies as covariates bias
---

# Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning

> [!summary]
> Three results about how learned proxies must be built and used. **Theorem 2:** if every Stage-1 step depends only on an unlabeled pool independent of the analysis sample, the learned proxies satisfy the exclusion restrictions (E1)-(E2) exactly, for every analysis unit, any pool size and any outcome of the label-free selection; the same CCA fitted on the analysis sample breaks them (partial correlation of the two proxies given $(L,X)$: +0.64 in-sample vs −0.02 with a disjoint pool). **Proposition 4:** learned proxies are posterior summaries of $L$, not $L$ itself, so plugging them in as ordinary covariates leaves bias whenever they do not determine $L$, while proximal 2SLS stays consistent at every noise level. **Corollary 1:** conditioning on $X$ guarantees that $d\ge k$ proxies keep all linear information about $L$ beyond $X$; unconditional CCA can spend its directions on the covariates.

## Overview

The setup, (P), (S) and (E1)-(E2) are defined in [[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]]; the algorithm is in [[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]]. The authors describe Theorem 2 as "the most any procedure can offer since none can create (P)".

## Main Content

### Exclusion is inherited exactly

> [!theorem] Theorem 2: exact inheritance of exclusion (Hong, Gao, Liu 2026, Sec. 5.1)
> Under (P) and (S), the proxies produced by Algorithm 1, including the dictionary, standardization, the selection of $(B,\lambda)$ and the CCA, satisfy (E1)-(E2) exactly for every analysis unit, for any pool size and any outcome of the selection. The same CCA fitted on the analysis sample does not: there is a law satisfying (P) under which it violates (E2) for every unit.

^thm-exclusion-inheritance

**Why (App. A, H.3).** Let $\omega$ be the pool and the random seeds. Every Stage-1 step (dropping rare one-hot columns, spectral features, standardization with pool means and standard deviations, residualization on $[1,X]$ with pool coefficients, the seeded 80/20 split, the argmax over a finite grid with a fixed tie-break, the final refit) is a measurable function of $\omega$ alone; treatment, time and event never enter. Conditional independence survives fixed maps: if $Q_1\perp\!\!\!\perp Q_2\mid Q_3$ then $h_1(Q_1,Q_3)\perp\!\!\!\perp h_2(Q_2,Q_3)\mid Q_3$ (Dawid 1979). Applying this to both parts of (P) gives (E1) and (E2); by (S) each analysis unit is independent of $\omega$, so one may condition on it.

**Why in-sample fitting fails.** Let $M_z$ and $M_w$ be scalar noise independent of everything, so (P) holds trivially. A one-dimensional CCA fitted on the $n$ analysis units gives centred proxies with $E[\tilde Z_i\tilde W_i]=E|\hat r|>0$: the fit itself aligns the two proxies of each unit, so they are dependent given $(L,X)$ and (E2) fails for every unit. In a latent-factor example with $n=400$ and $p=60$, the partial correlation of the two proxies given $(L,X)$ is +0.64 when CCA is fitted on the analysis sample and −0.02 with a disjoint pool.

### Why bridges are still needed

Under (P), $E[g(M_w)\mid M_z,X]=E\big[E[g(M_w)\mid L,X]\mid M_z,X\big]$, so the canonical functions are posterior means of functions of $L$ ([[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]]). A posterior mean is a noisy summary, not the latent itself, which is why a proximal estimator is still required.

> [!theorem] Proposition 4: why bridges are needed (Hong, Gao, Liu 2026, App. B)
> Let $L$ be scalar, $A=\pi L+\kappa^\top X+\nu$, $\tilde Z=aL+\delta_z$, $\tilde W=bL+\delta_w$, $Y=\tau A+\beta L+\gamma^\top X+e$, with $a,b\ne0$ and mutually independent mean-zero noises (Gaussianity not needed).
>
> (a) Least squares of $Y$ on $(1,A,X,\tilde Z,\tilde W)$, the proxies used as covariates, converges to
> $$
> \tau+\beta\,\frac{\mathrm{Cov}(\check A,\check L)}{\mathrm{Var}\,\check A}=\tau+\frac{\beta\pi\,\mathrm{Var}\,\check L}{\pi^2\,\mathrm{Var}\,\check L+\sigma_\nu^2},
> $$
> where checks denote residuals on $(1,X,\tilde Z,\tilde W)$. The bias is nonzero whenever $\beta\pi\ne0$ and the proxies do not determine $L$ ($\mathrm{Var}\,\check L>0$).
>
> (b) 2SLS of $Y$ on $(1,A,X,\tilde W)$ with instruments $(1,A,X,\tilde Z)$ is consistent for $\tau$ for every noise level $\sigma_z^2,\sigma_w^2$, provided $ab\,\mathrm{Var}(L^\circ)\ne0$, where $L^\circ=L-\mathrm{proj}(L\mid1,A,X)$.

^prop-bridges-needed

This is the paper's argument against substitute-confounder methods (Kallus et al. 2018; CEVAE, Louizos et al. 2017; the deconfounder, Wang and Blei 2019): adjusting for an inferred confounder as a covariate cannot remove proxy noise. It is also why adjusting for >2,000 raw features with a generalized random forest (GRF-all) was 30% worse than CPF in the synthetic benchmark, and why dropping the bridges and adjusting for CPF proxies as covariates raised survival-probability RMSE by 17%-20% ([[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]]).

### The role of $X$-conditioning

Let $r$ be the rank of the part of the modalities that depends on $X$.

> [!theorem] Corollary 1: $X$-conditioning (Hong, Gao, Liu 2026, App. B)
> (a) $X$-conditional CCA with $d\ge k$ attains the bound of Theorem 3(a): $\mathrm{proj}(\bar L\mid1,X,D_z)$ lies in $\mathrm{span}(1,X,\tilde Z)$, however $X$ enters the modalities. (b) Unconditional CCA attains it as well if the $X$-dependent part is visible in both modalities and $d\ge k+r$. (c) Otherwise unconditional CCA can fall strictly below; if that part is invisible in one modality, it does so for every $d$.

^cor-x-conditioning

In App. H.12 the authors give examples for both failure modes, one with $d<k+r_z$ and one with an invisible $X$-part, where plain CCA reaches $R^2=4/9$ against the bound of $1/2$. In the synthetic designs $X$ enters each modality through one linear index, so removing $X$-conditioning changed RMSE by under 1% (at most 1.7% in any scale-sweep cell); the authors present it as a guard against covariates that dominate a modality.

## Examples

> [!example] Worked example (computed here from Proposition 4(a), not from the paper): bias of proxies used as covariates
> Take $\beta=1$, $\pi=1$, $\sigma_\nu^2=1$, and suppose the two proxies together leave residual latent variance $\mathrm{Var}\,\check L=0.25$ after partialling out $(1,X,\tilde Z,\tilde W)$. Then the covariate-adjusted estimate converges to
> $$
> \tau+\frac{1\cdot1\cdot0.25}{1\cdot0.25+1}=\tau+0.2 .
> $$
> Halving the proxy noise shrinks $\mathrm{Var}\,\check L$ and the bias but never removes it; 2SLS with $\tilde Z$ instrumenting $\tilde W$ is consistent at any noise level.

> [!example] Illustration (not from the paper): fitting a representation for geo-level MMM
> An analyst embeds two text or log sources per geo-week and wants to use the embeddings as proxies for local demand. Theorem 2 says the embedding (including any hyperparameter search) should be fitted on geo-weeks outside the analysis panel, for instance other markets or an earlier period, never on the analysis geo-weeks themselves; otherwise the fitted directions align the two proxies within each unit and (E2) fails.

## Connections

- Proximal 2SLS is the linear estimator of [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]], and the instrumenting logic is that of [[Instrumental Variables]].
- Proposition 4(a) is an [[Omitted Variables Bias]] formula with the noisy proxy standing in for the omitted latent.
- Sample separation here protects exclusion, a different purpose from [[Cross-Fitting and Sample Splitting]], which removes overfitting bias in nuisance estimation.

## See Also

- [[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]]
- [[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]]
