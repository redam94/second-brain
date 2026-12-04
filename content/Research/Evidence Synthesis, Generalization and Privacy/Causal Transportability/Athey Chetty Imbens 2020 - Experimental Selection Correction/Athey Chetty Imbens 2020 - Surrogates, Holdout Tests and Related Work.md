---
title: "Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/concept
  - doc/paper
source: "[[raw/2006.09676 Athey Chetty Imbens 2020 - Experimental Selection Correction.md]]"
source_location: "Sec. 1 and Fig. 1, pp. 1-8; Sec. 6 and fn. 11, pp. 25-26; Appendix Fig. 1, p. 34"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Athey Chetty Imbens 2020 - Experimental Selection Correction"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]]"
  - "[[Athey Chetty Imbens 2020 - Class Size and Graduation Application]]"
used_by: []
aliases:
  - ESC vs surrogate index
  - ESC holdout falsification test
---

# Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work

> [!summary]
> The surrogate approach needs (i) treatment to affect the primary outcome only through the secondary outcome and (ii) no unobserved confounding of the secondary-primary relation in the observational data; it does not need treatment in the observational data. ESC needs treatment observed (with variation) in the observational data, but in exchange allows a direct effect of treatment on the primary outcome and an unobserved confounder of treatment and both outcomes, so it "strictly weakens" the surrogacy assumptions. Outcomes seen in both samples but not used in the correction give a falsification test of latent unconfoundedness and external validity jointly. The assumption fails when some shocks move the secondary outcome but not the primary one, and the confounder cannot have more dimensions than the secondary outcomes.

## Overview

This note collects the paper's positioning: the comparison with surrogates (Fig. 1), the holdout-outcome test, a corollary about a common applied heuristic, related work, and the conclusion's limits and extensions.

## Main Content

### Surrogate vs ESC (Fig. 1)

| | Surrogate index | ESC |
|---|---|---|
| Experimental data | $W\to Y^{\mathrm{S}}$ observed; $Y^{\mathrm{P}}$ not observed | same |
| Observational data | $Y^{\mathrm{S}}$ and $Y^{\mathrm{P}}$; $W$ need not be observed | $W$, $Y^{\mathrm{S}}$ and $Y^{\mathrm{P}}$ all observed |
| Effect of $W$ on $Y^{\mathrm{P}}$ | only through $Y^{\mathrm{S}}$ | direct arc $W\to Y^{\mathrm{P}}$ allowed |
| Confounding in observational data | none of the $Y^{\mathrm{S}}$-$Y^{\mathrm{P}}$ relation | an unobserved $U$ may affect $W$, $Y^{\mathrm{S}}$ and $Y^{\mathrm{P}}$, provided the same unobserved confounders drive both outcomes (latent unconfoundedness) |

The surrogate method (Prentice 1989; Athey et al. 2019) is widely used; the paper's concern is that test scores, a standard surrogate in labor economics, miss other pathways such as non-cognitive skills (Heckman et al. 2006; Chetty et al. 2011). "The ESC estimator relaxes these assumptions by (i) permitting a direct effect of $W_i$ on $Y_i^{\mathrm{P}}$ (Panels C and D) and (ii) allowing for an unobserved confounder ($U_i$) that influences both class size and graduation outcomes in the observational data (Panel D)." In the application, the surrogate index roughly doubles the ESC graduation estimate, which the paper links to test-score fade-out ([[Athey Chetty Imbens 2020 - Class Size and Graduation Application]]).

### Holdout falsification tests

A holdout outcome $Y^{\mathrm{H}}$, observed in both samples but not used to build the correction, can be predicted by ESC and compared with the experiment (App. Fig. 1 uses eighth-grade scores). In the application ESC built from third-grade scores reproduces STAR's grade 4-8 effects, which tests latent unconfoundedness and external validity **jointly**. Such outcomes can alternatively be added as further secondary outcomes (Fig. 5 does this).

### Corollary about a common heuristic

If the observational estimate of the effect on the secondary outcome equals the experimental estimate, then under linearity, latent unconfoundedness and external validity the observational estimator is also unconfounded for the primary outcome. Applied studies often cite matching secondary-outcome estimates as justification (Chetty et al. 2014; Bleemer 2022); "Our analysis makes precise the conditions—most importantly, latent unconfoundedness across outcomes—under which this heuristic is justified."

### Related work as the paper places it

| Work | Setting | Relation to ESC |
|---|---|---|
| Rosenman et al. (2018) | assignment unconfounded in both samples | combining samples only improves precision |
| Rosenman et al. (2020) | unobserved confounding in the observational sample, outcome in both | shrinkage estimators to reduce bias |
| Kallus and Mao (2020) | unconfounded in the combined sample but not in each separately | starts from MAR plus unconfoundedness on the full sample |
| Kallus et al. (2018) | same variables, including the primary outcome, in both samples | experiment used to estimate observational bias |
| Mealli and Pacini (2013) | instrumental variables | multiple outcomes improve estimates |
| Bhattacharya (2013) | policy rules | combines experimental and observational data |
| Athey and Imbens (2006), changes-in-changes | panel data | closest conceptually: the control function is "essentially the rank of the secondary outcome in the distribution of secondary outcomes in the experimental sample with the same treatment" |
| Meza and Singh (2024); Park and Sasaki (2024a, b); Imbens et al. (2025) | later work | extend identification and estimation |

Under the maintained assumptions, differences between experimental and observational estimates are attributed to violations of unconfoundedness in the observational data, not to lack of external validity.

### Limits and future work (Sec. 6, fn. 11)

- Latent unconfoundedness "requires that the unobserved confounders that affect the primary and secondary outcomes are the same."
- Footnote 11: it rules out shocks that affect test performance but not later outcomes, such as illness or noise on test day. Test-retest reliability is very high here (above 0.8), so such noise is minimal; elsewhere it may be larger and IV approaches could adjust for it.
- The confounder's dimension is bounded by the number of secondary outcomes ([[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]]).
- Future work could "characterize and weaken the latent unconfoundedness condition, potentially by leveraging multiple intermediate variables or partial identification strategies", and use validation studies to find settings where it is a good approximation.
- "Our approach strictly weakens the assumptions underlying the popular approach of using intermediate outcomes as surrogates, yielding more credible estimates of causal effects when both the treatment and primary outcome are observed in the observational dataset."

## Examples

> [!example] Example: A marketing reading of the holdout test
> A retailer runs a 4-week randomized promotion test (secondary outcome: 4-week spend) and has CRM data where promotion receipt was targeted (treatment, 4-week spend and 12-month spend observed). Week-8 spend is recorded in both the test and the CRM data. Building ESC from 4-week spend and checking that it reproduces the experimental week-8 effect is the analogue of the paper's grade 4-8 check. The scenario is illustrative and not from the paper.

## Connections

- Shrinkage when both samples see the outcome: [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]].
- Sensitivity analysis for fused data: [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]].
- A different way to combine experimental and observational estimates of the same effect: [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]].
- Changes-in-changes and DiD: [[Differences-in-Differences - Synthesis]].

## See Also

- [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]]
