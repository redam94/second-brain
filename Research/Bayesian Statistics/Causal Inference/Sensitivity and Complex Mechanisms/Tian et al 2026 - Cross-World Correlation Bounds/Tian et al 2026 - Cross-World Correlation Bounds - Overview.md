---
title: "Tian et al 2026 - Cross-World Correlation Bounds - Overview"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/bayesian-statistics
  - type/overview
  - doc/paper
source: "[[raw/2611.32615 Tian et al 2026 - Cross-World Correlation Bounds.md]]"
source_location: "Whole paper, arXiv:2611.32615v1, pp. 1-24 (Secs. 1-5, references); Supplementary Material not read"
date_ingested: 2026-12-03
folder: "Bayesian Statistics/Causal Inference/Sensitivity and Complex Mechanisms/Tian et al 2026 - Cross-World Correlation Bounds"
doc_type: paper
status: ingested
depends_on:
  - "[[Instrumental Variables and Principal Stratification]]"
  - "[[Unidentified Parameters - Partial Identification and Bayesian Updating]]"
used_by:
  - "[[Tian et al 2026 - Cross-World Correlation and Principal Strata]]"
aliases:
  - "Partial Identification under Imperfect Compliance via Cross-World Correlation Restriction"
  - Tian et al 2026
  - cross-world correlation restriction
  - cross-world correlation sensitivity analysis
---

# Tian et al 2026 - Cross-World Correlation Bounds - Overview

> [!summary]
> Tian, Liu, Liu and Wu use one number, the **cross-world correlation** $\rho=\mathrm{Corr}(T(0),T(1))$ between a unit's treatment status under each instrument value, as the sensitivity parameter for randomized experiments with imperfect compliance and a binary outcome. The data never identify $\rho$, but once the two treatment marginals are known each feasible $\rho$ pins down the shares of never-takers, compliers, defiers and always-takers, and **monotonicity is the top of the feasible range**. The paper derives closed-form sharp bounds for the ATE and the LATE at a fixed $\rho$ and over ranges of $\rho$. For the ATE, smaller $\rho$ means tighter bounds, and restricting $\rho$ can beat the Balke-Pearl bounds even though monotonicity itself cannot. For the LATE, bounds need not move monotonically in $\rho$, point identification has exact conditions, and a **breakdown point** marks where the Wald ratio leaves the identified set.

## Overview

**Research question.** In an encouragement design or a trial with noncompliance, random assignment and the exclusion restriction alone give the Balke-Pearl bounds for the ATE and only bounds for the LATE. Adding monotonicity (no defiers) point-identifies the LATE by the Wald ratio but does not sharpen the ATE bounds. Monotonicity is often doubtful (college proximity can push some people away from college through its costs), yet analysts may still know something about compliance behaviour. Is there a single, interpretable parameter that spans the range from "no restriction" to "monotonicity", and what does each value of it imply for the ATE and LATE?

**Answer.** The cross-world correlation of the potential treatment statuses. Positive values are plausible in many applications: someone with a strong underlying propensity to take the treatment is likely to take it under either assignment. Restricting $\rho$ to a prespecified range, even one that still allows defiers, gives a sensitivity analysis that encompasses the Balke-Pearl bounds and the Wald ratio as special cases.

