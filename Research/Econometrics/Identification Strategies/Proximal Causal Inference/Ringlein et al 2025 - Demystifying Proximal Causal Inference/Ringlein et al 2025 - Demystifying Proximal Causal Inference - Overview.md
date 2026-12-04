---
title: "Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/overview
  - doc/paper
source: "[[raw/2512.24413 Ringlein et al 2025 - Demystifying Proximal Causal Inference.md]]"
source_location: "Whole paper, arXiv:2512.24413v2, 33 PDF pages read in full: Secs. 1-7 (pp. 1-22), Appendices I-II (pp. 22-29), references (pp. 29-33)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Ringlein et al 2025 - Demystifying Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]"
used_by: []
aliases:
  - "Demystifying Proximal Causal Inference"
  - Ringlein et al 2025
  - PCI practitioner review
---

# Ringlein et al 2025 - Demystifying Proximal Causal Inference - Overview

> [!summary]
> Ringlein, Nguyen, Zandi, Stuart and Parikh write a tutorial review of proximal causal inference (PCI) for applied researchers. They restate the base assumptions in plain language, put the two nonparametric identification routes side by side (an **outcome bridge**, after Miao et al. and Tchetgen Tchetgen et al., and a **treatment bridge**, after Cui et al.), and read the abstract completeness conditions as two practical questions: do the proxies have **at least as many dimensions** as the unmeasured confounder $U$, and is **each dimension** of $U$ tied to some proxy? They compare estimators from parametric estimating equations and two-stage regression through the doubly robust estimator to kernel and minimax methods. Then they turn to choosing proxies: through measurement-error thinking, negative controls and temporal order, with data checks that can support but never confirm a choice. A conceptual antidepressant example shows the main tension. A narrow definition of $U$ makes completeness easy but breaks the proxy independence assumptions; a broad one repairs independence but leaves too few proxies. The paper has no data analysis and reports no new numerical results.

## Overview

**Research question.** PCI can identify causal effects when the confounders are not all measured, using two kinds of auxiliary variables: treatment confounding proxies $Z$ and outcome confounding proxies $W$. The theory is spread across papers with different notation, and its key assumptions (conditional independences involving an unobserved $U$, and completeness) are hard to judge in practice. What do the assumptions mean, how do the estimators compare, and how should an analyst pick and check proxies?

**Answer.** The review organises the literature around one picture (Figure 3): a shared set of base assumptions, then either an outcome-bridge path or a treatment-bridge path, each needing a bridge to exist and a completeness condition linking proxies to $U$. Its main practical message is that everything hinges on stating what $U$ is. The definition of $U$ decides which assumptions look plausible, and the dimension of $U$ decides how many proxies of each type are needed.

**Contributions.**

1. A plain-language table of the base assumptions and necessary conditions (Table 1), and a diagram of both identification paths (Figure 3).
2. The outcome and treatment bridges, presented as parallels to outcome regression and inverse probability weighting, with the doubly robust estimator as the parallel to AIPW.
3. A practical reading of completeness (relative dimensionality and component-wise relevance), with a worked case where it fails.
4. A comparison of estimators, including the exact equivalence of two-stage linear regression and the linear estimating equations (Appendix II.III).
5. Guidance on proxy selection and empirical checks, a conceptual example, and a list of open problems.

## Main Content

### Headline points

There are no estimates to report. The points the authors stress:

