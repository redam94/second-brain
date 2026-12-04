---
title: "Doss VandenBerg 2026 - Simulations and Nurse Staffing Application"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/dose-response
  - type/application
  - doc/paper
source: "[[raw/2611.33440 Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves.md]]"
source_location: "Sec. 5, Figs. 1-2, pp. 24-27; Sec. 6, Fig. 3, pp. 27-29"
date_ingested: 2026-12-03
folder: "Econometrics/Causal Machine Learning/Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves"
doc_type: paper
status: ingested
depends_on:
  - "[[Doss VandenBerg 2026 - Causal Bands with Cross-Fitting]]"
  - "[[Doss VandenBerg 2026 - Adaptivity of Band Widths]]"
used_by: []
aliases:
  - nurse staffing readmission penalty dose-response
  - Doss VandenBerg simulation study
---

# Doss VandenBerg 2026 - Simulations and Nurse Staffing Application

> [!summary]
> In simulations with four confounders, a truncated-normal continuous treatment on $[0,5]$ and three monotone or convex target curves ($n=1000,2000$; $10^4$ replications), nominal 95% causal bands covered the true curve 99% to 99.7% of the time, more conservatively when the estimators are biased (curves with kinks), and were visibly narrower where the curve is flat (monotone) or linear (convex). In the application, monotone (nonincreasing) bands for the effect of average nurse staffing hours per patient day on a hospital's chance of a CMS readmission penalty admit no constant curve, so they show a significant staffing effect without assuming a parametric dose-response form.

## Overview

The simulation design follows Kennedy et al. (2017) and Doss et al. (2024); the data application revisits McHugh, Berez & Small (2013), also analysed in Kennedy et al. (2017), Doss et al. (2024) and Doss (2026).

## Main Content

### Simulation design (Sec. 5)

$$
\mathbf L=(L_1,\dots,L_4)^T\sim N(0,\mathbf I_4),\qquad A\mid\mathbf L\sim N\big(2.5+\lambda(\mathbf L),2^2\big)\text{ truncated to }[0,5],\qquad\lambda(\mathbf L)=s(L_1+L_2-L_3-L_4),
$$

$$
Y\mid\mathbf L,A\sim N\big(\mu(\mathbf L,A),0.5^2\big),\qquad\mu(\mathbf L,A)=2\lambda(\mathbf L)-sA(L_1+L_3)+\theta(A),
$$

with confounding strength $s=0.05$, so $\theta(a)=\mathbb E[Y^a]$. Target curves:

- $\theta_1(a)=(a-2.5)^2\,\mathbb 1\{a>2.5\}$: flat then rising; used for both monotone and convex bands.
- $\theta_2$ (monotone): $4(a-1)$ for $a\le1$, $1$ on $(1,3)$, $(a-2)^2$ for $a\ge3$.
- $\theta_3$ (convex): $2(a-1)^2$ for $a\le1$, $a-1$ on $(1,3)$, $\frac13(a-2)^3+\frac53$ for $a\ge3$. Note $\theta_2=\theta_3'$.

**Implementation.**
- Quantiles of the multiscale variation by Monte Carlo. A relatively large change in the parameters (notably the relative size of $\sigma_0$ and $\eta_0$) was needed to change their distribution noticeably, so the authors expect bootstrapping to be stable.
- Parametric nuisance fits on each fold: $\hat g_v$ from a linear regression of $A$ on $\mathbf L$ with a normal density whose SD is the regression standard error; units with $\hat g_v(A\mid\mathbf L)<0.1$ dropped.
- Marginal density for pseudo-outcomes $\hat\omega_{-v}(a)=\frac1n\sum_i\hat\pi_{-v}(a\mid\mathbf L_{i,v})$; for the monotone reweighting $f=\hat\omega$, a kernel density estimate.
- 200 treatment values evenly spaced on $[0,5]$; 200 bandwidths exponentially spaced from $1/n$ to $5$.

**Results.**

| Finding | Detail |
|---|---|
| Coverage | between 0.99 and 0.997 in all cases, at nominal 0.95, attributed to the conservative Makarov bounds |
| More conservative for $\theta_2,\theta_3$ | their estimators are biased (kinks); $\theta_1$'s are not |
| Adaptivity visible | tighter bands where the monotone curve is flatter or the convex curve more linear |
| Band length vs $n$ | the $n=2000$ median length lies below the $n=1000$ curve throughout (Figs. 1-2, right panels) |

