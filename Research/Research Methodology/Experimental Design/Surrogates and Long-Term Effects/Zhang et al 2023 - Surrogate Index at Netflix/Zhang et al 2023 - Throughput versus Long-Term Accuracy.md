---
title: "Zhang et al 2023 - Throughput versus Long-Term Accuracy"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/online-experimentation
  - type/concept
  - doc/paper
source: "[[raw/2311.11922 Zhang et al 2023 - Surrogate Index at Netflix.md]]"
source_location: "Sec. 1 paras. 1 and 3, p. 1; Sec. 3 final paragraph, pp. 4-5"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Zhang et al 2023 - Surrogate Index at Netflix"
doc_type: paper
status: ingested
depends_on:
  - "[[Zhang et al 2023 - Decision Agreement, Precision and Recall]]"
used_by: []
aliases:
  - experiment throughput versus recall
  - shorter test cycles with surrogates
---

# Zhang et al 2023 - Throughput versus Long-Term Accuracy

> [!summary]
> Moving from a 2-month to a 2-week testing cycle could at most raise experimentation capacity by 300%. With 65% recall on launch decisions, about 53% more 2-week experiments ($1/0.65\approx1.54$) would be needed to capture the same gains as the 2-month cycle. Under the paper's assumptions (the distribution of true effects does not change as more experiments are run, effects of different experiments add up, and extra experiments cost little at the margin), the throughput of the shorter cycle likely outweighs the reliability of measuring long-term effects directly.

## Overview

The paper ends with a back-of-the-envelope trade-off between how many tests can be run and how often each test reaches the right launch decision.

## Main Content

### The argument

1. **Capacity.** A test slot that lasts 2 weeks instead of 2 months can be reused about four times as often, a capacity increase of up to 300%. The authors note that it is unlikely all of this could be used effectively.
2. **Lost gains per test.** With 65% recall, the 2-week cycle launches 65% of the winners that the 2-month cycle would launch.
3. **Break-even.** To capture the same total gain, one needs $1/0.65\approx 1.54$ times as many tests, about 53% more 2-week experiments (the paper's figure), well under the 300% ceiling.
4. **Conclusion.** If extra experiments have no or very low marginal cost, faster testing wins.

> [!definition] Assumptions behind the throughput argument (Zhang et al 2023)
> (i) The distribution of "true" treatment effects does not change with the number of experiments run; (ii) the treatment effects of different experiments are additive; (iii) additional experiments have no or very low marginal costs.

^def-zhang-throughput-assumptions

### What the argument leaves out

- **Precision.** About one in five index launches (79% precision) is not significantly positive at 63 days. These carry no significant harm (no sign reversals in Fig. 4) but use launch capacity and may add maintenance cost.
- **Missed harms.** Over half of the arms that are significantly negative at 63 days are not flagged at 14 days ([[Zhang et al 2023 - Decision Agreement, Precision and Recall]]). They are not launched either, since they are not significantly positive, so the launch rule is protected; but an "accept unless harmful" rule would not be.
- **Idea supply.** Assumption (i) fails if the best ideas are tested first, so the marginal test has a smaller expected effect.
- **Interaction.** Assumption (ii) fails when features interact, which is common in personalisation.

## Examples

> [!example] Example: a quarterly testing budget (illustrative, not from the paper)
> **Setup.** A team has slots for 6 two-month tests per quarter, or up to 24 two-week tests. Each test has a 10% chance of being a winner worth \$100k.
>
> **Two-month cycle.** $6\times0.10=0.6$ expected winners, worth \$60k, all detected (by definition of the benchmark).
>
> **Two-week cycle with the index.** Suppose the team can generate only 12 good ideas: $12\times0.10\times0.65=0.78$ expected detected winners, worth \$78k. Break-even needs $6/0.65\approx 9.2$ tests, so any idea supply above about 9.2 tests per quarter favours the short cycle.
>
> **Caveat.** If the extra ideas are weaker (lower hit rate), assumption (i) fails and the break-even moves up.

## Connections

- The recall figure used: [[Zhang et al 2023 - Decision Agreement, Precision and Recall]].
- The bias-variance view of choosing the test length is related to sequential reading in [[The Peeking Problem and Optional Stopping]] and [[Always-Valid p-values and the mSPRT]].
- [[Online Experimentation - Overview]] — test programmes and capacity.

## See Also

- [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] — the same "years earlier" argument made for policy evaluation.
