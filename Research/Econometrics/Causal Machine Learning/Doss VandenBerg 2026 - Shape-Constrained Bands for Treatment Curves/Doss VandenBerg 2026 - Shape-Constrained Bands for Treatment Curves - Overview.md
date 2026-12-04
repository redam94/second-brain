---
title: "Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/treatment-effects
  - topic/dose-response
  - type/overview
  - doc/paper
source: "[[raw/2611.33440 Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves.md]]"
source_location: "Whole paper, arXiv:2611.33440v1, main text pp. 1-29 (Secs. 1-6, Figs. 1-3); proofs pp. 34-71 not read beyond p. 34"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves"
doc_type: paper
status: ingested
depends_on:
  - "[[Neyman Orthogonality]]"
  - "[[Cross-Fitting and Sample Splitting]]"
  - "[[Frequentist Causal Estimation]]"
used_by:
  - "[[Doss VandenBerg 2026 - Setup and Doubly Robust Pseudo-Outcomes]]"
  - "[[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]]"
aliases:
  - Doss VandenBerg 2026
  - Adaptive confidence bands for a continuous treatment effect curve under shape constraints
  - shape-constrained dose-response bands
---

# Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview

> [!summary]
> Doss & VandenBerg (arXiv 2026) build **simultaneous** confidence bands for the causal dose-response curve $\theta(a)=\mathbb E[Y^a]$ of a continuous treatment, assuming only that $\theta$ is monotone or convex (nonincreasing or concave by a sign flip) and that confounding is measured. They first extend Dümbgen's (2003) multiscale shape-constrained bands from the Gaussian white-noise model to random-design, heteroscedastic regression, which needs a local linear estimator for convex curves because Nadaraya-Watson's conditional bias can point the wrong way. The bands are honest (uniform over the shape class) and adapt: their width shrinks at the optimal sup-norm rate for the unknown local flatness or smoothness, down to $n^{-1/2}$ on flat (monotone) or linear (convex) stretches. They then run the same machinery on cross-fitted doubly robust pseudo-outcomes (Kennedy et al. 2017), valid when the two nuisance error rates multiply to $o((nh_{\max})^{-1/2})$. Simulated coverage at nominal 95% was 0.99 to 0.997; on hospital data the bands rule out a flat effect of nurse staffing on the chance of a readmission penalty.

## Overview

**Research question.** With a continuous treatment and observational data, how can one give a band $[\hat\ell(t),\hat u(t)]$ that contains the whole curve $\theta$ with probability at least $1-\alpha$, without the slow $(\log n)^{-1}$ convergence of extreme-value bands (Bickel-Rosenblatt) or the bias-handling compromises (under- or over-smoothing) of bootstrap bands? The paper's answer is to buy bias control with a shape assumption that is often natural in dose-response problems: more of the treatment never hurts (monotone), or returns diminish (concave).

**Position in the literature (Sec. 1.1, pp. 2-3).** Neyman-orthogonal estimation of continuous-treatment curves goes back to Kennedy et al. (2017). Westling, Gilbert & Carone (2020) estimate a monotone causal curve, Doss (2026) gives adaptive *pointwise* intervals for it, and Takatsu & Westling (2025) give the first valid simultaneous Neyman-orthogonal bands but without shape information or adaptation. This paper adds both.

**Why the mean and not the median (pp. 4-5).** Dümbgen & Johns (2004) and later work already allow random design for *median* bands, but the median is the wrong target for a binary outcome (the nurse-staffing response is binary); in the authors' preliminary simulations with light tails, mean bands were more than 60% shorter; convex median bands need $O(n^4)$ computation; and the Kennedy pseudo-outcome device does not carry over to the median directly.

## Main Content

### Contributions

1. **Non-causal bands for random design with heteroscedasticity** (Sec. 3.2): a Gaussian strong approximation of the kernel-estimator process, uniform in bandwidth, and coverage $\ge 1-\alpha+o(1)$ (Theorem 3.2) that is honest over the shape class (Remark 3.3). See [[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]].
2. **Kernel choice** (Sec. 3.3): one-sided linear kernels with Nadaraya-Watson for monotone curves; for convex curves a local linear estimator, which has nonpositive conditional bias with any nonnegative one-sided kernel (Lemma 3.4), and a checkable condition (Proposition 3.1) for the upper band that holds with probability tending to one for a symmetric kernel (Theorem 3.3). See [[Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands]].
3. **Adaptivity** (Sec. 3.4): local and global rates that match the white-noise optimum up to log factors (Theorems 3.4-3.8). See [[Doss VandenBerg 2026 - Adaptivity of Band Widths]].
4. **Causal bands** (Sec. 4): cross-fitted pseudo-outcomes, a covariance model for the within-fold dependence they create, Makarov-bound critical values, and Theorem 4.1. See [[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]].

The authors name Theorem 4.1, Theorem 3.2, the kernel results of Section 3.3 and Theorem 3.4 as the main theoretical contributions (p. 23).

### Headline numbers

| Item | Value | Where |
|---|---|---|
| Nominal level | 0.95 | Secs. 5-6 |
| Simulated coverage of the true $\theta$ | between 0.99 and 0.997 in all cases | Sec. 5, p. 27 |
| Simulation sizes | $n=1000$ and $2000$, $10^4$ replications | Sec. 5 |
| Fastest width rate (flat monotone / linear convex) | $O_p(n^{-1/2})$ | Theorems 3.4-3.7 |
| Hölder-$\beta$ width rate | $O_p\big((\log n/n)^{\beta/(2\beta+1)}\big)$ | Theorem 3.8 |
| Nurse staffing | no constant curve fits inside the bands | Sec. 6, Fig. 3 |

