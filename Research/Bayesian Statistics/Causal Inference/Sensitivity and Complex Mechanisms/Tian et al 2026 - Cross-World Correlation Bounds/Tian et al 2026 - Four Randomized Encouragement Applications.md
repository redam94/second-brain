---
title: "Tian et al 2026 - Four Randomized Encouragement Applications"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/bayesian-statistics
  - type/application
  - doc/paper
source: "[[raw/2611.32615 Tian et al 2026 - Cross-World Correlation Bounds.md]]"
source_location: "Sec. 4, three-step workflow and Examples 1-4 with Figures 1-4 (pp. 14-21)"
date_ingested: 2026-12-03
folder: "Bayesian Statistics/Causal Inference/Sensitivity and Complex Mechanisms/Tian et al 2026 - Cross-World Correlation Bounds"
doc_type: paper
status: ingested
depends_on:
  - "[[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]]"
  - "[[Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown]]"
used_by: []
aliases:
  - cross-world correlation empirical workflow
  - FLU IMPROVE Beam Head encouragement examples
  - correlation-restricted bounds in four trials
---

# Tian et al 2026 - Four Randomized Encouragement Applications

> [!summary]
> The paper runs a three-step workflow (check monotonicity compatibility and compute thresholds; report baseline Balke-Pearl and LATE bounds plus the Wald ratio; trace the correlation-restricted bounds over a grid of $\rho$) on four studies with binary instrument, treatment and outcome. In **FLU** the data fail the monotonicity check, but assuming $\rho>0.643$ makes the LATE strictly negative. In **IMPROVE** the Wald ratio survives everywhere and restricting $\rho\ge0.138$ narrows the LATE interval by 43.11%. In **Beam** the Wald ratio is excluded for $\rho<0.281$, while the ATE tightens for $\rho<0.417$. In **Head** an empty cell point-identifies the LATE at every $\rho$, and the Wald ratio is outside the set for every $\rho$ below the upper endpoint. Estimates are plug-in cell proportions; no confidence intervals are reported.

## Overview

Theory is in [[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]] (Theorem 1, Lemma 1, Proposition 2) and [[Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown]] (Theorems 2-3, Propositions 3-4). All analyses maintain only Assumptions 1-2 (exclusion and random assignment).

## Main Content

### The three-step workflow (Sec. 4)

1. **Preliminary assessment and thresholds.** Estimate $\hat\Delta_T$; if negative, swap the labels of $Z$. Compute $\hat L_\rho$, $\hat U_\rho$ and the cell proportions $\hat p_{yt|z}$. Check the compatibility inequalities (4); only if they hold compute $\hat{\bar\rho}_\tau$ and $\hat{\bar\rho}_{\tau_c}$.
2. **Baseline estimation.** Estimate the sharp ATE and LATE bounds under Assumptions 1-2 and the Wald ratio $\hat w$; if (4) holds, also the ATE bounds under Assumptions 1-3 as a benchmark.
3. **Correlation-restricted bounds and comparisons.** Over a prespecified grid of $\rho$, estimate the Theorem 1 and Theorem 2 bounds and compare them with the baselines and with $\hat w$.

### Example 1: FLU (influenza vaccination)

Hirano et al. (2000): physicians were randomly chosen to receive letters encouraging them to vaccinate patients; 2,861 patients. $Z$: the physician received a letter; $T$: vaccinated; $Y$: flu-related hospitalization in the winter.

- Letters raised vaccination (30.77% vs 18.93%, $\hat\Delta_T=0.118$) and lowered hospitalization (7.81% vs 9.29%, $\hat\Delta_Y=-0.015$). Feasible range $[\hat L_\rho,\hat U_\rho]=[-0.322, 0.725]$.
- The cell proportions **do not satisfy (4)**, so no thresholds are computed and monotonicity-based comparisons are not meaningful.
- Baseline: ATE $[-0.239, 0.642]$, LATE $[-0.406, 0.049]$, both containing zero; $\hat w=-0.125$.
- Along $\rho$: the ATE lower bound decreases to the Balke-Pearl value $-0.239$ at $\rho=0.409$ and the upper bound increases to $0.642$ at $\rho=0.605$, both constant afterwards. The LATE lower bound falls to its minimum $-0.406$ at $\rho=0.409$ and then rises; the upper bound rises to its maximum $0.049$ at $\rho=0.605$ and then falls, a direct instance of the non-monotonicity in Remark 1.
- **Sign threshold.** The LATE upper bound crosses zero at $\hat\rho_{\text{sign}}=0.643$, so the LATE is strictly negative (protective) for every $\rho>0.643$. The authors read this as the amount of compliance information needed to establish a protective complier effect while still allowing defiers.
- Widths: ATE from a minimum of 0.560 at $\hat L_\rho$ to the Balke-Pearl width 0.881 at $\rho=0.605$; LATE width peaks at 0.445 at $\rho=0.409$ and then decreases.

