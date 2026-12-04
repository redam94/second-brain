---
title: "Yang et al 2024 - Spatially Randomized Designs - Overview"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/overview
  - doc/paper
source: "[[raw/2403.11400 Yang et al 2024 - Spatially Randomized Designs.md]]"
source_location: "Whole paper, arXiv:2403.11400v2, 22 PDF pages (Sections 1-5 pp. 1-20; references pp. 20-22)"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Yang et al 2024 - Spatially Randomized Designs"
doc_type: paper
status: ingested
depends_on:
  - "[[Switchback Experiment Design and Analysis]]"
  - "[[Interference and Marketplace Experiments]]"
used_by:
  - "[[Yang et al 2024 - Spatial Designs and Mean-field Interference Models]]"
aliases:
  - "Spatially Randomized Designs Can Enhance Policy Evaluation"
  - Yang Shi Yao Wang Zhu 2024
  - spatially randomized designs paper
---

# Yang et al 2024 - Spatially Randomized Designs - Overview

> [!summary]
> Yang, Shi, Yao, Wang and Zhu (arXiv 2024, v2 2025) ask whether a platform that tests a city-wide policy (a subsidy, a dispatch rule) should switch the whole city at once (the *global* design) or randomize treatment across the city's $R$ spatial units, unit by unit or cluster by cluster. Under mean-field spillover to neighbouring units and spatially correlated noise, they show that spatial randomization removes much of the correlated noise: with OLS the MSE ratio to the global design is $O(r^2/R)$ for unit-level randomization and $O(c/R+mr^2/R^2)$ for clusters of size $c$, where $r$ is the interference range. Doubly robust estimators pay an extra $2^r$ ("curse of spatial interference") that clustering confines to cluster boundaries; the best cluster size scales with $r$. The results carry over to a dynamic setting with carryover and switchback timing, and are illustrated on simulations and a Didi Chuxing subsidy experiment.

## Overview

**Research question.** Ride-hailing platforms run A/B tests of policies that act on a whole city, under tight budgets (typically two weeks) and with effects of only 0.5%-2%. Supply and demand are spatially correlated, and a subsidy in one area pulls drivers from adjacent areas, so SUTVA fails. Earlier design work assumed noise independent across units and ignored that daily data are replicates. Which spatial design gives the most precise ATE estimate and the most powerful test, and how do interference range, noise correlation and cluster size decide it?

**Answer.** Three contributions (Sec. 1):
1. A unified framework covering global, individual-randomized and cluster-randomized designs, with parametric (OLS on a mean-field model) and semiparametric (doubly robust, cross-fitted) estimators, extended to a dynamic setting.
2. MSE and power results showing how efficiency depends on spatial correlation, interference range and cluster size, with guidance on the optimal cluster size.
3. A link to A/B testing in ride-hailing, e-commerce and digital advertising, where local interventions affect neighbours.

## Main Content

### Headline numbers

| Setting | Result |
|---|---|
| OLS, individual vs global (Thm 2.2) | $\mathrm{MSE}(\hat\tau^i)/\mathrm{MSE}(\hat\tau^g)\lesssim(r+1)^2/\nu$; $O(r^2/R)$ when total covariance grows linearly in $R$ |
| OLS, cluster vs global (Case 2) | $O(c/R+mr^2/R^2)$ |
| DR, individual vs global (Thm 2.4) | excess MSE ratio $\lesssim(r+1)^22^r/\nu$ |
| DR, cluster vs global (Thm 2.4) | $O\big(\frac{cr\,r_c2^{r_c}}{\nu_1}+\frac{cr}{\nu_2}\big)$, with $r_c\le r$ (Fig. 2: $r=3,4,6$ gives $r_c=3,3,4$) |
| Individual vs cluster (Remark 1) | individual better if $r\ll c$ (OLS) or $r\ll\log c$ (DR); cluster better otherwise |
| Optimal cluster size (Remark 2) | $c^*=r$ (OLS, bounded positive covariances); $c^*\asymp r$ (DR) |
| Power (Cor. 2.6, OLS) | consistent iff $h\gg c_\delta R$ (global), $h\gg c_\delta r\sqrt R$ (individual), $h\gg c_\delta(\sqrt m\,r+\sqrt{cR})$ (cluster) |
| Simulations, $R=144$, $\rho=0.9$ (Table 1) | MSE ratios to global: OLS 0.117 (individual) and 0.185 (cluster) at $r=3$; DR 0.062 and 0.089 |
| Ride-hailing simulator (Table 3) | MSE ratio individual/global 0.010-0.037 without interference, 0.128-0.158 with it; power at a 1% effect 1.00 or 0.32 vs 0.16 for global |
| Didi subsidy experiment | 17 regions, 24 days, 30-minute switchback; effect on driver income significant, $p=1.0158\times10^{-5}$ |

### Map of the cluster