### Source Map

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1 (pp. 1-5) | motivation, literature on continuous treatments and on bands, contributions | this note |
| Sec. 2 (p. 5); Sec. 4.1 (pp. 16-20) | $\theta(a)=\mathbb E[Y^a]$, pseudo-outcome $\xi$, Assumptions I, D, S, E, cross-fitting | [[Doss VandenBerg 2026 - Setup and Doubly Robust Pseudo-Outcomes]] |
| Sec. 3.1-3.2 (pp. 6-11) | Dümbgen white-noise bands, random-design estimators, Lemmas 3.1-3.3, Theorems 3.1-3.2, honesty | [[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]] |
| Sec. 3.3 (pp. 12-13) | kernels (6), Remarks 3.4-3.5, Lemma 3.4, Proposition 3.1, Theorem 3.3 | [[Doss VandenBerg 2026 - Kernel Choice for Monotone and Convex Bands]] |
| Sec. 3.4 (pp. 14-16) | Lemma 3.5, Theorems 3.4-3.8 | [[Doss VandenBerg 2026 - Adaptivity of Band Widths]] |
| Sec. 4.2 (pp. 20-23) | causal multiscale terms, Lemmas 4.1-4.4, Makarov bounds, Theorem 4.1, Remark 4.2 | [[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]] |
| Secs. 5-6 (pp. 24-29), Figs. 1-3 | simulations; nurse staffing and readmission penalties | [[Doss VandenBerg 2026 - Simulations and Nurse Staffing Application]] |
| Secs. 7-14 (pp. 34-71) | proofs | not read beyond p. 34 |
| (not in paper) | reading for MMM response curves | the section below and [[Doss VandenBerg 2026 - Simulations and Nurse Staffing Application]] |

### Relevance to marketing measurement

A media response curve is a continuous-treatment dose-response curve: $\theta(a)$ is expected sales (or conversions) if spend were set to $a$. MMM practice almost always assumes it is nondecreasing and concave, which are exactly this paper's shape classes (concave via $-\theta$ convex), and spend is rarely randomised, so confounding by planned demand is the norm.

- **A band, not a parametric curve.** MMMs usually force a Hill or logistic form ([[Shape (Saturation) Effects]], [[Functional Forms in Marketing]]) and report pointwise intervals for its parameters. These bands assume only monotonicity or concavity and cover the whole curve at once, so statements like "the curve is flat beyond \$X" or "the marginal return at \$X is positive" can be read off the band with their simultaneous error rate intact.
- **Adaptivity is the saturation story.** Theorems 3.6-3.7 say the band is tightest, at rate $n^{-1/2}$, where a monotone curve is flat or a concave curve is linear. Saturated spend ranges are exactly the flat part, so the data can establish saturation sharply where it exists, rather than through the chosen functional form. That is the question behind [[ROAS, mROAS, and Optimal Media Mix|mROAS]]-based reallocation.
- **A test of "spend matters at all".** The application's argument transfers directly: if no constant function fits between the bands, the data reject a null dose-response, a simultaneous test that does not depend on a parametric saturation curve.
- **Where it does not transfer directly.** The theory is for i.i.d. units with a single treatment dimension and needs positivity of the spend density given covariates; weekly MMM data have carryover (adstock), autocorrelation and several correlated channels. The natural use is on cross-sectional or panel units (stores, geos, accounts) where spend varies for observed reasons, with the doubly robust pseudo-outcomes absorbing those reasons; compare the observational DML set-up for ad spend in [[Dillon et al - Observed Confounding and Double ML for Ad Spend]]. Bands are wide near the edges of the spend range and conservative overall (coverage 0.99+ at nominal 0.95).

**Worked example.** PyMC Challenges E135, "Where spend stops paying": [E135_where_spend_stops_paying](https://redam94.github.io/pymc-challenges/examples/E135_where_spend_stops_paying.html).

## Examples

See [[Doss VandenBerg 2026 - Multiscale Bands Under Random Design]] for the size of the multiscale penalty $\Gamma$ at different window widths and [[Doss VandenBerg 2026 - Adaptivity of Band Widths]] for the width rates at $n=1000$ and $2000$.

## Connections

- Orthogonal scores and the product-rate condition: [[Neyman Orthogonality]], [[DML Estimators for ATE and the Interactive Model]]; the pseudo-outcome is the continuous-treatment cousin of the AIPW score, see [[Q - The Common Structure of Doubly-Robust Estimators]].
- Cross-fitting and the DML2 variant used in the application: [[Cross-Fitting and Sample Splitting]].
- Other simultaneous bands in the vault: [[Simultaneous Inference via Multiplier Bootstrap]] (event-study ATT bands); forest confidence intervals in [[Asymptotic Normality and Inference for Forests]] are pointwise.
- Identification assumptions: [[Potential Outcomes Framework]], [[Conditional Independence Assumption]], [[Common Support and Overlap]].

## See Also

- [[Causal Machine Learning - Overview]] — the cluster this paper extends from scalar effects to whole curves.
- [[Shape of the Marketing Response Function]] — why concave and S-shaped response curves are expected.
