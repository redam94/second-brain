---
title: "Chen Lim 2026 - Motivating Example Fit vs RoAS"
tags:
  - source/ingested
  - topic/market-response
  - topic/model-validation
  - type/example
  - doc/paper
source: "[[raw/2611.06111 Chen Lim 2026 - When Predictive Fit Misleads.md]]"
source_location: "Sec. 3, Eqs. (1)-(5), Table 1, Fig. 1, pp. 3-6; Appendix A, Tables A.1-A.2, Fig. A.1, pp. 21-22"
date_ingested: 2026-12-03
folder: "Market Response Models/Bayesian Media Mix Modeling/Chen Lim 2026 - When Predictive Fit Misleads"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Lim 2026 - When Predictive Fit Misleads - Overview]]"
  - "[[Shape (Saturation) Effects]]"
  - "[[Carryover (Adstock) Functional Forms]]"
used_by:
  - "[[Chen Lim 2026 - MMM Specification and Constrained Estimation]]"
  - "[[Chen Lim 2026 - RoAS-Focused Evaluation Framework]]"
aliases:
  - Hill C vs Weibull C example
  - fifth-decimal R-squared example
---

# Chen Lim 2026 - Motivating Example Fit vs RoAS

> [!summary]
> On one simulated 8-location, 6-channel, 208-week dataset generated with a concave Hill saturation, the misspecified Weibull C candidate has the highest out-of-sample $R^2$ (0.99480 against 0.99477 for the correct Hill C), yet its RoAS mean absolute error is 0.614 against 0.419, a ratio of 1.47. Sales fit cannot tell the two apart; only the known RoAS can. The example is a typical, not extreme, case drawn by a rule fixed in advance from the Monte Carlo study.

## Overview

Section 3 makes the paper's point before any formalism. A practitioner usually has several specifications that fit sales about equally well; here that situation is built so that one candidate is known to be right. The question is whether the fit metrics point to it.

## Main Content

### Data-generating process

Sales for $L=8$ locations over $T=208$ weeks with $C=6$ channels follow a log-linear model (Eq. 1):

$$
\log(y_{lt})=\beta_0+\sum_{j=2}^{L}\beta_{L,j}\mathbb 1\{l=j\}+\sum_{i=1}^{C}\Big(\beta_i+\sum_{j=2}^{L}\beta_{i,j}\mathbb 1\{l=j\}\Big)m_{i,lt}+\beta_p\log(p_{lt})+\beta_t t+\beta_d d_{lt}+\beta_u u_t+\beta_c c_t+\sum_{k=1}^{3}\gamma_k h_{k,t}+\beta_s^{(1)}\sin\!\Big(\frac{2\pi t}{52}\Big)+\beta_s^{(2)}\cos\!\Big(\frac{2\pi t}{52}\Big)+\epsilon_{lt}
$$

with price $p_{lt}$, discount $d_{lt}$, unemployment $u_t$, consumer confidence $c_t$, three holiday indicators (Independence Day, Thanksgiving, Christmas), a trend and an annual cycle (Table A.1). The media variable is built in two stages (Eq. 2), $m_{i,lt}=f_{\text{sat}}(g_{\text{adstock}}(x_{i,lt};\alpha_i);K_i,O_i)$, with geometric adstock (Eq. 3) and a Hill saturation (Eq. 4); the formal definitions are in [[Chen Lim 2026 - MMM Specification and Constrained Estimation]].

### RoAS on a log-sales model

Because the model is on the log scale, RoAS comes from counterfactual predictions. With $\hat\eta^{(i)}_{lt}$ the fitted linear predictor with all channels active and $\hat\eta^{(-i)}_{lt}$ the predictor with channel $i$ set to zero (other covariates at observed values), the noise-free predictions are $\hat y^{(i)}_{lt}=\exp(\hat\eta^{(i)}_{lt})$ and $\hat y^{(-i)}_{lt}=\exp(\hat\eta^{(-i)}_{lt})$. Under homoskedastic Gaussian log errors the conditional mean multiplies both by the same factor $\exp(\sigma^2/2)$, so the factor is dropped.

> [!definition] Definition: Channel RoAS over an evaluation window (Chen Lim 2026, Eq. 5)
> $$
> \widehat{\mathrm{RoAS}}_i=\frac{\sum_{l=1}^{L}\sum_{t=1}^{T}\big(\hat y^{(i)}_{lt}-\hat y^{(-i)}_{lt}\big)\,p_{lt}}{\sum_{l=1}^{L}\sum_{t=1}^{T}x_{i,lt}}
> $$
> The sums run over an evaluation window $\mathcal W$. The counterfactual spend path equals the factual one except that channel $i$ is zero inside $\mathcal W$; spend before $\mathcal W$ is kept, so the adstock entering $\mathcal W$ is factual, and returns after the window are not counted. In the simulations $\mathcal W$ is the 52 test weeks; in the application it is the test weeks of each experiment.

^def-chen-lim-window-roas

The paper stresses that this is an **average** incremental return over the observed spend path, not the return to an additional dollar; marginal RoAS or finite-difference returns around the current budget bear more directly on reallocation (compare [[ROAS, mROAS, and Optimal Media Mix]]).

