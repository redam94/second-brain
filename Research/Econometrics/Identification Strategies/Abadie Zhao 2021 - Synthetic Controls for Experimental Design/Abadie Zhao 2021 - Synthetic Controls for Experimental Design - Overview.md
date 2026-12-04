---
title: "Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/synthetic-control
  - topic/geo-experiments
  - type/overview
  - doc/paper
source: "[[raw/2108.02196 Abadie Zhao 2021 - Synthetic Controls for Experimental Design.md]]"
source_location: "Whole paper, arXiv:2108.02196v5, main text pp. 1-35 (Secs. 1-6); Appendix A and Online Appendix partly read (see raw record)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Abadie Zhao 2021 - Synthetic Controls for Experimental Design"
doc_type: paper
status: ingested
depends_on:
  - "[[Synthetic Control]]"
  - "[[Abadie 2021 - Overview]]"
used_by:
  - "[[Abadie Zhao 2021 - Synthetic Control Design Formulations]]"
  - "[[Chen et al 2023 - Supergeo Design - Overview]]"
aliases:
  - "Synthetic Controls for Experimental Design"
  - Abadie Zhao 2021
  - Abadie and Zhao 2021
  - synthetic control designs
---

# Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview

> [!summary]
> Abadie (MIT) and Zhao (Boston University) ask how to run an experiment when the units are a few dozen markets or stores and only one or a handful can be treated. Randomizing is unbiased before the draw but can leave a treated group that looks nothing like the population afterwards. They instead **choose** the treated units and their weights so the "synthetic treated unit" reproduces the population average of pre-experiment predictors, and choose control weights so the "synthetic control unit" does the same. Under a linear factor model the estimator's bias is bounded by a term that shrinks with the number of fitting periods; an exact permutation test and conformal-style intervals use pre-experiment **blank periods** held out from weight fitting. On Walmart sales and in simulations the designs beat randomized, stratified, regression-adjusted and nearest-neighbour alternatives by a wide margin.

## Overview

**Research question.** In settings such as a ride-sharing company testing a pay policy, treatment must be applied at the level of whole markets (within-market randomization raises equity concerns and interference, as drivers steal business from one another). With few aggregate units, randomization guarantees only ex-ante unbiasedness: the realised treated group can differ sharply from the rest at baseline, and the ex-post bias can be large. How should one pick the treated and control units, and how can one then do inference?

**Answer.** The treated units should satisfy two goals: be **representative** of the aggregate of interest (for example the national market), so that a weighted average of their treated outcomes reproduces the population average; and not be **idiosyncratic**, so that the untreated units can approximate them. Synthetic control designs pick both sets of units and weights by optimisation over pre-experiment predictors. The paper:

