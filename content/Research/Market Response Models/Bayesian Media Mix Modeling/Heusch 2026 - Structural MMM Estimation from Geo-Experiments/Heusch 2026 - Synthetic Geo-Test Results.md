---
title: "Heusch 2026 - Synthetic Geo-Test Results"
tags:
  - source/ingested
  - topic/market-response
  - topic/model-validation
  - type/example
  - doc/paper
source: "[[raw/2608.21128 Heusch 2026 - Structural MMM Estimation from Geo-Experiments.md]]"
source_location: "Sec. V.A-D, Tables II-III, Figs. 1 and 4-6, pp. 5-7; Appendix C.A, Table IV, p. 12"
date_ingested: 2026-12-03
folder: "Market Response Models/Bayesian Media Mix Modeling/Heusch 2026 - Structural MMM Estimation from Geo-Experiments"
doc_type: paper
status: ingested
depends_on:
  - "[[Heusch 2026 - Differencing Equation and Identification]]"
  - "[[Heusch 2026 - Data Preparation and Bayesian Model]]"
used_by:
  - "[[Heusch 2026 - Calibration Methods and MMM Integration]]"
aliases:
  - Heusch synthetic PLA results
  - lambda-beta identification ridge
---

# Heusch 2026 - Synthetic Geo-Test Results

> [!summary]
> On a synthetic three-year online retailer whose budgets respond to expected demand and whose bidding chases performance, the PLA channel has true ROAS 4.20x. An observational MMM with standard controls estimates 10.66x, and one given the true confounders still 8.45x; both 90% intervals exclude the truth. The structural estimator on two pooled geo-tests gives 4.31x [3.87, 4.74] and on four 4.14x [3.77, 4.51], with every true parameter inside its interval. Adstock is pinned down by the transitions into and out of the dark period; $\lambda$ and $\beta$ trade off along a ridge (correlation -0.68), but the response curve and ROAS over the tested spend range are tightly identified. Results barely move under other priors.

## Overview

Section V demonstrates the method where the truth is known. The data come from a companion paper (Heusch 2026, arXiv:2608.21130) whose notebook generates the exact dataset; all values are fictional but set within the range of industry benchmarks.

## Main Content

### The synthetic world (Sec. V.A, p. 5)

- An online retailer with three channels (paid search, social media, TV) over 156 weeks, with realistic seasonality and trends.
- **Endogenous allocation**: budgets respond to expected demand, and algorithmic bidding chases performance signals.
- True saturation and adstock with known parameters. For the PLA channel:

| Parameter | True value | On the estimation scale |
|---|---|---|
| $\alpha$ | 0.2 (20% weekly carryover) | 0.20 (scale-free) |
| $\lambda$ | 0.008 per thousand euros of adstocked spend; half-saturation at roughly EUR 137K weekly adstocked spend | 1.71 |
| $\beta$ | 1,100 (thousands of euros per unit of saturated adstock) | 0.18 |
| ROAS | 4.20x | |

### The four geo-tests (Sec. V.B, pp. 5-6)

| Test | Weeks | Spend level (mean control-group PLA spend per week) |
|---|---|---|
| Test 1 | 20-23 | low (EUR 54K) |
| Test 2 | 55-58 | high (EUR 129K) |
| Test 3 | 100-103 | moderate (EUR 64K) |
| Test 4 | 140-143 | low-to-moderate (EUR 57K) |

Each test has 4 pre-test weeks, 4 test weeks with PLA set to zero in the treatment group, and 8 cooldown weeks. Estimation uses all 16 weeks of every test, with lagged spends taken from the full spend history, so the gap-opening and gap-closing transitions enter the likelihood. Together the tests probe adstocked spend from roughly EUR 43K to EUR 194K a week. The groups are simulated at country scale, so the rescaling step of Section IV is not needed.

### ROAS (Sec. V.C, Table II, p. 6)

| Method | ROAS | 90% CI | True value in CI? |
|---|---|---|---|
| True ROAS | 4.20x | | |
| MMM (realistic) | 10.66x | [6.99, 14.42] | No |
| MMM (oracle ctrl.) | 8.45x | [6.97, 9.82] | No |
| Structural (2 tests) | 4.31x | [3.87, 4.74] | Yes |
| Structural (4 tests) | 4.14x | [3.77, 4.51] | Yes |

Both observational benchmarks are fitted on the full three years.

- **Realistic** controls: the observed promotion dummy, the observed promotional price level and three annual Fourier harmonics, "the standard seasonal controls in Robyn, Meridian, and pymc-marketing".
- **Oracle** controls: the true promotion state, true price level, seasonal component, product-quality drift and market sentiment, "covariates no practitioner possesses, providing an upper bound on what better controls could achieve."

The realistic MMM overstates ROAS by about 2.5 times, and even the oracle about doubles it with an interval that excludes the truth. Two mechanisms survive perfect controls: the bidding algorithm reacts to realised weekly performance, including its random part, and the true baseline combines its components multiplicatively while the controls enter linearly. For the structural estimator precision improves as tests are pooled, but two tests already give accurate point estimates.

### Parameters (Sec. V.D, Table III, pp. 6-7)

