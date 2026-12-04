---
title: "Athey Chetty Imbens 2020 - Estimators and Inference"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/method
  - doc/paper
source: "[[raw/2006.09676 Athey Chetty Imbens 2020 - Experimental Selection Correction.md]]"
source_location: "Sec. 4, pp. 16-17; Sec. 5.2 fn. 10 (bootstrap), p. 20; Appendix B, pp. 29-30; Appendix C (Stata code), p. 31"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Athey Chetty Imbens 2020 - Experimental Selection Correction"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]]"
  - "[[Athey Chetty Imbens 2020 - Setup and Linear Control Function]]"
used_by:
  - "[[Athey Chetty Imbens 2020 - Class Size and Graduation Application]]"
aliases:
  - ESC control-function estimator
  - ESC estimators and bootstrap
---

# Athey Chetty Imbens 2020 - Estimators and Inference

> [!summary]
> Because the model is just-identified, control-function, imputation, weighting and influence-function estimators of $\tau$ are first-order equivalent. The paper's main estimator is the control function: estimate the conditional CDF of the secondary outcome given treatment and covariates in the experiment, evaluate it at each observational unit's own values to get a control variable $\hat\eta_i$ (its rank), then apply any standard unconfoundedness estimator in the observational sample with $X_i$ and $\hat\eta_i$ as adjustment variables. Inference uses the bootstrap, re-estimating both stages; conventional second-stage standard errors are invalid.

## Overview

Section 4 lists four approaches and focuses on the one specific to this setting; Appendix B describes the other three, which "resemble" their counterparts under ordinary unconfoundedness; Appendix C gives three lines of Stata. "Because the model is just-identified, all four of these methods are first-order equivalent, although they will have different finite sample properties" (citing Newey 1994; Chen and Santos 2018).

## Main Content

### Control-function estimator (Sec. 4)

> [!definition] Definition: ESC control variable (Athey Chetty Imbens 2020, Sec. 4, Steps 1-2)
> In the experimental sample estimate
> $$
> F_{Y^{\mathrm{S}}\mid W,X}(y^{\mathrm{S}}\mid w,x)\equiv\mathrm{pr}\big(Y_i^{\mathrm{S}}\le y^{\mathrm{S}}\,\big|\,W_i=w,X_i=x,G_i=\mathrm{E}\big),
> $$
> and for every observational unit set
> $$
> \hat\eta_i=\hat F_{Y^{\mathrm{S}}\mid W,X}\big(Y_i^{\mathrm{S}}\,\big|\,W_i,X_i\big).
> $$
> With a vector of secondary outcomes this becomes a vector of conditional CDFs, "demonstrating that multiple secondary outcomes can weaken the identifying assumptions."

^def-aci-control-variable

**Step 3.** Estimate the covariate-adjusted treated-control difference in the observational sample, using $X_i$ and $\hat\eta_i$ as the adjustment set, with any conventional unconfoundedness method: matching, regression, inverse propensity weighting, augmented IPW or other doubly robust methods. (The printed display of the Step 3 target conditions only on $W$, $X$ and $G=\mathrm{O}$; from the text it should also condition on $\eta$.) The regression/imputation version uses

$$
\gamma(w,h,x)\equiv\mathbb{E}\big[Y_i^{\mathrm{P}}\,\big|\,W_i=w,\eta_i=h,X_i=x,G_i=\mathrm{O}\big]
$$

and averages $\hat\gamma(1,\hat\eta_i,X_i)-\hat\gamma(0,\hat\eta_i,X_i)$ over observational units. The printed formula for $\hat\tau^{\mathrm{cf}}$ has $\hat\gamma(1,\cdot)$ in both the treated and the control sum, with normalizations $1/N_1^{\mathrm{O}}$ and $1/N_0^{\mathrm{O}}$ ($N_w^g=\sum_i\mathbf{1}_{W_i=w,G_i=g}$); this looks like a typesetting slip and is not reproduced here.

Under standard conditions (Newey 1994; Chen and Santos 2018) the estimator is semiparametrically efficient, asymptotically linear and normal; the efficiency bound can be used for variance estimation, or the regular bootstrap.

