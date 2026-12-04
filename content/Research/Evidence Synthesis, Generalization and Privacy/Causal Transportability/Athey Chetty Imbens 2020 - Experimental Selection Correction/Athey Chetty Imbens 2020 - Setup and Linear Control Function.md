---
title: "Athey Chetty Imbens 2020 - Setup and Linear Control Function"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/method
  - doc/paper
source: "[[raw/2006.09676 Athey Chetty Imbens 2020 - Experimental Selection Correction.md]]"
source_location: "Sec. 1 (three-step recipe), pp. 3-5; Sec. 2.1-2.2, Eqs. (2.1)-(2.4), pp. 8-11"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Athey Chetty Imbens 2020 - Experimental Selection Correction"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]]"
used_by:
  - "[[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]]"
  - "[[Athey Chetty Imbens 2020 - Estimators and Inference]]"
aliases:
  - ESC linear control function
  - experimental selection correction three steps
---

# Athey Chetty Imbens 2020 - Setup and Linear Control Function

> [!summary]
> Two samples share a treatment $W_i$, a secondary outcome $Y_i^{\mathrm{S}}$ and covariates $X_i$; only the observational sample also has the primary outcome $Y_i^{\mathrm{P}}$, and only the experimental sample has randomized $W_i$. In a linear model with constant effects, the experiment gives $\hat\tau^{\mathrm{S}}$ and $\hat\gamma^{\mathrm{S}}$; each observational unit's residual $\hat\alpha_i^{\mathrm{S}}=Y_i^{\mathrm{S}}-W_i\hat\tau^{\mathrm{S}}-X_i^\top\hat\gamma^{\mathrm{S}}$ measures its selection; and OLS of $Y_i^{\mathrm{P}}$ on $W_i$, $X_i$ and $\hat\alpha_i^{\mathrm{S}}$ in the observational sample is consistent for $\tau^{\mathrm{P}}$ when the primary-outcome confounding is a multiple of the secondary-outcome confounding plus noise unrelated to treatment.

## Overview

Section 2 introduces the key assumption and the control-function estimator in linear models, which "simplifies exposition and captures the key ideas that apply in more general models." The Introduction gives the same recipe as three regression steps.

## Main Content

### Setup (Sec. 2.1, pp. 8-9)

- Potential outcomes (Rubin 1974): primary $Y_i^{\mathrm{P}}(0),Y_i^{\mathrm{P}}(1)$, often long-term (in the application a binary indicator for high-school graduation); secondary $Y_i^{\mathrm{S}}(0),Y_i^{\mathrm{S}}(1)$ (end-of-third-grade test score). Both may be vectors, e.g. test scores in several grades.
- Binary treatment $W_i\in\{0,1\}$ (small third-grade class $=1$). Realized outcomes $Y_i^{\mathrm{P}}=Y_i^{\mathrm{P}}(W_i)$, $Y_i^{\mathrm{S}}=Y_i^{\mathrm{S}}(W_i)$; pretreatment variables $X_i$ not affected by treatment.
- Estimand (2.1): $\tau^{\mathrm{P}}\equiv\mathbb{E}[Y_i^{\mathrm{P}}(1)-Y_i^{\mathrm{P}}(0)]$; $\tau^{\mathrm{S}}$ is "not of intrinsic interest."
- **Observational sample**: a random sample from the population of interest, observing $(W_i,Y_i^{\mathrm{S}},Y_i^{\mathrm{P}},X_i)$.
- **Experimental sample**: "a possibly selective sample from the same population, with random assignment of treatment $W_i$", observing $(W_i,Y_i^{\mathrm{S}},X_i)$ but not $Y_i^{\mathrm{P}}$.
- Sample indicator $G_i\in\{\mathrm{E},\mathrm{O}\}$; the pooled data are a random sample of size $N$ from an artificial super-population with $(W_i,G_i,Y_i^{\mathrm{S}},Y_i^{\mathrm{P}}\mathbf{1}_{G_i=\mathrm{O}},X_i)$ observed.

### The linear model (Sec. 2.2, pp. 9-10)

Secondary outcome, in both samples:

$$
Y_i^{\mathrm{S}}(0)=X_i^\top\gamma^{\mathrm{S}}+\alpha_i^{\mathrm{S}},\qquad Y_i^{\mathrm{S}}(1)=Y_i^{\mathrm{S}}(0)+\tau^{\mathrm{S}}.
$$

Randomization gives $W_i\perp\alpha_i^{\mathrm{S}}\mid X_i,G_i=\mathrm{E}$, but in the observational sample $W_i\not\perp\alpha_i^{\mathrm{S}}\mid X_i,G_i=\mathrm{O}$. The primary outcome has its own coefficients,

$$
Y_i^{\mathrm{P}}(0)=X_i^\top\gamma^{\mathrm{P}}+\alpha_i^{\mathrm{P}},\qquad Y_i^{\mathrm{P}}(1)=Y_i^{\mathrm{P}}(0)+\tau^{\mathrm{P}},
$$

