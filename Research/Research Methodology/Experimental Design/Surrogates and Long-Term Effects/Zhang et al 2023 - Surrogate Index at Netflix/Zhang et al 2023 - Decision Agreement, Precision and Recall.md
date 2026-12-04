---
title: "Zhang et al 2023 - Decision Agreement, Precision and Recall"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/online-experimentation
  - type/application
  - doc/paper
source: "[[raw/2311.11922 Zhang et al 2023 - Surrogate Index at Netflix.md]]"
source_location: "Abstract; Sec. 1 para. 3, p. 1; Sec. 3 para. 3 and Fig. 4, p. 4"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Zhang et al 2023 - Surrogate Index at Netflix"
doc_type: paper
status: ingested
depends_on:
  - "[[Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates]]"
used_by:
  - "[[Zhang et al 2023 - Throughput versus Long-Term Accuracy]]"
aliases:
  - surrogate index launch precision and recall
  - surrogate index confusion matrix
---

# Zhang et al 2023 - Decision Agreement, Precision and Recall

> [!summary]
> Each arm is classified as significantly positive, not significant or significantly negative by the 63-day direct read and by the 14-day surrogate index read. The paper reports about 95% agreement, 79% precision and 65% recall for "launch" (significantly positive) decisions, and no case where the index would launch an arm that is significantly negative at 63 days. The index is more often not significant (about 86.5% of arms) than the direct read (about 79%) despite its lower variance. From the rounded cells of Fig. 4 one gets 88% exact agreement, about 82% precision and 67-68% recall, so the basis of the headline figures is not fully recoverable from the paper.

## Overview

This is the paper's main result: a test of the index as a decision rule rather than as an estimator.

## Main Content

### The confusion matrices (Fig. 4)

Percent of the 1,098 arms. Rows: 63-day direct read; columns: surrogate index read.

**Pre-Test index**

| Direct \ Index | sig. positive | not sig. | sig. negative |
|---|---|---|---|
| sig. positive | 6.9 | 3.4 | 0.0 |
| not sig. | 1.5 | 76.4 | 1.1 |
| sig. negative | 0.0 | 5.7 | 4.9 |

**Similar Test index**

| Direct \ Index | sig. positive | not sig. | sig. negative |
|---|---|---|---|
| sig. positive | 7.0 | 3.3 | 0.0 |
| not sig. | 1.5 | 76.5 | 1.1 |
| sig. negative | 0.0 | 5.8 | 4.8 |

### What the paper states

- The index agrees with the long-term read "in terms of statistical hypothesis testing" about 95% of the time.
- Surprisingly, given its lower variance, the index is more often not significant: about 86.5% of index reads against about 79% of 2-month reads.
- If one ships on a significantly positive long-term read, the index achieves 79% precision and 65% recall with respect to the 2-month decision.
- There was not a single case where the index would have launched an arm that was significantly negative when directly measured.

The abstract words the last point differently ("79% and 65% recall"); the body says precision and recall.

### What the cells give

Simple arithmetic on the rounded cells (Pre-Test; Similar Test in brackets):

| Quantity | From the cells | Paper |
|---|---|---|
| Exact agreement (diagonal) | 88.2% (88.3%) | about 95% |
| Direct read not significant | 79.0% (79.1%) | about 79% |
| Index read not significant | 85.5% (85.6%) | about 86.5% |
| Precision for launch, $6.9/(6.9+1.5)$ | 82% (82%) | 79% |
| Recall for launch, $6.9/(6.9+3.4)$ | 67% (68%) | 65% |
| Sign reversals (sig. positive vs sig. negative) | 0.0% | none |

The row of non-significant direct reads matches, but the other headline figures do not follow from the cells as printed. Possible reasons, none stated in the paper: the headline is counted per test rather than per arm, uses a different $T$ or design, or "agreement" means no contradiction in sign rather than the same class. These figures should be treated as approximate.

### Reading the pattern

- **Asymmetric errors.** The index rarely calls significance the direct read does not (1.5% + 1.1% of arms), and misses significance more often (3.4% + 5.7%). It is conservative.
- **Negative effects are missed more than positive ones.** Of arms significantly negative at 63 days (10.6%), the index flags 4.9 points and misses 5.7; of significantly positive ones (10.3%), it flags 6.9 and misses 3.4. Slowly emerging harms, such as fatigue, are what a 14-day read is least able to see.
- **The two training designs are practically indistinguishable.**

## Examples

> [!example] Example: precision and recall for a launch programme
> **Setup.** 1,000 arms, with launch defined as significantly positive at 63 days. Using the Pre-Test cells: 103 true launches.
>
> **Index decisions.** The index launches 84 arms: 69 true launches and 15 that are not significant at 63 days.
>
> **Metrics.** Precision $69/84\approx 0.82$, recall $69/103\approx 0.67$.
>
> **Cost.** 34 good arms are not launched on the 14-day read; none of the 84 launches is significantly harmful at 63 days.

## Connections

- The estimates being classified: [[Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates]].
- Why the index might miss slow harms: violations of Surrogacy discussed in [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]].
- The decision cost of lower recall: [[Zhang et al 2023 - Throughput versus Long-Term Accuracy]].

## See Also

- [[Sample Ratio Mismatch and Trustworthiness Checks]] — other checks a test programme runs before trusting a read.
