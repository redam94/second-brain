---
title: "Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/theorem
  - doc/paper
source: "[[raw/2402.00335 Liu et al 2024 - Regression-Based Proximal Causal Inference.md]]"
source_location: "Sec. 2.1-2.2, Figure 1, Eqs. (1)-(11), Result 1, pp. 2-5; Appendix A.2, Eqs. (24)-(28), and outline, Appendix pp. 2, 4"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Liu et al 2024 - Regression-Based Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]"
  - "[[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]"
used_by:
  - "[[Liu et al 2024 - Proximal Two-Stage Poisson Regression]]"
  - "[[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]]"
  - "[[Liu et al 2024 - Link Combinations, Inference and Software]]"
  - "[[Ringlein et al 2025 - PCI Estimators Compared]]"
aliases:
  - proximal control variable S
  - linear proximal regression identity
---

# Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression

> [!summary]
> Every regression-based proximal estimator in this paper has the same shape. A first-stage regression of the outcome-inducing proxy $W$ on the treatment $A$ and the treatment-inducing proxy $Z$ produces a **proximal control variable** $S$, a quantity that, under the paper's models, is a linear function of $E[U\mid A,Z]$, the conditional mean of the unmeasured confounder. Putting $S$ next to $A$ in a second-stage regression for $Y$ then adjusts for $U$, and the coefficient on $A$ is the causal effect. For continuous $Y$ and $W$ with linear models this is the proximal two-stage least squares of Tchetgen Tchetgen et al.; Result 1 states the identity that makes it work. The construction needs $W$ to be relevant for $U$ and fails if $A$ affects $W$ directly.

## Overview

The paper reviews the linear case first because the GLM versions follow its logic: take conditional expectations of the structural models given $(A,Z)$, show that the outcome and the proxy depend on $(A,Z)$ only through $A$ and a common linear index in $E[U\mid A,Z]$, and use the fitted proxy model to stand in for that index.

## Main Content

### Set-up and proxy conditions

Observed are i.i.d. copies of $(Y,A,X,Z,W)$; $U$ is unobserved. $Y$ is the outcome, $A$ the treatment (binary, polytomous or continuous), $X$ measured confounders, $Z$ treatment confounding proxies, $W$ outcome confounding proxies. Figure 1 shows three DAGs: (1) $U$ causes $Z$, $W$, $A$ and $Y$, and $A\to Y$; (2) adds direct arrows $Z\to A$ and $W\to Y$; (3) adds measured confounders $X$.

> [!definition] Definition: proxy conditions for regression-based PCI (Liu et al 2024, Eqs. 1-3)
> $U$ includes all unmeasured common causes of $A$ and $Y$ given $X$:
> $$
> Y_a\perp\!\!\!\perp A\mid X,U. \qquad (1)
> $$
> $Z$ and $W$ are valid treatment and outcome confounding proxies if
> $$
> Z\perp\!\!\!\perp Y\mid A,X,U, \qquad (2)
> $$
> $$
> W\perp\!\!\!\perp(A,Z)\mid X,U. \qquad (3)
> $$
> $Z$ and $A$ may be causally associated, and so may $W$ and $Y$. A proxy conditionally independent of both $A$ and $Y$ given $(X,U)$ can be used as either type.

^def-liu-proxy-conditions

These are the conditions of [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]]; the paper calls $Z$ a negative control exposure (NCE) and $W$ a negative control outcome (NCO) in the broader sense. The exposition suppresses $X$ (DAG 2); the approach extends to DAG 3 by adding $X$ to both stages, and all results hold in DAG 1 as a submodel.

### Linear structural models and Result 1

For continuous $(Y,W)$, suppose

$$
E[Y\mid A,Z,U]=\beta_0+\beta_aA+\beta_uU, \qquad (4)
$$

$$
E[W\mid A,Z,U]=\alpha_0+\alpha_uU. \qquad (5)
$$

$Z$ is absent from (4) and $(A,Z)$ from (5), as the proxy conditions require, and (4) has no $A$-by-$U$ interaction. The target is $\beta_a=E[Y^{a=1}-Y^{a=0}\mid U]$, the effect on the additive scale. Taking expectations given $(A,Z)$ gives $E[Y\mid A,Z]=\beta_0+\beta_aA+\beta_uE[U\mid A,Z]$ (6) and $E[W\mid A,Z]=\alpha_0+\alpha_uE[U\mid A,Z]$ (7).

> [!theorem] Theorem: linear proximal regression identity (Liu et al 2024, Result 1)
> Under (4) and (5), provided $\alpha_u\ne0$,
> $$
> E[Y\mid A,Z]=\beta_0^*+\beta_a^*A+\beta_u^*E[W\mid A,Z], \qquad (8)
> $$
> with $\beta_0^*=\beta_0-\beta_u\alpha_0/\alpha_u$, $\beta_a^*=\beta_a$ and $\beta_u^*=\beta_u/\alpha_u$. The condition $\alpha_u\ne0$ says $W$ is relevant for $U$.

