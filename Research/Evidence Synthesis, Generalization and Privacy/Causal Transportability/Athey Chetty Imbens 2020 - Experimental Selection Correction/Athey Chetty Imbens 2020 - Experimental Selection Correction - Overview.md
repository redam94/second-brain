---
title: "Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/overview
  - doc/paper
source: "[[raw/2006.09676 Athey Chetty Imbens 2020 - Experimental Selection Correction.md]]"
source_location: "Whole paper, arXiv:2006.09676v2, 39 PDF pages (Sections 1-6 printed pp. 1-26, Appendices A-C pp. 27-34, references pp. 35-38)"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Athey Chetty Imbens 2020 - Experimental Selection Correction"
doc_type: paper
status: ingested
depends_on:
  - "[[Potential Outcomes Framework]]"
  - "[[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]]"
used_by:
  - "[[Athey Chetty Imbens 2020 - Setup and Linear Control Function]]"
  - "[[Shi Pan Miao 2021 - Bias Correction and External Controls]]"
aliases:
  - "Using Experiments to Correct for Selection in Observational Studies"
  - "The Experimental Selection Correction Estimator: Using Experiments to Remove Biases in Observational Estimates"
  - "Combining Experimental and Observational Data to Estimate Treatment Effects on Long Term Outcomes"
  - Athey Chetty Imbens 2020
  - experimental selection correction
  - ESC estimator
---

# Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview

> [!summary]
> Athey, Chetty & Imbens combine an experiment that observes the treatment and a short-run (secondary) outcome with an observational dataset that observes the treatment, the secondary outcome and the long-run (primary) outcome but where treatment is not randomized. In the observational data, the gap between each unit's secondary outcome and the value predicted from the experimental treatment effect measures selection; controlling for it identifies the treatment effect on the primary outcome under **latent unconfoundedness**, the assumption that the same unobserved confounders drive both outcomes. This is strictly weaker than the surrogacy assumptions. Applied to third-grade class size, it turns a negative observational effect on high-school graduation (-1.76 pp) into +0.69 pp, and its predictions for later test scores match the Tennessee STAR experiment.

## Overview

**Research question.** Researchers increasingly have (i) large observational datasets where treatment is not randomized but both primary outcomes (e.g. graduation) and secondary outcomes (e.g. test scores) are observed, and (ii) experiments where treatment is randomized but only secondary outcomes are observed, because primary outcomes arrive with long lags. How can the two be combined to estimate the treatment effect on the primary outcome when the observational data are confounded?

**Answer.** The Experimental Selection Correction (ESC) estimator. In the linear case it has three steps: estimate the treatment effect on the secondary outcome in the experiment; compute, for each observational unit, the residual of its secondary outcome around the experimentally predicted value; regress the primary outcome on treatment in the observational data controlling for that residual. In general the control variable is the unit's rank in the experimental distribution of the secondary outcome given treatment and covariates. Identification needs random assignment in the experiment, conditional external validity of the experiment, and latent unconfoundedness, with no functional-form or distributional assumptions.

Versions: the arXiv record is titled *Using Experiments to Correct for Selection in Observational Studies*; the v2 PDF (May 2025) carries the title *The Experimental Selection Correction Estimator: Using Experiments to Remove Biases in Observational Estimates*; an earlier version circulated as *Combining Experimental and Observational Data to Estimate Treatment Effects on Long Term Outcomes* (first version August 2019).

## Main Content

### Headline numbers (STAR experiment plus NYC records, effect of small 3rd-grade class)

| Estimate | 3rd-grade test score (SD) | High-school graduation (pp) |
|---|---|---|
| Experiment (STAR), OLS | 0.19 (0.04) | not observed |
| Observational (NYC), OLS | -0.12 (0.01) | -1.76 (0.29) |
| Observational OLS with demographic controls | about the same as OLS (Fig. 3) | -1.53 (0.28) |
| ESC (STAR + NYC) | 0.19 (0.04), by construction | 0.69 (0.34) |
| ESC with demographic controls | | 0.74 (0.34) |
| Surrogate index (Fig. 6, read from the figure) | | about twice the ESC estimate |