**Three new insights** (the authors' list): (i) restrictions on $\rho$ can strictly sharpen the Balke-Pearl bounds even when defiers remain possible; (ii) necessary and sufficient conditions characterize point identification of the LATE at a fixed $\rho$; (iii) the thresholds for sharpening the ATE bounds and for excluding the Wald ratio from the LATE identified set are explicitly ordered.

## Main Content

### Main results (the paper's Table 1)

| Estimand | Assumptions 1-2 (random assignment, exclusion) | Adding monotonicity (Assumption 3) | Adding a correlation restriction (Assumption 4) |
|---|---|---|---|
| ATE | Balke-Pearl bounds | unchanged | can be tighter |
| LATE | sharp bounds | point identified (Wald ratio) | can be tighter |

The Wald ratio always lies inside the baseline LATE identified set but may fall outside the set under a correlation restriction.

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Sec. 1 (pp. 2-4) | motivation, contributions, three strands of IV literature | this overview |
| Sec. 2, Sec. 3.1, Table 1 (pp. 4-8) | setup, Assumptions 1-4, strata as functions of $\rho$, feasible range, Proposition 1 | [[Tian et al 2026 - Cross-World Correlation and Principal Strata]] |
| Sec. 3.2, Sec. 3.4 first half (pp. 8-14) | Theorem 1, Corollary 1, Balke-Pearl recovery, Lemma 1, Proposition 2 | [[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]] |
| Sec. 3.3, Sec. 3.4 second half (pp. 10-14) | Theorem 2, sign condition, Remark 1, Theorem 3, Corollaries 2-3, Propositions 3-4 | [[Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown]] |
| Sec. 4, Figs. 1-4 (pp. 14-21) | three-step workflow; FLU, IMPROVE, Beam and Head examples | [[Tian et al 2026 - Four Randomized Encouragement Applications]] |
| Sec. 5 (p. 21) | conclusion and extensions | this overview |

### Headline numbers from the applications

| Study | Feasible $\rho$ range | Baseline ATE | Baseline LATE | Wald ratio | What the restriction adds |
|---|---|---|---|---|---|
| FLU (influenza letters, 2,861 patients) | $[-0.322, 0.725]$ | $[-0.239, 0.642]$ | $[-0.406, 0.049]$ | −0.125 | LATE strictly negative for every $\rho>0.643$ |
| IMPROVE (aneurysm repair, 501 patients) | $[-0.454, 0.335]$ | $[-0.260, 0.297]$ | $[0.004, 0.248]$ | 0.079 | over $\rho\in[0.138, 0.335]$ the LATE interval is $[0.005, 0.143]$, a 43.11% narrower width |
| Beam (job-fair vouchers, 220 participants) | $[-0.421, 0.455]$ | $[-0.188, 0.493]$ | $[-0.080, 0.236]$ | 0.2188 | Wald ratio excluded for $\rho<0.281$ |
| Head (epidural analgesia, 116 participants) | $[-0.781, 0.044]$ | $[0.029, 0.112]$ | $[0.065, 0.069]$ | 0.068 | LATE point identified at every fixed $\rho$; Wald ratio outside the set for every $\rho$ below the upper endpoint |

### Conclusion and extensions (Sec. 5)

The approach keeps random assignment and the exclusion restriction and characterizes the dependence between a unit's potential treatment statuses through one correlation. The authors see extensions to multivalued assignments and treatments as desirable; these would need interpretable restrictions on richer compliance structures, for which existing methods for discrete causal models (Duarte et al. 2024; Song et al. 2024) may provide a foundation. The paper reports identification results only; estimation is by plugging in cell proportions, and no inference procedure or confidence intervals are given in the main text.

### Relevance to marketing measurement

The paper's applications are medical and economic; the translations below are illustrative, not analyses in the paper.

- **Ad holdouts with leakage.** In a user-level ad experiment the assignment $Z$ (eligible vs holdout) is random but exposure $T$ is not, and the standard ITT-to-treatment-on-the-treated rescaling relies on one-sided noncompliance or monotonicity ([[From ITT to Treatment-on-the-Treated in Ad Experiments]]). When holdout users can still be reached (a leaky holdout, cross-device exposure, another campaign serving the same creative) and some eligible users are shown less because of assignment (frequency caps or auction interactions), defiers are possible. The cross-world correlation lets an analyst keep the experiment's randomization while relaxing monotonicity gradually.
- **A defensible prior on $\rho$.** Heavy users are exposed whatever their assignment and light users rarely, so the two potential exposures are plausibly positively correlated. Stating "$\rho\ge0$" or "$\rho\ge0.3$" is often easier to defend than "no defiers"; the paper's Corollary 1 says only the upper endpoint of the range matters for the ATE.
- **Check the Wald ratio, not just its interval.** Proposition 3 gives a breakdown point below which the usual ITT/(exposure difference) lift is not even a possible LATE value. Reporting it alongside the ratio tells a stakeholder how much defier behaviour the headline number can survive.
- **Geo tests with imperfect compliance.** In geo experiments where treated markets do not all run the campaign and some control markets receive spillover spend, the same binary-IV structure applies at the market level, with the caveat that the paper covers binary outcomes (for example, whether a market hit a sales target).
- **Bayesian reading.** $\rho$ is an unidentified parameter: the data update the strata only through the identified marginals, so a prior on $\rho$ passes through unchanged ([[Unidentified Parameters - Partial Identification and Bayesian Updating]]). As data accumulate, a posterior for the ATE or LATE under a prior supported on a range of $\rho$ stays spread over (at most) the paper's identified set for that range, with the prior deciding where inside it the mass sits.

**Worked example.** PyMC Challenges E137, "When the holdout leaks": [E137_when_the_holdout_leaks](https://redam94.github.io/pymc-challenges/examples/E137_when_the_holdout_leaks.html).

## Examples

See [[Tian et al 2026 - Cross-World Correlation and Principal Strata]] for the strata shares implied by different $\rho$ in the FLU data, and [[Tian et al 2026 - Four Randomized Encouragement Applications]] for a reconstruction of the Head example.

## Connections

- **Compliance strata and the Wald estimand:** [[Instrumental Variables and Principal Stratification]] (Bayesian IV with latent strata under monotonicity), [[Instrumental Variables]] and [[Local Average Treatment Effects]] (the econometric treatment of LATE and the Wald ratio).
- **Potential outcomes:** the "cross-world" quantities $T(0)$ and $T(1)$ are never jointly observed for one unit ([[Potential Outcomes Framework]]).
- **Related work named in Sec. 1:** sharp bounds under random assignment and exclusion (Robins 1989; Manski 1990; Balke and Pearl 1997; Kitagawa 2021; Richardson and Robins 2010, 2014; Swanson et al. 2018; Levis et al. 2025; Kédagni et al. 2024); monotonicity and the Wald ratio (Imbens and Angrist 1994; Angrist et al. 1996; Imbens and Rubin 1997; Bai et al. 2026); relaxing monotonicity (de Chaisemartin 2017; Small et al. 2017; Dahl et al. 2023); defier share as a sensitivity parameter (Swanson and Hernán 2018; Huber 2014; Noack 2021; Yap 2025); joint relaxations of monotonicity and independence (Picchetti 2026). The term "cross-world" follows Bodik et al. (2026).

## See Also

- [[Sensitivity Analysis in Observational Studies]] — sensitivity parameters for unmeasured confounding, the analogue on the observational side.
- [[Causal Estimands]] — ATE vs LATE as targets.