and $W_i$ is again endogenous: $W_i\not\perp\alpha_i^{\mathrm{P}}\mid X_i,G_i=\mathrm{O}$.

> [!definition] Definition: Latent unconfoundedness, linear form (Athey Chetty Imbens 2020, Eq. 2.2)
> $$
> \alpha_i^{\mathrm{P}}=\delta\,\alpha_i^{\mathrm{S}}+\varepsilon_i^{\mathrm{P}},\qquad W_i\perp\varepsilon_i^{\mathrm{P}}\;\big|\;X_i,\alpha_i^{\mathrm{S}},G_i=\mathrm{O}.
> $$
> The part of the primary-outcome residual not explained by the secondary-outcome residual, $\varepsilon_i^{\mathrm{P}}\equiv\alpha_i^{\mathrm{P}}-\mathbb{E}[\alpha_i^{\mathrm{P}}\mid\alpha_i^{\mathrm{S}}]$, is orthogonal to treatment. "The key substantive restriction captured by this condition is that the unobserved confounders that affect the secondary outcome are the same as those that affect the primary outcome."

^def-aci-latent-unconfoundedness-linear

> [!theorem] Theorem: Linear control-function regression (Athey Chetty Imbens 2020, Eqs. 2.3-2.4)
> Estimate $\hat\tau^{\mathrm{S}},\hat\gamma^{\mathrm{S}}$ by OLS in the experimental sample, form for observational units
> $$
> \hat\alpha_i^{\mathrm{S}}=Y_i^{\mathrm{S}}-W_i\hat\tau^{\mathrm{S}}-X_i^\top\hat\gamma^{\mathrm{S}},
> $$
> and regress in the observational sample
> $$
> Y_i^{\mathrm{P}}=W_i\tau+X_i^\top\gamma+\delta\,\alpha_i^{\mathrm{S}}+\varepsilon_i^{\mathrm{P}},\qquad W_i\perp\varepsilon_i^{\mathrm{P}}\;\big|\;X_i,\alpha_i^{\mathrm{S}},G_i=\mathrm{O}.
> $$
> Because the error is orthogonal to treatment in this specification, OLS gives a consistent estimator of $\tau^{\mathrm{P}}$ under the paper's assumptions.

^thm-aci-linear-control-function

If treatment were random in the observational sample (and the linear model correct), the residuals $\alpha_i^{\mathrm{S}}$ would be uncorrelated with $W_i$ there; when it is not, their association with treatment is what corrects the primary-outcome regression.

### The three steps as stated in the Introduction (pp. 4-5)

1. Estimate the effect of class size on test scores, $\tau^{\mathrm{S}}$, by linear regression in the experimental sample (Table 1, Column 1).
2. For every observational student, compute the residual $\alpha_i^{\mathrm{S}}=Y_i^{\mathrm{S}}-\tau^{\mathrm{S}}W_i$, using $\tau^{\mathrm{S}}$ from the experiment.
3. Regress graduation on class size in the observational data, controlling for $\alpha_i^{\mathrm{S}}$.

Footnote 2: any quasi-experimental design that gives an unbiased $\tau^{\mathrm{S}}$ can replace the randomized experiment. Intuitively, $\alpha_i^{\mathrm{S}}$ "functions as a selection correction", similar to Heckman (1979) selection models and control-function methods (Heckman and Robb 1985; Imbens and Newey 2009; Wooldridge 2015).

## Examples

> [!example] Example: What Table 1 implies about $\delta$ in the linear model
> In the linear model, observational OLS of $Y^{\mathrm{S}}$ on $W$ is off by $b^{\mathrm{S}}$, the selection in $\alpha^{\mathrm{S}}$, and OLS of $Y^{\mathrm{P}}$ on $W$ is off by $\delta\,b^{\mathrm{S}}$ (the $\varepsilon^{\mathrm{P}}$ part is orthogonal to $W$). Table 1 gives $b^{\mathrm{S}}=-0.12-0.19=-0.31$ SD and a primary-outcome shift from $-1.76$ to $0.69$, i.e. $\delta\,b^{\mathrm{S}}=-1.76-0.69=-2.45$ pp. So the correction behaves as if $\delta\approx2.45/0.31\approx7.9$ percentage points of graduation per SD of the selection residual. This is a back-of-envelope reading of reported numbers, not a quantity the paper reports, and it ignores differences in fixed effects across the columns.

## Connections

- The selection-correction lineage: [[Instrumental Variables]] (control functions in IV are compared in [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]]).
- Potential-outcomes notation: [[Potential Outcomes Framework]].
- A related two-sample bias structure where both samples observe the outcome: [[Rosenman 2020 - Setup Assumptions and Bias Structure]].

## See Also

- [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]] — the nonparametric version.
- [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]]
