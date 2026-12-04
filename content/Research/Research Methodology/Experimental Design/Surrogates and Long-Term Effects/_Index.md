---
title: "Index: Surrogates and Long-Term Effects"
tags:
  - type/index
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/surrogates
parent: "[[Research/Research Methodology/Experimental Design/_Index|Experimental Design]]"
date_updated: 2026-12-04
concept_count: 18
---

# Surrogates and Long-Term Effects

> [!abstract] Routing Summary
> How to estimate a long-term treatment effect from short-term outcomes measured in an experiment, by combining the experiment with an observational sample in which both short-term surrogates and the long-term outcome are seen. This folder holds 3 papers and 18 notes: the surrogate index and surrogate score with their identification conditions, a validation over 200 Netflix A/B tests, and a proximal version that allows unobserved confounding of surrogates and outcome.
> - Need surrogacy and comparability, the surrogate index and score, efficiency bounds and estimators? → [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]]
> - Need evidence on how well a surrogate index agrees with long-run decisions in practice? → [[Zhang et al 2023 - Surrogate Index at Netflix - Overview]]
> - Need the surrogate index when an unobserved confounder links surrogates and long-term outcome? → [[Hung Chen 2026 - Proximal Surrogate Index - Overview]]
^routing-summary

## Sub-topics

- [[Research/Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Athey Chetty Imbens Kang 2016 - Surrogate Index/_Index|Athey Chetty Imbens Kang 2016 - Surrogate Index]] (7 notes) — COVERS: surrogacy and comparability assumptions, the surrogate index and surrogate score, how surrogacy differs from mediation, IV and missing data, identification and efficiency bounds, bias when the assumptions fail, estimators, and the GAIN job-training validation.
- [[Research/Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Zhang et al 2023 - Surrogate Index at Netflix/_Index|Zhang et al 2023 - Surrogate Index at Netflix]] (5 notes) — COVERS: an auto-surrogate index trained on 14-day outcomes, compared with direct long-term estimates over 1,098 arms of 200 tests: effect distributions, decision agreement, precision and recall, and the throughput versus accuracy trade-off.
- [[Research/Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Hung Chen 2026 - Proximal Surrogate Index/_Index|Hung Chen 2026 - Proximal Surrogate Index]] (6 notes) — COVERS: confounded surrogates, proxies and transportability, outcome- and surrogate-bridge identification, multiply robust estimation and efficiency, and a Job Corps application.

## Cross-Cutting Concepts

- **Combining experimental and observational data**: the same two-sample structure as [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview|Athey Chetty Imbens 2020]] in Causal Transportability.
- **Proxies for unmeasured confounding**: the proximal version builds on [[Research/Econometrics/Identification Strategies/Proximal Causal Inference/_Index|Proximal Causal Inference]].

## See Also

- [[Research/Research Methodology/Experimental Design/_Index|Experimental Design]] — parent folder
- [[Online Experimentation - Overview]] — the A/B-testing setting where surrogates are most used
