---
title: "Index: Hong Gao Liu 2026 - Contrastive Proxy Forests"
tags:
  - type/index
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
parent: "[[Research/Econometrics/Identification Strategies/Proximal Causal Inference/_Index|Proximal Causal Inference]]"
date_updated: 2026-12-03
concept_count: 6
---

# Hong Gao Liu 2026 - Contrastive Proxy Forests

> [!abstract] Routing Summary
> This folder captures Hong, Gao & Liu (arXiv 2611.32708v1, Nov 2026), *Contrastive Proxy Forests: Completeness-Preserving Proxy Learning from Multimodal Records*. It learns the two proxies of proximal causal inference from high-dimensional records (clinical notes on the treatment side, ECGs on the outcome side) by $X$-conditional contrastive learning on an unlabeled pool, solved exactly by ridge CCA, then feeds them to a proximal causal forest. It covers the setup and the notion of style, the algorithm, the exact inheritance of exclusion, completeness and efficiency results with the failure of PCA, synthetic benchmarks, and MIMIC-IV and NHANES checks against trial answers. It builds on [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] and [[Ringlein et al 2025 - Completeness Conditions in Practice]]. It contains 7 notes plus this index.
> - Need the paper on one page, the headline numbers or the marketing reading? → [[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]]
> - Need condition (P) for whole modalities, the latent $L=(U,V)$, completeness for $L$ or what "style" means? → [[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]]
> - Need the algorithm, the contrastive loss, why it equals ridge CCA, or the dictionary and ridge choices? → [[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]]
> - Need why proxies must be learned on a disjoint pool, why bridges beat covariate adjustment, or what $X$-conditioning buys? → [[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]]
> - Need when learned proxies stay complete, label-free efficiency, or why PCA fails under style? → [[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]]
> - Need the simulation design, the style sweep, raw records vs learned proxies, or the ablations? → [[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]]
> - Need the warfarin, supplements and statins results against randomized trials? → [[Hong Gao Liu 2026 - MIMIC-IV and NHANES Trial Benchmarks]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Modalities, (P), style | [[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]] | definition | [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]] | $L=(U,V)$; completeness needs $d\ge\dim U+\dim V$ |
| CPF algorithm | [[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]] | method | modalities note | contrastive loss = Frobenius distance to $K_\lambda$ minus a constant, so the minimizer is $X$-conditional ridge CCA |
| Exclusion and bridges | [[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]] | theorem | algorithm note, [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]] | disjoint pool keeps (E1)-(E2) exactly; proxies as covariates stay biased |
| Completeness and PCA | [[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]] | theorem | algorithm note, [[Ringlein et al 2025 - Completeness Conditions in Practice]] | label-free CCA is as efficient as label-using compression; PCA uncorrelated with $\bar L$ under strong style |
| Synthetic evidence | [[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]] | application | theory notes | 17.3% lower RMST RMSE than PCA under strong style |
| Real-data evidence | [[Hong Gao Liu 2026 - MIMIC-IV and NHANES Trial Benchmarks]] | application | synthetic note | warfarin on stroke +1.84 days vs trials +1.15 to +1.86 |

## Notes

- [[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]] — CONTAINS: research question, answer, contributions, headline-numbers table, map of the cluster, discussion and limitations, relevance to marketing measurement (latent demand, PCA of control sets, disjoint pools, activity bias, bridges), worked example link, connections.
- [[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]] — CONTAINS: observed data and targets, Lemma H.1 on shared non-confounders, Def. condition (P) with (S), (E1)-(E2), Def. H.1 completeness for the latent, Theorem H.1 summary, (P) in practice, four ways to obtain proxies, Def. style, Table 23 style regression, marketing illustration.
- [[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]] — CONTAINS: raw-input dictionaries, the $X$-conditional contrastive loss, Theorem 1 with proof idea, Lemma H.4 ridge limits (CCA to PLS), Algorithm 1, Proposition 3 random-phase waveforms, Theorem 5 dictionary monotonicity, Theorem 6 finite pools, ridge worked check.
- [[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]] — CONTAINS: Theorem 2 with proof and in-sample counterexample (+0.64 vs −0.02), Proposition 4 why bridges are needed, Corollary 1 $X$-conditioning, worked bias example, geo-level MMM illustration.
- [[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]] — CONTAINS: Def. linear factor model (F), Theorem 3 with variance factorization, Corollary H.1, Theorem 4 nonlinear canonical functions, Proposition 1 completeness of learned proxies, Lemma 1 non-Gaussian completeness and Fejér counterexample, Proposition 2 PCA under style, incomplete-proxy bias table, outcome-only factors, PCA flip worked example.
- [[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]] — CONTAINS: design (groups A and B), Table 18 style sweep, Table 1 main benchmark, external baselines, Table 21 raw vs learned, computing cost, Tables 19-20 proxy dimension and pool size, Table 3 ablations, Table 4 outcome types, gap-closed worked reading.
- [[Hong Gao Liu 2026 - MIMIC-IV and NHANES Trial Benchmarks]] — CONTAINS: MIMIC-IV cohort, modalities and trial transport, NHANES cohort, Table 5 results, style regime of real notes, distance-to-trial worked reading, marketing analogue.

## Sources
- [[raw/2611.32708 Hong Gao Liu 2026 - Contrastive Proxy Forests.md]] — arXiv:2611.32708v1 (24 Nov 2026), 44 PDF pages; main text and Appendices A-G read in full, Appendix H proofs skimmed. Sole source.

## See Also
- [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] — the framework paper.
- [[Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview]] — practical completeness and proxy selection.
- [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] — regression-based estimators.
- [[Activity Bias in Advertising]] — the ad-lift confounding problem the Overview maps onto CPF.
