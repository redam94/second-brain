---
title: "Index: Shi Pan Miao 2021 - Data Integration in Causal Inference"
tags:
  - type/index
  - source/ingested
  - topic/causal-transportability
parent: "[[../_Index|Causal Transportability]]"
date_updated: 2026-12-03
concept_count: 7
---

# Shi Pan Miao 2021 - Data Integration in Causal Inference

> [!abstract] Routing Summary
> This folder captures Shi, Pan & Miao (arXiv 2110.01106, 2021), *Data Integration in Causal Inference*. The review organises causal data integration by each dataset's missing-data pattern. It covers:
> - generalizing and transporting trials with outcome-regression, IPW and doubly robust AIPW estimators, including covariates observed only on a subsample of the target (Table 1);
> - correcting confounded observational studies with trial or validation data, and borrowing external controls;
> - data combination when no sample has every variable: moment restrictions, statistical matching and regression with data fusion;
> - two-sample IV and Mendelian randomization;
> - distributed data under privacy limits, Bayesian borrowing and multi-environment causal discovery.
>
> It contains 7 notes plus this index.
> - Need the paper on one page, the missing-pattern table, the section-to-note map or the marketing reading? → [[Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview]]
> - Need $\tau$, $\tau_1$, $\tau_0$, the confounding, selection and collider biases, or Assumptions 1-5? → [[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]]
> - Need OR, IPW and AIPW for generalizability vs transportability, or which targets are identified when covariates come from a subsample (Table 1)? → [[Shi Pan Miao 2021 - Generalizability and Transportability Estimators]]
> - Need to correct an observational study with a trial, the bias function $\lambda$, the validation-sample control variate, or external controls? → [[Shi Pan Miao 2021 - Bias Correction and External Controls]]
> - Need moment restrictions with a shared variable, eq. (9), statistical matching, eq. (10), or summary-level fusion? → [[Shi Pan Miao 2021 - Data Combination Without Complete Data]]
> - Need two-sample IV, TS2SLS or two-sample Mendelian randomization? → [[Shi Pan Miao 2021 - Two-Sample IV and Mendelian Randomization]]
> - Need distributed-data sharing levels, Bayesian borrowing, causal discovery across environments or the paper's closing discussion? → [[Shi Pan Miao 2021 - Distributed, Bayesian and Causal Discovery Settings]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Review framework | [[Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview]] | overview | [[Potential Outcomes Framework]] | settings classified by what each sample observes (Table 2) |
| Targets and assumptions | [[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]] | definition | overview | $\tau,\tau_1,\tau_0$; treatment and selection exchangeability and positivity |
| Trial-to-target estimators | [[Shi Pan Miao 2021 - Generalizability and Transportability Estimators]] | method | assumptions | AIPW doubly robust in $P(S=1\mid X)$ or $m_a$; under S2.2 $\tau$ not identifiable, $\tau_0$ is |
| Bias correction, external controls | [[Shi Pan Miao 2021 - Bias Correction and External Controls]] | method | estimators | bias function $\lambda(X_1;\varphi)$; optimal $\hat\tau_1+\alpha(\hat\tau_{ep,1}-\hat\tau_{ep,0})$ |
| Data combination | [[Shi Pan Miao 2021 - Data Combination Without Complete Data]] | method | assumptions, estimators | DR estimators under $S\perp(Y,X)\mid Z$; matching valid under $Y\perp X\mid Z$ |
| Two-sample IV | [[Shi Pan Miao 2021 - Two-Sample IV and Mendelian Randomization]] | method | data combination, [[Instrumental Variables]] | ATE $=\operatorname{cov}(Z,Y)/\operatorname{cov}(Z,A)$; TS2SLS more efficient than the ratio |
| Distributed, Bayesian, discovery | [[Shi Pan Miao 2021 - Distributed, Bayesian and Causal Discovery Settings]] | synthesis | assumptions | four sharing levels; verify-in-sample vs verify-out-of-sample |

## Notes

- [[Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview]] — CONTAINS: research question, type of paper, Table 2 missing-pattern summary, main messages, Source Map, relevance to marketing measurement, geo-test example.
- [[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]] — CONTAINS: Sec. 2 notation, Def. target effects, three biases, Def. Assumptions 1-3 with eq. (1), Def. Assumptions 4-5 with eq. (2) and weaker versions, lift-test audience example.
- [[Shi Pan Miao 2021 - Generalizability and Transportability Estimators]] — CONTAINS: scenarios S1, S2.1, S2.2, eqs. (3)-(7), Theorem-style AIPW eq. (8) and double robustness, Table 1 summary with footnotes, survey-covariates example.
- [[Shi Pan Miao 2021 - Bias Correction and External Controls]] — CONTAINS: Sec. 3.1.4 list, Def. confounding-bias function, secondary-outcome and validation-sample methods, Sec. 3.3 external controls, Table 2 label warning, lift-test calibration example.
- [[Shi Pan Miao 2021 - Data Combination Without Complete Data]] — CONTAINS: Sec. 4.1.1 moment restrictions, ATT and IV examples, eq. (9), separable moments, conditional independence, statistical matching, eq. (10), Sec. 4.3 bounds and $K+1$ datasets, clean-room example.
- [[Shi Pan Miao 2021 - Two-Sample IV and Mendelian Randomization]] — CONTAINS: IV conditions, ratio estimand, Def. two-sample IV and TS2SLS, heterogeneous samples, Mendelian randomization literature groups, Table 2 label warning, bid-multiplier example.
- [[Shi Pan Miao 2021 - Distributed, Bayesian and Causal Discovery Settings]] — CONTAINS: Sec. 5.1 sharing-level table, Sec. 5.2 Bayesian methods, Sec. 5.3 two types of discovery, Sec. 6 discussion, clean-room ladder example.

## Sources
- [[raw/2110.01106 Shi Pan Miao 2021 - Data Integration in Causal Inference.md]] — arXiv:2110.01106v1 (3 Oct 2021), 37 PDF pages; main text, Tables 1-2 and references pp. 21-28 and 35 read. Sole source.

## See Also
- [[Degtiar Rose 2023 - Generalizability and Transportability Review - Overview]], [[Dahabreh 2020 - Extending Inferences from a Randomized Trial - Overview]] — transporting trial results.
- [[Pearl Bareinboim 2014 - External Validity and Transportability - Overview]], [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]] — graphical transportability and data fusion.
- [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]], [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]], [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]], [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]] — combining experiments with observational data.