Qualitative reading of the figures (shapes only, no values reported in the text): median band length is U-shaped in the treatment for $\theta_1$, large near $a=0$ and $a=5$ and smallest in the flat middle; for monotone $\theta_2$ it is high on the rising segment below $a=1$, spikes at the kink at $a=1$, is smallest on the flat stretch $(1,3)$, and grows again after $a=3$; for convex $\theta_3$ it is smallest on the linear stretch $(1,3)$.

### Nurse staffing and readmission penalties (Sec. 6)

- **Question** (Kennedy et al. 2017): the causal effect of nurse staffing on how likely a hospital is to be penalised by the Centers for Medicare and Medicaid Services (CMS) for excess readmissions.
- **Outcome** $Y$: indicator that the hospital was penalised.
- **Treatment** $A$: average nurse staffing hours per patient day (registered nursing hours divided by inpatient days); hospitals restricted to $4\le A\le30$, as in Doss (2026).
- **Covariates** $\mathbf L$, nine possible confounders: number of beds, teaching intensity, non-profit status, rural vs urban, proportion of patients on Medicaid, average patient socioeconomic status, market competition, skilled nursing facility, and whether open heart or organ transplant surgery is performed. Patient race proportion and operating margin, used by McHugh et al. and Kennedy et al., were not available.
- **Shape**: monotone, because more staffing should not raise the chance of a penalty (nonincreasing, handled via $-\theta$).
- **Nuisances**: Super Learner (van der Laan, Polley & Hubbard 2007) for $\hat\mu_v$ (trained on the other folds, predicted for each $(A,\mathbf L)$ in fold $v$); for $\hat g_v$, Super Learner predicts the mean and variance of $A\mid\mathbf L$, a kernel density estimator then gives $\pi_0$, and $\omega_0$ is estimated by averaging $\hat\pi_{-v}(a\mid\mathbf L)$ over $\mathbf L$; units with $\hat g<0.1$ dropped.
- **Variant**: DML2-style, with splitting used for the pseudo-outcomes and their covariance but not in the band construction.
- **Grid**: 100 evenly spaced locations from 6 to 28 hours; 100 bandwidths exponentially spaced from 0.2 to 24.

**Result (Fig. 3).** The 95% simultaneous bands are shown with an isotonic least-squares estimator and the 95% pointwise intervals of Doss (2026). As in Doss et al. (2024), the data show a significant relationship: **no constant treatment curve fits between the bands**. The bands follow the least-squares estimate reasonably closely. Read from the figure (approximate): the isotonic estimate is about 0.89 at low staffing and steps down to about 0.68 above roughly 26 hours; the lower band near 6 to 8 hours (about 0.84) sits above the upper band near 28 hours (about 0.83), which is what rules out a constant; the simultaneous bands are wider than the pointwise intervals everywhere, and very wide below about 8 hours. The estimate and pointwise intervals differ slightly from Doss (2026) because the sample split is random. The number of hospitals is not stated in the main text.

## Examples

> [!example] Example: Reading the "no constant fits" test off a band
> A constant curve $\theta\equiv c$ lies inside the bands only if $c\ge\sup_t\hat\ell(t)$ and $c\le\inf_t\hat u(t)$. Using the approximate values read from Figure 3, $\sup_t\hat\ell\approx0.84$ (left end) and $\inf_t\hat u\approx0.83$ (right end); since $0.84>0.83$, no $c$ works, and the hypothesis of no staffing effect is rejected at the 5% level with the bands' simultaneous guarantee. The margin is thin here (and the figure reading is approximate): the comparison is between the two ends of the treatment range, where bands are widest.

> [!example] Example: The same test for a media response curve
> Replace hospitals by geos, staffing hours by weekly spend per capita and the penalty by sales per capita, with covariates for market size and seasonality of demand. A concave (nondecreasing) constraint applies. If $\sup_t\hat\ell(t)>\inf_t\hat u(t)$, spend has a non-zero effect somewhere in the observed range. If in addition the band above some spend level $t_0$ is narrow and contains a constant, the data show saturation beyond $t_0$ without assuming a Hill curve, which is the question the PyMC Challenges notebook [E135_where_spend_stops_paying](https://redam94.github.io/pymc-challenges/examples/E135_where_spend_stops_paying.html) poses. This is an illustrative translation, not an analysis in the paper.

## Connections

- The MMM saturation framing: [[Shape (Saturation) Effects]], [[ROAS, mROAS, and Optimal Media Mix]].
- Observational ad-spend effects with DML: [[Dillon et al - Observed Confounding and Double ML for Ad Spend]].
- Overlap trimming at $\hat g<0.1$ parallels propensity trimming for binary treatments: [[Common Support and Overlap]].

## See Also

- [[Doss VandenBerg 2026 - Shape-Constrained Bands for Treatment Curves - Overview]]
