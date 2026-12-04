---
title: "Shi Pan Miao 2021 - Bias Correction and External Controls"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/method
  - doc/paper
source: "[[raw/2110.01106 Shi Pan Miao 2021 - Data Integration in Causal Inference.md]]"
source_location: "Sec. 3.1.4, p. 10; Sec. 3.2, pp. 10-11; Sec. 3.3, p. 12; Table 2 rows 3.2-3.3, p. 37"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Shi Pan Miao 2021 - Data Integration in Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]]"
  - "[[Shi Pan Miao 2021 - Generalizability and Transportability Estimators]]"
  - "[[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]]"
  - "[[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]]"
  - "[[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]]"
used_by: []
aliases:
  - correcting observational bias with trial data
  - external and historical controls (Shi Pan Miao)
  - confounding bias function lambda
---

# Shi Pan Miao 2021 - Bias Correction and External Controls

> [!summary]
> The review covers three uses of a trial alongside other data. First, Sec. 3.1.4 lists further generalization tools: TMLE, augmented calibration weighting, sensitivity analysis that replaces selection exchangeability with a bias function, and methods for several trials or for mixed probability and non-probability samples. Second, Sec. 3.2 runs the logic in reverse and uses a small unconfounded source (a trial or a validation sample with every confounder) to **correct the bias of a large confounded observational study**. The routes are to model the confounding-bias function, to calibrate on a secondary outcome, or to combine an error-prone and a corrected estimator optimally. Third, Sec. 3.3 covers **external controls**: borrowing historical or real-world control outcomes when a trial has only one arm, or to make a two-arm trial more efficient.

## Main Content

### Other generalization methods (Sec. 3.1.4)

The review points to these without detail:

- targeted maximum likelihood (Rudolph & van der Laan 2017);
- augmented calibration weighting (Dong et al. 2020);
- **sensitivity analysis** in which Assumption 4 is replaced by a pre-specified bias function for how outcomes differ between $S=1$ and $S=0$ given $X$ (Dahabreh et al. 2019);
- extending several trials or a meta-analysis to a target population (refs [23], [24], [38], [39]);
- identification from an arbitrary collection of observational and experimental datasets (Lee, Correa & Bareinboim 2020);
- combining probability and non-probability samples with high-dimensional data (Yang, Kim & Song 2020).

### Correcting observational bias (Sec. 3.2)

Here the trial has internal validity and the observational study does not, so the trial lends strength to the observational analysis. In the setup of Yang, Zeng & Wang (2020), $X=(X_1,U)$ with $U$ unobserved. The trial has $(Y,A,X_1,S=1)$ and $X_1$ suffices for treatment exchangeability there. The observational study has $(Y,A,X_1,S=0)$ and is confounded by $U$. A weaker form of selection exchangeability is assumed.

> [!definition] Confounding-bias function (Yang, Zeng & Wang 2020)
> $$
> \lambda(X_1;\varphi)=\mathbb E[Y(0)\mid A=1,X_1,S=0;\varphi]-\mathbb E[Y(0)\mid A=0,X_1,S=0;\varphi],
> $$
> the gap in untreated potential outcomes between treated and untreated observational units with the same $X_1$. It is zero when there is no unmeasured confounder. Estimating $\varphi$ with the trial's help and combining both sources improves the efficiency of the ATT estimate.

^def-confounding-bias-function-shi

Related approaches in the review:

- **Interpolating** $\mathbb E[Y\mid A,X_1]$ between trial and observational data to correct confounding (Kallus, Puli & Shalit 2018).
- Using a trial to correct an observational estimator that relies on an **invalid instrument** (Gui 2020).
- **A secondary outcome as a calibration device** (ref. [45], Athey, Chetty & Imbens 2020; see [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]]).
  - The trial has $(W,A,X)$, where $W$ is a secondary outcome. The observational data, a random sample of the target, have $(Y,W,A,X)$.
  - The primary outcome $Y$ is expensive to measure in the trial.
  - If $X$ suffices for treatment exchangeability, the effects on $W$ should agree across sources. Their difference therefore measures confounding, and a control-function method uses it to adjust the effect on $Y$.
  - The review cites this work under its earlier title about long-term outcomes.
- **Validation plus main data** (Yang & Ding 2019).
  - A small validation sample has every confounder, $(Y,A,X_1,U)$; a large main sample has $(Y,A,X_1)$. Both are random samples of the target.
  - Let $\hat\tau_1$ be the consistent validation estimate. Let $\hat\tau_{ep,1}$ and $\hat\tau_{ep,0}$ be "error-prone" estimates that ignore $U$, computed in the validation and main samples. Their difference consistently estimates zero.
  - Within the class $\hat\tau_1+\alpha(\hat\tau_{ep,1}-\hat\tau_{ep,0})$, the joint asymptotic distribution gives the $\alpha$ with the smallest variance: a control-variates estimator.
- Propensity score calibration (Stürmer et al. 2005) and conditional propensity scores (McCandless, Richardson & Best 2012).

### External controls (Sec. 3.3)

Single-arm trials are used when recruitment is hard (rare diseases) or randomizing to control is unethical (high unmet need). Control information from earlier trials or observational data can emulate the missing arm, cutting cost and duration and adding power.

- **Setup in the text.** Single-arm trial data $(Y,A=1,X,S=0)$ form a random sample of the target; external controls are $(Y,A=0,X,S=1)$; the goal is $\mathbb E[Y(0)\mid S=0]$. Traditional approaches are meta-analysis and matching, under an exchangeability condition like Assumption 4.
- **Outcome regression** (Li & Song 2020, ref. [58]): fit an outcome model on the external controls, then standardize to the trial's covariates. This is eq. (3) with $a=0$.
- **Two-arm trial plus external controls** (Li, Miao, Lu & Zhou 2020). The semiparametric efficiency bound for $\mathbb E[Y(1)-Y(0)\mid S=0]$ is lower when external control data are added. They give a doubly robust, locally efficient estimator combining outcome regression with weighting by the treatment probability.

> [!warning] Label inconsistency in the paper
> In Table 2 (p. 37), row 3.3 lists $S=1$ with $A=1$ and $S=0$ with $A=0$. The text on p. 12 puts the single-arm trial at $S=0$ with $A=1$ and the external controls at $S=1$ with $A=0$. The two are swapped. The text version is used here.

## Examples

> [!example] Example: calibrating an observational attribution model with a lift test
> (Illustration, not from the paper.) An advertiser's observational model, fit on all users, says a channel lifts conversions by 4%. A randomized holdout on a 5% slice of users says 2.5%. The observational model has confounding (people who see more ads were already more likely to buy) but is precise; the test is unbiased but noisy. The Yang-Ding idea fits this case. Compute the observational model's estimate inside the test slice too. Its difference from the full-population estimate should be near zero, and that difference serves as a control variate to sharpen the test's estimate. The bias-function route models how the 1.5-point gap varies with user covariates instead.

## Connections

- Shrinkage combination of experimental and observational estimates: [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]].
- Choosing between or blending such estimators by cross-validation: [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]].
- Sensitivity of fused estimates to violations: [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]].
- Surrogate outcomes measured in both sources: [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]].

## See Also

- [[Shi Pan Miao 2021 - Generalizability and Transportability Estimators]]
- [[Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview]]