### Example 2: IMPROVE (ruptured aortic aneurysm repair)

IMPROVE trial (2014), endovascular strategy vs open repair, 501 patients with confirmed rupture who underwent repair. $Z$: assigned endovascular; $T$: received endovascular repair; $Y$: alive at 30 days.

- Assignment raised endovascular repair (57.53% vs 13.22%, $\hat\Delta_T=0.443$) and 30-day survival (67.57% vs 64.05%). Feasible range $[-0.454, 0.335]$.
- (4) holds; $\hat{\bar\rho}_\tau=0.138$ and $\hat{\bar\rho}_{\tau_c}=\hat L_\rho=-0.454$, so the Wald ratio is in the LATE set throughout the feasible range.
- Baseline: ATE $[-0.260, 0.297]$ (contains zero); LATE $[0.004, 0.248]$ (entirely positive); $\hat w=0.079$. Under monotonicity the ATE interval is unchanged.
- Along $\rho$: the ATE upper bound reaches $0.297$ at $\rho=-0.257$; the lower bound reaches $-0.260$ at the threshold $0.138$. The LATE upper bound rises to $0.248$ at $\rho=-0.257$ and then falls; the lower bound rises slowly up to $0.138$ and faster afterwards; both meet $\hat w$ at $\hat U_\rho=0.335$.
- Widths: ATE from 0.425 at $\hat L_\rho$ to 0.557 at $0.138$; LATE peaks at 0.244 at $\rho=-0.257$ and shrinks to zero at $\hat U_\rho$.
- **Range restriction.** Over $\rho\in[0.138, 0.335]$ the ATE interval equals the Balke-Pearl one, but the sharp LATE interval is $[0.005, 0.143]$, width 0.139, a 43.11% reduction from the baseline width 0.244. So a restriction that does nothing for the ATE can still sharpen the LATE.

The paper's text in this example calls random allocation "Assumption 1" and the exclusion "Assumption 2", the reverse of the numbering in Sec. 2.

### Example 3: Beam (job-fair vouchers)

Beam (2016), rural Philippines, 220 participants. $Z$: offered a restaurant voucher conditional on attending a job fair; $T$: attended; $Y$: self-reported informal-sector employment about ten months later.

- Vouchers raised attendance (48.05% vs 16.08%, $\hat\Delta_T=0.320$); informal employment 18.18% vs 11.19%. Feasible range $[-0.421, 0.455]$.
- (4) holds; $\hat{\bar\rho}_\tau=0.417$ and $\hat{\bar\rho}_{\tau_c}=0.281$.
- Baseline: ATE $[-0.188, 0.493]$, LATE $[-0.080, 0.236]$, both containing zero; $\hat w=0.2188$.
- Along $\rho$: the ATE lower bound reaches its Balke-Pearl value at $\rho=-0.111$, the upper at $0.417$. The LATE lower bound bottoms out at $\rho=-0.111$; the upper peaks at $0.417$ and both meet $\hat w$ at $\hat U_\rho=0.455$. ATE width peaks at 0.680 at $0.417$; LATE width peaks at 0.262 at $-0.111$.

| $\rho$ range | ATE vs Balke-Pearl | Wald ratio |
|---|---|---|
| $[-0.421, 0.281)$ | strictly narrower (LATE also narrower than baseline) | above the LATE upper bound: not a valid LATE estimate |
| $[0.281, 0.417)$ | strictly narrower | inside the LATE interval |
| $[0.417, 0.455]$ | no tightening | inside the LATE interval |

This is the clearest illustration of Proposition 4's three regimes.

### Example 4: Head (epidural analgesia)

