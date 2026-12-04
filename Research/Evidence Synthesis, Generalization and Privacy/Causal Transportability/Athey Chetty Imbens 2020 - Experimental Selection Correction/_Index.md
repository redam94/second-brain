---
title: "Index: Athey Chetty Imbens 2020 - Experimental Selection Correction"
tags:
  - type/index
  - source/ingested
  - topic/causal-transportability
parent: "[[../_Index|Causal Transportability]]"
date_updated: 2026-12-03
concept_count: 5
---

# Athey Chetty Imbens 2020 - Experimental Selection Correction

> [!abstract] Routing Summary
> This folder captures Athey, Chetty & Imbens (arXiv 2006.09676, 2020, revised 2025), *Using Experiments to Correct for Selection in Observational Studies*: the Experimental Selection Correction (ESC) estimator for a primary outcome observed only in confounded observational data, using an experiment that observes the treatment and a secondary outcome; the linear control-function recipe; latent unconfoundedness and the identification theorem; control-function, imputation, weighting and influence-function estimators with bootstrap inference; and the Tennessee STAR plus New York City application on class size and high-school graduation. It contains 5 notes plus this index.
> - Need the paper on one page, the headline numbers, the section-to-note map or the marketing reading? → [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]]
> - Need the two-sample setup, the linear model, Eq. (2.2) or the three regression steps? → [[Athey Chetty Imbens 2020 - Setup and Linear Control Function]]
> - Need Assumptions 1-4, Lemma 1, Theorem 1 and its proof, the Imbens-Newey comparison or the MAR lemma? → [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]]
> - Need the conditional-CDF control variable, the alternative estimators, the bootstrap or the Stata code? → [[Athey Chetty Imbens 2020 - Estimators and Inference]]
> - Need the STAR and NYC data, Table 1, the controls, subgroup and surrogate comparisons? → [[Athey Chetty Imbens 2020 - Class Size and Graduation Application]]
> - Need ESC vs surrogates, holdout falsification tests, related work or the method's limits? → [[Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Linear ESC | [[Athey Chetty Imbens 2020 - Setup and Linear Control Function]] | method | overview | $\alpha^{\mathrm P}=\delta\alpha^{\mathrm S}+\varepsilon^{\mathrm P}$; regress $Y^{\mathrm P}$ on $W$, $X$, $\hat\alpha^{\mathrm S}$ |
| Latent unconfoundedness | [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]] | theorem | linear ESC, [[Potential Outcomes Framework]] | Assumptions 1-3 not enough (Lemma 1); Assumptions 1-4 point-identify $\tau$ (Theorem 1) |
| Control-function estimator | [[Athey Chetty Imbens 2020 - Estimators and Inference]] | method | identification | $\hat\eta_i=\hat F_{Y^{\mathrm S}\mid W,X}(Y_i^{\mathrm S}\mid W_i,X_i)$; four first-order equivalent estimators; bootstrap |
| Class size and graduation | [[Athey Chetty Imbens 2020 - Class Size and Graduation Application]] | application | estimators | OLS -1.76 pp vs ESC +0.69 pp; ESC matches STAR on grades 4-8 |
| Surrogates and holdout tests | [[Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work]] | concept | identification, application | strictly weaker than surrogacy; surrogate estimate about twice ESC |

## Notes

- [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]] — CONTAINS: research question, ESC in brief, title history, headline-numbers table, Source Map, relevance to marketing measurement.
- [[Athey Chetty Imbens 2020 - Setup and Linear Control Function]] — CONTAINS: Sec. 2.1 setup and samples, Eq. (2.1), linear model, Def. latent unconfoundedness in linear form (Eq. 2.2), Eqs. (2.3)-(2.4), Introduction's three steps, implied-$\delta$ example.
- [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]] — CONTAINS: Eqs. (3.1)-(3.2), Def. Assumptions 1-3, Lemma 1 with proof idea, Eq. (3.5), DiD/CIC analogy, Def. Assumption 4, Remarks 1-2, Imbens-Newey comparison table, Theorem 1, identification formula (App. A), Lemma 2 (MAR).
- [[Athey Chetty Imbens 2020 - Estimators and Inference]] — CONTAINS: Sec. 4 control variable and Step 3, printed-formula caveats, bootstrap (fn. 10), Stata code (App. C), imputation, weighting and influence-function estimators (App. B), worked residual example.
- [[Athey Chetty Imbens 2020 - Class Size and Graduation Application]] — CONTAINS: Sec. 5.1 data and App. Table 1, Table 1 and App. Table 2, fns. 7-9, Figs. 2-6 read approximately, App. Fig. 1, scaling example.
- [[Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work]] — CONTAINS: Fig. 1 comparison table, holdout tests, heuristic corollary, related-work table, Sec. 6 limits and extensions, fn. 11, marketing holdout example.

## Sources
- [[raw/2006.09676 Athey Chetty Imbens 2020 - Experimental Selection Correction.md]] — arXiv:2006.09676v2 (28 May 2025), 39 PDF pages incl. Appendices A-C. Sole source.

## See Also
- [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]] — combining experimental and observational estimates of the same outcome by cross-validation.
- [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]], [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]], [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]] — other ways to fuse experiments with observational data.
- [[Dahabreh 2020 - Extending Inferences from a Randomized Trial - Overview]], [[Degtiar Rose 2023 - Generalizability and Transportability Review - Overview]] — transporting trial results.
