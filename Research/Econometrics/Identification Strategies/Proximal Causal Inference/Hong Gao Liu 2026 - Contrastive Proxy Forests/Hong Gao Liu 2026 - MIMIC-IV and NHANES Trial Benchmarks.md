---
title: "Hong Gao Liu 2026 - MIMIC-IV and NHANES Trial Benchmarks"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/application
  - doc/paper
source: "[[raw/2611.32708 Hong Gao Liu 2026 - Contrastive Proxy Forests.md]]"
source_location: "Sec. 6.7 and Table 5 (pp. 7-8); App. G including implementation and Table 23 (pp. 24-28)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Hong Gao Liu 2026 - Contrastive Proxy Forests"
doc_type: paper
status: ingested
depends_on:
  - "[[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]]"
  - "[[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]]"
  - "[[Survival Analysis]]"
used_by: []
aliases:
  - CPF warfarin MIMIC-IV benchmark
  - CPF NHANES statins and supplements
---

# Hong Gao Liu 2026 - MIMIC-IV and NHANES Trial Benchmarks

> [!summary]
> The authors test CPF on observational questions whose answers are known from randomized trials. In **MIMIC-IV** (warfarin vs no anticoagulation after a first admission with atrial fibrillation, 7,336 patients), clinical notes are the treatment-side modality and the latest pre-treatment 12-lead ECG the outcome-side one. For ischemic stroke, CPF's RMST effect of +1.84 days is the only estimate inside the trial range (+1.15 to +1.86); $X$-only adjustment gives +0.62, while hand-picked and PCA proxies overstate (+2.82, +2.02). For death every estimate falls in the wide trial range and CPF is closest. In **NHANES** (dietary recall vs accelerometry) the methods differ little: supplements come out near zero, and for statins every adjusted estimate overshoots the trial gain, CPF least (+2.94 months vs +0.8 to +1.8).

## Overview

The synthetic results ([[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]]) show CPF's advantage appears when style is strong. Here the question is whether real notes are in that regime, and whether the method moves estimates toward trial answers. Intervals overlap, so the authors read the evidence as agreement with trials rather than statistically separating the methods.

## Main Content

### MIMIC-IV cohort (App. G)

- **Data.** MIMIC-IV 3.1 on PhysioNet. Adults discharged alive after a first admission with atrial fibrillation, no warfarin before admission, no DOAC during admission, hospice discharges and strokes within 7 days excluded.
- **Treatment and outcomes.** $A=1$: warfarin at discharge; $A=0$: no anticoagulant. Outcomes: death within 360 days and ischemic stroke within 243 days (censored at death), as RMST in days.
- **Covariates.** 20, including age, sex, components of CHA2DS2-VASc and HAS-BLED, and pre-admission labs.
- **Samples.** Unlabeled pool of 6,000 patients outside the analysis sample; analysis sample 7,336 patients (2,756 treated, 1,461 deaths, 95 strokes).
- **Confounding.** Frailty: untreated patients often have contraindications or short life expectancy.
- **Treatment-side modality.** Radiology reports and recent discharge summaries from 30 days before admission to 6 hours after, with every sentence on anticoagulation or the ECG removed. Dictionary: frozen Bio_ClinicalBERT embedding plus TF-IDF (2,768 columns).
- **Outcome-side modality.** The latest 12-lead ECG before the decision. Dictionary: pool-fitted autoencoder plus per-lead log spectra (1,264 columns), with $B=10$ Hz and $\lambda=1$ chosen without labels. Both modalities precede the first warfarin order; the index-stay discharge summary, which lists discharge medications, is never used.
- **Hand-picked comparison (following NC-CSF).** $W$: pre-admission platelets, albumin, ALT and AST. $Z$: English as preferred language, private insurance, weekend admission and calendar year.
- **Trial answer.** A Cochrane meta-analysis (Aguilar and Hart 2005) of five warfarin trials (2,313 participants) reports odds ratios 0.34 (0.23-0.52) for ischemic stroke and 0.69 (0.50-0.94) for death. Treating each OR as a hazard ratio $\theta$ and setting $S_1=S_0^\theta$ on the cohort's Kaplan-Meier curve gives trial values of +1.59 days (stroke) and +13.3 days (death) of RMST; the confidence intervals give the ranges. The ranges reflect only the trials' sampling uncertainty, and the trials enrolled outpatients around 1990, unlike this older hospitalized cohort.

