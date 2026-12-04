---
title: "Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/overview
  - doc/paper
source: "[[raw/2611.32708 Hong Gao Liu 2026 - Contrastive Proxy Forests.md]]"
source_location: "Whole paper, arXiv:2611.32708v1: main text pp. 1-8 (Secs. 1-7) and Appendices A-G pp. 12-28 read in full; Appendix H pp. 29-44 skimmed (see raw record)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Hong Gao Liu 2026 - Contrastive Proxy Forests"
doc_type: paper
status: ingested
depends_on:
  - "[[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]"
  - "[[Ringlein et al 2025 - Completeness Conditions in Practice]]"
used_by:
  - "[[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]]"
aliases:
  - "Contrastive Proxy Forests: Completeness-Preserving Proxy Learning from Multimodal Records"
  - Contrastive Proxy Forests
  - Hong Gao Liu 2026
  - completeness-preserving proxy learning
---

# Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview

> [!summary]
> Hong, Gao and Liu turn proxy *selection* in proximal causal inference into proxy *learning*. When the treatment-side proxy $Z$ and outcome-side proxy $W$ must be extracted from high-dimensional records (clinical notes, electrocardiograms), PCA and pretrained embeddings keep the directions of largest variance, which are often **style** (how a record was produced) rather than the confounder, and then completeness fails. Their observation: under the proximal exclusion conditions the two modalities are conditionally independent given the latent $L$ and covariates $X$, so **whatever they share given $X$ is information about the confounder**. **Contrastive Proxy Forests (CPF)** learns both proxies by $X$-conditional contrastive learning on an unlabeled pool disjoint from the analysis sample; the objective is solved exactly by $X$-conditional ridge CCA; the proxies then feed a proximal causal forest (NC-CSF for survival). Learning on a disjoint pool preserves the exclusion restrictions exactly, and the proxies inherit the completeness of the raw records under stated conditions. With strong style CPF cut RMST CATE RMSE by 17.3% against PCA proxies, and on MIMIC-IV it was the only method whose warfarin-on-stroke estimate (+1.84 days of RMST) fell inside the trial range (+1.15 to +1.86).

## Overview

