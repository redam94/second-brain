---
title: "Yang et al 2025 - Related Work and Discussion"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/concept
  - doc/paper
source: "[[raw/2511.00727 Yang et al 2025 - Cross-Validated Causal Inference.md]]"
source_location: "Sec. 1 contributions, pp. 3-4; Sec. 7 Related Work, p. 19; Sec. 8 Discussion, p. 19; Sec. 9 Acknowledgments, p. 20; references, pp. 20-21"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Yang et al 2025 - Cross-Validated Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Yang et al 2025 - Simulation Comparisons]]"
  - "[[Yang et al 2025 - LaLonde Case Study]]"
  - "[[Yang et al 2025 - Finite-Sample and Robustness Guarantees]]"
used_by: []
aliases:
  - CVCI related work
  - CVCI vs shrinkage and pooling
---

# Yang et al 2025 - Related Work and Discussion

> [!summary]
> The paper borrows cross-validation from stacking, aggregation and the super learner but changes its objective from predictive fit to agreement of a causal parameter with experimental evidence, and splits only the experimental data. It positions CVCI against combination methods that need a prespecified bias structure, extra model assumptions, covariate similarity, a pooling test, equal effects within strata (shrinkage) or a constructed error-prone estimator, and claims to need none of these. Extensions it names are other estimands such as the CATE and exploiting known structure between the two models.

## Overview

Sections 7-8 are short. This note records how the authors place their method and what they say it does not yet do.

## Main Content

### Cross-validation, repurposed (Sec. 7)

CVCI is "inspired by" stacking (Wolpert 1992; Breiman 1996), aggregation (Tsybakov 2003, 2004) and the super learner (van der Laan et al. 2007). "While the statistical literature usually focuses on predictive fit as the cross-validation objective to aggregate estimators, we design the cross-validation procedure to be explicitly tailored for causal estimation. That is, we have a full nuisance model, but we are mostly interested in its causal parameter (representing the treatment effect) over a specific population (the experimental population). As a result our cross-validation objective is a causal objective that only evaluates the causal parameter, and we split only the experimental data instead of all available data throughout the process."

### Other ways to combine experiments and observational data

"A systematic and unified framework to combine experimental and observational data remains largely absent—existing literature is often ad hoc in nature and hinges on auxiliary assumptions".

| Family | Examples cited | What it relies on, per the paper |
|---|---|---|
| Prespecified bias structure | Kallus, Puli & Shalit (2018); van der Laan et al. (2026, adaptive TMLE) | a model for how the observational data are biased |
| Additional model assumptions | Yang & Ding (2020); Gagnon-Bartsch et al. (2023) | extra structure linking the sources |
| Covariate similarity | Gui (2024, Marketing Science), combining data with imperfect instruments | similar covariates across sources |
| Pooling after a test | Ross et al. (2009); Gao & Yang (2023); Yang et al. (2023); Xiong et al. (2023); Armstrong, Kline & Sun (2025); Chen et al. (2025); Dang et al. (2025) | parametric tests or a transportable treatment effect |
| Shrinkage | Stein (1956); Green & Strawderman (1991); Rosenman et al. (2023) | "assume that the average effects are equal across data sources within each predefined stratum—a condition that may not hold in practice" |
| Error-prone estimators | Yang & Ding (2020) | balancing biased components to cancel confounding; "an appealing idea, though in practice it can be challenging to construct such estimators" |

"We do not assume any of them." In the experiments the error-prone estimator wins clearly where its premise holds, and the adaptive soft threshold of Armstrong, Kline & Sun has lower MSE by design ([[Yang et al 2025 - Simulation Comparisons]]), so the claim is about assumptions and bias, not uniform MSE dominance.

### Discussion (Sec. 8)

- "We have proposed a simple, general method for integrating experimental and observational data, leveraging cross-validation to adaptively tune their relative contribution. Our approach requires no additional specification or identification assumptions and accommodates a broad range of scenarios beyond the scope of existing methods."
- Extensions: "In principle, this could be extended from ATE to other causal estimands, such as the conditional average treatment effect. The generality of our framework opens opportunities to exploit problem-specific structure, such as the relationship between experimental and observational models, for tailored adaptations in applications."
- Acknowledgments (Sec. 9) state: "We use AI to help write code, process data, and generate content. The authors are responsible for the final content, including materials prepared with AI assistance."

### Limits visible in the paper (this note's reading)

- **Estimand.** The target is the ATE in the experimental population; the observational data only reduce variance for that estimand.
- **Experiment size.** The guarantees need $\sqrt{N^{\mathrm{exp}}}$ large relative to $K\log^{1.5}K$ ([[Yang et al 2025 - Finite-Sample and Robustness Guarantees]]), and with $N^{\mathrm{exp}}=50$ rare small positive weights on a badly biased source produce large errors.
- **Weight uncertainty.** $\hat\lambda$ varies with the random fold split; the LaLonde results average 5,000 splits and bootstrap over both data and splits ([[Yang et al 2025 - LaLonde Case Study]]).
- **Gains are modest when bias is moderate.** The MSE gain over the experiment disappears at about 1.2 experimental standard errors of bias and turns into a loss at about 2.

## Examples

> [!example] Example: Choosing between CVCI and shrinkage for an MMM calibration
> A team has a randomized geo test over 200 regions and a national MMM. Shrinkage in the style of Rosenman et al. needs the MMM's channel effect to equal the test effect within each predefined stratum (say, region type) up to the bias the method tolerates. CVCI needs only the test's region-level data, which it splits into folds, and a model whose channel coefficient the experimental loss can pull toward the test estimate. If the team doubts that any stratification makes the MMM and the test comparable, CVCI's weaker requirement is the reason to prefer it; if the test had only a handful of regions, the folds would be too small for CVCI's guarantees. The scenario is illustrative and not from the paper.

## Connections

- Shrinkage combination in the vault: [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]].
- A related use of an experiment to correct a confounded observational estimate, for a different outcome: [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]].
- Choosing marketing models by agreement with experiments rather than predictive fit: [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]].

## See Also

- [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]]