### NHANES cohort (App. G)

- **Data.** NHANES 2003-2006, participants aged 40+, mortality linked through 2019, 10-year horizon (RMST in months).
- **Modalities.** Treatment side: 24-hour dietary recall as a food-group token sequence. Outcome side: 7-day accelerometry (672 dimensions). 19 covariates. Unlabeled pool: 2,805 participants aged 20-39.
- **Questions.** Supplements, which trials found to have no effect (Gaziano 2012; Sesso 2012) but which go with healthy lifestyles; statins, which are prescribed to people at high risk (confounding by indication). The Cholesterol Treatment Trialists' all-cause mortality RR of 0.90 (0.87-0.93) per 1 mmol/L LDL reduction translates to typical HRs of 0.85-0.93 and +0.8 to +1.8 months of 10-year RMST.
- **Hand-picked proxies.** Chronic comorbidity ($W$) and health-care use ($Z$).

### Results (Table 5)

Average RMST effects with 95% bootstrap intervals from 250 replicates. CSF ($X$ only) is the same forest without proxies.

| Question | Unadjusted | CSF ($X$ only) | NC-CSF (hand-picked) | NC-CSF (PCA) | CPF | RCT |
|---|---|---|---|---|---|---|
| Warfarin → death (days) | +18.92 | +18.46 (+14.99, +23.32) | +17.98 (+13.54, +21.55) | +16.53 (+12.12, +20.52) | +15.95 (+11.86, +19.74) | +2.5 to +21.9 |
| Warfarin → stroke (days) | +0.86 | +0.62 (−0.53, +1.94) | +2.82 (+0.90, +4.43) | +2.02 (+0.10, +3.31) | +1.84 (−0.00, +2.85) | +1.15 to +1.86 |
| Supplements (months) | −1.14 | +0.50 (−1.14, +1.96) | +0.49 (−0.75, +1.78) | −0.23 (−1.39, +0.96) | +0.19 (−1.02, +1.43) | approx. 0 |
| Statins (months) | −5.34 | +3.38 (+1.88, +4.98) | +3.41 (+2.02, +4.77) | +3.03 (+1.58, +4.44) | +2.94 (+1.64, +4.57) | +0.8 to +1.8 |

- **Stroke.** CPF is the only method inside the trial range. Adjustment for $X$ misses most of the benefit, with an interval covering zero; hand-picked and PCA proxies overstate it.
- **Death.** Every estimate lies in the wide trial range; CPF is closest to the trial value.
- **Supplements.** CPF gives +0.19 months against −1.14 unadjusted.
- **Statins.** Unadjusted, users appear to lose 5.34 months. Every adjusted estimate reverses the sign but overshoots the trials; CPF overshoots least. CPF is closest in NHANES too, but by small margins.

### Are the notes in the style regime?

Beyond $X$, the composition of the documentation (number, types and length of reports) explains 40% of the variance of the notes' PCA proxies but only 7% of CPF's, which places the notes in the regime of Proposition 2 ([[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]]). The full regression table is in [[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]].

## Examples

> [!example] Worked reading (computed here from Table 5, not from the paper): distance to the trial range for stroke
> The trial range is +1.15 to +1.86 days. CPF (+1.84) is inside it. PCA (+2.02) is 0.16 days above the upper end, hand-picked (+2.82) 0.96 above, and $X$-only (+0.62) 0.53 below the lower end. All three proxy methods have intervals that overlap the trial range, so the comparison is about point estimates, as the authors note.

> [!example] Illustration (not from the paper): a marketing analogue of the trial benchmark
> A team with past randomized geo tests could check a proxy method the same way: estimate the lift of a channel observationally with proxies learned from two record types (say, planning documents and pre-period search panels) and compare with the geo-test answer, as the authors compare MIMIC-IV estimates with warfarin trials. As here, transported trial answers carry their own population differences.

## Connections

- RMST and the Kaplan-Meier transport of trial hazard ratios are standard [[Survival Analysis]] tools.
- The hand-picked proxy sets follow the NC-CSF paper; their fragility is the motivating problem in [[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]].

## See Also

- [[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]]
- [[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]] — another clinical worked example of choosing proxies.
