---
title: "Zhang et al 2023 - Surrogate Index at Netflix - Overview"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/online-experimentation
  - type/overview
  - doc/paper
source: "[[raw/2311.11922 Zhang et al 2023 - Surrogate Index at Netflix.md]]"
source_location: "Whole paper, arXiv:2311.11922v2, 5 PDF pages (Abstract; Sec. 1 Introduction, Sec. 2 Setting with Eqs. 1-3 and Fig. 1, Sec. 3 Results with Figs. 2-4)"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Zhang et al 2023 - Surrogate Index at Netflix"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]]"
  - "[[Online Experimentation - Overview]]"
used_by:
  - "[[Zhang et al 2023 - Auto-Surrogate Index and Training Designs]]"
aliases:
  - "Evaluating the Surrogate Index as a Decision-Making Tool Using 200 A/B Tests at Netflix"
  - Zhang et al 2023
  - Netflix surrogate index study
---

# Zhang et al 2023 - Surrogate Index at Netflix - Overview

> [!summary]
> Zhang, Zhao, Dimakopoulou, Le and Kallus (arXiv 2023, v2 2024) ask whether a surrogate index read after 14 days leads to the same decisions as the directly measured day-63 effect. Across 1,098 arms of 200 personalisation A/B tests at Netflix, a linear **auto-surrogate** index (the long-term average of a daily metric regressed on its first $T$ daily values) gives estimates with lower variance and a mean difference from the direct read of about zero, but with fat tails. Statistical conclusions agree about 95% of the time; for "launch" decisions (positive and significant), the index has 79% precision and 65% recall, and it never recommended launching an arm whose direct read was significantly negative. The authors argue that the extra throughput of two-week tests outweighs the lost recall.

## Overview

**Research question.** Online tests are short because short cycles mean faster iteration and more capacity, but short-term and long-term effects can diverge through novelty effects, user fatigue and "clickbaitness" (Kohavi et al. 2012). The surrogate index of Athey et al. (cited as the 2019 NBER version of [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]]) is the principled fix. Does it work as a decision tool at scale, on real experiments where the long-term answer is known?

**Answer.** It is an empirical validation, not a methods paper. The design is the LaLonde-style check of [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] repeated over hundreds of experiments: run tests for 63 days, compute the direct effect, and compare it with the index estimate that would have been available at day $T$ (the headline uses $T=14$).

## Main Content

### Headline numbers

| Quantity | Value |
|---|---|
| Data | 1,098 test arms from 200 A/B tests of personalisation algorithms |
| Long term | 63 days after a single-shot allocation; metrics are averages of a per-day observation |
| Surrogate index | linear auto-surrogate of order $T$, headline $T=14$ days |
| Training designs | Pre-Test (same users' 63 days before allocation) and Similar Test (another A/B test in the same product space) |
| Agreement of statistical conclusions | about 95% |
| Arms not significant | about 86.5% by the index, about 79% by the 2-month read |
| Launch decisions | 79% precision, 65% recall |
| Index launches an arm with a significantly negative direct read | 0.0% of arms |
| Capacity argument | 2-week cycle could raise capacity by at most 300%; 65% recall needs about 53% more 2-week tests to match 2-month gains |

### Map of the cluster

| Question | Note |
|---|---|
| What is the auto-surrogate index, and how is it trained? | [[Zhang et al 2023 - Auto-Surrogate Index and Training Designs]] |
| How do the index estimates compare in distribution with direct reads? | [[Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates]] |
| How often do decisions agree, and what are precision and recall? | [[Zhang et al 2023 - Decision Agreement, Precision and Recall]] |
| Is faster testing worth the lost recall? | [[Zhang et al 2023 - Throughput versus Long-Term Accuracy]] |
| Where do the definitions of surrogacy and comparability come from? | [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]] |

### Relevance to marketing measurement

- **Ad-lift and conversion-lift tests.** Lift tests are usually read at the end of a short window, while the business cares about 60- to 90-day revenue or retention. An auto-surrogate index regresses the long-window metric on the daily values of the same metric in the first two weeks, which needs no new data pipeline. The study shows such an index is roughly unbiased on average across many tests but can be badly off for individual tests (fat-tailed differences).
- **Delayed conversions.** Where conversions arrive late, the index plays the role of a model of eventual outcome given early outcome; see [[Delayed and Censored Feedback - Overview]] for the conversion-modelling view.
- **Carryover in MMM.** The gap between a 14-day and a 63-day read is a carryover question; the shape of the decay that an auto-surrogate learns is analogous to the adstock decay of [[Carryover (Adstock) Functional Forms]].
- **Geo tests.** Geo experiments typically run for a few weeks with long post-periods; the Pre-Test training design (fit the index on the same units' pre-period) maps directly onto geo pre-periods, though the paper tests it only on user-level data.
- **Portfolio thinking.** The decision metrics (precision, recall, sign errors) are the right yardstick for a test programme, not the error of any single estimate.

## Examples

> [!example] Example: reading the confusion matrix as a launch policy
> **Setup.** Rows are the 63-day reads, columns the 14-day index reads, both classified as significantly positive, not significant or significantly negative (Fig. 4, Pre-Test index).
>
> **Launch set by the direct read.** 6.9% + 3.4% = 10.3% of arms.
>
> **Launch set by the index.** 6.9% + 1.5% = 8.4% of arms, none of which is significantly negative by the direct read.
>
> **Reading.** The index is conservative: it misses some winners (3.4% of arms) and promotes a few arms that are not significant at 63 days (1.5%), but it does not reverse signs.

### Limitations

- A short note: no outcome names, effect sizes, sample sizes per arm, standard-error computation or model fit statistics are reported.
- Only linear auto-surrogate indices are examined; no other short-term metrics, covariates or nonlinear models.
- The "long term" is only 63 days, so the result says little about effects measured in quarters or years.
- No formal check of Surrogacy or Comparability; the Pre-Test design in particular assumes that the pre-allocation relation between early and later days carries over to the post-allocation period.
- The stated 95% agreement, 79% precision and 65% recall cannot be reproduced exactly from the rounded cells of Fig. 4 (see [[Zhang et al 2023 - Decision Agreement, Precision and Recall]]).

## Connections

- Core definitions and identification: [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]], [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]].
- The index estimator applied here: [[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]].
- The experimentation context: [[Online Experimentation - Overview]]; regression on pre-period values of the same metric also underlies [[CUPED and Regression-Adjusted Variance Reduction]].
- Long-run versus short-run estimands: [[Estimands in Longitudinal Research]].

## See Also

- [[Hung Chen 2026 - Proximal Surrogate Index - Overview]] — what to do when the short-term metrics do not satisfy Surrogacy because of an unobserved confounder.
- [[The Peeking Problem and Optional Stopping]] — another source of error from reading tests early.
