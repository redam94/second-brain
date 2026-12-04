---
title: "Shi Pan Miao 2021 - Two-Sample IV and Mendelian Randomization"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/method
  - doc/paper
source: "[[raw/2110.01106 Shi Pan Miao 2021 - Data Integration in Causal Inference.md]]"
source_location: "Sec. 4.2, pp. 16-17; Table 2 row 4.2, p. 37"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Shi Pan Miao 2021 - Data Integration in Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Instrumental Variables]]"
  - "[[Shi Pan Miao 2021 - Data Combination Without Complete Data]]"
used_by: []
aliases:
  - two-sample IV (Shi Pan Miao)
  - TS2SLS
  - two-sample Mendelian randomization
---

# Shi Pan Miao 2021 - Two-Sample IV and Mendelian Randomization

> [!summary]
> In two-sample IV, one sample has the instrument and the treatment, and the other has the instrument and the outcome. The IV estimand is a ratio of two covariances, so each piece can come from a different sample if both samples come from the same population. The two-sample IV estimator (Angrist & Krueger 1992) does exactly that. **Two-sample 2SLS** instead predicts treatment in the outcome sample from a first stage fitted in the treatment sample. It is more efficient because it implicitly corrects for differences in the instrument distribution. Newer work allows the instrument distribution to differ across samples (Graham, Pinto & Egel 2016; Shu & Tan 2020) and gives nonparametric identification with a multiply robust estimator (Sun & Miao 2018). Two-sample **Mendelian randomization** applies the idea to genetic instruments using published GWAS summary statistics, with extensions for invalid and weak instruments and for heterogeneous samples.

## Main Content

### IV conditions and the ratio estimand

An instrument $Z$ must (I) be associated with treatment, (II) affect the outcome only through treatment, and (III) be independent of the unmeasured confounders $U$. With binary $A$, suppose $U$ does not modify the effect at the individual level, $Y=h(\varepsilon)A+g(U,\varepsilon)$. Then
$$
\text{ATE}=\mathbb E[h(\varepsilon)]=\frac{\operatorname{cov}(Z,Y)}{\operatorname{cov}(Z,A)}.
$$
For vector $A$ with $Y=\beta A+\varepsilon_Y$ and $A=\gamma Z+\varepsilon_A$, $\hat\beta=\widehat{\operatorname{cov}}(Z,A)^{-1}\widehat{\operatorname{cov}}(Z,Y)$. In one sample this is 2SLS.

### Two samples

The text's setup has $(Z,A,X,S=1)$ and $(Z,Y,X,S=0)$, sharing $(Z,X)$; covariates are then suppressed. No dataset has $(Z,Y,A,X)$ together.

> [!definition] Two-sample IV and two-sample 2SLS
> - **Two-sample IV** (Angrist & Krueger 1992, and ref. [78]): estimate $\operatorname{cov}(Z,A)$ in $S=1$, $\operatorname{cov}(Z,Y)$ in $S=0$, and take the ratio.
> - **Two-sample 2SLS** (refs [79]-[81]): regress $A$ on $Z$ in $S=1$; apply the fitted first stage to $Z$ in $S=0$ to form $\hat A$; regress $Y$ on $\hat A$ in $S=0$.
>
> The one-sample equivalence of IV and 2SLS breaks with two samples. TS2SLS is more efficient than two-sample IV because it implicitly corrects for differences in the distribution of $Z$ between samples (ref. [82]).

^def-two-sample-iv-shi

### Heterogeneous samples

Classical two-sample methods assume both samples come from one joint distribution $f(Z,Y,A)$. When the instrument distribution differs, $f(Z\mid S=1)\neq f(Z\mid S=0)$:

- Graham, Pinto & Egel (2016) model $P(S=1\mid Z)$ parametrically and obtain a doubly robust, locally efficient estimator. It applies to general data combination; see [[Shi Pan Miao 2021 - Data Combination Without Complete Data]].
- Shu & Tan (2020)'s moment-restriction methods also cover two-sample IV.
- Sun & Miao (2018) give sufficient conditions for nonparametric identification of the ATE across heterogeneous samples, the semiparametric efficiency bound, and a multiply robust, locally efficient estimator.

### Two-sample Mendelian randomization

Genetic variants serve as instruments, and the instrument-treatment and instrument-outcome associations come from public genome-wide association study (GWAS) summary statistics. Privacy rules usually prevent sharing individual genotypes, so summary statistics are what is available. The review groups the literature as follows:

- traditional methods that need valid instruments (refs [83]-[88]);
- methods robust to **invalid instruments**, meaning pleiotropy that violates condition (II) (refs [89]-[94]);
- methods for **weak instruments** (refs [94]-[96]);
- a method robust to incompatible samples (ref. [97]).

> [!warning] Label inconsistency in the paper
> Table 2 (p. 37) row 4.2 shows $S=1$ with $(Z,Y)$ and $S=0$ with $(Z,A)$. The text on p. 16 puts treatment in $S=1$ and outcome in $S=0$. The pattern is the same with the labels swapped; this note follows the text.

## Examples

> [!example] Example: two-sample IV in advertising
> (Illustration, not from the paper.) A platform randomizes a bid multiplier $Z$ across geos. The ad server logs show how $Z$ moved impressions $A$, which gives sample 1. A separate retail sales panel, sampled from the same geos, shows how $Z$ moved sales $Y$, which gives sample 2. Neither file has impressions and sales at the same unit. The ratio of the two reduced-form slopes estimates sales per incremental impression. TS2SLS is preferable if the panel's geos have a different mix of bid multipliers from the ad logs. The exclusion restriction requires that the bid multiplier affects sales only through impressions, for example not through changes in ad placement quality.

## Connections

- One-sample IV assumptions, LATE and weak instruments: [[Instrumental Variables]].
- Many-instrument and DML versions of IV in the vault: [[Ahrens et al 2025 - Introduction to Double Debiased Machine Learning - Overview]].

## See Also

- [[Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview]]
