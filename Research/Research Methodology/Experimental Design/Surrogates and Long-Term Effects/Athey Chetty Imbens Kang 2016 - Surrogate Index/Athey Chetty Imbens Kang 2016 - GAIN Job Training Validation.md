---
title: "Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/application
  - doc/paper
source: "[[raw/1603.09326 Athey Chetty Imbens Kang 2016 - Surrogate Index.md]]"
source_location: "Sec. 7 (Figs. 3-4, Tables 4-7, bounds and value of surrogacy), pp. 30-39; Sec. 8 Conclusion, pp. 39-40; Online App. A Table 8, p. 45; App. C Tables 9-10, pp. 74-75"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Athey Chetty Imbens Kang 2016 - Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]]"
used_by:
  - "[[Hung Chen 2026 - Job Corps Application]]"
aliases:
  - GAIN surrogate index application
  - Riverside GAIN surrogate validation
---

# Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation

> [!summary]
> In the Riverside arm of California's GAIN welfare-to-work experiment, the long-term effect over nine years is known (0.064 in mean quarterly employment, \$249 in mean quarterly earnings). Hiding it and imputing it from a surrogate index fitted on three other counties, the index, score and influence-function estimators land within two standard errors of the benchmark after five quarters, while the naive short-term effect needs more than 25 quarters. Six quarters of surrogates give standard errors of about 0.006 against 0.012 for the benchmark. Direct tests support Surrogacy after about three quarters but reject Comparability, and the worst-case bounds are wide.

## Overview

The design follows LaLonde (1986): an experiment whose long-term answer is known is used to test a method that would be needed when it is not.

## Main Content

### Data and design (Sec. 7, 7.1)

- **GAIN** (Greater Avenues to Independence): a 1980s California programme for welfare (AFDC) recipients, evaluated by MDRC in randomised trials in six counties (Riccio et al. 1989; Friedlander and Robins 1995; Hotz, Imbens and Klerman 2006).
- Four counties have 36 quarters (nine years) of employment, earnings (1999 dollars) and aid from the UI records.
- **Experimental sample:** Riverside, 4,405 treated and 1,040 controls (5,445). Riverside had the largest effects and a "jobs first" approach; the other sites emphasised human capital.
- **Observational sample:** Alameda, Los Angeles and San Diego pooled, $N_{\mathrm O}=13{,}725$, using only surrogates, pre-treatment variables and the outcome; treatment and location are discarded.
- **Primary outcomes:** the average of the 36 quarterly employment indicators, and of quarterly earnings.
- **Surrogates $S^t$:** employment, earnings and aid in each of the first $t$ quarters, with pre-treatment characteristics and lagged outcomes as $X$.
- **Benchmark:** 6.4 percentage points (s.e. 1.2) for employment and \$249 (s.e. \$84 in the text, \$83 in Table 5) for earnings.
- Effects were large early and then declined (Fig. 3).

### Estimates by number of surrogate quarters (Table 4, employment)

| $t$ | Naive effect on first $t$ quarters | Surrogate index | Surrogate score | Influence function |
|---|---|---|---|---|
| 1 | 0.049 (0.013) | 0.011 (0.003) | 0.010 (0.002) | 0.009 (0.003) |
| 3 | 0.104 (0.011) | 0.042 (0.004) | 0.043 (0.004) | 0.043 (0.004) |
| 6 | 0.117 (0.010) | 0.061 (0.006) | 0.063 (0.006) | 0.064 (0.006) |
| 12 | 0.108 (0.010) | 0.065 (0.007) | 0.071 (0.008) | 0.072 (0.008) |
| 24 | 0.085 (0.010) | 0.064 (0.009) | 0.070 (0.010) | 0.071 (0.010) |
| 36 | 0.064 (0.010) | 0.058 (0.009) | 0.065 (0.010) | 0.066 (0.010) |

Benchmark: 0.064 (0.012).

### Earnings (Table 5, \$ per quarter)

| $t$ | Naive | Surrogate index | Surrogate score | Influence function |
|---|---|---|---|---|
| 1 | 122.4 (28.9) | 41.8 (13.4) | 29.6 (9.5) | 20.3 (12.6) |
| 3 | 260.6 (31.8) | 154.5 (23.4) | 186.8 (24.1) | 177.0 (24.9) |
| 6 | 327.1 (36.6) | 238.8 (31.5) | 279.7 (32.5) | 270.1 (32.9) |
| 12 | 353.9 (41.3) | 249.1 (39.4) | 306.8 (42.9) | 296.0 (43.6) |
| 24 | 322.2 (46.5) | 241.0 (49.8) | 298.3 (49.7) | 288.8 (50.8) |
| 36 | 249.1 (50.0) | 210.9 (50.2) | 276.6 (51.4) | 268.4 (52.5) |

