---
title: "Heusch 2026 - Differencing Equation and Identification"
tags:
  - source/ingested
  - topic/market-response
  - topic/model-validation
  - type/theorem
  - doc/paper
source: "[[raw/2608.21128 Heusch 2026 - Structural MMM Estimation from Geo-Experiments.md]]"
source_location: "Sec. III.A-C, Figs. 1-2, footnotes 3-5, pp. 2-4; Appendix A.A-A.D, pp. 10-11"
date_ingested: 2026-12-03
folder: "Market Response Models/Bayesian Media Mix Modeling/Heusch 2026 - Structural MMM Estimation from Geo-Experiments"
doc_type: paper
status: ingested
depends_on:
  - "[[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]]"
  - "[[Carryover (Adstock) Functional Forms]]"
  - "[[Shape (Saturation) Effects]]"
used_by:
  - "[[Heusch 2026 - Data Preparation and Bayesian Model]]"
  - "[[Heusch 2026 - Synthetic Geo-Test Results]]"
  - "[[Heusch 2026 - Calibration Methods and MMM Integration]]"
aliases:
  - geo-test differencing equation
  - Heusch parallel universes identification
---

# Heusch 2026 - Differencing Equation and Identification

> [!summary]
> In a geo-test of channel $A$, treatment and control outcomes share a common term $\mu_t$ (baseline, other channels, controls, unobserved factors) and differ only through channel $A$'s adstocked, saturated spend. Subtracting treatment from control removes $\mu_t$, so the outcome gap equals $\beta_A[\mathrm{sat}(x^{*,\text{control}}_{t,A};\lambda_A)-\mathrm{sat}(x^{*,\text{treatment}}_{t,A};\lambda_A)]$ plus noise uncorrelated with the spend gap by randomization. Unlike the observational MMM, this needs no conditional-independence assumption. The speed at which the gap opens and closes identifies the adstock decay, the gap's response to different spend levels identifies saturation, and its level identifies effectiveness.

## Overview

Section III sets out how a geo-test runs, the MMM transformations the paper uses, and the differencing equation; Appendix A gives the formal identification argument and relates it to difference-in-differences, instrumental variables and potential outcomes.

## Main Content

### Geo-experiments and the usual ROAS summary (Sec. III.A, pp. 2-3)

Geo-experiments split a market into units (DMAs or metro regions) and assign them at random; during the test, spend on the channel is changed in the treatment group, often to zero ("go-dark"). A test has three phases:

1. **Pre-test**: both groups run as normal (parallel trends).
2. **Test**: marketing differs between the groups.
3. **Cooldown**: marketing returns to normal and residual effects decay.

Fig. 1 shows a synthetic test: sales in both groups, PLA spend in both groups, and the control-minus-treatment sales difference against the true effect gap.

The usual summary is one number per test:

$$
\text{ROAS}=\frac{\sum_{t\in\text{test}}\left(y_t^{\text{ctrl}}-y_t^{\text{treat}}\right)}{\sum_{t\in\text{test}}\left(x_t^{\text{ctrl}}-x_t^{\text{treat}}\right)},
$$

which answers "What was the average return on this marketing spend?" but discards the dynamics.

### MMM transformations (Sec. III.B, p. 3)

> [!definition] Definition: Normalized geometric adstock (Heusch 2026, Sec. III.B)
> For weekly spend $x_t$, lookback window $L$ (e.g. 6 weeks) and decay $\alpha\in[0,1)$:
> $$
> x_t^{*}=\frac{\sum_{\ell=0}^{L-1}\alpha^{\ell}x_{t-\ell}}{\sum_{\ell=0}^{L-1}\alpha^{\ell}}.
> $$
> With $\alpha=0$ only the current week counts; with $\alpha=0.7$ spend from several weeks ago still contributes substantially. The denominator makes the weights sum to one, so (footnote 3) EUR 1,000 of spend produces EUR 1,000 of total adstock spread over the weeks.

^def-heusch-normalized-adstock

> [!definition] Definition: Logistic saturation and channel effect (Heusch 2026, Sec. III.B, footnote 4)
> Incremental sales from the channel are $\beta\,\mathrm{sat}(x_t^{*};\lambda)$ with
> $$
> \mathrm{sat}(x;\lambda)=\frac{1-e^{-\lambda x}}{1+e^{-\lambda x}},\qquad\lambda>0.
> $$
> A larger $\lambda$ means the channel saturates at lower spend; $\beta$ converts the saturated adstock into euros of incremental revenue.

^def-heusch-logistic-saturation

**What a geo-test reveals about each parameter.**

- **Adstock, from the test and cooldown phases.** When the treatment goes dark the gap widens gradually as its adstock drains, and in cooldown it narrows gradually as adstock rebuilds. The rate of these transitions identifies $\alpha$: transitions within a week or two mean low $\alpha$, slow ones mean high $\alpha$.
- **Saturation, from spending variation.** Tests at different spend levels trace the curve: if doubling spend doubles the gap, $\lambda$ is small; if the gap grows by less, returns are diminishing.
- **Effectiveness**, from the level of the outcome differences (Sec. VI.B, p. 8).

### The differencing equation (Sec. III.C, p. 4)

