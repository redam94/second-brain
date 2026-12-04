---
title: "Shi Pan Miao 2021 - Distributed, Bayesian and Causal Discovery Settings"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/synthesis
  - doc/paper
source: "[[raw/2110.01106 Shi Pan Miao 2021 - Data Integration in Causal Inference.md]]"
source_location: "Sec. 5.1-5.3, pp. 18-19; Sec. 6 Discussion, p. 20"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Shi Pan Miao 2021 - Data Integration in Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]]"
  - "[[Propensity Score and the Balancing Property]]"
  - "[[Causal Discovery - Overview]]"
  - "[[Viechtbauer 2010 - Conducting Meta-Analyses in R with the metafor Package - Overview]]"
used_by: []
aliases:
  - distributed data networks for causal inference
  - verify-in-sample vs verify-out-of-sample
  - Bayesian borrowing across data sources
---

# Shi Pan Miao 2021 - Distributed, Bayesian and Causal Discovery Settings

> [!summary]
> Section 5 surveys three more integration settings. In **distributed data networks**, such as multi-site health records, privacy keeps individual data at each site. The methods form a ladder by how much each site shares: confounder summary scores, then cell counts, then distributed regression, then site-level estimates for meta-analysis. **Bayesian** methods borrow strength through priors on how sources relate, impute confounders missing in a large dataset from a small validation set, or put informative priors on bias parameters. **Causal discovery** from several environments either pools data, using invariance or context variables, or learns per context and merges graphs. The Discussion (Sec. 6) splits integration into "verify-in-sample" (generalizability) and "verify-out-of-sample" (transportability). It notes that nearly all methods rest on exchangeability or homogeneity across sources, so sensitivity analysis should be routine.

## Main Content

### Distributed data (Sec. 5.1)

Meta-analysis without individual patient data has a long history. In distributed networks for comparative effectiveness and safety research with real-world data, each partner sends a summary dataset to an analysis centre. The review orders the methods by how much information leaves each site, from least to most aggregated.

| Level | What each site shares | Refs |
|---|---|---|
| 1 | individual-level treatment, outcome and a **confounder summary score** (propensity or prognostic score), so the centre can run score-based methods | [105]-[108] |
| 2 | **counts per cell**, with cells defined by confounders or propensity-score strata; propensity matching within a site may come first | [109]-[113] |
| 3 | quantities for **distributed regression** | [114], [115] |
| 4 | **site-specific effect estimates**, combined by meta-analysis | [112] |

### Bayesian methods (Sec. 5.2)

- Priors that borrow information across sources (refs [116]-[119]). Ref. [120] combines a primary source with any number of supplemental sources, each with outcome, treatment and confounders.
- **Missing confounders**: when confounders are missing in a large main dataset but present in a small validation set, treat them as missing data and impute (refs [121]-[123]). Ref. [124] adds Bayesian variable selection for the case of many missing covariates relative to the validation size, and allows effects to differ between main and validation data.
- **Informative priors on bias**: ref. [125] places priors on unmeasured-confounding bias parameters. This covers static and dynamic treatment regimes and treatment-induced confounding of the mediator-outcome relation.

### Causal discovery from several datasets (Sec. 5.3)

The datasets come from different environments or experimental conditions and may measure different variables. The review sorts methods into two types.

1. **Pooling.** Combine the data to learn a single context-independent graph (refs [126]-[130]). One version uses **invariant prediction**: the outcome's distribution given its direct causes is the same across conditions (ref. [129]). Another adds context variables that tell the datasets apart (ref. [131]).
2. **Per-context learning.** Compute statistics or constraints in each context separately, then combine them into one graph (refs [132]-[134]).

### Discussion (Sec. 6)

- Every setting is a missing-data problem. When the study sample is a subset of the target, the task is generalizability, or "verify-in-sample".
- When study and target only partly overlap, or do not overlap at all, the task is transportability, or "verify-out-of-sample". Selection exchangeability then needs the inclusion and exclusion variables to not predict the outcome, or at least to not modify the effect.
- Most methods rely on exchangeability or homogeneity across sources, so sensitivity analysis to violations should be routine.
- Open problems: identification in complex settings where no sample has every variable, and the link to **covariate shift** in machine learning.

## Examples

> [!example] Example: the distributed ladder in a data clean room
> (Illustration, not from the paper.) Several retailers want to measure one manufacturer's campaign without pooling customer rows. Level 1 has each retailer send exposure, purchase and a propensity score per customer. That is still individual-level, so a clean room may refuse it. Level 2 has each retailer send counts of exposed and unexposed buyers within propensity strata. Level 4 has each retailer send its own lift estimate and standard error, which the manufacturer pools with a random-effects meta-analysis. Each step down shares less but makes it harder to adjust for confounders consistently across retailers.

## Connections

- Random-effects pooling of site estimates: [[Viechtbauer 2010 - Conducting Meta-Analyses in R with the metafor Package - Overview]].
- Formal privacy guarantees for released statistics: [[Dwork Roth 2014 - Algorithmic Foundations of Differential Privacy Ch 1-3 - Overview]].
- Graph learning background: [[Causal Discovery - Overview]], [[Directed Acyclic Graphs]].
- Covariate shift in prediction: [[Conformal Prediction Under Covariate Shift]].
- Sensitivity analysis for fused estimates: [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]].

## See Also

- [[Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview]]