1. proposes a family of designs: Unconstrained and Constrained (cardinality limit on treated units), Weakly-targeted (trades the ATE target against the weighted ATT), Unit-level (a synthetic control for each treated unit), Clustered, and Penalized (after Abadie and L'Hour);
2. bounds the bias of the estimator under a linear factor model (Theorem 1), extending observational synthetic control bias results to the experimental case;
3. proposes a permutation test using blank periods that is exact under exchangeable factors (Theorem 2), and split-conformal confidence intervals with approximate pointwise coverage (Theorem 3);
4. shows on Walmart data and in simulations that synthetic control designs can substantially reduce bias relative to randomization.

## Main Content

### Headline numbers

| Setting | Result |
|---|---|
| Walmart placebo experiment (45 stores, 15 experimental weeks), Constrained design with at most 2 treated stores | p-value 0.933; 95% intervals cover zero in every week |
| Walmart, out-of-sample normalized RMSE with at most 2 treated stores | 0.018 (synthetic control) vs 0.312 (random), 0.299 (stratified), 0.070 (1-NN), 0.063 (5-NN) |
| Simulation, 15 units, linear factor model, Unconstrained design | MAE 0.83, RMSE 0.97, rejection rate 0.946 at 5% |
| Simulation under the null | average p-value 0.495, rejection rate 0.060 (Unconstrained) |
| Simulation, RMSE with 1 treated unit | 3.45 (synthetic control) vs 6.35 (random), 6.35 (stratified), 8.14 (regression), 5.28 (1-NN), 4.40 (5-NN) |
| Simulation, RMSE with up to 7 treated units | 0.97 (synthetic control) vs 3.01 (random), 1.85 (stratified), 3.90 (regression) |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Sec. 1 (pp. 1-5) | ride-sharing motivation, the two goals, literature | this overview |
| Sec. 2 (pp. 6-15) | estimand (1), weights (2), goals (3)-(5), designs (6)-(11), clustering, Figure 1 | [[Abadie Zhao 2021 - Synthetic Control Design Formulations]] |
| Online Appendix OA.1, OA.4-OA.5 | penalized and bias-corrected variants, swapping rule, enumeration and QCQP implementation | [[Abadie Zhao 2021 - Synthetic Control Design Formulations]] |
| Sec. 3 to Theorem 1 (pp. 15-18), App. A.1 | factor model (12), Assumptions 1-4, bias bounds (15)-(16), proof idea | [[Abadie Zhao 2021 - Factor Model and Bias Bounds]] |
| Online Appendix OA.3 | ATT target, Assumptions 5-6, Theorems OA.5-OA.6 | [[Abadie Zhao 2021 - Factor Model and Bias Bounds]] |
| Sec. 3 inference (pp. 19-22), App. A.2-A.3, OA.2 | blank periods, null (17), test (18)-(19), Theorem 2, intervals (20)-(21), Theorems 3, A.2 and OA.1 | [[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]] |
| Sec. 4, Table 1, Figs. 2-3 (pp. 22-25), OA.6 | Walmart placebo experiment | [[Abadie Zhao 2021 - Walmart Illustration and Simulations]] |
| Sec. 5, Tables 2-5, Figs. 4-5 (pp. 25-34), OA.3.1, OA.7 | simulation design and results, nonlinear model, test size, comparison with randomized designs | [[Abadie Zhao 2021 - Walmart Illustration and Simulations]] |
| Sec. 6 (pp. 34-35) | conclusions | this overview |

### Related work as the paper places it

- Doudchenko et al. (n.d.) choose treated units to maximise power using placebo estimates, targeting the effect for the units best tracked by others. Doudchenko et al. (2021) use a weighted average of treated units closely matched by controls, with permutation inference that needs observations independent and identically distributed over time. This paper's inference allows serial dependence and nonstationarity and uses predictors beyond pre-treatment outcomes.
- Multi-site experiments (Egami and Lee 2024; Montiel Olea et al. 2024) differ because there the treatment is assigned at the micro level within sites.
- Stratification cannot adapt to this setting: the number of strata is at most the number of treated units, so with one treated unit there is a single stratum.

### Conclusions (Sec. 6)

Experimental design has focused on large samples and randomization, which is inadequate when treating more than a few units is infeasible. Randomized designs can then produce estimators with large post-randomization biases, either because the treated units fail to approximate the population's treated outcome or because the control arm fails to approximate the treated units' untreated outcomes. The synthetic control design optimises jointly over the identities of treated and control units and their weights. Because interventions at the micro level (customers, workers, families) are often unfeasible, impractical or ineffective, the authors see broad scope for design methods aimed at large aggregate entities such as regional markets, school districts and states.

### Relevance to marketing measurement

- **Geo tests where only a few markets can go live.** A brand testing a new channel, a price change or a store format often cannot treat half of its DMAs. This paper gives a principled way to pick the two or three test markets and to build a weighted control from the rest, chosen before launch, which is exactly the "matched market test" practice made rigorous.
- **Representativeness is a design goal.** Classic test-market selection picks markets that look like each other. Here the treated set must also reproduce the national average of the predictors, so the estimate targets the national lift (the ATE with weights $f_j$, for example market size), not only the lift in the chosen markets. The Weakly-targeted design makes the trade-off explicit.
- **Inference without randomization.** The permutation test and intervals use held-out pre-period weeks as placebos, so a geo test can report a p-value and an interval even with one treated market. The price is that the fitting and blank windows must be set aside before launch.
- **Compared with matched-pair designs.** [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview|Trimmed Match]] and [[Chen et al 2023 - Supergeo Design - Overview|supergeo design]] keep randomization and treat about half the geos; this paper drops randomization to treat very few. Which to use depends on how many markets can be treated.
- **Feeding an MMM.** The design yields a lift estimate for chosen weeks and markets with an interval, a natural calibration target for an MMM (see [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]] and [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]]).

## Examples

See [[Abadie Zhao 2021 - Synthetic Control Design Formulations]] for a four-unit worked design, and [[Abadie Zhao 2021 - Blank-Period Permutation Test and Conformal Intervals]] for why the simulation's p-value of 0.004 is the smallest one possible.

## Connections

- Observational synthetic control background in the vault: [[Synthetic Control]], [[Abadie 2021 - Overview]], [[Synthetic Control Bias Theory]], [[Synthetic Control Inference and Diagnostics]], [[Synthetic Control Extensions]] (the Abadie and L'Hour penalized estimator that the Penalized design adapts).
- The proof of the exact test relies on Theorem D.1 of Chernozhukov, Wüthrich and Zhu: [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]].
- Panel estimators that could analyse the same designs: [[Synthetic Difference-in-Differences - Overview]], [[SDID for Geo Experiments and Marketing Panels]], [[Generalized Synthetic Control Method]].
- Geo-experiment designs that keep randomization: [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]], [[Chen et al 2023 - Supergeo Design - Overview]], [[Geo-Experiment Design and Power Analysis]].

## See Also

- [[Q - Comparing Geo-Test Estimators from TBR to Synthetic DiD]] — where synthetic control sits among geo-test estimators.
- [[Split Conformal Prediction and the Coverage Guarantee]] — the idea behind the blank-period intervals.
