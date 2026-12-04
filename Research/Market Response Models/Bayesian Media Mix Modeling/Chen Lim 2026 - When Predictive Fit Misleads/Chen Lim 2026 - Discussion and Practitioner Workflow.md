---
title: "Chen Lim 2026 - Discussion and Practitioner Workflow"
tags:
  - source/ingested
  - topic/market-response
  - topic/model-validation
  - type/note
  - doc/paper
source: "[[raw/2611.06111 Chen Lim 2026 - When Predictive Fit Misleads.md]]"
source_location: "Highlights for Practitioners (front matter); Sec. 2, pp. 2-3; Sec. 5.3, p. 13; Sec. 7-8, pp. 16-17"
date_ingested: 2026-12-03
folder: "Market Response Models/Bayesian Media Mix Modeling/Chen Lim 2026 - When Predictive Fit Misleads"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Lim 2026 - Replicated Simulation Findings]]"
  - "[[Chen Lim 2026 - Geo-Holdout Application Two Advertisers]]"
used_by: []
aliases:
  - Chen Lim limitations and next steps
---

# Chen Lim 2026 - Discussion and Practitioner Workflow

> [!summary]
> The paper's managerial message: good predictive fit is not enough for media investment decisions, because a model can fit past sales well and still credit the wrong channels. Use experiments (after checking they measure the same RoAS as the model) to choose among specifications; let an imprecise experiment qualify but not override a clear fit difference; without experiments report RoAS across plausible specifications. Limitations it names: average rather than marginal RoAS, exogenous spend and no unmodelled confounding, a narrow candidate set, every channel benchmarked, and frequentist estimation.

## Overview

Sections 7 and 8 and the front-matter "Highlights for Practitioners" turn the results into practice; Section 2 places the paper in the literature.

## Main Content

### Position in the literature (Sec. 2)

- Experiments, including geo experiments, are widely seen as credible measures of incremental advertising effects but are costly and cannot support continuous measurement, so they are often used as external benchmarks for MMM RoAS.
- The causal-parameter framing links to econometric identification work; in particular Ebbes et al. (2011) show that under endogeneity, holdout prediction can favour biased least-squares estimates over consistent IV estimates, so validation must match the parameter of interest. This paper studies the same problem for nonlinear MMMs.
- Multicollinearity (Ebbes et al. 2021) and the difficulty of telling nonlinear and time-varying effects apart from observational data (Dew et al. 2024) recur; Palu (2026) reports that adstock kernels of different shapes fit equally well but imply several-fold different channel multipliers.
- Tools: Meta's Robyn adds a lift-calibration error as a third objective in its multi-objective model selection; Google's Meridian uses experiment results to set channel RoAS priors; Zhang et al. (2024) develop such prior calibration and note that practitioners already choose among MMMs by closeness to experimental estimates, a choice they regard as subjective. The paper's contribution is a systematic evaluation of how often, and by how much, fit-based selection departs from experiment-based selection, including with noisy experiments.
- Posterior predictive checks used alone share the limitation of $R^2$; posterior RoAS distributions quantify estimation uncertainty, and "a Bayesian version of our criterion would compare posterior RoAS with experimental benchmarks."

### Highlights for practitioners (front matter)

1. Fit metrics tell how well a model predicts sales, not whether its channel RoAS is right; near-equal fits can give very different RoAS.
2. In simulations and real applications the best-fitting model often did not give the most accurate RoAS; it works well only when adstock and saturation are correct and noise is low, and in practice no one knows the correct settings.
3. With geo experiments or other lift tests, use their RoAS to **choose among** specifications, not only to check the final model. Precise experiments improve the choice; imprecise ones should not override a clear difference in fit.
4. Without experiments, fit several plausible specifications and report how RoAS changes across them.

### Managerial implications (Sec. 7)

Experiments help most when sales are noisy or the carryover is wrong, and less as they become less precise. Report forecast checks and causal checks separately: $R^2$, MAPE and RMSE "are useful, but they are not evidence that the RoAS is right."

### Conclusions and limitations (Sec. 8)

- Across hundreds of simulated datasets the best-fitting model was not the one closest to the true RoAS in about one dataset in four when settings were correct and the signal strong, and in about half or more when sales were noisy or the carryover wrong.
- "Evaluation criteria should match the purpose of the model": $R^2$, MAPE and RMSE are the right tools for forecasting; for RoAS, compare specifications with experimental estimates of the same quantity.
- The approach is not tied to a model: richer carryover forms (e.g. the rational transfer functions Palu advocates) can be compared against experiments the same way.
- The paper targets **average** RoAS over the observed spend path, which geo-holdout experiments measure; with experiments at different spend levels the same approach applies to marginal RoAS.
- Like all MMMs the candidates assume exogenous spend and no unmodelled confounding; calibration against experiments checks the RoAS without relying on these assumptions.
- Named next steps: larger channel sets, experiments covering only some channels, endogenous spend, precision-weighted losses, channel interactions, and Bayesian calibration against experiments.
- Python code (including replication code) and simulated datasets are available on request; the anonymised application data are provided with the code.

### Limitations visible in the design (vault reading)

- The noisy-benchmark study assumes unbiased experiments available for **every** channel; real programmes test a few channels, sometimes with transport issues across markets and periods.
- Selection is among four saturation forms with a fixed carryover family; Findings 2 and 5 show that the carryover choice can matter more than the saturation choice, and the application suggests a shared misspecification no candidate escapes.
- Selecting on test-set RoAS error uses the benchmark once for selection; the reported error of the selected model is then optimistic, a point the paper does not address.

## Relevance to marketing measurement

For an MMM team this is a concrete protocol: keep a library of completed geo-holdout and lift results, compute each candidate MMM's RoAS over exactly each test's weeks and channel switch-off, and rank candidates by distance to those results, weighting by experimental precision. A large gap for every candidate is a signal to revise the model structure, not to pick the least-bad candidate. Where it fits in a Bayesian workflow: the experiments can either select (this paper), enter as priors (Meridian; [[Q - Using Experiment Results as Priors in a Bayesian MMM]]) or enter as likelihood terms; this paper's evidence is that selection by fit alone should be dropped in all three.

## Connections

- [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]] — the industry catalogue of why MMMs fail to deliver causal ROAS; this paper quantifies one failure (model selection by fit).
- [[Model Selection and Overfitting - Synthesis]] — predictive model selection, the tool this paper argues is mismatched to a causal target.
- [[Unidentified Parameters - Keeping the Answer on the Question]] — the vault's principle that predictive criteria should not adjudicate causal decompositions.

## See Also

- [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]]
- [[Chen Lim 2026 - RoAS-Focused Evaluation Framework]]
