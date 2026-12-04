---
title: "Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/definition
  - doc/paper
source: "[[raw/2611.32708 Hong Gao Liu 2026 - Contrastive Proxy Forests.md]]"
source_location: "Sec. 1 and Fig. 1a (pp. 1-2), Sec. 3 (p. 3), App. H.1 including Def. H.1, Thm. H.1 and Lemma H.1 (pp. 29-30), App. G style analysis and Table 23 (pp. 26-28)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Hong Gao Liu 2026 - Contrastive Proxy Forests"
doc_type: paper
status: ingested
depends_on:
  - "[[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]]"
  - "[[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]"
  - "[[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]"
used_by:
  - "[[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]]"
  - "[[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]]"
  - "[[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]]"
aliases:
  - treatment-side and outcome-side modalities
  - modality-specific style
  - proximal condition for modalities
  - condition (P) for multimodal records
---

# Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements

> [!summary]
> Hong, Gao and Liu replace the two hand-picked proxies of proximal causal inference with two **modalities**: a treatment-side record $M_z$ (clinical notes) and an outcome-side record $M_w$ (an ECG). The proximal condition (P) is imposed on the whole modalities, and the target is a pair of low-dimensional proxies $\tilde Z=a(M_z)$, $\tilde W=b(M_w)$ that satisfy the exclusion restrictions (E1)-(E2) **and** are complete for the latent $L$. The latent is $L=(U,V)$: the confounder plus any shared non-confounder, which is harmless for validity but raises the dimension completeness needs. The obstacle is **style**, variation specific to one modality (note author, template, electrode placement) that generic compression keeps first; in MIMIC-IV, documentation composition explains 40% of the variance of the notes' PCA proxies beyond the covariates.

## Overview

