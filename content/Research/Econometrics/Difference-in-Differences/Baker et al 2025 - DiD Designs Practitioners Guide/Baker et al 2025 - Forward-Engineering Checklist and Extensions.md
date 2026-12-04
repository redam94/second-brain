---
title: "Baker et al 2025 - Forward-Engineering Checklist and Extensions"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - type/method
  - doc/paper
source: "[[raw/2503.13323 Baker et al 2025 - DiD Designs Practitioners Guide.md]]"
source_location: "Sec. 6 (pp. 54-56); Appendix A.1-A.5 (pp. 58-68; A.5 read to p. 68)"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Baker et al 2025 - DiD Designs Practitioners Guide"
doc_type: paper
status: ingested
depends_on:
  - "[[Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE]]"
used_by: []
aliases:
  - eight-step DiD checklist
  - forward engineering vs reverse engineering
  - DiD extensions (triple differences, distributional, repeated cross-sections)
---

# Baker et al 2025 - Forward-Engineering Checklist and Extensions

> [!summary]
> The guide closes with an eight-step recipe for any DiD study: define the target parameters, state the identifying assumptions formally, choose the estimation method, say where uncertainty comes from, estimate, run a sensitivity analysis, analyze heterogeneity, and keep learning (use another design if DiD's assumptions fail). Running a regression first and interpreting it afterwards is "reverse engineering" a design from a method. The appendix applies the same recipe to treatments that switch on and off, continuous or multi-valued doses, triple differences, distributional effects and repeated cross-sections, flagging in each case a trap: dimensionality, selection bias across doses, DDD not being a difference of two DiDs, non-identified effect distributions, and compositional change.

## Overview

Section 6 is the paper's synthesis. Its starting point was a $2\times2$ design "researchers have been using for almost 200 years", its end point a five-cohort, 11-year design with six covariates, three parallel-trends assumptions and four estimators; the message is that complex designs are navigable only if one knows how they are built from simple ones.

## Main Content

### The eight steps (Sec. 6)

> [!definition] Definition: forward-engineering steps for a DiD study (Baker et al 2025, Sec. 6)
> 1. **Define target parameters** in potential-outcomes notation fitted to the setting: building-block parameters (often weighted averages over units) and summary parameters that aggregate them.
> 2. **State the identification assumptions formally**: which parallel trends, no anticipation, overlap; argue for them and bring evidence that could falsify or support them, such as pre-treatment differential trends.
> 3. **Determine the estimation method**: sample means, or regression adjustment, inverse probability weighting, doubly robust; state the modeling restrictions each adds.
> 4. **Discuss sources of uncertainty**: sampling or design-based, what is fixed and what is random, and inference compatible with that.
> 5. **Estimate.**
> 6. **Conduct sensitivity analysis**: combine knowledge of how the Step 2 assumptions might fail, and by how much, with the Step 3 estimator to see how estimates move; a good study is robust to likely violations of plausible size.
> 7. **Conduct heterogeneity analysis**: over time, across unit characteristics, across sources of treatment variation, stating which heterogeneous effects are identified and estimated.
> 8. **Keep learning**: DiD is one design among many; if its assumptions are implausible ex ante or refuted, explore other designs, and if existing methods fall short, forward-engineer new ones.

^def-baker-eight-steps

Regression-based DiD can still fit these steps, since the properties of common specifications are now well understood, but the question and the identification strategy should drive the analysis, not the other way round.

### Appendix extensions (A.1-A.5)

**A.1 Treatments that turn on and off.** Potential outcomes are indexed by treatment **sequences** $\mathbf d\in\{0,1\}^T$ (Robins 1986), groups by realized sequences, and building blocks are $ATT(\mathbf d,t)=\mathbb E[Y_t(\mathbf d)-Y_t(\mathbf 0)\mid G=\mathbf d]$. With many small sequence groups this becomes a curse of dimensionality, so the literature restricts dynamics: de Chaisemartin and D'Haultfoeuille (2020) assume no carryover and estimate instantaneous effects; Imai, Kim and Wang (2023) allow carryover for $\ell$ periods; de Chaisemartin and D'Haultfoeuille (2023a) "staggerize" sequences by first exposure, at some cost in interpretability. These procedures target different parameters and should not be compared as if they estimated the same thing.

**A.2 Continuous or multi-valued treatments.** In a two-period design with doses $d$ in period 2, the parameters are $ATT(d|d')$, $ATE(d)$, per-dose versions $ATT(d|d')/d$, aggregates such as $\mathbb E[ATT(D|D)\mid D>0]/\mathbb E[D\mid D>0]$, and average causal responses (derivatives in $d$). Following Callaway, Goodman-Bacon and Sant'Anna, $ATT(d|d)$ is identified as in the binary case, but causal-response and $ATE$-type parameters need a stronger parallel trends at non-zero doses, and TWFE coefficients admit several decompositions, each with negative weights, extra bias terms or uninterpretable weights. de Chaisemartin et al. (2024a) handle units already treated in period 1 using "stayers" and a no-carryover assumption. The two approaches are complements. See [[Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview]].

**A.3 Triple differences.** When a policy targets an eligible subgroup (e.g. women) in some states, DDD relaxes parallel trends to allow group- and subgroup-specific violations (Gruber 1994; Olden and Møen 2022). Groups are defined by the enabling date $S$ and eligibility $Q$ ($G=S$ if eligible, $\infty$ otherwise), and Assumption DDD-PT-GT-all requires the eligible-minus-ineligible trend gap, conditional on $X$, to be equal across enabling groups. Only with two periods, two groups and no covariates is $ATT(2,2)$ the difference of two DiDs. Ortiz-Villavicencio and Sant'Anna (2025) show that with covariates or staggered adoption with not-yet-treated comparisons, treating DDD as a difference of two DiDs can be severely biased, and give RA, IPW and DR DDD estimators.

**A.4 Distributional DiD.** Targets include distribution and quantile treatment effects on the treated, $DTT(y|g,t)=F_{Y_t(g)|G=g}(y)-F_{Y_t(\infty)|G=g}(y)$ and $QTT(\tau|g,t)$. The difficulty is the counterfactual distribution $F_{Y_t(\infty)|G=g}$, and papers rely on different, non-nested assumptions (Athey and Imbens 2006; Bonhomme and Sauder 2011; Callaway, Li and Oka 2018; Callaway and Li 2019; Roth and Sant'Anna 2023b; and others). The distribution of individual effects, $P(Y_t(g)-Y_t(\infty)\le y\mid G=g)$, is generally not point identified, only partially.

**A.5 Repeated cross-sections and unbalanced panels.** A balanced panel is not required: the unconditional $2\times2$ uses only group-by-period means. With covariates, the standard methods (Abadie 2005; Sant'Anna and Zhao 2020; Callaway and Sant'Anna 2021) assume **stationarity**, that the joint distribution of covariates and treatment groups does not change across periods. If true it allows pooling covariates across periods and gains power (Sant'Anna and Xu 2023); if false it biases estimates (Hong 2013; Sant'Anna and Xu 2023). Without it the natural target becomes the ATT among treated units **sampled in the post period**, identified from the same four conditional means but aggregated only over post-period treated units' covariates (Assumptions CPT-RCS and SO-RCS; Eqs. A.3-A.7).

## Examples

> [!example] Worked example: the checklist for a regional campaign test (illustration, not from the paper)
> (1) Target: average weekly sales lift per store in the 40 test regions over weeks 1-8, weighted by store count. (2) Assumptions: holdout regions' sales would have moved in parallel, conditional on region size and baseline growth; no anticipation (no pre-launch promotion); overlap in size and growth. (3) Doubly robust DiD with long differences per week. (4) Regions were chosen, not randomized: sampling view, cluster by region. (5) Estimate. (6) Sensitivity: how large a weekly trend violation, relative to the largest pre-period gap, would erase the lift? (7) Heterogeneity: lift by region size tercile. (8) If the pre-period shows clearly diverging trends, switch to a synthetic-control style design ([[Synthetic Control]], [[Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview]]).

## Connections

- [[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]] — the stronger assumption behind dose-response slopes (A.2).
- [[Honest DiD - Sensitivity to Parallel Trends Violations]] and [[Wang et al 2026 - OVB in DiD - Overview]] — two forms of Step 6.
- [[Degtiar 2023 - Testing Treatment Effect Heterogeneity]] — testing heterogeneity, relevant to Step 7.

## See Also

- [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]] — the paper on one page.
- [[Differences-in-Differences - Synthesis]] — the vault's synthesis of DiD methods.