^thm-liu-result-1

> [!definition] Definition: proximal control variable (Liu et al 2024, Appendix p. 2 and A.2)
> The proximal control variable is $S=g(E[W\mid A,Z])$, or $S=g(E[W\mid A,Z,Y=y_0])$ for a fixed reference value $y_0$ when the outcome is binary or polytomous, where $g$ is the link function of the first-stage model. In each case the paper's structural models make $S$ a linear transformation of $E[U\mid A,Z]$ (or of the analogous conditional mean of $U$); in the linear case $S=E[W\mid A,Z]=\alpha_0+\alpha_uE[U\mid A,Z]$.

^def-liu-proximal-control-variable

### The two-stage procedure

Since $E[W\mid A,Z]$ is unknown, it is estimated, for example by $E[W\mid A,Z]=\alpha_0^*+\alpha_a^*A+\alpha_z^*Z$ (9), though more flexible models are allowed:

1. Specify a linear regression for $E[W\mid A,Z]$, say $W\sim A+Z$.
2. Fit the first-stage regression $W\sim A+Z$.
3. Compute $\hat E[W\mid A,Z]=\hat\alpha_0^*+\hat\alpha_a^*A+\hat\alpha_z^*Z$.
4. Fit the second-stage regression $Y\sim A+\hat E[W\mid A,Z]$; the coefficient on $A$ is $\hat\beta_a$.

As Tchetgen Tchetgen et al. established, $\hat\beta_a$ is consistent and asymptotically normal under these assumptions provided $W$ and $Z$ are $U$-relevant so that $\alpha_z^*\ne0$. The procedure mirrors IV two-stage least squares, so off-the-shelf software such as R's `ivreg` runs it. Models (4) and (5) do not depend on the direct arrows $Z\to A$ and $W\to Y$, so the same procedure applies in DAG 1. Measured confounders enter both stages, e.g. $E[W\mid A,Z,X]=\alpha_0^*+\alpha_a^*A+\alpha_z^*Z+\alpha_{az}^*AZ+\alpha_x^*X$ and $E[Y\mid A,Z,X]=\beta_0^*+\beta_a^*A+\beta_u^*E[W\mid A,Z,X]+\beta_x^*X$ with $\beta_a^*=\beta_a$ (Appendix A.1).

### When the exclusion condition fails

If (3) fails because $A$ has a direct effect on $W$, the first stage becomes $E[W\mid A,Z]=\alpha_0+\alpha_aA+\alpha_uE[U\mid A,Z]$ (10). If, for example, $E[U\mid A,Z]$ is linear in $A$ and $Z$, then $E[W\mid A,Z]=(\alpha_0+\alpha_u\gamma_0)+(\alpha_a+\alpha_u\gamma_a)A+\alpha_u\gamma_zZ$ (11), and the second-stage regression cannot distinguish $\beta_a^*$ from $\beta_a$ and $\beta_a-\beta_u\alpha_a/\alpha_u$. (The PDF writes the linear model for $E[U\mid A,Z]$ with "$\gamma_uU$" in place of a $Z$ term; (11) shows the intended $\gamma_zZ$.) Identification would then need additional assumptions.

## Examples

> [!example] Why the fitted proxy removes the bias (illustrative, not from the paper)
> Let $\beta_a=2$, $\beta_u=3$, $\alpha_0=0$, $\alpha_u=1.5$, so $W=1.5U+$ noise. Then $\beta_u^*=3/1.5=2$ and Result 1 says $E[Y\mid A,Z]=\beta_0+2A+2E[W\mid A,Z]$. If treated units have higher $U$ on average, say $E[U\mid A=1,Z=z]-E[U\mid A=0,Z=z]=0.4$, a regression of $Y$ on $A$ and $Z$ would be off by $3\times0.4=1.2$ on $A$, by (6). In the two-stage regression the fitted $E[W\mid A,Z]$ differs by $1.5\times0.4=0.6$ between the groups, which with coefficient 2 absorbs exactly the 1.2, leaving 2 on $A$. Regressing on the observed $W$ instead of its fitted value would not work, because $W$'s own noise attenuates its coefficient, the errors-in-variables problem that the first stage removes.

## Connections

- The proxy conditions and linear structural model in the founding paper: [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]].
- Proximal two-stage least squares and its IV-software recipe: [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]], [[Instrumental Variables]].
- The GLM extensions built on the same proximal control variable: [[Liu et al 2024 - Proximal Two-Stage Poisson Regression]], [[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]].
- All link combinations, covariates and inference: [[Liu et al 2024 - Link Combinations, Inference and Software]].

## See Also

- [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] — the paper on one page.
- [[Shi et al 2021 - Supplemental Proxies and GMM for SC Weights]] — the same linear proximal logic with donor and left-out control units.
