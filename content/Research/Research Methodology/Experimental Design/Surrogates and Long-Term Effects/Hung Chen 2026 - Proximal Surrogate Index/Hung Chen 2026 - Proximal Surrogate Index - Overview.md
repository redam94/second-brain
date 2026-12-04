---
title: "Hung Chen 2026 - Proximal Surrogate Index - Overview"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/overview
  - doc/paper
source: "[[raw/2601.17712 Hung Chen 2026 - Proximal Surrogate Index.md]]"
source_location: "Whole paper, arXiv:2601.17712v1, 38 PDF pages (Sec. 1 Introduction; Sec. 2 Setup with Table 1; Sec. 3 Review and Fig. 1, Table 2; Sec. 4 Identification; Sec. 5 Estimation; Sec. 6 Job Corps with Tables 3-4; Sec. 7 Conclusion; Appendices A-B)"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Hung Chen 2026 - Proximal Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]]"
  - "[[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]"
used_by:
  - "[[Hung Chen 2026 - Confounded Surrogates and the Front-Door View]]"
  - "[[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]]"
aliases:
  - "The Proximal Surrogate Index: Long-Term Treatment Effects under Unobserved Confounding"
  - Hung Chen 2026
  - proximal surrogate index paper
---

# Hung Chen 2026 - Proximal Surrogate Index - Overview

> [!summary]
> Hung and Chen (arXiv 2026) keep the two-sample surrogate setting of [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]] (an experiment without the long-term outcome, an observational sample without the treatment) but allow an unobserved confounder $U$ of the surrogates and the long-term outcome. Using two kinds of proxies for $U$, an outcome-aligned proxy $W$ seen in both samples and a surrogate-aligned proxy $Z$ seen in the observational sample, they identify the long-term effect through an **outcome bridge** $h_0(W,S,X)$, called the **proximal surrogate index**, or through a new **surrogate bridge** $q_{a,0}(Z,S,X)$ that reweights the observational sample. A multiply robust formula, valid if any one of four nuisance pairs is right, gives cross-fitted estimators with rate conditions, an efficient influence function and an efficiency bound. With no confounding, all three reduce exactly to the surrogate index, surrogate score and influence-function forms of Athey et al. In a Job Corps split-sample check, the standard index finds less than half of the experimental effect, while the proximal index comes close to it, with wider standard errors.

## Overview

**Research question.** Surrogate index identification needs Surrogacy and Comparability, which fail when something unobserved, such as ability or motivation, drives both the short-term outcomes and the long-term outcome. Can the long-term effect still be identified, nonparametrically, when the treatment and the long-term outcome are never observed together?

**Answer.** Yes, if two proxies for the confounder are available and no direct effect of treatment on the long-term outcome bypasses the surrogates. The paper reads the surrogate problem as a front-door problem: the experiment identifies treatment to surrogates, and proximal causal inference ([[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]) identifies surrogates to outcome in the confounded observational sample, with the surrogates $S$ playing the role of the treatment in the proximal framework.

## Main Content

### Headline results

| Item | Content |
|---|---|
| Setting | Experiment E observes $(A,S,X,W)$; observational sample O observes $(Y,S,X,W,Z)$; $U$ never observed |
| Estimand | $\tau_0=\mathbb E[Y(1)-Y(0)\mid G=\mathrm E]$ |
| Key assumptions | no direct effect; unconfoundedness given $(X,U)$ in each sample; proxy conditional independences; transportability given $U$; bridge existence and completeness |
| Identification (Thm. 1) | $\mathbb E[Y(a)\mid X,G=\mathrm E]=\mathbb E[h_0(W,S,X)\mid A=a,X,G=\mathrm E]$ |
| Identification (Thm. 2) | $\mathbb E[Y(a)\mid G=\mathrm E]=\mathbb E[q_{a,0}(Z,S,X)\,Y\mid G=\mathrm O]$ |
| Robustness (Thm. 3) | moment $\varphi=\varphi_{\mathrm E}+\varphi_{\mathrm O}$ unbiased under any of four nuisance sets |
| Inference (Thms. 5-8) | $\sqrt N$-normal with product-rate conditions mixing strong and weak metrics; semiparametrically efficient under surjectivity |
| Job Corps, weekly earnings at year 4 | RCT 15.30 (5.49); standard SI 7.05 (3.70); SI with proxies as covariates 7.30 (3.69); proximal 16.43 (7.92) |
| Job Corps, share of weeks employed at year 4 | RCT 2.87 (1.14); standard SI 0.80 (0.67); SI with proxies 0.84 (0.67); proximal 3.50 (1.96) |

### Map of the cluster

| Question | Note |
|---|---|
| How does unobserved confounding break the surrogate index, and why is it a front-door problem? | [[Hung Chen 2026 - Confounded Surrogates and the Front-Door View]] |
| What are the assumptions: no direct effect, unconfoundedness given $U$, the two proxies, transportability? | [[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]] |
| What are the outcome bridge (proximal surrogate index) and surrogate bridge, and how do they identify the effect? | [[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]] |
| How is it estimated, with what rates, and what is the efficiency bound? | [[Hung Chen 2026 - Multiply Robust Estimation and Efficiency]] |
| Does it work on real data? | [[Hung Chen 2026 - Job Corps Application]] |
| Where do the basic surrogate definitions come from? | [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]] |