| Topic | Message |
|---|---|
| Defining $U$ | Existence of some $U$ satisfying latent unconfoundedness is easy; the later assumptions are only judgeable once $U$ has a concrete meaning. |
| Two identification paths | Outcome bridge: bridge exists and $Z$ complete for $U$. Treatment bridge: bridge exists and $W$ complete for $U$. |
| Completeness | Needs at least as many proxy dimensions as $U$ dimensions, and every dimension of $U$ reflected in some proxy; one-dimensional $Z$ against a two-dimensional normal $U$ fails. |
| Estimation | Two-stage linear regression is the linear estimating-equation estimator; the doubly robust estimator is consistent if either bridge is correct; nonparametric methods need tuning and larger samples. |
| Regression-based PCI | Liu et al.'s two-stage GLMs target a conditional coefficient, such as a conditional log odds ratio, not the marginal ATE, and lack doubly robust protection. |
| Proxy selection | Measurements used in the treatment decision can be $Z$ but not $W$; pre-treatment variables can be $W$ only if unused in assignment; post-outcome variables as $Z$ need the outcome not to affect them. |
| Data checks | $Z$–$Y$ given $(A,X)$, $W$–$A$ given $X$ and $Z$–$W$ given $(A,X)$ are informative under the independence assumptions; $Z$–$A$ and $W$–$Y$ are not. |
| The tension | Narrow $U$ makes completeness plausible and independence implausible; broad $U$ does the reverse unless more proxies are added. |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Secs. 1-3.1, Table 1, Remarks 1-6; App. I.I-I.II | standard estimators under unconfoundedness, base PCI assumptions, U-relevance, disconnected proxies, IV comparison, proxies as measurements, parametric model | [[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles]] |
| Secs. 3.2, 3.3, 3.5, Figure 3, Remarks 7-9; App. I.IV | outcome bridge intuition and identification, treatment bridge, the two paths side by side | [[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]] |
| Sec. 3.4, Remarks 10-11, Sec. 6.2, Remark 16; App. I.III, II.V | four completeness conditions, Andrews correlation view, dimensionality and relevance, a failure example, the binary look-up table | [[Ringlein et al 2025 - Completeness Conditions in Practice]] |
| Secs. 4-5, Remarks 12-15; App. II.I-II.IV | parametric bridges, estimating equations and GMM, two-stage regression, doubly robust estimator, nonparametric methods, two-stage GLMs, invalid proxies | [[Ringlein et al 2025 - PCI Estimators Compared]] |
| Secs. 6-7, Figure 4 | proxy sources, empirical checks, antidepressant example, discussion and open problems | [[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]] |

### Assumptions to keep in view

- Consistency, latent unconfoundedness $Y(a)\perp A\mid U,X$ and latent positivity.
- $Z\perp Y\mid U,A,X$ and $W\perp(A,Z)\mid U,X$, with both proxies U-relevant.
- For the chosen path, existence of the bridge and the matching completeness condition; for estimation, usually a parametric form for one or both bridges.
- All of the $U$-level conditions are untestable; the data can only make them more or less plausible.

### Relevance to marketing measurement

- **Ad-lift without a holdout.** Observational ad measurement is confounded by purchase intent that targeting picks up ([[Activity Bias in Advertising]]). The review's proxy rules map cleanly onto ad data. A signal the targeting system reads (site visits through a pixel, prior engagement) is used in assignment, so it can serve only as $Z$. A signal the platform never sees and the ad cannot move (survey answers collected elsewhere, behaviour on unrelated surfaces before the campaign) is a $W$ candidate.
- **How many proxies.** "Intent" is rarely one thing. If it splits into category interest and brand preference, the completeness argument asks for at least two proxies of each type. That is a concrete reason to collect more than one negative-control outcome in a measurement plan.
- **MMM with unobserved demand.** Unmeasured demand confounds spend and sales in regression MMM ([[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]]). The two-stage estimator gives a way to adjust with proxies, but only if the media in question cannot move the $W$ series and the budget rule does not use it; both claims need defending channel by channel.
- **Geo tests and synthetic controls.** With few treated markets, the panel version of PCI uses donor outcomes as proxies ([[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]]). The completeness reasoning here explains why more donors or supplemental proxies help.
- **Robustness and checks.** The doubly robust estimator is the proximal analogue of AIPW and is the natural default when both a demand model and an exposure model are available. The informative association checks are cheap to run before any proximal fit, but passing them is not validation.

## Examples

Worked examples are in each note: an ad-exposure dimension count in [[Ringlein et al 2025 - Completeness Conditions in Practice]], a loyalty-email two-stage fit in [[Ringlein et al 2025 - PCI Estimators Compared]], and a paid-social proxy audit in [[Ringlein et al 2025 - Proxy Selection and the Antidepressant Example]]. All are illustrative and not from the paper.

## Connections

- The framework paper this review builds on, cited in its published version (Statistical Science 2024): [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]].
- The two-stage GLM extension the review discusses in Section 5.1: [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]].
- PCI for synthetic controls: [[Shi et al 2021 - Proximal Causal Inference for Synthetic Controls - Overview]]. The review's own synthetic-control citation is a different paper (Liu, Tchetgen Tchetgen and Varjão 2023, on surrogates), not this one.
- The unconfoundedness alternative and its sensitivity analysis: [[Sensitivity Analysis in Observational Studies]], [[Conditional Independence Assumption]].
- The instrumental-variable comparison: [[Instrumental Variables]].

## See Also

- [[Potential Outcomes Framework]] — the potential outcomes $Y(a)$ used throughout.
- [[DAGs and Causal Identification]] — the causal graphs used throughout the paper.
- [[Q - The Common Structure of Doubly-Robust Estimators]] — the shared form of the doubly robust estimator.