A small class has 7 fewer students on a mean of 28, so a 25% class-size reduction raises NYC graduation by 0.69 pp on a base of 51.4%.

### Source Map

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1, Fig. 1, Table 1, Fig. 2 (pp. 1-8) | question, surrogate vs ESC DAGs, three-step recipe, preview of results, related work | this note; [[Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work]] |
| Sec. 2 (pp. 8-11) | setup, linear model, latent unconfoundedness in linear form, control-function regression | [[Athey Chetty Imbens 2020 - Setup and Linear Control Function]] |
| Sec. 3 (pp. 11-16); App. A (pp. 27-28) | Assumptions 1-4, Lemma 1, Theorem 1, Lemma 2 (MAR), link to control functions and nonparametric IV, proofs | [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]] |
| Sec. 4 (pp. 16-17); App. B-C (pp. 29-31) | control-function, imputation, weighting and influence-function estimators, bootstrap, Stata code | [[Athey Chetty Imbens 2020 - Estimators and Inference]] |
| Sec. 5, Figs. 2-6, App. Tables 1-2, App. Fig. 1 (pp. 18-25, 32-34) | STAR and NYC data, results, robustness, surrogate comparison | [[Athey Chetty Imbens 2020 - Class Size and Graduation Application]] |
| Sec. 6 (pp. 25-26) | conclusion, extensions, limits of latent unconfoundedness | [[Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work]] |
| References (pp. 35-38) | bibliography | not captured |

### Relevance to marketing measurement

- **Short-term tests, long-term outcomes.** Marketing experiments (A/B tests, conversion-lift and geo tests) usually run for weeks and observe short-run metrics, while the outcomes that matter (retention, repeat purchase, customer lifetime value) appear later and are observed mostly in non-randomized data such as CRM records. This paper's data structure is exactly that, and ESC is an alternative to the surrogate-index approach that companies use to project long-run effects from short-run ones.
- **What ESC needs that a surrogate does not.** The observational data must contain the treatment itself (e.g. campaign exposure or promotion receipt) with variation, not just the short- and long-run outcomes.
- **What it buys.** It allows a direct effect of treatment on the long-run outcome that bypasses the short-run metric, and it allows confounding in the observational data, provided the confounders that bias the short-run metric are the same ones that bias the long-run outcome. In marketing terms: targeting that picks high-intent customers inflates both short-run conversion and long-run value, and ESC uses the experiment to measure that inflation on the short-run metric and remove it from the long-run one.
- **When it fails.** Shocks that move the short-run metric but not the long-run one (a test-day "illness" in the paper; for a marketer, e.g. a one-off stock-out or tracking outage) violate latent unconfoundedness, and the confounder cannot have more dimensions than the short-run metrics used.
- **A built-in check.** Outcomes observed in both datasets but not used for the correction (the paper's grades 4-8 test scores) give a falsification test; a marketing analogue is a mid-horizon metric measured both in the experiment and in the CRM data.

## Examples

See [[Athey Chetty Imbens 2020 - Setup and Linear Control Function]] for a worked calculation of the selection bias implied by Table 1, and [[Athey Chetty Imbens 2020 - Class Size and Graduation Application]] for the full results.

## Connections

- Sister paper on combining experimental and observational estimates for the same outcome: [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]].
- Other experiment-plus-observational designs in the vault: [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]] (shrinkage when both samples observe the outcome), [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]], [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]].
- Transporting trial results to a target population, the external-validity assumption used here: [[Dahabreh 2020 - Extending Inferences from a Randomized Trial - Overview]], [[Degtiar Rose 2023 - Generalizability and Transportability Review - Overview]].
- Foundations: [[Potential Outcomes Framework]], [[Instrumental Variables]].

## See Also

- [[Degtiar 2023 - Marketing Application Transporting Experiment Results]] — the vault's marketing reading of moving experimental results to other populations.
- [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]] — the identification result.
