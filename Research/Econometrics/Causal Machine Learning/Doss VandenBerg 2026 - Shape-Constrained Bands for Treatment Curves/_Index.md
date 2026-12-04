---
title: "Index: Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves"
tags:
  - type/index
  - source/ingested
  - topic/causal-inference
  - topic/dose-response
parent: "[[../_Index|Causal Machine Learning]]"
date_updated: 2026-12-03
concept_count: 7
---

# Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves

> [!abstract] Routing Summary
> This folder captures Doss & VandenBerg (arXiv 2611.33440, 2026), *Adaptive confidence bands for a continuous treatment effect curve under shape constraints*: simultaneous, honest and adaptive confidence bands for a monotone or convex (concave) dose-response curve $\theta(a)=\mathbb E[Y^a]$, built by extending Dümbgen's multiscale shape-constrained bands to random-design regression and applying them to cross-fitted doubly robust pseudo-outcomes. It contains 6 notes plus the overview and this index.
> - Need the paper on one page, the Source Map or the MMM response-curve reading? → [[Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview]]
> - Need the target, Assumptions I, D, S, E or the Kennedy pseudo-outcome? → [[Doss VandenBerg 2026 - Setup and Doubly Robust Pseudo-Outcomes]]
> - Need Dümbgen's multiscale term, the penalty $\Gamma$, the random-design estimators or the coverage and honesty results (Theorems 3.1-3.2)? → [[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]]
> - Need which kernels give a signed bias, why local linear for convex curves, or Proposition 3.1? → [[Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands]]
> - Need how fast the bands shrink (flat, linear, Hölder)? → [[Doss VandenBerg 2026 - Adaptivity of Band Widths]]
> - Need the causal bands, the within-fold covariance, Makarov critical values or Theorem 4.1? → [[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]]
> - Need the simulation design, coverage numbers or the nurse-staffing result? → [[Doss VandenBerg 2026 - Simulations and Nurse Staffing Application]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Framing, marketing reading | [[Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview]] | overview | [[Neyman Orthogonality]], [[Cross-Fitting and Sample Splitting]] | four contributions; coverage 0.99-0.997 at nominal 0.95 |
| Pseudo-outcome and assumptions | [[Doss VandenBerg 2026 - Setup and Doubly Robust Pseudo-Outcomes]] | definition | [[Potential Outcomes Framework]] | $\mathbb E[\xi\mid A=a]=\theta(a)$ if $\mu$ or $g$ correct; $r_\mu r_g=o((nh_{\max})^{-1/2})$ |
| Random-design multiscale bands | [[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]] | theorem | overview | strong approximation (Lemma 3.1); coverage (Thm 3.2); honesty (Remark 3.3) |
| Kernel choice | [[Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands]] | theorem | random-design bands | one-sided NW for monotone; local linear lower bias (Lemma 3.4); condition (7) |
| Adaptivity | [[Doss VandenBerg 2026 - Adaptivity of Band Widths]] | theorem | kernel choice | $n^{-1/2}$ on flat/linear parts; $(\log n/n)^{\beta/(2\beta+1)}$ for Hölder-$\beta$ |
| Causal bands | [[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]] | method | pseudo-outcomes, random-design bands | $\eta_0$ covariance; Makarov $\hat\kappa_\alpha$; Theorem 4.1 |
| Simulations, application | [[Doss VandenBerg 2026 - Simulations and Nurse Staffing Application]] | application | causal bands | no constant curve fits for nurse staffing |

## Notes

- [[Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview]] — CONTAINS: research question, literature position, why mean not median bands, contributions, headline numbers, Source Map, relevance to MMM response curves and saturation, E135 link.
- [[Doss VandenBerg 2026 - Setup and Doubly Robust Pseudo-Outcomes]] — CONTAINS: data and nuisance definitions, Assumption I, pseudo-outcome and its oracle/partial-oracle/estimated versions, Assumption D, cross-fitted pseudo-outcome with within-fold average, Assumptions S and E, Remark 4.1, one-misspecified-nuisance example.
- [[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]] — CONTAINS: white-noise model and eq. (1), multiscale term and $\Gamma$, reweighted NW and local linear estimators, $V_n$, standard errors, Lemmas 3.1-3.3, Theorem 3.1 with proof idea, condition (4), bands, Theorem 3.2, Remark 3.3 honesty, penalty-size example.
- [[Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands]] — CONTAINS: kernels (6), Remarks 3.4-3.5, Lemma 3.4 with proof, max-of-two lower band, Proposition 3.1 condition (7), Theorem 3.3, Epanechnikov choice, summary table, straight-line-fit example.
- [[Doss VandenBerg 2026 - Adaptivity of Band Widths]] — CONTAINS: eq. (8), Lemma 3.5, Theorems 3.4-3.5 (local) with proof, Theorems 3.6-3.7 (global flat/linear), Hölder class definition, Theorem 3.8 with proof, rate table at $n=1000,2000,10000$.
- [[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]] — CONTAINS: fold-averaged estimator, $\sigma_0$, $\eta_0$, $\hat\Sigma_{n,v}$, GLS standard errors, decomposition of the multiscale term, Lemmas 4.1-4.4, Makarov critical value, bands, Theorem 4.1, Remark 4.2, practical recipe, DML2 note, Makarov-conservativeness example.
- [[Doss VandenBerg 2026 - Simulations and Nurse Staffing Application]] — CONTAINS: simulation DGP and $\theta_1,\theta_2,\theta_3$, implementation choices, coverage results, qualitative band-length patterns, nurse-staffing data, covariates, nuisance fitting, grid, Figure 3 reading, no-constant test, media translation.

## Sources
- [[raw/2611.33440 Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves.md]] — arXiv:2611.33440v1 (24 Nov 2026), 71 pp.; main text pp. 1-29 read in full, proofs (pp. 34-71) not read beyond p. 34. Sole source.

## See Also
- [[Causal Machine Learning - Overview]], [[DML Estimators for ATE and the Interactive Model]] — scalar-effect siblings in this cluster.
- [[Shape (Saturation) Effects]], [[Shape of the Marketing Response Function]] — where monotone and concave response curves come from in marketing.
- [[Simultaneous Inference via Multiplier Bootstrap]] — another simultaneous-band construction in the vault.