The proximal framework ([[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]) asks two things of $W$ and $Z$. The exclusion restrictions are a design judgment; completeness ([[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]) asks that the proxies vary with every aspect of the confounder, and when it fails the estimate is biased, not merely noisy. This note fixes the paper's setup: what is observed, what the latent is, what (P) says, and what "style" means. The algorithm that solves the problem is in [[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]].

## Main Content

### Observed data and targets

Each unit has covariates $X$, a binary treatment $A$, an outcome $Y$, a treatment-side modality $M_z$ and an outcome-side modality $M_w$; either side may bundle several modalities (the MULTI setting adds medication tokens on the treatment side and a lab panel on the outcome side). The estimand is the CATE $\tau(x)=E[Y(1)-Y(0)\mid X=x]$. With right-censored survival the data are $\tilde T=\min(T,C)$ and the event indicator $\Delta$; the RMST effect takes $Y=\min(T,t_0)$ and the survival-probability effect takes $Y=1\{T>t_0\}$.

### The latent $L=(U,V)$

The paper's latent is $L=(U,V)$, where $U$ is the confounder and $V$ is a shared factor that enters both modalities but affects neither treatment nor outcome. Whatever CPF learns concerns $L$, not $U$ alone.

> [!theorem] Lemma H.1: a shared non-confounder enlarges the latent (Hong, Gao, Liu 2026, App. H.1)
> If $V\perp\!\!\!\perp(A,T(0),T(1),C)\mid U,X$ and latent ignorability holds with $U$, then it holds with $L=(U,V)$. If the modalities are measurable functions of $(U,V,X)$ and independent noise, (P) holds with $L$. The enlargement is harmless for validity, but completeness is then required for $L$ of dimension $k=\dim U+\dim V$, so at least $d\ge k$ proxies are needed.

^lem-shared-non-confounder

### The proximal condition for modalities

> [!definition] Definition: condition (P) and the proxy requirements (Hong, Gao, Liu 2026, Sec. 3)
> **(P)** for the modalities:
> $$
> M_z\perp\!\!\!\perp\big(Y(0),Y(1),C,M_w\big)\mid A,L,X,\qquad M_w\perp\!\!\!\perp(A,M_z)\mid L,X,
> $$
> together with latent ignorability, positivity given $L$ and the censoring assumptions of NC-CSF. **(S)**: Stage 1 sees only an unlabeled pool $\{(M_z,M_w,X)\}$ that is independent of the analysis sample. The goal is maps $a,b$ such that $\tilde Z=a(M_z)$ and $\tilde W=b(M_w)$ are complete and satisfy
> $$
> \text{(E1)}\ \ \tilde Z\perp\!\!\!\perp\big(Y(0),Y(1),C,\tilde W\big)\mid A,L,X,\qquad \text{(E2)}\ \ \tilde W\perp\!\!\!\perp(A,\tilde Z)\mid L,X.
> $$

^def-condition-p

> [!definition] Definition H.1: completeness for the latent (Hong, Gao, Liu 2026, Sec. 3 and App. H.1)
> A proxy $S$ is complete for $L$ if, for almost every $(a,x)$ and every $g$ with $E[|g(L)|\mid X=x]<\infty$,
> $$
> E[g(L)\mid S,A=a,X=x]=0\ \text{a.s.}\ \Longrightarrow\ g(L)=0\ \text{a.s. given } (A,X)=(a,x).
> $$

^def-completeness-for-latent

Under (E1)-(E2), the NC-CSF identification conditions with latent $L$, completeness for $L$ and existence of bridge functions, NC-CSF identifies the RMST and survival-probability CATEs with the guarantees of Gao et al. (2026) (Theorem H.1). The survival targets enter only through NC-CSF; the paper's efficiency results use a scalar outcome without censoring, such as $\min(T,t_0)$ or an IPCW transform.

### Condition (P) in practice

CPF assumes (P) and does not test it. Every function of a modality inherits (P), so assuming it for a whole modality is stronger than assuming it for a few variables. The paper's design rule:

- **Treatment side:** records written before the treatment decision, with every mention of the treatment removed. A record that may drive the decision can sit on this side.
- **Outcome side:** measurements taken before treatment, which treatment therefore cannot change.

In MIMIC-IV the treatment side keeps notes from 30 days before admission to 6 hours after, with every sentence on anticoagulation or the ECG removed, and the outcome side is the latest 12-lead ECG before the decision ([[Hong Gao Liu 2026 - MIMIC-IV and NHANES Trial Benchmarks]]).

### Four ways to obtain proxies (Fig. 1a)

| Route | Uses the records | Keeps completeness | Few stable dimensions |
|---|---|---|---|
| Hand-picked tabular variables | no | no | yes |
| PCA or pretrained embeddings | yes | lost when style dominates (Prop. 2) | yes |
| Raw records | yes | yes | no (thousands of unstable dimensions) |
| CPF | yes | yes | yes |

Hand-picking is fragile: in the ACTG175 analysis of NC-CSF, three clinically reasonable choices of $W$ and $Z$ moved the average CATE from 3.76 to 5.93 days. Raw records keep everything but force the bridge to be fitted over thousands of dimensions from the analysis sample alone, which is unstable and far slower ([[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]]).

### Style

> [!definition] Definition: style (Hong, Gao, Liu 2026, Sec. 1 and Thm. 4)
> **Style** is modality-specific variation: variation in one modality that reflects how the record was produced (who wrote a note, which template, electrode placement) rather than the latent. Formally (Theorem 4), style is any variable $S$ with $M_z=h(M_z^c,S)$, $h$ injective, and $S$ independent of the content $M_z^c$ and the other modality jointly.

^def-style

**Key observation.** Under (P), $M_z$ and $M_w$ are conditionally independent given $(L,X)$. So whatever the two modalities share beyond $X$ is information about $L$, and style, being specific to one modality, is not shared. Generic compression has no such filter: PCA keeps the directions of largest variance, and when style variance exceeds that of the shared signal the PCA proxies can be uncorrelated with the confounder (Proposition 2 in [[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]]).

### How much style real notes carry (App. G, Table 23)

The authors regressed each MIMIC-IV proxy direction on recording conditions and patient state beyond $X$ (5-fold cross-validated ridge on 7,336 rows). Recording conditions are the composition of the notes (number, types and length of reports) and the device and filter settings of the ECG; patient state is lab values and ECG intervals and axes.

| Proxy directions | $X$ alone | Patient state beyond $X$ | Recording conditions beyond $X$ and patient state |
|---|---|---|---|
| Clinical notes, PCA-8 | .102 | .003 | .399 |
| Clinical notes, CPF | .045 | .000 | .067 |
| ECG, PCA-8 | .025 | .066 | .000 |
| ECG, CPF | .028 | .089 | .000 |

Documentation composition explains 40% of the variance of the notes' top eight principal components but only 7% of CPF's directions; lab values explain under 1%. Device settings explain none of the ECG directions, and there CPF carries more measured physiology than PCA. The authors call these lower bounds on style, since author, template and electrode placement are unobserved, and note that documentation composition may partly reflect the course of care.

## Examples

> [!example] Illustration (not from the paper): style in marketing logs
> Suppose weekly latent demand $U$ drives both media spend and sales. A treatment-side record could be the text of media plans and briefs written before the spend decision; an outcome-side record could be a pre-period panel of search-query volumes. In the briefs, which agency template was used and how long the document runs are style; in the search panel, a change of keyword taxonomy or a tracking outage is style. Neither is shared across the two sources, so a method that keeps only shared variation given $X$ would ignore both, while PCA of either source could rank them first.

## Connections

- The proxy roles and exclusion conditions restate [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]] for whole modalities; [[Ringlein et al 2025 - Completeness Conditions in Practice]] reads completeness as relative dimensionality, which Lemma H.1 sharpens by counting $\dim V$ as well as $\dim U$.
- Choosing which records go on which side is the same design problem as [[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]], now at the level of modalities.

## See Also

- [[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]]
- [[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]]
- [[Survival Analysis]] — RMST and survival-probability targets.