Head et al. (2002), epidural vs patient-controlled intravenous opioid analgesia in labour for women with severe preeclampsia; 116-participant cross-tabulation as reported by Zhou et al. (2023). $Z$: assigned epidural; $T$: received epidural; $Y$: cesarean delivery.

- Epidural receipt 53/56 vs 2/60 ($\hat\Delta_T=0.913$); cesarean 10/56 vs 7/60. Feasible range $[-0.781, 0.044]$.
- (4) holds; $\hat{\bar\rho}_\tau=\hat{\bar\rho}_{\tau_c}=\hat U_\rho=0.044$.
- Baseline: ATE $[0.029, 0.112]$, LATE $[0.065, 0.069]$, both positive; $\hat w=0.068$.
- The sharp ATE interval is strictly inside the Balke-Pearl one at every $\rho<\hat U_\rho$; width grows from 0.020 at $\hat L_\rho$ to 0.087 at $\hat U_\rho$.
- **Point identification.** Because $\hat p_{11|0}=\hat p_{10|1}=0$ (the paper cites "Corollary 2" for this condition), the LATE bounds coincide at every fixed $\rho$: $L=U=\hat\Delta_Y/(\hat\Delta_T+\hat\pi_d(\rho))$. As $\rho$ rises this approaches $\hat w$ from below and equals it only at $\hat U_\rho$, so $\hat w$ lies outside the sharp LATE set for every $\rho<\hat U_\rho$.

## Examples

> [!example] Worked check (computed here from the printed margins): the threshold gap in Beam and IMPROVE
> Beam: $\lambda_0=0.1608$, $\lambda_1=0.4805$ give $\gamma\approx0.1835$ and $U_\rho\approx0.455$ (as printed). Converting the printed thresholds back into defier shares via $\pi_d=\gamma(U_\rho-\rho)$: $d_\tau\approx0.1835\times(0.455-0.417)\approx0.007$ and $d_{\tau_c}\approx0.1835\times(0.455-0.281)\approx0.032$. So the ATE starts to tighten once about 0.7% defiers are allowed, but the Wald ratio is ruled out only beyond about 3.2%. Proposition 4's lower bound on the gap is $(d_\tau/\gamma)(1-|w|)/(1+|w|)\approx0.038\times0.781/1.219\approx0.024$, well below the observed gap $0.417-0.281=0.136$.
>
> IMPROVE: $\lambda_0=0.1322$, $\lambda_1=0.5753$ give $\gamma\approx0.1674$ and $U_\rho\approx0.335$. At $\rho=L_\rho=-0.454$ the defier share is $\gamma(U_\rho-L_\rho)\approx0.132=\lambda_0$, the most the data allow (always-takers vanish there). Since the printed breakdown point equals $L_\rho$, even that maximal defier share leaves the Wald ratio $0.079$ inside the LATE set.

> [!example] Illustration (not from the paper): a leaky ad holdout run through the workflow
> An advertiser randomizes users to eligible ($Z=1$) or holdout ($Z=0$); exposure $T$ is whether the user saw the campaign, and $Y$ is a conversion. Step 1: compute exposure rates in each arm, the feasible range of $\rho$ and the cell proportions; if some holdout users were exposed and the (4) inequalities hold, compute both thresholds. Step 2: report the Balke-Pearl interval for the average effect of exposure, the baseline LATE interval and the usual treatment-on-the-treated lift (the Wald ratio). Step 3: plot both intervals against $\rho$ and mark where the Wald lift drops out. A stakeholder who thinks heavy users are exposed under either assignment (positive $\rho$) can then see whether the headline lift survives, as in IMPROVE, or depends on assuming away defiers, as in Head.

## Connections

- The ITT-to-TOT scaling in ad experiments ([[From ITT to Treatment-on-the-Treated in Ad Experiments]]) is the Wald ratio examined here; Beam and Head show it can fall outside the identified set under modest defier shares.
- A Bayesian treatment of the same compliance strata, under monotonicity, is in [[Instrumental Variables and Principal Stratification]].

## See Also

- [[Tian et al 2026 - Cross-World Correlation Bounds - Overview]]
- [[Tian et al 2026 - Cross-World Correlation and Principal Strata]] — the FLU strata shares across $\rho$.