### Notation against Athey et al.

| Object | Athey Chetty Imbens Kang notes | This paper |
|---|---|---|
| Treatment | $W_i$ | $A$ |
| Sample indicator | $P_i\in\{\mathrm E,\mathrm O\}$ | $G\in\{\mathrm E,\mathrm O\}$ |
| Surrogate index | $\mu(s,x,\mathrm O)$ | $h_0(w,s,x)$, which equals $\mu(s,x,\mathrm O)$ when $U$ is empty |
| Outcome-aligned proxy | none | $W$ (not the treatment) |

The letter $W$ means the treatment in the Athey et al. notes and a proxy here.

### Relevance to marketing measurement

- **Long-term value from short tests when engagement confounds.** An ad or promotion test observes short-term metrics (visits, first purchases) but not 12-month revenue, which sits in a CRM table where test assignment is not recorded. A latent "customer quality" drives both early activity and long-run spend, which is exactly the $U\to S$, $U\to Y$ case where the standard index is biased (illustrative, not from the paper).
- **Candidate proxies.** Pre-test engagement or tenure seen in both the test and the CRM data can play $W$; a post-period survey such as a brand-lift or satisfaction survey, collected only in the historical data, can play $Z$ if it carries no direct effect on long-run spend once early behaviour is accounted for (illustrative, not from the paper). Each choice is an untestable assumption.
- **Investment-type treatments.** The Job Corps finding, that a treatment which lowers short-term outcomes but raises long-term ones is misread by the index, is the pattern of brand-building or onboarding interventions that sacrifice short-term conversions.
- **Not a free lunch.** The proximal estimate's standard error is two to three times that of the standard index (7.92 against 3.70; 1.96 against 0.67) and larger than that of the direct experimental estimate, so the method trades bias for variance.

## Examples

> [!example] Example: when adding proxies as covariates does not help (illustrative, not from the paper)
> **Setup.** A retailer has a 4-week loyalty test (surrogate: 4-week spend) and 2 years of CRM history (outcome: 12-month spend). Unobserved customer affinity raises both.
>
> **Standard index.** Regress 12-month spend on 4-week spend in CRM data and apply to the test: the slope partly reflects affinity, not the causal effect of early spend.
>
> **Proxies as covariates.** Adding pre-period tenure ($W$) and a satisfaction survey ($Z$) as regressors only partially adjusts; in Job Corps this "Naive (2)" barely moves the estimate (7.05 to 7.30).
>
> **Proximal index.** Use $Z$ as an instrument-like variable to solve the bridge equation for $h(W,S,X)$ in CRM data, then impute $h$ in the test. This is the step that recovered the benchmark in Job Corps.

### Limitations

- The no-direct-effect assumption (Assumption 2) is needed and cannot be relaxed: without it, the effect is not identified because treatment and long-term outcome are never seen together.
- Proxy validity (Assumption 5), transportability given $U$ (Assumption 6) and completeness (Assumptions 8 and 10) are untestable; the application only argues for GED status and English mother tongue as proxies.
- The bridge equations are ill-posed integral equations; the application uses a linear bridge with the outcome-regression estimator, not the multiply robust estimator, so the nonparametric machinery is not tried on data.
- The Job Corps check splits one randomised sample, so Comparability and transportability hold by construction; it tests confounding of surrogates and outcome only, not differences between samples.
- One application, one version of the preprint (v1), no simulations.

## Connections

- The base method and assumptions: [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]], [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]].
- What happens to the index when Surrogacy fails, without proxies: [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]].
- The proximal toolkit: [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]], [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]], [[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]].
- Combining experimental and observational data: [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]].

## See Also

- [[Zhang et al 2023 - Surrogate Index at Netflix - Overview]] — the standard index validated at scale, where confounding of early and late metrics is the main risk.
- [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] — the same check of a surrogate estimate against an experimental benchmark, on another job training programme.