| Paper section | Content | Note |
|---|---|---|
| Abstract, Sec. 1, Fig. 1 (pp. 1-3) | motivation, ride-sourcing setting, contributions, related work | this note |
| Sec. 2.1-2.2, Algorithm 1 (pp. 3-7) | ATE, three designs, mean-field interference, OLS estimators (4)-(5), DR estimator (7) | [[Yang et al 2024 - Spatial Designs and Mean-field Interference Models]] |
| Sec. 2.3-2.4, Fig. 2 (pp. 6-11) | Theorems 2.2, 2.4, 2.5, Cases 1-2, Remarks 1-2, Corollary 2.6 | [[Yang et al 2024 - MSE, Power and Optimal Cluster Size]] |
| Sec. 3, Algorithm 2 (pp. 11-15) | dynamic model (13), Proposition 3.1, DRL estimator, temporal designs, Theorems 3.2 and 3.4 | [[Yang et al 2024 - Dynamic Setting with Carryover]] |
| Sec. 4, Tables 1-3, Figs. 3-6 (pp. 15-19) | grid simulations, ride-hailing simulator, Didi experiment | [[Yang et al 2024 - Simulations and Didi Subsidy Experiment]] |
| Sec. 5 (p. 20) | conclusions and open problems | this note (Limitations) |
| Supplementary material | proofs, Theorems S.1 and S.4, propensity formulas, minimax learning | not on arXiv, not read |

### Related work (Sec. 1)

- **Off-policy evaluation.** AIPW-type estimators (Jiang and Li; Thomas and Brunskill), infinite-horizon methods (Shi et al.; Kallus and Uehara), surveyed by Uehara, Shi and Kallus. These do not handle spatial interference or design.
- **Spatial causal inference.** Partial interference (Liu, Hudgens and Becker-Dreps; Zigler and Papadogeorgou), network interference (Aronow and Samii; Puelz et al.) and others estimate effects under interference but do not study which design to run.
- **Experimental design under interference.** Prior work (Jagadeesan et al.; Leung; Kong, Yuan and Zheng; Zhou et al.) assumed noise independent across spatial units and did not use daily replicates.

### Relevance to marketing measurement

- **Spillover between DMAs.** A geo test is a spatially randomized design with DMAs (or geo clusters) as units. Shoppers, commuters, media signals and shared inventory cross DMA borders, so a control DMA beside a treated one is partly treated: that is the $\theta_\iota\bar A_{i,\iota}$ term of the paper's model. Randomizing single DMAs then estimates the direct effect plus a diluted spillover. The paper's answer is to model the spillover through the share of treated neighbours, or to randomize clusters of neighbouring DMAs so that most DMAs sit inside a cluster where neighbours share their arm. Its optimal-cluster-size rule, $c^*\asymp r$, says how coarse to make geo clusters: about as wide as the spillover reach. See [[Geo-Experiment Methodology - Overview]] and [[Chen et al 2023 - Supergeo Design - Overview]].
- **Global vs randomized.** A national on/off test (all markets switched together) is the paper's global design. Its noise is the sum of correlated market-level shocks, which randomization across markets cancels; the paper's MSE ratios of order $r^2/R$ explain why a geo split usually beats a national pre/post or national flighting test, provided spillover is local.
- **Carryover is adstock.** In the dynamic model the treatment shifts a state variable (here, requests or driver supply) that feeds later outcomes; the ATE adds a delayed indirect effect $c_{\iota t}^\top\Gamma^g_{\iota t}$ to the direct effect (Proposition 3.1). In media terms this is the adstock or brand-stock channel ([[Carryover (Adstock) Functional Forms]]): a weekly on/off geo test measures only the immediate effect unless the analysis models how this week's exposure moves next week's baseline. See [[Q - How Adstock Breaks Switchback and Sequential Test Assumptions]].
- **Switchback in geo.** The Didi experiment randomized each region on a 30-minute switchback schedule, the geo-by-time design that a geo test with weekly re-randomization would use; Theorem 3.2 shows the spatial gains hold under constant, independent or switchback timing.
- **Estimand.** As in MMM, the target is "treat everywhere" minus "treat nowhere", summed over units, not the local contrast between treated and control units.

## Examples

See [[Yang et al 2024 - MSE, Power and Optimal Cluster Size]] for a worked numerical reading of Case 2 and [[Yang et al 2024 - Simulations and Didi Subsidy Experiment]] for Tables 1-3.

### Limitations and open directions

- Interference is reduced to a mean field: only the share of treated neighbours matters, and the neighbour sets $\mathcal N_\iota$ are taken as known.
- Days are independent replicates; within-day errors are independent over time in the dynamic model, which rules out temporal random effects (the authors list this, and its endogeneity bias, as future work).
- The dynamic results assume a finite number of stages $M$; with infinitely many stages the variance estimate may diverge (open problem).
- More complex interference structures and multivalued treatments are left open.
- The DR propensities and density ratios, and all proofs, are in the supplementary material, which is not on arXiv.
- The real-data example has only 17 regions and uses an individual-randomized switchback, so it illustrates the method rather than comparing designs.

## Connections

- Extends [[Switchback Experiment Design and Analysis]] by adding a spatial randomization layer on top of temporal (switchback) assignment, and analysing the interaction of spatial correlation with design.
- A companion to [[Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview]], which crosses spatial clusters with time blocks under graph interference and Markov carryover, with HT estimators instead of regression.
- Interference background: [[Interference and Marketplace Experiments]], [[Potential Outcomes Framework]].
- Doubly robust and cross-fitted estimation: [[Causal Machine Learning - Overview]], [[Q - The Common Structure of Doubly-Robust Estimators]].
- Sequential policy evaluation: [[Dynamic Treatment Regimes Framework]], [[Q - A Map of Sequential Decision Methods from Bandits to RLHF]].
- Design-based inference and panel alternatives: [[Randomization Inference - Overview]], [[Synthetic Control Requirements]].

## See Also

- [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]] — a paired geo design that assumes away geographic spillover.
- [[Power Analysis and Sample Size]] — the power side of design choice.
- [[Online Experimentation - Overview]] — the A/B testing context.