### Candidates and scoring

Training weeks 1-156 ($N_{\text{train}}=$ 1,248 observations) and test weeks 157-208 ($N_{\text{test}}=416$). Four candidates are fitted, all with geometric adstock, differing only in the saturation curve: Hill or Weibull, each concave (C) or sigmoidal (S). The data come from Hill C, so Hill C is correctly specified. Each is scored on sales prediction (out-of-sample $R^2$, MAPE, RMSE) and on RoAS recovery (MAE and MAPE against the known RoAS).

The dataset is one replication (Monte Carlo seed 12014) from the S2 study of [[Chen Lim 2026 - Replicated Simulation Findings]]. Among the 160 S2 datasets with adstock-included candidates, the highest-$R^2$ candidate is not the RoAS-best in 32; these were ranked by the ratio of their RoAS-MAEs and the one with the (lower) median ratio is shown.

### Table 1: test weeks 157-208

| Metric | Hill C | Hill S | Weibull C | Weibull S |
|---|---|---|---|---|
| Out-of-sample $R^2$ | 0.995 | 0.994 | **0.995** | 0.991 |
| MAPE (%) | 1.71 | 1.97 | **1.70** | 2.29 |
| RMSE | 20.2 | 22.5 | **20.2** | 26.9 |
| RoAS-MAE | **0.419** | 1.029 | 0.614 | 1.515 |
| RoAS-MAPE (%) | **12.2** | 30.5 | 18.4 | 47.9 |

Channel RoAS (known value in parentheses):

| Channel | Hill C | Hill S | Weibull C | Weibull S |
|---|---|---|---|---|
| 1 (4.42) | 4.40 | 2.89 | 4.16 | 2.60 |
| 2 (4.48) | 5.18 | 3.19 | 5.35 | 2.74 |
| 3 (4.33) | 4.54 | 4.38 | 4.76 | 2.85 |
| 4 (3.24) | 2.41 | 2.01 | 2.66 | 3.37 |
| 5 (3.19) | 3.78 | 4.47 | 4.31 | 1.69 |
| 6 (1.97) | 2.14 | 1.18 | 1.53 | 4.38 |

At full precision Weibull C has the highest $R^2$, 0.99480, against 0.99477 for Hill C: the difference is in the fifth decimal. MAPE is 1.70% against 1.71% and RMSE 20.2 against 20.2. Yet Weibull C's RoAS-MAPE is 18.4% against 12.2%. Even the correct model errs (RoAS-MAPE of 12.2%), as expected when adstock, saturation, coefficients, location effects and controls are estimated together; what matters is the comparison, and there the fit points the wrong way.

### Table A.2: generating media parameters

| Parameter | Ch 1 | Ch 2 | Ch 3 | Ch 4 | Ch 5 | Ch 6 |
|---|---|---|---|---|---|---|
| Mean media coefficient $\bar b_i$ | 1.448 | 1.225 | 1.018 | 0.792 | 0.570 | 0.295 |
| Adstock decay $\alpha_i$ | 0.513 | 0.509 | 0.745 | 0.787 | 0.732 | 0.642 |
| Scale $K_i$ | 8,000 | 7,200 | 6,400 | 5,600 | 4,800 | 4,000 |
| Shape $O_i$ | 0.523 | 0.528 | 0.561 | 0.450 | 0.526 | 0.448 |
| Known RoAS (test weeks) | 4.420 | 4.484 | 4.328 | 3.239 | 3.191 | 1.973 |

Figure A.1 shows Weibull C and Hill C practically indistinguishable on all three sales metrics.

## Examples

> [!example] Example: Where the 1.47 comes from
> RoAS-MAE averages absolute channel errors. For Weibull C: $|4.16-4.42|+|5.35-4.48|+|4.76-4.33|+|2.66-3.24|+|4.31-3.19|+|1.53-1.97| = 0.26+0.87+0.43+0.58+1.12+0.44=3.70$, so MAE $\approx 3.70/6\approx0.62$ (the paper's 0.614 uses unrounded values). For Hill C the errors are $0.02,0.70,0.21,0.83,0.59,0.17$, sum $2.52$, MAE $\approx0.42$. The ratio is about $1.47$. Channel 5 alone (Weibull C overstates by about a third) accounts for much of the gap, and nothing in the sales fit signals it.

## Connections

- The same "equal fit, different answer" pattern appears in [[Chan Perry 2017 - Five Plausible MMMs (Model Selection and Model Uncertainty)]], where five plausible MMMs give different ROAS.
- [[MMM Model Selection and Application]] picks among adstock and shape forms by BIC; this example shows why a fit criterion can choose the wrong one when candidates fit equally well.
- The general warning against letting predictive criteria arbitrate causal decompositions is [[Unidentified Parameters - Keeping the Answer on the Question]].

## See Also

- [[Chen Lim 2026 - RoAS-Focused Evaluation Framework]] — the selection rule this example motivates.
- [[Chen Lim 2026 - Replicated Simulation Findings]] — how often this happens across 320 datasets per condition.
