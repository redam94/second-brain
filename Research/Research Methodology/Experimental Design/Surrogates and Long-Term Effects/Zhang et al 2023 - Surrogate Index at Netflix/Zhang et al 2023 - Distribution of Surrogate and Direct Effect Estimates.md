---
title: "Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/online-experimentation
  - type/application
  - doc/paper
source: "[[raw/2311.11922 Zhang et al 2023 - Surrogate Index at Netflix.md]]"
source_location: "Sec. 2 last paragraph and Fig. 1, pp. 2-3; Sec. 3 paras. 1-2 with Figs. 2-3, pp. 2-4"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Zhang et al 2023 - Surrogate Index at Netflix"
doc_type: paper
status: ingested
depends_on:
  - "[[Zhang et al 2023 - Auto-Surrogate Index and Training Designs]]"
  - "[[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]]"
used_by:
  - "[[Zhang et al 2023 - Decision Agreement, Precision and Recall]]"
aliases:
  - surrogate index variance reduction at Netflix
  - fat-tailed surrogate index errors
---

# Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates

> [!summary]
> Across the 1,098 arms, both auto-surrogate indices (Pre-Test and Similar Test) give a distribution of estimated long-term effects that is narrower than the distribution of direct 63-day reads, as the theory predicts. The difference between index and direct read has a mean of essentially zero, so the index is unbiased on average across tests, but that difference is fatter-tailed than a normal distribution. In one illustrative long-running test, the index settles near the 63-day effect within about ten days and stays inside the direct read's confidence band, while the direct running read overshoots for several weeks. The two training designs give almost identical results.

## Overview

These are the paper's descriptive results (Figs. 1-3). No numerical summaries are printed; values below are read from the figures.

## Main Content

### Lower variance than the direct read (Fig. 1)

- **Common scale.** With all three distributions scaled by the standard deviation of the direct reads, the direct-read density peaks near 0.62, the Pre-Test index near 0.75 and the Similar Test index near 0.71: the index distributions are more concentrated.
- **Each scaled by its own SD.** All three peak near 0.6, above the 0.4 of a standard normal, with heavier tails: treatment-effect estimates across tests are fat-tailed, as reported by Peysakhovich and Lada (2016), Peysakhovich and Eckles (2018), Coey and Cunningham (2019) and Azevedo et al. (2020).

The lower spread is "consistent with the theory": replacing the realised long-term outcome by its prediction from early outcomes removes the part of the long-term noise not explained by the surrogates (Remark 7 in [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]]). Part of the narrower spread may also be shrinkage of true effects if the index understates late changes; the figure alone cannot separate the two.

### One test over time (Fig. 2)

Estimated effect of one arm against day $t$, for the direct running read at day $t$, the Pre-Test index and the Similar Test index using $t$ days:

| Day range | Direct read at day $t$ | Index read with $t$ days |
|---|---|---|
| 1-3 | very wide interval, crosses zero, starts negative | starts near zero, narrower |
| about 7-10 | rising, above the 63-day value by about day 11 | reaches close to the 63-day value |
| about 11-28 | stays above the 63-day value | tracks the 63-day value |
| 28-63 | declines towards the 63-day value | stays on it; all three converge |

The 63-day estimate and its 95% interval are drawn as reference lines; the index bands are narrower than the direct band throughout. The paper reads this as the index recovering the long-term effect "at much shorter timescale and with lower variance", consistent with Athey et al., and notes the two training designs are highly aligned. It is one test, chosen as illustrative.

### Differences from the direct read (Fig. 3)

The density of (index read minus 2-month read), scaled by the standard deviation of the differences:

- The empirical means (vertical lines) sit at about zero for both designs: the index "unbiasedly" recovers the directly measured effect, which is itself unbiased for the true effect under SUTVA.
- The densities peak near 0.57, against 0.4 for a standard normal, with long tails out to about $\pm 5$ SDs: most tests are close, a few are far off.

## Examples

> [!example] Example: why "unbiased on average" is not enough for one test
> **Setup.** Suppose index-minus-direct differences across tests have mean zero and a fat-tailed distribution like Fig. 3.
>
> **Programme view.** Averaged over a portfolio of tests, the index neither inflates nor deflates the total measured gain.
>
> **Single-test view.** For the rare test in the tail (for example a novelty effect that fades after week two), the index read can be several standard deviations from the long-term answer.
>
> **Practice.** Use the index to decide routinely, but keep a holdout or a long-running read for tests whose mechanism suggests novelty, fatigue or pull-forward (illustrative advice, not from the paper).

## Connections

- The estimator: [[Zhang et al 2023 - Auto-Surrogate Index and Training Designs]].
- Why the index has lower variance: [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]].
- The GAIN counterpart, where the naive running read also overshoots before declining: [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]].
- Decisions built from these estimates: [[Zhang et al 2023 - Decision Agreement, Precision and Recall]].

## See Also

- [[The Peeking Problem and Optional Stopping]] — the error from stopping on an early direct read, which the index is meant to replace.
