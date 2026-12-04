---
title: "Yang et al 2025 - LaLonde Case Study"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/application
  - doc/paper
source: "[[raw/2511.00727 Yang et al 2025 - Cross-Validated Causal Inference.md]]"
source_location: "Sec. 1 Fig. 1, p. 3; Sec. 5 and Table 1, pp. 14-16; App. A (Fig. 6), pp. 22-23; App. E (Fig. 14, Tables 2-5), pp. 35-41"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Yang et al 2025 - Cross-Validated Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Yang et al 2025 - CVCI Procedure and ERM Formulation]]"
used_by:
  - "[[Yang et al 2025 - Related Work and Discussion]]"
aliases:
  - CVCI LaLonde NSW application
  - CVCI LaLonde semi-synthetic RMSE
---

# Yang et al 2025 - LaLonde Case Study

> [!summary]
> The National Supported Work (NSW) experiment (185 treated, 260 controls after the Dehejia-Wahba selection) is combined with non-experimental control groups from the PSID and CPS to estimate the effect of job training on 1978 earnings. Observational-only estimates swing from \$-15205 to about \$1400 depending on the regression and control group; CVCI stays near the experimental \$1794 ± 658, giving the observational data little weight when the regression has only the treatment and more weight as informative covariates are added. CVCI is more reliable than observational-only in every configuration and than pooling in 30 of 48. In semi-synthetic data the observational bias is large enough that CVCI usually loses a little to the experiment, except in one configuration where it has the lowest RMSE.

## Overview

LaLonde (1986) showed that non-experimental methods failed to reproduce the NSW experiment; Dehejia and Wahba (1999) re-analysed a subsample. The paper reuses that design: the experimental sample is NSW treated plus controls, and the observational sample is NSW treated plus a survey control group, the setting in which the observational estimate is the Dehejia-Wahba estimate.

## Main Content

### Data (Sec. 5.1, App. E.1, E.3)

- **NSW selection (Fig. 14, Table 2).** Male participants under 55 and not retired in 1975 (about 2,490 in small print); dropping those without 1975 or 1978 earnings (1,772, 71.1%) and without 1974 earnings (277, 11.1%) leaves 445 (17.8%): 185 treated, 260 controls, matching Dehejia and Wahba. Treated / control shares: Black 0.8432 / 0.8269, Hispanic 0.0595 / 0.1077, married 0.1892 / 0.1538, no degree 0.7081 / 0.8346, unemployed in 1974 0.7081 / 0.7500, unemployed in 1975 0.6000 / 0.6846.
- **Observational control groups.** PSID-1 and CPS-1 (full); PSID-2 (PSID-1 unemployed when surveyed in 1976); PSID-3 (PSID-2 unemployed in 1975); CPS-2 (CPS-1 unemployed in 1976); CPS-3 (CPS-2 with 1975 income below the poverty level).
- **Regressions of RE78 (1978 real earnings).** Eight covariate sets; Table 1 shows column 1 (treatment only), column 3 (treatment and RE75) and column 8 (treatment, age, schooling, high-school dropout, race, marriage, RE75, 1975 employment, RE74, 1974 employment).
- **Four methods.** Experiment-only ($\lambda=0$); CVCI (5-fold, averaged over 5,000 random splits); observational-only ($\lambda=1$, NSW treated plus survey controls); pooling (all data treated as observational, $\lambda=1$).
- **Semi-synthetic version.** Linear models fitted to the real data with Gaussian residuals resampled, so the experimental estimate is unbiased for a known truth.

### Real-data estimates (Table 1A; ± bootstrapped SD)

| Method | Data | Col. 1 | Col. 3 | Col. 8 |
|---|---|---|---|---|
| Experiment-only | NSW T+C | 1794 ± 658 | 1750 ± 657 | 1671 ± 666 |
| CVCI ($\hat\lambda$) | + PSID-1 controls | 1761 ± 672 (0.0) | 1511 ± 721 (0.6) | 1282 ± 708 (0.8) |
| CVCI ($\hat\lambda$) | + CPS-1 controls | 1740 ± 673 (0.3) | 1465 ± 724 (0.9) | 1162 ± 628 (1.0) |
| Observational-only | NSW T + PSID-1 C | -15205 ± 657 | -582 ± 765 | 4 ± 842 |
| Observational-only | NSW T + CPS-1 C | -8498 ± 582 | -78 ± 598 | 1066 ± 624 |
| Pooling | NSW T+C + PSID-1 C | -13598 ± 641 | -162 ± 713 | 741 ± 666 |
| Pooling | NSW T+C + CPS-1 C | -8333 ± 579 | -17 ± 592 | 1148 ± 618 |

Earnings are in dollars. The SDs of $\hat\lambda$ across splits are 0.0-0.3. The full Table 3 (all six control groups, eight columns) gives CVCI estimates between \$1090 and \$1761 with $\hat\lambda$ from 0.0 to 1.0; for example PSID-3 column 1 gives \$1279 ($\hat\lambda=0.9$) and CPS-3 column 1 gives \$1569 ($\hat\lambda=0.3$). Table 4 (bootstrap SDs) was read only approximately: experiment-only about 656-666, CVCI roughly 580-725.

