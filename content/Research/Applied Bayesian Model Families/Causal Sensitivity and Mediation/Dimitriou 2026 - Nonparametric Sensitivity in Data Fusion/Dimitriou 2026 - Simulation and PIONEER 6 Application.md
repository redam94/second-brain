---
title: "Dimitriou 2026 - Simulation and PIONEER 6 Application"
tags:
  - source/ingested
  - topic/causal-sensitivity
  - type/application
  - doc/paper
source: "[[raw/2611.37514 Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion.md]]"
source_location: "Sec. 4.1-4.2, Figs. 2-3, pp. 11-15; Web Appendix D, Fig. 4, pp. 27-28"
date_ingested: 2026-12-03
folder: "Applied Bayesian Model Families/Causal Sensitivity and Mediation/Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion"
doc_type: paper
status: ingested
depends_on:
  - "[[Dimitriou 2026 - Observational-Only Posterior and the OSM]]"
  - "[[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]]"
  - "[[Dimitriou 2026 - Bias Identification and Tipping Points]]"
used_by:
  - "[[Dimitriou 2026 - Discussion Limitations and Marketing Use]]"
aliases:
  - PIONEER 6 semaglutide sensitivity analysis
  - Causal-ICM simulation study
---

# Dimitriou 2026 - Simulation and PIONEER 6 Application

> [!summary]
> In a simulation with a known unmeasured confounder ($n_{\mathrm o}=5000$, $n_{\mathrm e}=50$, true ATE $0.2$), the OSM tipping point is $\delta^*\approx0.48$, observational-only Causal-ICM tips at $\rho^*\approx0.96$, and data-fusion Causal-ICM at $\rho^*\approx0.86$; the fusion band contains the true ATE only for $\rho\le0.95$. In a synthetic PIONEER 6 trial plus US claims example for oral semaglutide on HbA1c, the ATE credible band excludes zero for every $\rho\in[0,1]$, moving from about $-0.85$ at full pooling to $-0.73$ at the trial-only end, so there is no tipping point.

## Overview

Section 4 shows what the curves look like. The simulation isolates the comparison with the OSM; the semaglutide example shows a case where the observational data add precision without being able to overturn the trial, and Appendix D shows that the claims data alone would have told a confused story.

## Main Content

### Simulation (Sec. 4.1, Fig. 2)

**Design.** $X,U\sim\mathcal N(0,1)$ independent; $X$ observed in both studies, $U$ in neither.

$$
A\mid X,U,S=\mathrm o\sim\text{Bernoulli}(\operatorname{expit}(\alpha_0+\alpha_xX+\alpha_uU)),\qquad A\mid X,U,S=\mathrm e\sim\text{Bernoulli}(0.5),
$$

$$
Y=\beta_0+\tau A+\beta_xX+\beta_uU+\varepsilon,\qquad \varepsilon\sim\mathcal N(0,\sigma_Y^2),
$$

with $(\alpha_0,\alpha_x,\alpha_u)=(1.0,0.8,1.0)$ and $(\beta_0,\tau,\beta_x,\beta_u,\sigma_Y)=(0,0.2,1.0,1.0,1.0)$, $n_{\mathrm o}=5000$ observational and $n_{\mathrm e}=50$ RCT units. Realised arms (Fig. 2 footer): observational control 1568 (31%), treated 3432 (69%); RCT control 30 (60%), treated 20 (40%). The outcome is centred by its pooled mean.

**Hyperparameters.** RBF kernel; covariates standardised with the RCT mean and SD; length scale by the median pairwise distance; signal variance by the empirical outcome variance; noise variance from linear-model residuals. Observational data set the hyperparameters for the observational-only posterior, RCT data for the fusion posterior. Fusion prior means are the RCT arm means; the observational-only prior mean for both arms is the overall observational mean, so as $\rho\to0$ the ATE posterior centres near zero.

**Comparison** (columns: $\mathbb E[Y(0)]$, $\mathbb E[Y(1)]$, ATE; rows A OSM vs $\delta$, B observational-only Causal-ICM vs $\rho$, C data-fusion Causal-ICM vs $\rho$):

| Method | Behaviour | Tipping point |
|---|---|---|
| OSM | point estimate fixed, interval widens with $\delta$ | $\delta^*\approx0.48$ |
| Observational-only Causal-ICM | both estimate and interval move with $\rho$ | $\rho^*\approx0.96$, close to full pooling |
| Data-fusion Causal-ICM | posterior mean falls from about 1.0 at $\rho=1$ to about 0.6 at $\rho=0.80$ | $\rho^*\approx0.86$ |

The fusion result is more robust than the observational-only one, consistent with Propositions 3.4-3.5: a larger relaxation of treatment exchangeability is needed before the conclusion changes. Panels C1-C3 also show the RCT-only estimate ($\rho=0$, with 95% CI). The data-fusion band contains the true ATE only for $\rho\le0.95$: at full pooling the confounded observational estimate (about 1.0 against a truth of 0.2) dominates.