In the linear model of Section 2, $\hat\eta_i$ is replaced by the residual $\hat\alpha_i^{\mathrm{S}}$ and Step 3 is one OLS regression, which is what the application uses.

### Bootstrap (fn. 10) and code (App. C)

- Standard errors of all ESC estimates: resample student-level observations with replacement $B=1{,}000$ times, re-estimate the first-stage $\tau^{\mathrm{S}}$ and the second-stage ESC OLS in each replication, report the empirical standard deviation.
- Stata, on a stacked dataset with indicators `exp` and `obs`:
  - Step 1: `reg score treatment if exp==1`
  - Step 2: `predict score_pred` then `gen selection = score - score_pred if obs==1`
  - Step 3: `reg graduation treatment selection if obs==1`
  - Comment in the code: "conventional standard errors are invalid; bootstrap is needed".
- For comparison, the surrogate estimator: `reg graduation score if obs==1`, `predict graduation_pred`, then `reg graduation_pred treatment if exp==1`.
- An R version is in the Opportunity Insights replication repository (fn. 13).

### Alternative estimators (App. B)

| Estimator | Steps | Notes |
|---|---|---|
| Imputation | (1) fit $\kappa(w,x,y^{\mathrm{S}})\equiv\mathbb{E}[Y^{\mathrm{P}}\mid W=w,X=x,Y^{\mathrm{S}}=y^{\mathrm{S}},G=\mathrm{O}]$ in the observational sample; (2) impute $\hat Y_i^{\mathrm{P}}=\hat\kappa(W_i,X_i,Y_i^{\mathrm{S}})$ for experimental units; (3) apply standard program-evaluation methods to the experiment with imputed outcomes | with completely random assignment, the treated-minus-control mean of imputed outcomes in the experiment; not efficient when covariates matter |
| Weighting | estimate $f_{W,Y^{\mathrm{S}}\mid X,G}$ in each sample; weight observational units by $\lambda_i=f(W_i,Y_i^{\mathrm{S}}\mid X_i,\mathrm{E})/f(W_i,Y_i^{\mathrm{S}}\mid X_i,\mathrm{O})$; take the weighted treated-control difference of $Y^{\mathrm{P}}$ | unweighted differences are inconsistent; for efficiency also adjust for pre-treatment differences via $e(x,g)\equiv\mathrm{pr}(W=1\mid X=x,G=g)$; the printed normalizations appear garbled |
| Influence function | estimate the efficient influence function and average it (Chernozhukov et al. 2022 in general; Chen and Ritzwoller 2023 for this setting) | robust to misspecification of some nonparametric components; the influence function has an observational part (weighted residuals of $Y^{\mathrm{P}}$ around $\kappa$ plus the $\bar\kappa(1,x)-\bar\kappa(0,x)-\tau$ term) and an experimental part (weighted residuals of an experimental regression); the printed nuisance definitions have notational inconsistencies, so only the structure is recorded |

The imputation estimator is the mirror image of the identification formula in [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]]: $\kappa(1,\cdot)$ is the function $h$ there, and averaging it over experimental treated units gives $k$.

## Examples

> [!example] Example: The linear ESC as three regressions with made-up numbers
> Suppose Step 1 in the experiment gives $\hat\tau^{\mathrm{S}}=0.19$. An observational student in a small class ($W=1$) with score $Y^{\mathrm{S}}=-0.30$ gets $\hat\alpha^{\mathrm{S}}=-0.30-0.19=-0.49$; one in a regular class with $Y^{\mathrm{S}}=-0.30$ gets $\hat\alpha^{\mathrm{S}}=-0.30$. The same observed score signals a weaker unobserved type for the treated student, because the treatment should have raised it by 0.19. Step 3 then compares graduation across class sizes holding $\hat\alpha^{\mathrm{S}}$ fixed. Numbers other than 0.19 are invented for illustration.

## Connections

- The identification result these estimators implement: [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]].
- Doubly robust estimators in transportability: [[Degtiar 2023 - Doubly Robust and Combined Methods]].

## See Also

- [[Athey Chetty Imbens 2020 - Class Size and Graduation Application]] — the estimator applied.
- [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]]
