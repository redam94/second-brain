---
title: "Index: Wang et al 2026 - OVB in DiD"
tags:
  - type/index
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/causal-sensitivity
parent: "[[Research/Econometrics/Difference-in-Differences/_Index|Difference-in-Differences]]"
date_updated: 2026-12-03
concept_count: 6
---

# Wang et al 2026 - OVB in DiD

> [!abstract] Routing Summary
> This folder captures Wang, Sant'Anna, Chernozhukov & Cinelli (arXiv 2609.19386, v1 Sep 2026), *Omitted Variable Bias in Difference-in-Differences Designs*: long and short DiD estimands with an unobserved confounder, an exact OVB formula for the ATT (alignment × trend × selection × scale, all among the untreated), selection strength as a rise in average treatment odds or extra chi-squared imbalance, comparisons with Chernozhukov et al. (2026) and Huang-Pimentel (2025), benchmarks against observed covariates and pre-trends, DML inference, RV and XRV, and a minimum-wage application. It contains 7 notes plus this index.
> - Need the paper on one page, headline numbers or the marketing reading (non-random geo tests, observational ad-lift)? → [[Wang et al 2026 - OVB in DiD - Overview]]
> - Need the setup, latent parallel trends, long vs short estimand or Lemma 1's odds reweighting? → [[Wang et al 2026 - Long and Short DiD Estimands]]
> - Need Theorem 1, what each factor means or the $0.0089=0.194\times0.117\times2.548\times0.154$ decomposition? → [[Wang et al 2026 - OVB Formula for the ATT]]
> - Need Lemma 2, Corollaries 1-2 (odds, chi-squared imbalance, marginal sensitivity model) or Propositions 1-2? → [[Wang et al 2026 - Selection Strength via Treatment Odds and Imbalance]]
> - Need covariate multipliers $k_{0\Delta Y,j}$, $k_{0D,j}$, $\rho_{0,j}$ or magnitude vs bias-factor pre-trend extrapolation? → [[Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends]]
> - Need the DML scores (9)-(11), Algorithm 1, Theorem 2 confidence bounds, RV or XRV? → [[Wang et al 2026 - DML Inference and Robustness Values for DiD]]
> - Need Table 1, Figure 2 benchmark values or the conclusions on minimum wages? → [[Wang et al 2026 - Minimum Wage Sensitivity Application]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Long and short estimands | [[Wang et al 2026 - Long and Short DiD Estimands]] | definition | overview, [[Baker et al 2025 - Covariates and Conditional Parallel Trends]] | $\theta-\theta_s=-(\theta_0-\theta_{0s})$, an extrapolation error |
| OVB formula | [[Wang et al 2026 - OVB Formula for the ATT]] | theorem | estimands note, [[Cinelli Hazlett 2020 - Partial R2 Parameterization and Bias Formulas]] | $\theta-\theta_s=-\rho_0C_{0\Delta Y}C_{0D}S_0$ |
| Selection strength | [[Wang et al 2026 - Selection Strength via Treatment Odds and Imbalance]] | theorem | OVB note | odds and $\chi^2$ forms; $C^2_{0D}\le(\Lambda-1)^2/\Lambda$ |
| Benchmarking | [[Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends]] | method | OVB and selection notes, [[Cinelli Hazlett 2020 - Bounding Confounder Strength with Observed Covariates]] | $k$ multipliers; $\theta_\pm=\theta_s\pm k(S_0/S_0^{pre})\lvert\theta_s^{pre}\rvert$ |
| DML inference, RV, XRV | [[Wang et al 2026 - DML Inference and Robustness Values for DiD]] | method | OVB note, [[Neyman Orthogonality]] | orthogonal scores, one-sided bounds, RV and XRV |
| Minimum wage application | [[Wang et al 2026 - Minimum Wage Sensitivity Application]] | example | benchmarking and DML notes | $-0.0366$; RV 4.38%, XRV 0.20%; region benchmark |

## Notes

- [[Wang et al 2026 - OVB in DiD - Overview]] — CONTAINS: research question, five-part answer, headline-numbers table, section-to-note map, place in the literature, relevance to marketing measurement.
- [[Wang et al 2026 - Long and Short DiD Estimands]] — CONTAINS: setup (1)-(2), Def. latent parallel trends (3), Def. long and short estimands (4)-(5), Assumption 1, Remark 1, bias as PT failure, extrapolation error (6), Theorem Lemma 1, promotion example.
- [[Wang et al 2026 - OVB Formula for the ATT]] — CONTAINS: Theorem 1, factor table, scale interpretation, decomposition of the observed-covariate adjustment, imbalance-vs-bias example.
- [[Wang et al 2026 - Selection Strength via Treatment Odds and Imbalance]] — CONTAINS: Theorem Lemma 2, Corollary 1 (odds and imbalance), Corollary 2 (MSM bound), Eq. (7) and Proposition 1, Eq. (8) and Proposition 2, MSM bounds for three parameterizations, planner example.
- [[Wang et al 2026 - Benchmarking Against Covariates and Pre-Trends]] — CONTAINS: Def. covariate multipliers, alignment benchmark, benchmarked bound, pre-period placebo, Def. magnitude and bias-factor extrapolation, loyalty-launch example.
- [[Wang et al 2026 - DML Inference and Robustness Values for DiD]] — CONTAINS: scores (9)-(11), Algorithm 1, Theorem Lemma 3 and Theorem 2, Remark 2, Def. RV and XRV, reporting example.
- [[Wang et al 2026 - Minimum Wage Sensitivity Application]] — CONTAINS: data and design, Figure 1 estimates, decomposition, Table 1, Figure 2 benchmark table, conclusions, regional sales-test example.

## Sources
- [[raw/2609.19386 Wang et al 2026 - OVB in DiD.md]] — arXiv:2609.19386v1 (16 Sep 2026), 115 PDF pages; main text pp. 1-34 read in full; references from p. 35 and Appendices A-G not viewed. Sole source.

## See Also
- [[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]] — the regression sensitivity toolkit this extends to DiD.
- [[Honest DiD - Sensitivity to Parallel Trends Violations]] — the pre-trend route to sensitivity.
- [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]] — DiD design guide; sensitivity analysis is its step 6.
- [[Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview]] — continuous doses, named as future work.
- [[Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview]] — reweighting units when parallel trends looks fragile.
