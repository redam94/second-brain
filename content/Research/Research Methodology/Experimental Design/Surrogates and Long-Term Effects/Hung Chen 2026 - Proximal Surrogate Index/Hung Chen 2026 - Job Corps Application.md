---
title: "Hung Chen 2026 - Job Corps Application"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/application
  - doc/paper
source: "[[raw/2601.17712 Hung Chen 2026 - Proximal Surrogate Index.md]]"
source_location: "Sec. 6 with footnote 1, Table 3 and Table 4, pp. 14-16"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Hung Chen 2026 - Proximal Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]]"
  - "[[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]]"
used_by: []
aliases:
  - Job Corps proximal surrogate check
  - Job Corps surrogate index benchmark
---

# Hung Chen 2026 - Job Corps Application

> [!summary]
> The Job Corps randomised evaluation is split at random into an "experimental" half with the year-4 outcome hidden and an "observational" half with treatment hidden, so the true effect is known. Surrogates are year-2 and year-3 earnings and employment; proxies are GED possession ($W$) and English as mother tongue ($Z$). The standard surrogate index estimates less than half of the experimental effect on weekly earnings (7.05 against 15.30) and under a third on weeks employed (0.80 against 2.87); adding the proxies as covariates barely changes this. A linear proximal outcome bridge gives 16.43 and 3.50, close to the benchmark, with larger standard errors. A diagnostic regression shows that Surrogacy fails in the raw data and that instrumenting the proxy removes the residual treatment effect.

## Overview

The design is a LaLonde-style benchmark: start from a randomised evaluation, mask parts of it, and see which estimator recovers the experimental answer. Because the two samples are random halves of one experiment, Comparability and transportability hold by construction, so the exercise isolates failure of Surrogacy from unobserved confounding.

## Main Content

### Data and variables

- **Programme.** Job Corps, a large US randomised evaluation of job training for disadvantaged youth (Schochet et al. 2001, 2008). Data from the `causalweight` R package (paper's footnote 1).
- **Split.** Random partition into E (long-term outcome masked) and O (treatment masked). Sample sizes are not given in the parts read.

| Role | Variable |
|---|---|
| Treatment $A$ | random assignment to Job Corps |
| Long-term outcome $Y$ | weekly earnings in year 4; proportion of weeks employed in year 4 (two separate analyses) |
| Surrogates $S$ | the same two measures in years 2 and 3 |
| Outcome-aligned proxy $W$ | possession of a GED degree |
| Surrogate-aligned proxy $Z$ | English as mother tongue |
| Covariates $X$ | age, gender, race, education level, pre-programme earnings |

Both proxies are determined before treatment and are argued to carry information on $U$, such as cognitive skills and long-term career orientation.

### Methods compared

1. **RCT benchmark.** Regress $Y$ on $(1,A,X)$ in E, using the unmasked outcome.
2. **Naive (1), standard surrogate index.** Regress $Y$ on $(1,S,X)$ in O, predict $Y$ in E, regress the prediction on $(1,A,X)$.
3. **Naive (2).** As (1), with $W$ and $Z$ added as covariates in both regressions.
4. **Proposed.** Fit a linear outcome bridge $h(W,S,X;\beta)$ in O (solving Eq. 13 with $Z$ as the instrument-like proxy), predict in E, regress on $(1,A,X)$: the $\hat\tau_{\text{OB-OR}}$ estimator with linear nuisances.

Standard errors are plug-in sandwich standard errors from a joint GMM system; $p$-values are two-sided Wald tests.

### Results (Table 3)

| Method | Weekly earnings, year 4 | $p$ | Weeks employed, year 4 | $p$ |
|---|---|---|---|---|
| RCT | 15.30 (5.49) | 0.005 | 2.87 (1.14) | 0.012 |
| Naive (1) | 7.05 (3.70) | 0.057 | 0.80 (0.67) | 0.233 |
| Naive (2) | 7.30 (3.69) | 0.048 | 0.84 (0.67) | 0.210 |
| Proposed | 16.43 (7.92) | 0.038 | 3.50 (1.96) | 0.074 |

Units as printed; the paper does not state them in the parts read (earnings presumably in dollars per week; the employment values look like percentage points, not proportions).

**Derived comparisons (own arithmetic, not in the paper).**

| | Ratio to RCT, earnings | Ratio to RCT, weeks | Normal 95% interval, earnings | Normal 95% interval, weeks |
|---|---|---|---|---|
| RCT | 1.00 | 1.00 | 4.5 to 26.1 | 0.6 to 5.1 |
| Naive (1) | 0.46 | 0.28 | -0.2 to 14.3 | -0.5 to 2.1 |
| Naive (2) | 0.48 | 0.29 | 0.1 to 14.5 | -0.5 to 2.2 |
| Proposed | 1.07 | 1.22 | 0.9 to 32.0 | -0.3 to 7.3 |

All four naive intervals exclude the RCT point estimate; the proposed intervals contain it, but are wide.

### Why the index underestimates

- Job Corps participation temporarily suppresses short-term earnings and employment (participants train instead of working; Schochet et al. 2008), so the treatment effect on $S$ is negative or small while the effect on $Y$ is positive.
- Latent ability $U$ raises both $S$ and $Y$. In O, this adds a positive bias to the $S$-$Y$ slope and masks a negative structural relation (forgone short-term earnings as investment).
- The proxies let the bridge separate "low earnings because of training" from "low earnings because of low ability".

### Diagnostic (Table 4, experimental sample with outcomes)

| Regression | Weekly earnings: coefficient on $A$ | $p$ | Weeks employed: coefficient on $A$ | $p$ |
|---|---|---|---|---|
| OLS of $Y$ on $(1,A,S,X)$ | 8.603 (4.286) | 0.045 | 2.117 (0.933) | 0.023 |
| IV: $W$ instrumented by $Z$, controls $(1,A,S,X)$ | -0.125 (9.465) | 0.989 | 0.546 (1.848) | 0.768 |

Heteroskedasticity-robust standard errors, two-sided $t$-tests. A significant coefficient on $A$ given $S$ in OLS means Surrogacy fails in the data; once the instrumented proxy enters, the residual effect of $A$ is small and insignificant, consistent with the proxies capturing the confounder.

## Examples

> [!example] Example: reading the diagnostic as a pre-check (illustrative, not from the paper)
> **When possible.** Any validation set where treatment, surrogates and long-term outcome are all observed (an old long-running test, a holdout) allows the Table 4 check.
>
> **Step 1.** Regress the long-term outcome on treatment, surrogates and covariates. A material treatment coefficient flags Surrogacy failure.
>
> **Step 2.** Add the outcome-aligned proxy, instrumented by the surrogate-aligned proxy. If the treatment coefficient collapses, the proxies plausibly capture the confounder and the proximal index is worth using; if not, a direct effect or weak proxies remain.

## Connections

- The estimator used: $\hat\tau_{\text{OB-OR}}$ in [[Hung Chen 2026 - Multiply Robust Estimation and Efficiency]], based on [[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]].
- The same benchmark idea for the standard index: [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]].
- Another LaLonde-style benchmark in the vault: [[Yang et al 2025 - LaLonde Case Study]].

## See Also

- [[Hung Chen 2026 - Confounded Surrogates and the Front-Door View]] — the panel (b) structure this application illustrates.
