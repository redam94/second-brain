---
title: "Chen et al 2023 - Supergeo Design - Overview"
tags:
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
  - type/overview
  - doc/paper
source: "[[raw/2301.12044 Chen et al 2023 - Supergeo Design.md]]"
source_location: "Whole paper, arXiv:2301.12044v1, 36 PDF pages (Sections 1-5 pp. 1-19, Appendices A-F pp. 23-36)"
date_ingested: 2026-12-03
folder: "Market Response Models/Geo-Experiment Methodology/Chen et al 2023 - Supergeo Design"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]]"
  - "[[Geo-Experiment Design and Power Analysis]]"
used_by:
  - "[[Chen et al 2023 - Supergeo Model and the Bias of Trimming]]"
aliases:
  - "Supergeo Design: Generalized Matching for Geographic Experiments"
  - Supergeo Design
  - Chen et al 2023
  - supergeo paper
---

# Chen et al 2023 - Supergeo Design - Overview

> [!summary]
> Chen, Doudchenko, Jiang, Stein & Ying (Google and Columbia, 2023) generalise the matched pairs geo design: instead of pairing single geos, pair **supergeos**, small groups of geos whose summed pretest responses match. This keeps every geo in the experiment, which matters because trimming poorly matched pairs (as Trimmed Match does) can bias the iROAS estimate when the trimmed geos respond differently. Finding the best design is strongly NP-hard, but a covering mixed-integer program with heuristics solves it for all 210 US DMAs in a few hours. On two real advertising datasets with injected treatment, supergeo design with the plain empirical estimator matches or beats Trimmed Match on matched pairs and is nearly unbiased when iROAS varies with geo size.

## Overview

**Research question.** Matched pairs is the standard design for geo experiments, but with few and very unequal geos some pairs match badly. Dropping those pairs, at design or analysis time, improves precision but shrinks the sample and can change its average treatment effect, and it may mean stopping advertising in the excluded geos. Can the design itself match better without sacrificing data?

**Answer.** Four contributions:
1. **Supergeo design**, a new design that improves the balance of matched pairs by matching groups of geos.
2. It is particularly effective under **heterogeneous** effects, because it balances treatment and control without excluding the geos that would form poor pairs.
3. The generalised matching problem is **NP-hard**, yet a MIP approach solves it at practically important scale (hundreds of geos).
4. Validation on **real advertising data**.

The paper notes that finding the optimal design is closely related to minimum-weight matching on a hypergraph, but that its goal is the statistical properties of the experiment, not matching for its own sake.

## Main Content

### Headline numbers

| Setting | Result |
|---|---|
| Homogeneous iROAS, empirical estimator, 210 DMAs (Table 1) | RMSE: dataset A 0.97 (pairs) vs 0.42 (supergeo); B 2.03 vs 0.30 |
| Homogeneous iROAS, supergeo + empirical vs pairs + Trimmed Match | A 0.42 vs 0.33; B 0.30 vs 0.42 |
| iROAS rising with geo size (Table 2), Trimmed Match on pairs | bias 0.429 (A), 0.507 (B) |
| Same, supergeo + empirical estimator | RMSE 0.38 / 0.47, bias 0.003 / 0.004 |
| iROAS = 1 + uniform noise (Table 3) | trimming not substantially biased; supergeo + empirical 0.41 / 0.29 |
| Choice of maximum pair size, 40 synthetic geos (Fig. 6, Tables 4-5) | test loss and RMSE best at size 3-4; paper uses 4 |
| Computation | about 1 hour for ~50 geos with SCIP; a few hours for 210 DMAs with heuristics |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1 (pp. 1-5) | motivation, supergeo idea, contributions | this note |
| Sec. 2 (pp. 5-10) | iROAS, empirical and trimmed estimators (1)-(2), Assumptions 1-4, supergeo design, variance (3), err1-err3 decomposition (5)-(6) | [[Chen et al 2023 - Supergeo Model and the Bias of Trimming]] |
| Sec. 3 (pp. 11-14) | loss (7), size constraint, Theorem 5, covering MIP | [[Chen et al 2023 - NP-Hardness and MIP Formulation]] |
| Sec. 4, Tables 1-2, Fig. 1 (pp. 14-19) | half-synthetic evaluation on 210 DMAs | [[Chen et al 2023 - Empirical Evaluation on DMA Data]] |
| Sec. 5 (pp. 18-19) | future work | [[Chen et al 2023 - Empirical Evaluation on DMA Data]] |
| References (pp. 20-22) | bibliography | not captured |
| App. A-B (pp. 23-27) | Figures 2-5, Table 3 | [[Chen et al 2023 - Empirical Evaluation on DMA Data]] |
| App. C-D (pp. 26-33) | adversarial noise, Eq. (8), size choice, Tables 4-5, inference | [[Chen et al 2023 - Supergeo Size, Robustness and Inference]] |
| App. E-F (pp. 33-36) | partition and per-geo heuristics, proof of Theorem 5 | [[Chen et al 2023 - NP-Hardness and MIP Formulation]] |

### Relevance to marketing measurement

- **The big-market problem.** In US DMA tests a few markets (New York, Los Angeles) have no good single partner. Matched pairs either accepts a bad pair, which inflates variance (Table 1's empirical estimator on pairs), or trims it. Supergeo design pairs the big market with a group of smaller ones instead.
- **Trimming changes the estimand.** If large markets respond differently, for example because of saturation or a different competitive mix, trimming them reweights the experiment toward the smaller markets. The paper's Table 2 shows this bias can be about half the effect. For a test feeding budget allocation across all markets, keeping every market matters.
- **Design-based, cheap analysis.** After a supergeo design, the plain ratio of treatment-minus-control response to spend differences is unbiased under the paper's assumptions, and randomization inference is available. No pre-period model is needed at analysis time; pretest data is used only to choose the pairs.
- **Practical recipe.** Use pretest response as the matching variable, cap pair size at about 4, solve the covering MIP with heuristics, and validate the size cap by splitting the pretest period. Prefer more, smaller pairs: they guard against adversarial or unlucky confounding and keep inference workable.
- **Feeding an MMM.** As with any geo test, the result is an overall iROAS for a specific spend change (Eq. 4 weights geos by baseline spend), which should be matched carefully when used to calibrate or select a media mix model ([[Chen Lim 2026 - When Predictive Fit Misleads - Overview]], [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]]).

## Examples

See [[Chen et al 2023 - Supergeo Model and the Bias of Trimming]] for a worked illustration of trimming bias, and [[Chen et al 2023 - NP-Hardness and MIP Formulation]] for the hardness reduction on one triple.

## Connections

- The analysis-side predecessor whose estimand, assumptions and estimator this paper builds on and compares against: [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]].
- Classical geo design and estimation: [[Geo-Experiment Methodology - Overview]], [[Geo-Experiment Design and Power Analysis]], [[Time-Based Regression Estimator for Geo Experiments]].
- Design by optimisation in the synthetic-control world, which the paper cites as related MIP-based design: [[Abadie Zhao 2021 - Synthetic Controls for Experimental Design - Overview]]. The paper also mentions synthetic-control-style weighting of units as a possible further generalisation of simple summation: [[Synthetic Control]].
- Randomization inference after the experiment: [[Randomization Inference - Overview]], [[Fisher Randomization Test and the Sharp Null]].
- Interference between nearby geos, left for future work: [[Interference and Marketplace Experiments]].

## See Also

- [[Q - Comparing Geo-Test Estimators from TBR to Synthetic DiD]] — the wider menu of geo-test estimators.
- [[User-Level vs Geo-Level Experiments - When to Use Which]] — when a geo test is the right tool.
