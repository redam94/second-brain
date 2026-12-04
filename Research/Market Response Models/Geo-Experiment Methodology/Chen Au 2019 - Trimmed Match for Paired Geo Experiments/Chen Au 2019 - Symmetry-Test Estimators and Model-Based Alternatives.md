---
title: "Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives"
tags:
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
  - type/method
  - doc/paper
source: "[[raw/1908.02922 Chen Au 2019 - Trimmed Match for Paired Geo Experiments.md]]"
source_location: "Sec. 2 Background, pp. 3-4; Sec. 4 Related work, Proposition 3, Eq. (4.1), pp. 7-8"
date_ingested: 2026-12-03
folder: "Market Response Models/Geo-Experiment Methodology/Chen Au 2019 - Trimmed Match for Paired Geo Experiments"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]]"
  - "[[Geo-Experiment Design and Power Analysis]]"
  - "[[Time-Based Regression Estimator for Geo Experiments]]"
used_by:
  - "[[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]]"
  - "[[Chen Au 2019 - Trim Rate Selection and Simulation Study]]"
aliases:
  - sign-test iROAS estimator
  - signed-rank iROAS estimator
  - Rosenbaum test-inversion estimator for iROAS
---

# Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives

> [!summary]
> Before Trimmed Match, geo experiments were analysed with model-based estimators (Geo-Based Regression and Time-Based Regression) whose assumptions, the authors argue, are hard to justify: GBR is sensitive to its weights and its second stage can suffer endogeneity, and TBR assumes an untestable stable pre/post relationship. Under the paper's symmetry result, distribution-free alternatives follow from inverting a binomial sign test or a Wilcoxon signed-rank test of symmetry of $\epsilon_i(\theta)$, in the spirit of Rosenbaum (1996, 2002). These are the benchmarks $\hat\theta^{(binom)}$ and $\hat\theta^{(rank)}$ used throughout the paper.

## Overview

Section 2 explains why the authors want an estimator that "does not rely on any fragile and untestable modeling assumptions", and Section 4 reviews the obvious distribution-free candidates. Both matter for reading the simulation and case-study tables, where these estimators are the comparison set.

## Main Content

### Model-based estimators in use (Sec. 2)

Geo experiments were by then a standard tool for causal measurement of online advertising at Google (Blake, Nosko and Tadelis 2015; Ye et al. 2016; Kalyanam et al. 2018). To the authors' knowledge, all prior work on estimating ad effectiveness from geo experiments was model-based:

- **Geo-Based Regression** (Vaver and Koehler 2011): a two-stage weighted linear regression. Stage 1 predicts each geo's potential control spend from pre-period spend using control geos. Stage 2 regresses the response on pre-period response and incremental spend (0 for control geos, observed minus predicted spend for treated geos), with weights for heteroscedasticity from geo size. The iROAS is the coefficient on incremental spend. See [[Geo-Experiment Design and Power Analysis]].
- **Time-Based Regression** (Kerman, Wang and Vaver 2017): for experiments with only a few geos, a constrained version of the Bayesian structural time series model of Brodersen et al. (2015), which models the treatment group's pre-period series from the control group's series and predicts the treatment group's counterfactual. See [[Time-Based Regression Estimator for Geo Experiments]].

**Critique.**

- GBR results can be quite sensitive to the choice of weights. Even if geo-level incremental spends were known, unlike more recent regression adjustment (Lin 2013) its second stage can suffer from endogeneity: incremental spend may correlate with the residual despite randomized assignment.
- Fitting heterogeneous geo-level effects on response and spend separately, parametrically or nonparametrically (e.g. Bloniarz et al. 2016; Wager and Athey 2018; Kunzel et al. 2019), needs larger samples, and budget constraints may break the independence the models assume.
- TBR assumes the linear relationship between treatment and control series is stable from the pre-period into the experiment. This is untestable and may fail under changing dynamics (the paper cites the COVID-19 pandemic as an extreme case). See [[TBR Design Sensitivity and the Stationarity Assumption]].

A method robust to these failures is especially desirable when it must run inside a product serving many geo experiments.

### Inverting tests of symmetry (Sec. 4)

A statistic of the form $\epsilon_i(\theta)=Y_i-\theta X_i$ was first proposed by Rosenbaum (1996, 2002) to generalise the instrumental-variable argument of Angrist, Imbens and Rubin (1996), in a different context and without interference. Let $M_n(\theta)$ be a statistic for testing symmetry of $\{\epsilon_i(\theta)\}$ about zero:

- binomial sign test:
$$
M_n(\theta)=\sum_{i=1}^n\Big(I\big(\epsilon_i(\theta)>0\big)-\tfrac12\Big);
$$
- Wilcoxon signed-rank test:
$$
M_n(\theta)=\sum_{i=1}^n\mathrm{sgn}\big(\epsilon_i(\theta)\big)\cdot\mathrm{rank}\big(|\epsilon_i(\theta)|\big).
$$

> [!theorem] Proposition 3 (Chen Au 2019)
> Under Assumptions 0 and 1, the test statistic $M_n(\theta^*)$ for either the binomial sign test or Wilcoxon's signed-rank test follows a known distribution that is symmetric about 0.
>
> **Proof.** Follows directly from Proposition 2 (independence and symmetry of $\epsilon_i(\theta^*)$).

^thm-chen-au-proposition-3

**Confidence interval.** With $q_{1-\alpha/2}$ the $(1-\alpha/2)$ quantile of the null distribution of $M_n(\theta^*)$, a $100(1-\alpha)\%$ interval for $\theta^*$ is the minimal interval containing all $\theta$ with $|M_n(\theta)|\le q_{1-\alpha/2}$.

> [!definition] Definition: test-inversion point estimator (Chen Au 2019, Eq. 4.1)
> Because $M_n(\theta)=0$ may have no root, following Rosenbaum (1996) the point estimate is the midpoint of the set of minimisers,
> $$
> \hat\theta=\frac{\inf\Theta_M+\sup\Theta_M}{2},\qquad \Theta_M=\arg\min_{\theta\in\mathbb R}|M_n(\theta)|.
> $$
> $\hat\theta^{(binom)}$ and $\hat\theta^{(rank)}$ denote the versions built on the sign and signed-rank statistics.

^def-chen-au-test-inversion-estimator

Both estimators are distribution-free under the design. The simulations show they pay for this in efficiency, the sign-test version most of all, and the paper leaves other robust location methods to future work.

## Examples

See [[Chen Au 2019 - Trim Rate Selection and Simulation Study]] (Tables 2-3) for how $\hat\theta^{(binom)}$ and $\hat\theta^{(rank)}$ compare with the empirical and Trimmed Match estimators, and [[Chen Au 2019 - Case Studies and Discussion]] (Table 4) for their intervals on real experiments.

## Connections

- Test inversion under randomization: [[Fisher Randomization Test and the Sharp Null]], [[Permutation Tests and Exact Inference]], [[Randomization Inference - Overview]].
- The IV reading of $Y_i-\theta X_i$: [[Instrumental Variables]].
- How TBR, CausalImpact, synthetic control and SDID differ on the same geo test: [[Q - Comparing Geo-Test Estimators from TBR to Synthetic DiD]].

## See Also

- [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]] — the trimmed-mean estimator that replaces these test statistics.
- [[Geo-Experiment Methodology - Overview]] — GBR and TBR in the vault.
