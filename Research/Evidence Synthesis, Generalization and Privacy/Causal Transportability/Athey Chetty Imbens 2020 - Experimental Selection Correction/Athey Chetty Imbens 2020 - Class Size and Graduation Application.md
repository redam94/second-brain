---
title: "Athey Chetty Imbens 2020 - Class Size and Graduation Application"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/application
  - doc/paper
source: "[[raw/2006.09676 Athey Chetty Imbens 2020 - Experimental Selection Correction.md]]"
source_location: "Sec. 1, Table 1, Fig. 2, pp. 3-7; Sec. 5.1-5.2, Figs. 3-6, pp. 18-25; Appendix Tables 1-2 and Appendix Fig. 1, pp. 32-34"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Athey Chetty Imbens 2020 - Experimental Selection Correction"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens 2020 - Estimators and Inference]]"
  - "[[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]]"
used_by:
  - "[[Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work]]"
aliases:
  - STAR and NYC class size ESC application
  - ESC class size graduation results
---

# Athey Chetty Imbens 2020 - Class Size and Graduation Application

> [!summary]
> Tennessee STAR (randomized class size, test scores but no usable graduation data) is combined with New York City administrative records (non-random class size, test scores and high-school graduation). Observational OLS gives the wrong sign for third-grade scores (-0.12 SD vs +0.19 SD in STAR) and a negative graduation effect (-1.76 pp). The linear ESC estimate is +0.69 pp (s.e. 0.34) on a mean of 51.4%; demographic controls barely move either OLS or ESC; ESC reproduces STAR's grade 4-8 score effects, including fade-out, which it was not fitted to; and it is about half the surrogate-index estimate.

## Overview

The application estimates the effect of assignment to a small third-grade class on later test scores and on graduating from a NYC public high school, using end-of-third-grade test scores as the secondary outcome and STAR as the experimental sample.

## Main Content

### Data (Sec. 5.1, App. Table 1)

| | Tennessee STAR (experimental) | NYC (observational) |
|---|---|---|
| Setting | 79 low-income public schools in Tennessee, 1985-89 | NYC public school district, children in grades 3-8, 1991-2009 school years (1.76 million) |
| Treatment | random assignment within school to small (target 13-17) or regular (20-25) classes; 6,323 kindergartners in 1985-86 plus 5,248 later entrants randomized on entry in grades 1-3 | "small" = 26 (the sample median) or fewer students in third grade; not randomized |
| Secondary outcome | grade 3-8 math and reading scores, averaged and standardized within grade | same, standardized within grade |
| Primary outcome | not observed (fn. 1: graduation collected for only 43% of followed STAR students, not representative) | graduation from a NYC public high school by 2016 |
| Covariates | race/ethnicity, sex, free or reduced-price lunch | same (lunch status from 1999) |
| Sample restrictions | | as in Chetty et al. (2014): no special-education classrooms, no classes under 10 or over 50, test scores throughout grades 3-8 |

Summary statistics (App. Table 1, student-weighted means; N = 11,599 STAR and 1,758,838 NYC):

| Variable | STAR | NYC |
|---|---|---|
| Female (%) | 47.1 | 50.0 |
| Free/reduced-price lunch (%) | 60.6 | 80.8 |
| Missing free-lunch status (%) | 1.5 | 43.2 |
| Graduated NYC high school (%) | | 51.4 |
| White / Black / Hispanic / Asian (%) | 62.8 / 36.4 / 0.18 / 0.28 | 15.7 / 33.9 / 38.1 / 11.9 |
| Grade-3 class size, mean | 21.3 | 25.1 |
| In a small class at grade 3 (%) | 18.7 | 58.9 |
| Class size given large / small | 23.9 / 15.7 | 29.2 / 22.2 |
| Initially assigned to small (%) | 26.1 | |
| Class size given large / small assignment | 23.0 / 16.3 | |

Small classes have 6.7 fewer students in STAR (by initial assignment) and 7.0 fewer in NYC. Both are mostly low-income, about a third Black; NYC has a much larger Hispanic share. 27% of the NYC sample leaves the district before the end of high school and is coded as not graduating, so the paper says its estimates understate the effect on graduating from any high school (fn. 7). Footnote 3 says that adjusting for remaining demographic differences does not change the conclusions meaningfully.