| Method | $\alpha$ (adstock) | $\lambda$ (saturation) | $\beta$ (effectiveness) |
|---|---|---|---|
| True | 0.20 | 1.71 | 0.18 |
| Structural (2 tests) | 0.18 [0.08, 0.29] | 2.28 [0.91, 3.48] | 0.17 [0.11, 0.32] |
| Structural (4 tests) | 0.19 [0.09, 0.28] | 1.94 [0.65, 3.10] | 0.20 [0.11, 0.44] |
| MMM (realistic) | 0.50 [0.37, 0.62] | 1.27 [0.38, 2.62] | 0.86 [0.30, 2.03] |

Brackets are 90% credible intervals on the estimation scale: $\alpha$ is scale-free, $\lambda$ is multiplied by the maximum weekly PLA spend (EUR 214K) and $\beta$ is divided by the maximum weekly sales (EUR 6.03M).

> [!theorem] Theorem: What geo-test time series identify (Heusch 2026, Sec. V.D, Figs. 4-6; empirical)
> In the four-test structural fit, the adstock posterior centres almost exactly on the truth (0.19 against 0.20) because "the information lives in the pre-period and transition weeks of each test, which enter the likelihood in full." $\lambda$ and $\beta$ are individually wider because they trade off along a ridge (posterior correlation -0.68): over the tested spend range a flatter curve with a larger coefficient gives nearly the same response as a steeper curve with a smaller one. "What the data pin down tightly is the ridge's joint implication—the response curve over the tested range, and the ROAS it implies—which is why the ROAS intervals of Section 5.3 are far narrower than the marginal parameter intervals."

^thm-heusch-ridge-identification

(The paper's "Section 5.3" is Section V.C in its own numbering.)

- **Fig. 4** shows the marginal posteriors: the structural fits (blue and orange) cover the true values; the observational MMM is clearly biased, most of all in adstock and effectiveness.
- **Fig. 5** plots posterior response curves against the true curve, with tick marks at the adstocked spend levels the tests probed: "Over that range the curve is tightly identified; beyond it, the draws fan out—an honest statement of what the experiments do and do not pin down."
- **Fig. 6** shows the pairwise joint posteriors: the $\alpha$ panels are compact (adstock is identified separately by the gap-opening and gap-closing transitions), while the $\lambda$-$\beta$ panel shows the ridge, whose invariant is the response curve of Fig. 5 and the ROAS it implies.
- The realistic MMM is badly biased in adstock (0.50 against 0.20) and effectiveness (several times the truth), and these biases together produce the inflated ROAS.

### Prior sensitivity (App. C.A, Table IV, p. 12)

| Prior set | $\alpha$ prior | $\lambda$ prior | ROAS (4 tests), 90% CI |
|---|---|---|---|
| Baseline | Beta(1,3) | Gamma(3,1) | 4.14 [3.77, 4.51] |
| Diffuse | Beta(1,1) | Gamma(1,0.5) | 4.07 [3.69, 4.44] |
| Informative | Beta(2,8) | Gamma(5,2) | 4.14 [3.82, 4.45] |

"Results are robust to reasonable prior variations: point estimates shift by less than 2%, and all credible intervals contain the true ROAS." On the other side, re-estimating the realistic MMM under the prior set of the companion blog series (Beta(2,1) on carryover, Gamma(2,1) on saturation, Normal(0, 0.5) on the media coefficients) leaves its bias intact (11.67x against 10.66x): "the endogeneity bias is likelihood-driven, not prior-driven."

## Examples

> [!example] Example: Checking the stated scales and the size of the bias
> - **Half-saturation.** $\mathrm{sat}(x;\lambda)=1/2$ when $e^{-\lambda x}=1/3$, i.e. $x=\ln 3/\lambda=1.0986/0.008\approx137$ thousand euros, matching the paper's stated half-saturation of roughly EUR 137K.
> - **Estimation scale.** $\lambda_{\text{scaled}}=0.008\times214\approx1.71$ and $\beta_{\text{scaled}}=1100/6030\approx0.18$, matching Table III's true row.
> - **Bias.** $10.66/4.20\approx2.54$ for the realistic MMM and $8.45/4.20\approx2.01$ for the oracle. The oracle removes $(10.66-8.45)/(10.66-4.20)\approx34\%$ of the excess ROAS; the other two thirds come from the mechanisms no control fixes.
> - **Pooling.** The 90% ROAS interval is $4.74-3.87=0.87$ wide with two tests and $4.51-3.77=0.74$ with four, about 15% narrower.

## Connections

- The observational-failure result this mirrors at user level: [[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]].
- Saturation-versus-effectiveness trade-offs in Bayesian MMM: [[Jin 2017 MMM - Prior Sensitivity Experiments on Beta and Half-Saturation]], [[Unidentified Parameters - Keeping the Answer on the Question]].
- Response curves and ROAS for budget decisions: [[ROAS, mROAS, and Optimal Media Mix]].
- The same pattern of many curves fitting equally but implying different ROAS: [[Chen Lim 2026 - Replicated Simulation Findings]].

## See Also

- [[Heusch 2026 - Calibration Methods and MMM Integration]] — what the paper concludes from these results and its limitations.
- [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]]