Benchmark: \$249 (83).

- The naive short-run effect overshoots because early effects were larger than late ones; it needs more than 25 quarters to come within two standard errors of the benchmark.
- All three surrogate estimators are within two standard errors with five quarters, for both outcomes (Fig. 4 plots all 36 values of $t$).
- With few quarters the index understates the effect: one quarter of data cannot reveal the persistence of the gain.

### Testing the assumptions (Sec. 7.3.2, Tables 6-7)

**Surrogacy test.** In Riverside only (where $Y$ is in fact observed), regress the primary outcome on $X$, $S^t$ and the treatment indicator; a nonzero treatment coefficient means a direct effect.

**Comparability test.** Pool the samples and regress the outcome on $S^t$, $X$ and an experimental-sample indicator; a nonzero indicator coefficient means the outcome-surrogate relation differs.

| $t$ | Surrogacy, employment: coef (se) t | Comparability, employment: coef (se) t | Surrogacy, earnings: t | Comparability, earnings: t |
|---|---|---|---|---|
| 1 | 0.052 (0.010) 5.4 | 0.008 (0.005) 1.7 | 3.7 | -1.4 |
| 3 | 0.024 (0.009) 2.6 | -0.006 (0.004) -1.5 | 2.0 | -3.1 |
| 6 | 0.004 (0.008) 0.5 | -0.011 (0.004) -3.0 | 0.3 | -3.6 |
| 12 | -0.004 (0.006) -0.7 | -0.015 (0.003) -5.0 | -0.6 | -4.2 |
| 24 | -0.005 (0.003) -1.8 | -0.005 (0.001) -3.6 | -1.5 | -4.1 |
| 35 | 0.000 (0.000) -2.0 | 0.000 (0.000) -0.8 | -0.5 | -0.8 |

- Surrogacy is rejected only for $t\le 3$; after that most t-statistics are below 2 and the few above are small coefficients.
- The comparability coefficients shrink after $t=12$ but stay significant even with many quarters. (The paper's text says this indicates "a violation of Surrogacy"; from the test's construction it is Comparability that is rejected.)

### Bounds and the value of Surrogacy (Sec. 7.3)

- Bounds with six quarters, binary employment: without Surrogacy $[-0.186,0.124]$, uninformative because the data cannot estimate the direct effect; without Comparability $[-0.076,0.194]$, wide because treatment moves the surrogates strongly (see [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]]).
- Value of Surrogacy in Riverside with six quarters (Theorem 3): $\sqrt{\mathbb V_{\mathrm s}}=0.33\sqrt{\mathbb V_{\mathrm{ns}}}$.

### Conclusions the authors draw (Sec. 8)

- The workflow: estimate a surrogate index (parametric or not), then the treatment effect on it; check with held-out intermediate outcomes; report bias bounds.
- Surrogates help even when the long-term outcome is observable, especially when it is rare or noisy.
- In GAIN, short-term earnings and employment would have sped up detection by several years and raised precision substantially, and a single index predicted the heterogeneity in long-term effects across sites.
- They propose a public library of surrogate indices that can be reused across experiments.

## Examples

> [!example] Example: the arithmetic of "six quarters"
> **Benchmark.** 0.064 (0.012) after nine years.
>
> **Naive at six quarters.** 0.117 (0.010): the early gain, which later faded, is taken for the long-run gain.
>
> **Influence-function estimate at six quarters.** 0.064 (0.006): the index has learnt, from the other counties, how much of a six-quarter employment gain persists.
>
> **Reading.** The PDF abstract cites a 35% reduction in standard errors from the first six quarters. The pages read do not show how that figure was computed; the table's 0.006 against the benchmark's 0.012 is a larger ratio, so the basis of the 35% is unverified here.

## Connections

- Estimators used: [[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]].
- The tests check [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]] directly.
- Fading early effects are the same pattern as carryover decay in [[Carryover (Adstock) Functional Forms]]; the naive short-run lift is the wrong long-run estimand, as in [[Estimands in Longitudinal Research]].
- [[Athey Chetty Imbens 2020 - Class Size and Graduation Application]] runs a parallel LaLonde-style check for the latent-unconfoundedness approach.

## See Also

- [[Zhang et al 2023 - Surrogate Index at Netflix - Overview]] — the same validation logic repeated over 200 online experiments.