### PIONEER 6 and claims data (Sec. 4.2, Fig. 3)

**Data.** Synthetic versions of the PIONEER 6 randomised, double-blind cardiovascular safety trial of oral semaglutide (HbA1c recorded after one year) and of a large US health-claims database ($S=\mathrm o$), generated with the frengression method (Yang et al. 2026) to reproduce key characteristics of the real data. Outcome: HbA1c at one-year follow-up. Adjustment covariates available in both: sex, age, obesity history, diabetes, antihypertensive and lipid-lowering medication, baseline HbA1c, HDL and LDL cholesterol, serum creatinine. Target population: the trial population. The authors stress the analysis illustrates the method and is not clinical evidence.

**Sample sizes (Fig. 3):**

| Group | RCT (control / treatment) | Claims (control / treatment) |
|---|---|---|
| Full sample | n=2,922 (1,471 / 1,451) | n=8,907 (8,694 / 213) |
| Baseline HbA1c < 5.7 | n=68 (36 / 32) | n=216 (213 / 3) |
| Baseline HbA1c ≥ 5.7 | n=2,854 (1,435 / 1,419) | n=8,691 (8,481 / 210) |

**Hyperparameters.** For the observational-only posterior, two independent GPs (one per arm) fitted to claims data by marginal likelihood, with inducing points (Titsias 2009) for speed. For fusion, the same two GPs fitted to the full RCT data, tying hyperparameters to the randomised data; refitted within each subgroup. Subgroups split at the clinical HbA1c threshold of 5.7% (non-diabetic vs prediabetic); not prespecified, exploratory.

**Results.**
- The 95% credible band of the ATE excludes zero for every $\rho\in[0,1]$ in the full sample and in both subgroups: no tipping point.
- Full sample: ATE posterior mean moves from approximately $-0.85$ at $\rho=1$ to $-0.73$ at $\rho=0$; the latter is consistent with the original trial. Moving toward full pooling shifts the estimate further from zero and narrows the band, so the claims data strengthen the trial's conclusion.
- HbA1c ≥ 5.7 drives the result: approximately $-0.87$ to $-0.74$.
- HbA1c < 5.7: much smaller effect, $-0.10$ at $\rho=1$ and $-0.11$ at $\rho=0$, with the band close to zero, reflecting a smaller effect and fewer patients.
- In all rows the posterior mean and band change sharply between $\rho=1$ and $\rho=0.99$ and are nearly flat below: conclusions are insensitive to departures from no unmeasured confounding.

### Observational data alone (Appendix D, Fig. 4)

Claims data only, OSM vs observational-only Causal-ICM:
- **HbA1c < 5.7.** The methods disagree. The OSM's ATE point estimate is zero at $\delta=0$, tipping point $\delta^*\approx0.00$; observational-only Causal-ICM gives about $-0.52$ at $\rho=1$ with band $[-0.79,-0.24]$, shrinking to zero as $\rho$ falls, with tipping point $\rho^*\approx0.95$. Only 3 of the 216 claims patients are treated, so the OSM's random forest cannot split on treatment, and the treated-arm GP rests on three observations.
- **HbA1c ≥ 5.7.** The OSM again tips immediately ($\delta^*\approx0.01$); the Causal-ICM band widens rapidly, from roughly $[-0.1,0.3]$ at $\rho=1$ to $[-4.4,4.4]$ at $\rho=0$, reflecting heterogeneity in the claims population.
- Conclusion: without the trial anchor the claims data give no usable evidence for HbA1c ≥ 5.7; the sharp Section 4.2 conclusions rely on combining the two. Adding the RCT identifies the effect in that subgroup and recovers the full-sample result.

## Examples

> [!example] Example: Reading the semaglutide curve as a decision
> At $\rho=0$ the full-sample ATE is about $-0.73$; at $\rho=1$ about $-0.85$. Since the band excludes zero at both ends and everywhere between, a reviewer who distrusts the claims data entirely and one who would pool them reach the same sign; they differ only in magnitude (about 0.12 HbA1c points) and precision. That is the best case for fusion: the observational data are additive, not decisive.

## Connections

- Compare the simulation evidence in [[Rosenman 2020 - Simulation Results]], where shrinkage toward a biased observational study is judged by MSE rather than by tipping points.
- The thin-treated-arm failure in the HbA1c < 5.7 claims subgroup is a positivity problem in the sense of [[Dimitriou 2026 - Setup Assumptions and Confounding Bias|A5]]; see also [[Degtiar 2023 - Assessing Dissimilarity Between Study and Target]].

## See Also

- [[Dimitriou 2026 - Bias Identification and Tipping Points]] — how $\rho^*$ is computed.
- [[Dimitriou 2026 - Discussion Limitations and Marketing Use]]