**Research question.** Proximal causal inference identifies a treatment effect despite an unmeasured confounder $U$ (frailty, say) using two proxies: an outcome-side $W$ that may predict the outcome but is unaffected by treatment, and a treatment-side $Z$ that may drive treatment but has no direct effect on the outcome ([[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]). Identification asks two things of them. The **exclusion restrictions** are a design judgment no data can verify. **Completeness** asks that the proxies vary with every aspect of $U$; when it fails the estimate is biased, not just noisy, because it adjusts for the part of $U$ the proxies carry and leaves the rest. In practice $W$ and $Z$ are a few variables hand-picked from a structured table, and conclusions depend on the pick: in the ACTG175 analysis of NC-CSF (Gao et al., 2026), three clinically reasonable choices moved the average CATE from 3.76 to 5.93 days. Notes and waveforms carry much richer information about frailty and severity. How can they be turned into valid, complete proxies?

**Answer.** Learn the proxies from what the two modalities share. The paper's Figure 1a compares four routes: hand-picked variables (few stable dimensions, but discards the records and loses completeness), PCA or embeddings (uses the records, but loses completeness when style dominates), raw records (complete, but thousands of unstable dimensions), and CPF, the only one with all three properties.

**Contributions** (the paper's own three):

1. **From proxy selection to proxy learning.** CPF learns both proxies from multimodal records without labels, keeping only what the modalities share given $X$; the learning problem has an exact closed form, $X$-conditional ridge CCA.
2. **Guarantees for both requirements.** Learning preserves exclusion exactly for any pool size; the learned proxies are posterior summaries of the confounder that ignore style and inherit the completeness of the raw records under stated conditions; in a linear factor model the best label-free compression is as efficient as the best compression learned with outcomes.
3. **General-purpose proxies from one label-free fit.** Because Stage 1 never sees treatment or outcome, one fit serves any proximal estimator and outcome type (shown for survival, continuous and binary outcomes).

The authors stress: "What is new is not an estimator but a principled way to learn proxies".

## Main Content

### Headline numbers

| Setting | CPF | Comparison |
|---|---|---|
| Synthetic, strong style (group A), RMST CATE RMSE | .0374 | NC-CSF with PCA proxies .0452 (RMSE 17.3% lower with CPF); oracle with true $U$ .0232 |
| Synthetic, group A, share of the gap between $X$-only adjustment and the oracle closed | 71%–77% | 59%–63% with PCA proxies |
| Synthetic, no style (group B) | on par with PCA, PLS and Deep CCA | never significantly worse than PCA in 102 setting-level comparisons |
| Raw uncompressed records (about 2,200 columns) in the same estimator | CPF more accurate and more than 800 times faster to fit | raw RMST error about three times CPF's |
| MIMIC-IV, warfarin → ischemic stroke, RMST (days) | +1.84 | trial range +1.15 to +1.86; $X$-only +0.62; hand-picked +2.82; PCA +2.02 |
| NHANES, statins, RMST (months) | +2.94 (closest, small margin) | trial range +0.8 to +1.8; unadjusted −5.34 |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Sec. 1, Fig. 1a (pp. 1-2) | motivation, four ways to obtain proxies, style, contributions | this overview, [[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]] |
| Sec. 2 (pp. 2-3) | related work | this overview (Connections) |
| Sec. 3 (p. 3), App. H.1 (pp. 29-30) | modalities, $L=(U,V)$, condition (P), (E1)-(E2), completeness, (S), Lemma H.1, condition (P) in practice | [[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]] |
| Sec. 4, Alg. 1, Fig. 1b (pp. 3-4); Thm. 1; App. A, B (Thm. 5, Prop. 3, Thm. 6); Lemma H.4 | raw-input dictionaries, $X$-conditional spectral contrastive loss, ridge CCA closed form, label-free selection, finite pools | [[Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA]] |
| Sec. 5.1, Thm. 2 (p. 4); App. A; Prop. 4, Cor. 1 (App. B, pp. 16-17); H.3, H.11, H.12 | exact inheritance of exclusion, in-sample counterexample, why bridges are needed, role of $X$-conditioning | [[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]] |
| Sec. 5.2, Thms. 3-4, Props. 1-2 (pp. 4-5); App. A; Lemma 1; App. B incomplete-proxy example and outcome-only factors; H.4-H.6, H.13 | completeness inheritance, linear-factor efficiency, nonlinear canonical analysis, failure of PCA | [[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]] |
| Secs. 6.1-6.6, Figs. 2-3, Tables 1-4 (pp. 4-7); App. C-F (pp. 18-24, Tables 6-22, Figs. 4-9) | synthetic design, style transition, main benchmark, raw records, compression and pool size, ablations, other outcomes | [[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]] |
| Sec. 6.7, Table 5 (pp. 7-8); App. G, Table 23 (pp. 24-28) | MIMIC-IV warfarin and NHANES supplements/statins against trial answers; style in real notes | [[Hong Gao Liu 2026 - MIMIC-IV and NHANES Trial Benchmarks]] |
| Sec. 7 (p. 8) | discussion and limitations | this overview |

### Discussion and limitations (Sec. 7)

CPF changes how proximal inference obtains its proxies, not what it assumes about them. The exclusion restrictions remain a design assumption, now made for whole modalities, and learning on a disjoint pool keeps them intact. Learning can protect completeness, whose failure biases the estimate. The gain grows with modality-specific variation, and without it CPF loses nothing. Raw records are no way around compression: never less complete, yet less accurate and far slower on an ordinary analysis sample. Naive CCA is not enough either: fitted on the analysis sample it breaks exclusion (Theorem 2), without $X$-conditioning it can spend its directions on the covariates (Corollary 1), and without a ridge it finds perfect correlations in noise (Theorem 6).

**Limitations stated by the authors.** CPF neither tests nor relaxes the exclusion restrictions, and (P) for whole modalities is stronger than for a few variables; choosing *valid* proxies from records remains open (and is complementary: DANCE and Proxy-Rank select exclusion-satisfying scalars by tetrad or rank tests). Completeness is preserved, not created: a confounder the records do not reflect cannot be recovered. The exact conditions cover additive noise and discrete confounders; with heteroscedastic indicator noise or finitely many proxies for a continuous confounder, completeness holds only approximately. The efficiency results cover linear proximal estimators. The real-data trial answers are transported from trial populations to routine-care cohorts.

### Relevance to marketing measurement

The paper is about clinical records; the translations below are illustrative, not analyses in the paper.

- **Latent demand as $U$, rich logs as modalities.** In MMM the classic unmeasured confounder is demand that planners anticipate and the model cannot see ([[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]]). Marketers hold high-dimensional records that reflect it: planning briefs, media-plan text and bid logs written before the spend decision (a candidate treatment side), and pre-period search-query or site-traffic series that spend cannot change (a candidate outcome side). CPF's design rule for (P) carries over directly: the treatment side holds records written before the decision with every mention of the treatment removed; the outcome side holds measurements taken before treatment.
- **PCA of a big control set keeps style.** Analysts often compress hundreds of controls (search terms, web metrics) with PCA before an MMM. Proposition 2 says that when record-specific variation (tracking changes, tagging templates, report formats) dominates, PCA directions can be uncorrelated with the confounder. Keeping what two independent sources *share* given $X$ is the remedy.
- **Fit representations on a disjoint pool.** Theorem 2 gives a sharp rule for any learned control: fit the embedding or compression on separate units (other geos, other users, another period), never on the analysis sample, or the two proxies become dependent given $(L,X)$ and exclusion fails.
- **Ad-lift with activity bias.** In user-level observational lift studies, exposed users differ in latent activity ([[Activity Bias in Advertising]]). Pre-exposure browsing logs are a natural outcome-side modality and targeting-time signals a treatment-side one; CPF would learn the activity factor from what the two share.
- **Bridges, not covariate adjustment.** Proposition 4: plugging learned proxies in as ordinary controls leaves bias whenever they do not determine $L$; use them in a proximal estimator (in the linear case, 2SLS with $W$ instrumented by $Z$, as in [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]).

**Worked example.** PyMC Challenges E136, "What two logs agree on": [E136_what_two_logs_share](https://redam94.github.io/pymc-challenges/examples/E136_what_two_logs_share.html).

## Examples

See [[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]] for the scalar model showing why proxies used as covariates stay biased, and [[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]] for the two-factor example where incomplete proxies converge to the omitted-variable limit.

## Connections

- **Proximal framework and completeness:** [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] (the bridge and proximal g-formula), [[Ringlein et al 2025 - Completeness Conditions in Practice]] (completeness read as relative dimensionality and component-wise relevance, which CPF's "$d\ge k$" conditions make precise for learned proxies), [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] (regression-based estimators that could consume CPF proxies), [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]].
- **Related work named in Sec. 2:** efficient proximal estimators (Cui et al. 2024), proximal CATE learning (Sverdrup and Cui 2023), survival curves (Ying et al. 2022), kernel (Mastouri et al. 2021) and neural (Xu et al. 2021) bridges that accept high-dimensional proxies, and spectral representations fitted with the outcome on the estimation sample (Sun et al. 2025); all take $W$, $Z$ as given and give no completeness guarantee for learned features. Substitute-confounder methods (Kallus et al. 2018; Louizos et al. 2017; Wang and Blei 2019) adjust for inferred confounders as covariates, which Proposition 4 says cannot remove proxy noise.
- **Forests:** the downstream estimators NC-CSF and NC-CF build on causal survival forests and generalized random forests ([[Honest Trees and Causal Forests]], [[Generalized Random Forests - Local Moment Equations]]).
- **Contrastive learning and CCA:** spectral contrastive losses are matrix factorizations (HaoChen et al. 2021); multiview contrastive learning separates shared content from view-specific style (von Kügelgen et al. 2021; Daunhawer et al. 2023). The paper reads this causally through nonlinear canonical analysis (Lancaster 1958; Buja 1990).

## See Also

- [[Instrumental Variables]] — proximal 2SLS, the linear estimator behind the efficiency results, reuses IV machinery.
- [[Omitted Variables Bias]] — the limit an estimator reaches when proxies carry only part of the confounder.
- [[Cross-Fitting and Sample Splitting]] — a different use of sample separation; CPF's disjoint pool is about exclusion, not overfitting bias.
- [[Survival Analysis]] — RMST and survival-probability targets used throughout.
