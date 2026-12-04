---
title: "Index: Proximal Causal Inference"
tags:
  - type/index
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - topic/proximal-causal-inference
parent: "[[Research/Econometrics/Identification Strategies/_Index|Identification Strategies]]"
date_updated: 2026-12-04
concept_count: 31
---

# Proximal Causal Inference

> [!abstract] Routing Summary
> Proximal causal inference (PCI) identifies a causal effect despite an unmeasured confounder $U$ by using two kinds of proxies for it: treatment-inducing proxies $Z$ and outcome-inducing proxies $W$. Identification runs through an outcome or treatment bridge function that solves an integral equation, under a completeness condition. This folder holds 5 papers and 31 notes: the foundational statement, a tutorial review, a regression-based GLM version, PCI read as a theory of synthetic control, and proxies learned from high-dimensional records. The Hung Chen 2026 proximal surrogate index applies the same machinery to long-term effects (see [[Research/Research Methodology/Experimental Design/Surrogates and Long-Term Effects/_Index|Surrogates and Long-Term Effects]]).
> - Need the definitions, proxy types, the outcome bridge and the proximal g-formula? → [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]
> - Need a plain-language tutorial, both bridges side by side, and practical guidance on choosing proxies? → [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]]
> - Need PCI as two ordinary GLM fits (a proximal control variable), including count and categorical outcomes? → [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]]
> - Need synthetic control justified through proxies (donor outcomes as proxies of latent factors)? → [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]]
> - Need proxies learned from text, signals or other high-dimensional records while keeping completeness? → [[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]]
^routing-summary

## Sub-topics

- [[Research/Econometrics/Identification Strategies/Proximal Causal Inference/Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning/_Index|Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning]] (6 notes) — COVERS: the foundational statement of PCI: treatment- and outcome-inducing proxies, completeness, the outcome confounding bridge and proximal g-formula, the time-varying extension, proximal g-computation and proximal 2SLS, and the RHC and methotrexate applications.
- [[Research/Econometrics/Identification Strategies/Proximal Causal Inference/Ringlein et al 2025 - Demystifying Proximal Causal Inference/_Index|Ringlein et al 2025 - Demystifying Proximal Causal Inference]] (6 notes) — COVERS: a tutorial review for applied researchers: the base assumptions in plain language, outcome- and treatment-bridge identification side by side, completeness in practice, a comparison of PCI estimators, and proxy selection with an antidepressant example.
- [[Research/Econometrics/Identification Strategies/Proximal Causal Inference/Liu et al 2024 - Regression-Based Proximal Causal Inference/_Index|Liu et al 2024 - Regression-Based Proximal Causal Inference]] (6 notes) — COVERS: PCI as a first-stage regression of the outcome-inducing proxy (a proximal control variable) followed by a second-stage GLM: linear, Poisson, logistic and polytomous versions, every link combination, sandwich and bootstrap inference, and the RHC re-analysis.
- [[Research/Econometrics/Identification Strategies/Proximal Causal Inference/Shi et al 2021 - Proximal Causal Inference for Synthetic Controls/_Index|Shi et al 2021 - Proximal Causal Inference for Synthetic Controls]] (6 notes) — COVERS: synthetic control read as PCI, with latent factors as the unmeasured confounder and donor outcomes as proxies; why least-squares SC weights are inconsistent, GMM weights from supplemental proxies, stacked-GMM inference, a nonparametric bridge, and German reunification.
- [[Research/Econometrics/Identification Strategies/Proximal Causal Inference/Hong Gao Liu 2026 - Contrastive Proxy Forests/_Index|Hong Gao Liu 2026 - Contrastive Proxy Forests]] (7 notes) — COVERS: learning both proxies from multimodal records by X-conditional contrastive learning (solved by ridge CCA) and a proximal causal forest; inheritance of exclusion and completeness, why PCA fails, synthetic benchmarks, and MIMIC-IV and NHANES checks. Worked example E136.

## Cross-Cutting Concepts

- **Bridge functions**: introduced in [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview|Tchetgen Tchetgen 2020]], compared in [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview|Ringlein et al 2025]], reduced to a GLM in [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview|Liu et al 2024]].
- **Synthetic control**: [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview|Shi et al 2021]] gives the proxy view of [[Synthetic Control]] and [[Synthetic Control Bias Theory]].
- **Proxies and long-term effects**: [[Hung Chen 2026 - Proximal Surrogate Index - Overview|Hung Chen 2026]] uses outcome and surrogate bridges for the surrogate index.

## See Also

- [[Research/Econometrics/Identification Strategies/_Index|Identification Strategies]] — parent folder
- [[DAGs and Causal Identification]] — the confounding graph PCI starts from
- [[Instrumental Variables]] — the closest classical analogue
- [[Sensitivity Analysis in Observational Studies]] — the alternative when no valid proxies exist
