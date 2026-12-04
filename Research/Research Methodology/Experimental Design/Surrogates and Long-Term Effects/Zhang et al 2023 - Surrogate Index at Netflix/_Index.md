---
title: "Index: Zhang et al 2023 - Surrogate Index at Netflix"
tags:
  - type/index
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/online-experimentation
parent: "[[Research/Research Methodology/Experimental Design/Surrogates and Long-Term Effects/_Index|Surrogates and Long-Term Effects]]"
date_updated: 2026-12-03
concept_count: 5
---

# Zhang et al 2023 - Surrogate Index at Netflix

> [!abstract] Routing Summary
> This folder captures Zhang, Zhao, Dimakopoulou, Le & Kallus (arXiv 2311.11922, 2023; v2 2024), *Evaluating the Surrogate Index as a Decision-Making Tool Using 200 A/B Tests at Netflix*: a five-page empirical validation over 1,098 arms of 200 personalisation tests, comparing a 14-day linear auto-surrogate index (trained on pre-test data or on a similar test) with the directly measured 63-day effect. It reports lower variance, near-zero mean error with fat tails, about 95% agreement in conclusions, 79% precision and 65% recall for launch decisions, and a throughput argument for shorter tests. It builds on the definitions in the Athey Chetty Imbens Kang 2016 folder. It contains 5 notes plus this index.
> - Need the paper on one page, headline numbers or the ad-lift reading? → [[Zhang et al 2023 - Surrogate Index at Netflix - Overview]]
> - Need Eqs. 1-3, the auto-surrogate definition, or the Pre-Test and Similar Test designs? → [[Zhang et al 2023 - Auto-Surrogate Index and Training Designs]]
> - Need Figs. 1-3: variance, unbiasedness on average, fat tails, the single-test trajectory? → [[Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates]]
> - Need Fig. 4, agreement, precision and recall, and the arithmetic check? → [[Zhang et al 2023 - Decision Agreement, Precision and Recall]]
> - Need the 300% capacity and 53% break-even argument and its assumptions? → [[Zhang et al 2023 - Throughput versus Long-Term Accuracy]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Auto-surrogate index, training designs | [[Zhang et al 2023 - Auto-Surrogate Index and Training Designs]] | method | [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]], [[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]] | $\mu_i=\beta_0+\sum_{t\le T}\beta_tY_{it}$; $T=63$ reproduces the direct read |
| Distribution of estimates | [[Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates]] | application | auto-surrogate note, [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]] | lower variance; mean difference about 0; fat tails |
| Decision agreement | [[Zhang et al 2023 - Decision Agreement, Precision and Recall]] | application | distribution note | about 95% agreement; 79% precision, 65% recall; no sign reversals |
| Throughput trade-off | [[Zhang et al 2023 - Throughput versus Long-Term Accuracy]] | concept | decision note | up to 300% more capacity; about 53% more tests to break even |

## Notes

- [[Zhang et al 2023 - Surrogate Index at Netflix - Overview]] — CONTAINS: research question, headline-numbers table, map of the cluster, relevance to ad-lift, delayed conversions, adstock and geo pre-periods, confusion-matrix example, limitations.
- [[Zhang et al 2023 - Auto-Surrogate Index and Training Designs]] — CONTAINS: Eq. 1 direct read, Def. auto-surrogate index (Eqs. 2-3), special cases $T=63$ and running mean, mapping to the Athey et al. notation, Def. Pre-Test and Similar Test designs, comparability table, omissions, illustrative pull-forward example.
- [[Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates]] — CONTAINS: Fig. 1 read-offs, Fig. 2 trajectory table, Fig. 3 differences, link to Remark 7 variance reduction, example on unbiased-on-average.
- [[Zhang et al 2023 - Decision Agreement, Precision and Recall]] — CONTAINS: Fig. 4 confusion matrices in full, stated results, recomputation table and discrepancy, asymmetric-error reading, worked precision and recall.
- [[Zhang et al 2023 - Throughput versus Long-Term Accuracy]] — CONTAINS: capacity argument, Def. assumptions (i)-(iii), what the argument leaves out, illustrative testing-budget example.

## Sources
- [[raw/2311.11922 Zhang et al 2023 - Surrogate Index at Netflix.md]] — arXiv:2311.11922v2 (30 Jan 2024), 5 PDF pages; full text read (HTML v2 and PDF pp. 1-4). Sole source.

## See Also
- [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]] — the method being evaluated.
- [[Online Experimentation - Overview]] — the experimentation context.
- [[CUPED and Regression-Adjusted Variance Reduction]] — regression on the same metric's earlier values, for variance rather than prediction.
- [[Hung Chen 2026 - Proximal Surrogate Index - Overview]] — the sibling folder on confounded surrogates.
