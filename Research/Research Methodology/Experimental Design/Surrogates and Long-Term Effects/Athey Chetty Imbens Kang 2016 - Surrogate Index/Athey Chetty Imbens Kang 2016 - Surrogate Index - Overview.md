---
title: "Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/overview
  - doc/paper
source: "[[raw/1603.09326 Athey Chetty Imbens Kang 2016 - Surrogate Index.md]]"
source_location: "Whole paper, arXiv:1603.09326v5, 75 PDF pages (Sections 1-8 pp. 1-40, Online Appendices A-C pp. 45-75)"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Athey Chetty Imbens Kang 2016 - Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Potential Outcomes Framework]]"
used_by:
  - "[[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]]"
  - "[[Shi Pan Miao 2021 - Bias Correction and External Controls]]"
aliases:
  - "Estimating Treatment Effects using Multiple Surrogates: The Role of the Surrogate Score and the Surrogate Index"
  - "The Surrogate Index: Combining Short-Term Proxies to Estimate Long-Term Treatment Effects More Rapidly and Precisely"
  - Athey Chetty Imbens Kang 2016
  - surrogate index paper
---

# Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview

> [!summary]
> Athey, Chetty, Imbens and Kang (arXiv 2016, v5 2024) estimate a long-term treatment effect from an experiment that only observes short-term outcomes, by borrowing an observational sample that observes the short-term outcomes and the long-term outcome but not the treatment. Under unconfoundedness, the Prentice surrogacy condition and a comparability condition, the average treatment effect equals the average effect of the treatment on the **surrogate index** $\mu(s,x,\mathrm O)=\mathbb E[Y\mid S=s,X=x,P=\mathrm O]$; equivalent weighting (surrogate score) and doubly robust (influence function) representations follow. When the assumptions fail the same estimators still measure a well-defined causal effect, the effect on the index. In the GAIN job training experiment, an index built from six quarters of outcomes recovered the nine-year employment effect (0.064) with all three estimators inside two standard errors after five quarters, while the naive short-run effect needed more than 25 quarters.

## Overview

**Research question.** Decisions are made before long-term outcomes arrive: class-size policy before earnings, job training before lifetime employment, cancer drugs before mortality, and online experiments that "run for 2 weeks or less" while firms care about long-term effects (the paper quotes Gupta et al. 2019). Practitioners look at many short-term outcomes and combine them by judgement, often dropping the insignificant ones. Can the short-term outcomes be combined into one objective, data-driven measure that recovers the long-term effect, and under what assumptions?

**Answer.** Four contributions (Sec. 1):
1. Three assumptions, *Unconfoundedness*, *Surrogacy* (Prentice 1989) and *Comparability* (external validity of the surrogate-outcome relation across the two samples), under which the long-term average treatment effect is identified from an experimental sample (treatment, surrogates) plus an observational sample (surrogates, outcome). The identifying object is the surrogate index, the predicted long-term outcome given the surrogates. In a linear model it reduces to multiplying the experiment's effects on each surrogate by the observational regression coefficients of the outcome on the surrogates.
2. Semiparametric efficiency bounds for two samples and for a single sample with and without surrogacy, which measure how much information the surrogacy assumption carries.
3. Bias formulas and sharp bounds when Surrogacy or Comparability fail (with Unconfoundedness kept). The estimators then still estimate the effect on the surrogate index.
4. A LaLonde-style validation on the multi-site GAIN experiment: hide Riverside's long-term outcome and the other counties' treatment, and check whether surrogates from the first $T$ quarters recover Riverside's 36-quarter effect.

Multiple surrogates are the core idea: a single short-term outcome rarely satisfies surrogacy, but a rich vector of them (hundreds or thousands in modern data) can block more of the causal paths from treatment to outcome.

## Main Content

### Headline numbers

| Setting | Result |
|---|---|
| Identification (Thm. 1) | $\tau=\mathbb E[Y_i(1)-Y_i(0)\mid P_i=\mathrm E]$ equals the effect on $\mu(S,X,\mathrm O)$, an inverse-weighted outcome mean in the observational sample, and the mean of an influence function |
| Value of surrogacy (Thm. 3) | variance-bound reduction $\Delta=\mathbb E\big[\sigma^2(S,X,\mathrm E)\frac{\rho(S,X)(1-\rho(S,X))}{\rho(X)^2(1-\rho(X))^2}\big]\ge0$ |
| GAIN Riverside experiment | 4,405 treated, 1,040 controls; observational sample 13,725 in three other counties |
| Experimental benchmark | +6.4 pp (s.e. 1.2) quarterly employment; +\$249 (s.e. \$84) quarterly earnings, averaged over 36 quarters |
| Six quarters of surrogates (employment) | index 0.061 (0.006), score 0.063 (0.006), influence function 0.064 (0.006); naive six-quarter effect 0.117 (0.010) |
| Six quarters, value of surrogacy in Riverside | $\sqrt{\mathbb V_{\mathrm s}}=0.33\sqrt{\mathbb V_{\mathrm{ns}}}$ |
| Bounds without surrogacy, six quarters | $[-0.186,\,0.124]$; without comparability $[-0.076,\,0.194]$ |
| PDF abstract | six quarters would have given the nine-year employment effect "with a 35% reduction in standard errors" |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1 (pp. 1-5) | motivation, four contributions, library of surrogate indices, related literatures | this note |
| Sec. 2, Tables 1-2 (pp. 5-8) | two-sample setup, Assumption 1, estimand (2.1), notation | [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]] |
| Sec. 3.1-3.3, Figs. 1.a-1.d (pp. 8-15) | Assumptions 2-4, Definitions 1-3, Propositions 1-2, benefits of multiple surrogates | [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]] |
| Sec. 3.4, Table 3, Figs. 2.A-2.C (pp. 15-18) | surrogacy vs mediation vs IV, missing-data form (3.2) | [[Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data]] |
| Online App. B (pp. 45-49) | Assumptions 5-8, Propositions 3-4 | [[Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data]] |
| Sec. 4 (pp. 18-23) | representations (4.1)-(4.5), Theorems 1-3, Remarks 4-9 | [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]] |
| Sec. 5, App. C (pp. 23-27, 73-74) | Theorem 4, Lemmas 1-2, Remarks 10-13, Tables 9-10 | [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]] |
| Sec. 6 (pp. 27-30) | surrogate index, surrogate score, influence function and double matching estimators | [[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]] |
| Sec. 7, Figs. 3-4, Tables 4-8 (pp. 30-38, 45) | GAIN data, estimators, results, assumption tests, bounds, value of surrogacy | [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] |
| Sec. 8 (pp. 38-39) | conclusion | this note |
| References, proofs (pp. 39-44, 49-73) | bibliography; proofs of Propositions 1-3, Theorems 1-4, Lemmas 1-2 | partly read; not captured beyond the proof sketches in the theorem notes |