> [!theorem] Theorem: Geo-test differencing equation (Heusch 2026, Sec. III.C and App. A.C)
> For a geo-test of channel $A$, write
> $$
> y_t^{\text{control}}=\mu_t+\beta_A\,\mathrm{sat}\!\left(x_{t,A}^{*,\text{control}};\lambda_A\right)+\varepsilon_t^{\text{control}},\qquad y_t^{\text{treatment}}=\mu_t+\beta_A\,\mathrm{sat}\!\left(x_{t,A}^{*,\text{treatment}};\lambda_A\right)+\varepsilon_t^{\text{treatment}},
> $$
> where $\mu_t=\beta_0+\sum_{m\neq A}\beta_m\,\mathrm{sat}(x_{t,m}^{*};\lambda_m)+\sum_c\gamma_c z_{t,c}+\sum_u\delta_u w_{t,u}$ holds everything except channel $A$'s spend. If $\mu_t$ is the same in both groups, then
> $$
> y_t^{\text{control}}-y_t^{\text{treatment}}=\beta_A\left[\mathrm{sat}\!\left(x_{t,A}^{*,\text{control}};\lambda_A\right)-\mathrm{sat}\!\left(x_{t,A}^{*,\text{treatment}};\lambda_A\right)\right]+\nu_t,\qquad\nu_t=\varepsilon_t^{\text{control}}-\varepsilon_t^{\text{treatment}},
> $$
> with $\nu_t$ uncorrelated with the spend difference by randomization. The equation contains only the three unknowns $(\alpha_A,\lambda_A,\beta_A)$ and observed outcomes and spends.

^thm-heusch-differencing-equation

Why $\mu_t$ is the same in both groups (App. A.C): random assignment makes the groups statistically equivalent at baseline; non-tested channels have identical spending in both groups; observed controls (seasonality, pricing) take the same values; unobserved factors $w_{t,u}$ are balanced by randomization. So the intercept, the other channels, the controls and the unobserved confounders all cancel. In the paper's words: "We achieve causal identification through experimental design rather than by hoping our controls capture every relevant factor."

### Why the observational MMM is not identified (App. A.A-A.B, p. 10)

The full MMM is

$$
y_t=\beta_0+\sum_{m=1}^{M}\beta_m\,\mathrm{sat}(x_{t,m}^{*};\lambda_m)+\sum_{c=1}^{C}\gamma_c z_{t,c}+\sum_{u=1}^{U}\delta_u w_{t,u}+\varepsilon_t,
$$

with observed controls $z_{t,c}$ (seasonality indicators, pricing, economic conditions) and unobserved factors $w_{t,u}$ (competitor actions, macroeconomic sentiment), and three parameters $(\alpha_m,\lambda_m,\beta_m)$ per channel. A causal reading needs $\varepsilon_t\perp x_{t,m}\mid z_t$ for all $m$: the controls must capture every factor that drives both spend and outcomes. "In practice, this assumption is virtually impossible to satisfy", for four reasons the paper names:

- **Strategic timing**: a retailer raises TV spend before Black Friday because sales will be high, not because the ads cause them; without a control for anticipated holiday demand the model mixes seasonal and advertising effects.
- **Algorithmic optimization**: automated bidding (e.g. Google Smart Bidding) spends more when conversion rates are high, which may reflect demand, so $x_t$ and $\varepsilon_t$ correlate.
- **Budget responses**: a strong quarter raises next quarter's budget, linking past shocks to current spend.
- **Unobservable factors**: competitor actions, word-of-mouth momentum and macroeconomic sentiment.

"The consequence is bias: MMM estimates reflect some unknown mixture of true causal effects and spurious correlation from endogenous budget-setting."

The differencing estimator replaces this assumption by randomization: "No conditional independence required. We do not need to assume that controls capture all confounders. We do not need to model how budgets are set. Randomization handles all confounding—observed and unobserved—automatically."

### Relation to standard econometric approaches (App. A.D, p. 11)

| Lens | Similarity | Difference |
|---|---|---|
| Difference-in-differences | compares treatment and control over time | estimates structural parameters, not average treatment effects, and uses the whole series rather than pre/post |
| Instrumental variables | randomized assignment is an instrument for spending | estimates the structural form directly rather than by 2SLS |
| Potential outcomes | treatment and control are draws from the same potential-outcome distribution, differing only in realized treatment | the "parallel universes" framing is this Rubin-model reading |

## Examples

> [!example] Example: How fast the gap closes when $\alpha=0.2$
> Take $L=6$ and steady spend $x$ before a go-dark test. The normalizing sum is $\sum_{\ell=0}^{5}0.2^{\ell}=(1-0.2^{6})/0.8\approx1.2499$, so the weights are about $0.800, 0.160, 0.032, 0.0064, 0.0013, 0.0003$. In the first dark week the treatment's adstock falls to $1-0.800=0.200x$, in the second to about $0.040x$, in the third to about $0.008x$: 80% of the adstock gap appears in the first week. Cooldown mirrors this, consistent with the paper's remark that in Test 1 (Fig. 1) the gap closes almost immediately in cooldown.
> With $\alpha=0.7$ the sum is $(1-0.7^{6})/0.3\approx2.941$, the current-week weight is about $0.34$, and adstock is still about $0.66x$ after one dark week and $0.42x$ after two: a gradual transition. These different transition speeds are the information about $\alpha$ that an aggregate ROAS discards.

## Connections

- Adstock and saturation forms in the vault: [[Carryover (Adstock) Functional Forms]], [[Shape (Saturation) Effects]].
- Identification lenses the appendix invokes: [[Differences-in-Differences - Synthesis]], [[Instrumental Variables]], [[Potential Outcomes Framework]].
- The endogeneity gap in observed ad spend: [[Blake 2015 - OLS vs IV Spend Elasticities and the Endogeneity Gap]], [[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]].
- Geo-test design that this equation consumes: [[Geo-Experiment Methodology - Overview]], [[Time-Based Regression Estimator for Geo Experiments]].

## See Also

- [[Heusch 2026 - Data Preparation and Bayesian Model]] — how the equation is fitted.
- [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]]
