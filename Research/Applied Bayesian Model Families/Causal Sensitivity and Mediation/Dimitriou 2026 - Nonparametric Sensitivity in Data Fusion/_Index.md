---
title: "Index: Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion"
tags:
  - type/index
  - source/ingested
  - topic/causal-sensitivity
parent: "[[../_Index|Causal Sensitivity and Mediation]]"
date_updated: 2026-12-03
concept_count: 8
---

# Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion

> [!abstract] Routing Summary
> This folder captures Dimitriou, Fong, Tarp, Diaz-Ordaz & Lehmann (arXiv 2611.37514, 2026), *Bayesian Nonparametric Sensitivity Analysis for Unmeasured Confounding in Data Fusion*: the Causal-ICM two-task GP prior whose correlation $\rho$ is a trust dial between a trial and a confounded observational study, its closed-form posteriors, bounds on how much the observational data can move or sharpen the trial-only answer, the posterior of the confounding bias, tipping points, a simulation and a synthetic PIONEER 6 + claims example. It contains 7 notes plus this index.
> - Need the paper on one page, headline tipping points, the section-to-note map or the marketing reading? → [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]]
> - Need the assumptions A1-A7 or the definition of the confounding bias $d(x,a)$, $D(x)$? → [[Dimitriou 2026 - Setup Assumptions and Confounding Bias]]
> - Need the Causal-ICM prior or the joint posterior formulas (Prop. 3.1)? → [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]]
> - Need sensitivity analysis with observational data only, or the comparison with the Outcome Sensitivity Model? → [[Dimitriou 2026 - Observational-Only Posterior and the OSM]]
> - Need the trial-only plus shift decomposition, the $O_P(\rho\sqrt V)$ shift bound or the $(1-\rho^2)$ variance floor? → [[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]]
> - Need the bias posterior (Prop. 3.6) or how to compute a tipping point $\rho^*$? → [[Dimitriou 2026 - Bias Identification and Tipping Points]]
> - Need the simulation design or the semaglutide results? → [[Dimitriou 2026 - Simulation and PIONEER 6 Application]]
> - Need limitations, or how to use this with geo tests and MMM panels? → [[Dimitriou 2026 - Discussion Limitations and Marketing Use]]

## Concept Map

| Concept | Note | Type | Depends On | Key Result |
|---|---|---|---|---|
| Confounding bias $d(x,a)$ | [[Dimitriou 2026 - Setup Assumptions and Confounding Bias]] | definition | [[Potential Outcomes Framework]] | $d=\mu_{\mathrm o}-\mu_{\mathrm e}$ under A6; $\omega_{\mathrm o}-\tau_{\mathrm e}=D$ |
| Causal-ICM prior | [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]] | definition | [[Gaussian Process Regression]] | $\mu_{\mathrm o}=\rho u_1+\sqrt{1-\rho^2}u_2$, $\mu_{\mathrm e}=u_1$ |
| Joint posterior | [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]] | theorem | Causal-ICM prior | closed-form bivariate normal (Prop. 3.1) |
| Observational-only posterior | [[Dimitriou 2026 - Observational-Only Posterior and the OSM]] | theorem | joint posterior | mean $\rho m_{\mathrm o}$, variance $\ge(1-\rho^2)k$ asymptotically |
| Shift and variance bounds | [[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]] | theorem | joint posterior | $C=O_P(\rho\sqrt V)$; $V_{\mathrm e\mid\mathcal D}\ge(1-\rho^2)V_{\mathrm e\mid\mathcal D_{\mathrm e}}$ |
| Bias posterior, tipping point | [[Dimitriou 2026 - Bias Identification and Tipping Points]] | theorem | shift bounds | $d\mid\mathcal D$ Gaussian; $\rho^*$ where an interval endpoint is 0 |
| Simulation, PIONEER 6 | [[Dimitriou 2026 - Simulation and PIONEER 6 Application]] | application | all results | $\rho^*\approx0.86$ (fusion); no tipping point for semaglutide |
| Limitations, marketing use | [[Dimitriou 2026 - Discussion Limitations and Marketing Use]] | note | application | six extensions; trust dial for lift test + MMM panel |

## Notes

- [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]] — CONTAINS: research question, four contributions, headline tipping points table, Source Map, relevance to marketing measurement, E134 link.
- [[Dimitriou 2026 - Setup Assumptions and Confounding Bias]] — CONTAINS: Sec. 2: notation, Fig. 1 DAGs, Def. response surfaces, Def. A1-A7, why $\mu_{\mathrm o}\ne\nu_{\mathrm o}$, Def. $d(x,a)$ and $D(x)$, ATE and subgroup estimands, binary-confounder example.
- [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]] — CONTAINS: Sec. 3.1-3.2: multi-task GPs and ICM, Def. Causal-ICM, Prop. 3.1 with proof sketch (App. C.1), scalar worked example at $\rho=1,0.5,0$.
- [[Dimitriou 2026 - Observational-Only Posterior and the OSM]] — CONTAINS: Sec. 3.3: OSM bounds, Eq. (1), Cor. 3.2 with proof (App. C.2), three consequences, variance-floor example.
- [[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]] — CONTAINS: Sec. 3.4: Cor. 3.3, Prop. 3.4 (B1)-(B2) with proof steps (App. C.3), Gaussian-predictive remark, Prop. 3.5 (App. C.4), Prop. A.1, how-much-can-it-help example.
- [[Dimitriou 2026 - Bias Identification and Tipping Points]] — CONTAINS: Sec. 3.5: Prop. 3.6 with proof (App. C.5), App. B: functional $\Psi(\rho)$, credible interval, Def. tipping point, grid-plus-bisection, grid example.
- [[Dimitriou 2026 - Simulation and PIONEER 6 Application]] — CONTAINS: Sec. 4.1 design and Fig. 2 tipping points; Sec. 4.2 data, sample-size table, Fig. 3 results; App. D Fig. 4 observational-only subgroups.
- [[Dimitriou 2026 - Discussion Limitations and Marketing Use]] — CONTAINS: Sec. 5 six limitations and extensions; vault reading for geo tests, lift studies and MMM panels; illustrative iROAS example.

## Sources
- [[raw/2611.37514 Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion.md]] — arXiv:2611.37514v1 (27 Nov 2026), 28 pp. incl. Appendices A-D. Sole source.

## See Also
- [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]], [[Franks 2019 - Flexible Sensitivity Analysis Without Observable Implications - Overview]], [[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]] — siblings in this cluster.
- [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]], [[Dahabreh 2020 - Extending Inferences from a Randomized Trial - Overview]], [[Degtiar Rose 2023 - Generalizability and Transportability Review - Overview]] — transportability and data fusion.
- [[Gaussian Process Regression]], [[Research/Bayesian Statistics/Advanced Models/Nonparametric Causal Inference|Bayesian Non-parametric Causal Inference]] — GP background.