### Related literatures (Sec. 1)

- **Surrogacy** (Prentice 1989; Day and Duffy 1996; Begg and Leung 2000; Frangakis and Rubin 2002, among others). The earlier literature took the surrogate-outcome relation as known; this paper estimates it from a second sample, carries its uncertainty and states the assumption (Comparability) that licenses the transfer.
- **Mediation** (Baron and Kenny 1986; VanderWeele 2015). Mediation decomposes an effect into direct and indirect parts with all variables observed together; surrogacy assumes the direct effect away.
- **Missing data and data fusion** (Rubin 1976; Little and Rubin; Rässler 2004, 2012; Graham, Pinto and Egel 2016). The key assumptions are close to missing at random applied to a sample where each variable is missing in one part.

### Relevance to marketing measurement

- **Short tests, long payoffs.** A conversion-lift test or geo test runs for weeks, while the quantity the media plan needs (incremental sales over the life of the adstock, repeat purchase, customer value) arrives months later. The surrogate index is the formal way to read a long-run effect off short-run test metrics: fit $\mathbb E[\text{long-run outcome}\mid\text{short-run metrics},X]$ on historical customers or markets, apply it to the test's treated and control units, and difference. See [[Carryover (Adstock) Functional Forms]] for why the short window misses most of brand media's effect.
- **The paper's own ad example.** Figures 1.c-1.d use an advertisement: an informative ad raises interest in an item, which raises engagement with the site, which drives purchase. "Click on ad" alone is not a valid surrogate, and a clickbait ad that raises clicks without raising interest breaks it entirely; adding "time spent on site" reduces the bias. This is the classic danger of optimising creative to a proxy KPI (CTR, view-through) that the treatment can move without moving the outcome.
- **Comparability is the geo-test worry.** The observational sample (other markets, past campaigns, a CRM history) must share the experimental sample's outcome-given-surrogates relation. In GAIN it failed measurably because Riverside ran a different programme; for media, a surrogate model trained on markets with different competitive pressure, seasonality or creative may not transfer. [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]] gives an alternative that drops surrogacy but needs the treatment observed in the observational data.
- **Precision, not just speed.** Theorem 2 and Remark 7 show that the surrogate index can beat the experiment's own long-run outcome on variance, because the index replaces a noisy outcome by its prediction. That matters for MMM calibration: a lift estimate on a surrogate index has a tighter interval to pass to the model as a prior.
- **Library of surrogate indices.** The paper's proposed path is to validate, across many studies, the smallest set of short-run metrics that matches long-run effects, and then reuse that index. For an advertiser this is a validated "test KPI" that a long-horizon holdout has shown to track long-run sales.

## Examples

See [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] for the full Riverside tables, and [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]] for the four multiple-surrogate DAGs (skills, noisy exams, informative ad, clickbait ad).

### Limitations and open directions

- Surrogacy and Comparability have no testable implications with two samples (Remark 1, Theorem 1(iii)); the paper's checks need extra data (a held-out site or later outcomes).
- Without a bounded outcome the bias bounds are uninformative (Lemmas 1-2); in GAIN even the binary-outcome bounds are wide at six quarters.
- Finite-sample behaviour with high-dimensional surrogates is not characterised; the application uses linear and logistic models.
- The double matching estimator is offered for intuition and is not efficient.
- An earlier version had an error in the influence function, corrected following Chen and Ritzwoller (2023) (Remark 4).

## Connections

- The two-sample design is a data-fusion problem: [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]], [[Pearl 2014 - Motivating Examples and Transport Formulas]].
- The surrogate score plays the role of the propensity score: [[Propensity Score and the Balancing Property]].
- The influence-function representation is the AIPW structure: [[DML Estimators for ATE and the Interactive Model]], [[Q - The Common Structure of Doubly-Robust Estimators]].
- Mediation background: [[Imai 2010 - Causal Mediation Analysis - Overview]].
- Choosing a long-run estimand before a design: [[Estimands in Longitudinal Research]].
- Competing two-sample approach with latent unconfoundedness: [[Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work]].
- Delayed outcomes in online testing: [[Delayed and Censored Feedback - Overview]], [[Online Experimentation - Overview]].

## See Also

- [[Zhang et al 2023 - Surrogate Index at Netflix - Overview]] — the surrogate index evaluated as a decision tool on 200 Netflix A/B tests.
- [[Hung Chen 2026 - Proximal Surrogate Index - Overview]] — replaces surrogacy's no-confounding requirement with proxy variables.
- [[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]] — the unconfoundedness sensitivity literature the bias section parallels.