### Main estimates (Table 1, App. Table 2)

| | STAR OLS | NYC OLS | NYC OLS with demographic controls | ESC (STAR + NYC) | ESC with demographic controls |
|---|---|---|---|---|---|
| 3rd-grade score (SD) | 0.19 (0.04) | -0.12 (0.01) | | 0.19 (0.04) | |
| HS graduation (pp) | not observed | -1.76 (0.29) | -1.53 (0.28) | 0.69 (0.34) | 0.74 (0.34) |

STAR regressions include school fixed effects; NYC regressions include school and cohort fixed effects; demographic controls are the interaction of gender, race/ethnicity, free/reduced-price lunch and cohort, plus a missing-lunch indicator. The graduation regressions use N = 368,339. ESC standard errors are bootstrapped. The ESC third-grade estimate equals the STAR estimate "by construction".

- **Intent to treat (fn. 8).** STAR uses initial assignment, not realized class size, because of imperfect compliance; the 6.7-student gap in STAR is comparable to NYC.
- **Third grade (fn. 9).** Students who entered STAR earlier were also in small classes earlier, but effects on third-grade scores are similar for those treated only in third grade, which the paper attributes to rapid fade-out.
- The paper reads the gap between 0.19 and -0.12 as showing that the observational estimates are confounded under its external-validity assumption (the text says "Assumption 1" at this point).

### Figures (values read approximately from the plots)

- **Fig. 2, holdout test scores.** STAR effects are positive in every grade (about 0.19 in grade 3, then roughly 0.08-0.11 in grades 4-8); NYC OLS effects are negative throughout (about -0.12 to -0.09); ESC effects for grades 4-8 are positive, about 0.10, and track STAR's magnitude and fade-out pattern. "The close correspondence between the ESC estimates and the experimental estimates for the holdout outcomes ($Y^H$) of test scores in grades 4-8 supports the latent unconfoundedness assumption and demonstrates the ability of our approach to adjust for selection."
- **Fig. 3, controls.** Adding demographic controls leaves both OLS (still negative) and ESC (still positive) nearly unchanged. "This result demonstrates that the experimental selection correction can adjust for selection on dimensions that are typically unobserved in standard administrative datasets."
- **Fig. 4, subgroups.** ESC graduation effects are positive in every subgroup (full sample about 0.7; Black about 1.9 with a wide interval; White about 1.1; male about 1.0; female about 0.5; free-lunch eligible about 0.2; higher-SES about 1.1), with several intervals crossing zero; OLS is negative or near zero in each.
- **Fig. 5, which scores to correct with.** Using scores from grades 3 through 4, 5, 6, 7 or 8 as the secondary outcomes gives graduation effects of roughly 0.55-0.75 pp, with wider intervals as grades are added.
- **Fig. 6, surrogate index.** The surrogate-index estimate (STAR's third-grade effect times NYC's OLS coefficient of the later outcome on third-grade scores) overstates grade 4-8 score effects relative to STAR (not significantly), while ESC is closer; for graduation the surrogate gives roughly 1.5 pp against ESC's 0.69. The paper attributes this to fade-out "violating the assumption that test scores in earlier grades provide surrogates for later outcomes", and concludes that ESC "yields an estimated treatment effect on high school graduation that is about half as large as the surrogate-based estimate."
- **App. Fig. 1.** The ESC DAG with a holdout outcome $Y^{\mathrm{H}}$ (eighth-grade scores) observed in both samples, used for falsification.

## Examples

> [!example] Example: Scaling the headline
> A small class has 7 fewer students on a mean of 28, a reduction of $7/28=25\%$. The ESC effect of 0.69 pp on a base of 51.4% is a relative increase of about $0.69/51.4\approx1.3\%$ in the graduation rate. The OLS estimate of -1.76 pp would have implied a relative fall of about 3.4%. The relative figures are computed here, not reported in the paper.

## Connections

- Transporting a trial's results to another population, the external-validity question raised by Tennessee vs New York: [[Allcott 2015 - Model of External Validity and Site Selection Bias]], [[Dahabreh 2020 - Extending Inferences from a Randomized Trial - Overview]].
- An advertising parallel where observational methods failed to reproduce RCT lift: [[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]].

## See Also

- [[Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work]] — what the holdout and surrogate comparisons mean.
- [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]]