**Fig. 1 preview.** Without covariates, the selected $\hat\lambda$ is "always close to or exactly equal to 0" (PSID controls, 0.01 ± 0.01); with all covariates it averages 0.77. "The cross-validation makes clear that the data can tell us that the observational data are of little value in this case" versus "Here the data imply that the observational data are valuable." The average $\hat\lambda$ does not sit at the minimum of the average CV curve because a small tail of runs near zero skews it (App. A).

### What the results show (Sec. 5.2, App. E.2)

- The single-source estimates reproduce Dehejia and Wahba's Table 2, columns 1-4 of panels B and C: "results from nearly 27 years ago can still be largely replicated precisely today." Their column 5 could not be replicated exactly.
- "our method (the second panel) is more reliable than the approach that depends solely on observational data (the third panel) in all configurations, and in majority of cases (30 out of 48 configurations) when compared to pooling (the fourth panel)."
- **More informative covariates, more observational weight.** $\hat\lambda$ is small in column 1 and larger in columns 3 and 8, and noticeably larger in Table 3's columns 6-7, which add RE74.
- **More comparable control groups, more weight.** Subgroups closer to the NSW controls in pre-treatment variables get larger $\hat\lambda$, agreeing with LaLonde that PSID-2, PSID-3, CPS-2 and CPS-3 are more comparable.
- **Overlooked reproduction findings (App. E.2).** Column 5 (all covariates except the 1974 variables) on CPS-1 gives the most accurate statistically significant observational ATE, \$1167, "a potentially overlooked finding" that "contradicts LaLonde's assertion that subgroups such as PSID-2, PSID-3, CPS-2, and CPS-3 are more comparable". Adding RE74 makes column 2's significant negative estimates less negative but insignificant (column 6). Column 7 on CPS-3 gives \$1326 ($p=0.09$), but CPS-3 was selected on 1975 income and NSW was not: "The result may be attributable to good luck rather than a meaningful underlying effect."
- "we confirm what LaLonde found: there is inherent difficulty in accurate nonexperimental modeling due to extreme inter-model variability, even after choosing more suitable subsets."

### Semi-synthetic RMSE and its decomposition (Table 1B, Table 5)

| Method | Data | Col. 1 RMSE (bias, SD) | Col. 3 RMSE (bias, SD) | Col. 8 RMSE (bias, SD) |
|---|---|---|---|---|
| Experiment-only | NSW | **647.7** (-9.6, 647.7) | **646.0** (-9.1, 645.9) | 646.6 (-10.4, 646.5) |
| CVCI | PSID-1 | 651.5 (-50.9, 649.6) | 747.7 (-237.3, 709.1) | 734.1 (-251.0, 689.9) |
| CVCI | CPS-1 | 655.2 (-67.0, 651.8) | 767.7 (-271.9, 717.9) | **617.4** (-176.4, 591.7) |
| Observational-only | PSID-1 | 17017.6 (-16977.8, 1162.3) | 2469.7 (-2318.4, 851.1) | 1943.6 (-1655.8, 1017.8) |
| Observational-only | CPS-1 | 10282.3 (-10257.6, 712.5) | 1880.3 (-1802.2, 536.3) | 796.9 (-574.8, 552.0) |
| Pooling | PSID-1 | 15409.3 (-15398.7, 570.2) | 2038.9 (-1956.7, 573.1) | 1291.2 (-1141.9, 602.7) |
| Pooling | CPS-1 | 10143.0 (-10130.6, 501.6) | 1848.9 (-1779.3, 502.5) | 773.2 (-572.6, 519.6) |

Bold marks the lowest RMSE per column. CVCI wins only in CPS-1 column 8, which the paper links to the low-error region of Fig. 5a; elsewhere it trails the experiment slightly, as in Fig. 5c, because the LaLonde observational data are heavily biased and the experiment is small. Against observational-only and pooling it is better everywhere by a wide margin.

## Examples

> [!example] Example: What the CPS-1 column 8 win is made of
> From Table 5, CVCI's squared RMSE is $617.4^2\approx381{,}200$, of which bias contributes $176.4^2\approx31{,}100$ (about 8%) and variance $591.7^2\approx350{,}100$. The experiment's $646.6^2\approx418{,}100$ is almost all variance. CVCI trades about \$166 of bias for a fall in SD from 646.5 to 591.7, a net 9% cut in mean squared error. These shares are computed here from the table, not reported in the paper.

## Connections

- The same NSW / PSID / CPS data in a Bayesian sensitivity analysis: [[Franks 2019 - NHANES and Job Training Applications]].
- An advertising analogue of an experimental benchmark that observational methods fail to match: [[Experimental Benchmarks for Observational Ad Measurement]], [[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]].

## See Also

- [[Yang et al 2025 - Simulation Comparisons]] — the synthetic counterpart.
- [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]]
