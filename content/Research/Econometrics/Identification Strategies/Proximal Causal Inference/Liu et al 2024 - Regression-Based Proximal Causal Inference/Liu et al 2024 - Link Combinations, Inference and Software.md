---
title: "Liu et al 2024 - Link Combinations, Inference and Software"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/method
  - doc/paper
source: "[[raw/2402.00335 Liu et al 2024 - Regression-Based Proximal Causal Inference.md]]"
source_location: "Appendix outline and Table 2 notation, Appendix p. 2; A.1 with Figure 2, Appendix p. 3; A.9, Eqs. (100)-(102) and the M-estimation result, Appendix pp. 36, 38; A.10, Appendix p. 43; Sec. 2.3 p. 6"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Liu et al 2024 - Regression-Based Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]]"
  - "[[Liu et al 2024 - Proximal Two-Stage Poisson Regression]]"
  - "[[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]]"
used_by:
  - "[[Liu et al 2024 - Simulation and RHC Application]]"
aliases:
  - pci2s
  - proximal GLM link combinations
---

# Liu et al 2024 - Link Combinations, Inference and Software

> [!summary]
> Appendix A.1 collects the two-stage recipe for every pairing of outcome type (continuous, count, binary, polytomous) with proxy type, in a single table. Two rules generate the whole table: **if $Y$ is binary or polytomous, $Y$ enters the first stage** and the control variable is the first-stage fit at a fixed level of $Y$; **if $W$ uses a logit link, $W$ enters the second stage**. Measured covariates go in both stages. Inference treats both stages as one stacked M-estimator with a sandwich variance (closed-form Jacobian for these GLMs) or uses the nonparametric bootstrap. The R package `pci2s` implements the linear, count and binary cases; SAS code is given for the binary case.

## Overview

The main text works through matched link pairs (identity-identity, log-log, logit-logit). Practitioners often have mixed types, for example a continuous outcome with a binary proxy such as paternal smoking (the epidemiological example the appendix cites). This note is the lookup table and the variance machinery.

## Main Content

### Notation used in the appendix (Table 2)

No superscript marks a true parameter; a tilde marks a constant shifted by terms involving moment generating functions; an asterisk marks a linearly transformed parameter ($a\beta+b$ with $a\ne0$); a hat marks an estimate. $M(\cdot)$ is a moment generating function, and the paper writes $Y\propto_L X$ when $Y=aX+b$ with $a\ne0$. Model formulas use R `lm` syntax.

### The table of procedures (Appendix A.1, Figure 2)

Rows are the proxy type, columns the outcome type. Each cell gives the first-stage model, the proximal control variable $S$, and the second-stage model. "Logistic $I(Y=t)$" denotes a polytomous logistic regression.

| $W$ \ $Y$ | Continuous | Count | Binary | Polytomous |
|---|---|---|---|---|
| **Continuous** | Linear $W\sim A+Z$; $S=E[W\mid A,Z]$; Linear $Y\sim A+S$ | Linear $W\sim A+Z$; $S=E[W\mid A,Z]$; Poisson $Y\sim A+S$ | Linear $W\sim A+Z+Y$; $S=E[W\mid A,Z,Y=1]$; Logistic $Y\sim A+S$ | Linear $W\sim A+Z+Y$; $S=E[W\mid A,Z,Y=0]$; Logistic $I(Y=t)\sim A+S$ |
| **Count** | Poisson $W\sim A+Z$; $S=\log E[W\mid A,Z]$; Linear $Y\sim A+S$ | Poisson $W\sim A+Z$; $S=\log E[W\mid A,Z]$; Poisson $Y\sim A+S$ | Poisson $W\sim A+Z+Y$; $S=\log E[W\mid A,Z,Y=1]$; Logistic $Y\sim A+S$ | Poisson $W\sim A+Z+Y$; $S=\log E[W\mid A,Z,Y=0]$; Logistic $I(Y=t)\sim A+S$ |
| **Binary** | Logistic $W\sim A+Z$; $S=\operatorname{logit}P(W=1\mid A,Z)$; Linear $Y\sim A+S+W$ | Logistic $W\sim A+Z$; same $S$; Poisson $Y\sim A+S+W$ | Logistic $W\sim A+Z+Y$; $S=\operatorname{logit}P(W=1\mid A,Z,Y=1)$; Logistic $Y\sim A+S+W$ | Logistic $W\sim A+Z+Y$; $S=\operatorname{logit}P(W=1\mid A,Z,Y=0)$; Logistic $I(Y=t)\sim A+S+W$ |
| **Polytomous** | Logistic $I(W=k)\sim A+Z$; $S_k=\operatorname{logit}P(W=k\mid A,Z)$; Linear $Y\sim A+S+W$ | same first stage; Poisson $Y\sim A+S+W$ | Logistic $I(W=k)\sim A+Z+Y$; $S_k=\operatorname{logit}P(W=k\mid A,Z,Y=0)$; Logistic $Y\sim A+S+W$ | same first stage at $Y=0$; Logistic $I(Y=t)\sim A+S+W$ |

The appendix states that each procedure is consistent whether or not the direct arrows $Z\to A$ and $W\to Y$ are present. Derivations for mixed pairs are in A.5-A.7 (not read for this note; the table and the outline are the source here). Where the logit link is used, versions with interactions of $(Y,W)$ with $(A,Z,X)$ are in A.4.2, A.6.2, A.6.4, A.7.2 and A.7.4 (not read).

> [!definition] Definition: rules for building a regression-based proximal estimator (Liu et al 2024, Appendix A.1)
> 1. Fit a GLM of $W$ on $(A,Z,X)$ with the link suited to $W$; if $Y$ is binary or polytomous, include $Y$ as a regressor.
> 2. Form the proximal control variable $S$ as the fitted linear predictor; if $Y$ was included, evaluate it at the fixed reference level of $Y$ given in the table.
> 3. Fit a GLM of $Y$ on $(A,S,X)$ with the link suited to $Y$; if $W$ has a logit link, include $W$ as a regressor.
> 4. The coefficient on $A$ estimates the causal effect on the scale of the second-stage link.

^def-liu-two-stage-rules

### Covariates

Measured confounders enter both stages, with the first stage allowed to include treatment-proxy interactions:

$$
E[W\mid A,Z,X]=\alpha_0^*+\alpha_a^*A+\alpha_z^*Z+\alpha_{az}^*AZ+\alpha_x^*X,
$$

$$
E[Y\mid A,Z,X]=\beta_0^*+\beta_a^*A+\beta_u^*E[W\mid A,Z,X]+\beta_x^*X,\qquad \beta_a^*=\beta_a.
$$

### Inference as a stacked M-estimator (Appendix A.9)

Data are $O_i=(Y_i,A_i,W_i,Z_i^\top,X_i^\top)$ with $A$ and $W$ univariate. For the identity and log links without interactions:

$$
g_1(E[W\mid A,Z,X])=\alpha_0^*+\alpha_a^*A+\alpha_z^{*\top}Z+\alpha_x^{*\top}X, \qquad (100)
$$

$$
S(\alpha^*)=\alpha_0^*+\alpha_a^*A+\alpha_z^{*\top}Z+\alpha_x^{*\top}X, \qquad (101)
$$

$$
g_2(E[Y\mid A,Z,X])=\beta_0^*+\beta_a^*A+\beta_u^*S(\alpha^*)+\beta_x^{*\top}X. \qquad (102)
$$

With canonical links the maximum-likelihood score equations are the estimating functions

$$
\Psi_1(O;\alpha^*)=(1,A,Z^\top,X^\top)^\top\{W-g_1^{-1}(S(\alpha^*))\},\qquad \Psi_2(O;\alpha^*,\beta^*)=(1,A,S(\alpha^*),X^\top)^\top\{Y-g_2^{-1}(\beta_0^*+\beta_a^*A+\beta_u^*S(\alpha^*)+\beta_x^{*\top}X)\},
$$

each with conditional mean zero at the truth.

> [!theorem] Theorem: asymptotic normality of the two-stage estimator (Liu et al 2024, Appendix A.9)
> Under standard M-estimation regularity conditions (the paper restates van der Vaart 2000, Theorem 5.21),
> $$
> \sqrt N\{(\hat\alpha^*,\hat\beta^*)-(\alpha^*,\beta^*)\}\to N(0,V),\qquad V=\mathbb A^{-1}\mathbb B\,\mathbb A^{-\top},
> $$
> with $\mathbb A=E[\partial\Psi/\partial(\alpha^*,\beta^*)^\top]$ and $\mathbb B=E[\Psi\Psi^\top]$ for the stacked $\Psi=(\Psi_1^\top,\Psi_2^\top)^\top$. Since $\beta_a^*=\beta_a$, $\sqrt N(\hat\beta_a-\beta_a)\to N(0,\sigma_a^2)$ with $\sigma_a^2$ the corresponding diagonal entry of $V$, and a Wald interval is $\hat\beta_a\pm z_{1-\alpha/2}\hat\sigma_a/\sqrt N$.

^thm-liu-two-stage-asymptotics

The Jacobian $\mathbb A$ is block lower-triangular, because $\Psi_1$ does not depend on $\beta^*$, and has a closed form for the GLMs covered; the plug-in $V_n$ is consistent. Where no closed form exists (the paper points to cases with interactions), the R package `geex` computes the sandwich numerically. Naive second-stage standard errors that treat $S$ as known are not valid, because they ignore first-stage estimation error; the stacked sandwich accounts for it. The nonparametric bootstrap, resampling units and refitting both stages, is the convenient alternative the paper uses in its simulation.

### Software

- **R package `pci2s`**, installed from GitHub, with functions `p2sls.lm` (continuous $Y$ and $W$), `p2sls.loglin` (count) and `p2sls.logitreg` (binary). Arguments include `Y`, `A`, `Z`, `W` and a first-stage design such as `Xw = cbind(1, A, Z)`; results include `$summary_first_stage` and `$summary_second_stage` with the analytic standard errors. The paper notes that overdispersed counts can be handled with sandwich variance or a Negative Binomial fit in the package.
- **SAS** for the binary case: `proc logistic` for $W$ on $A$, $Z$, $Y$; a data step that builds $S$ as the intercept plus the $A$ and $Z$ terms plus the $Y$ coefficient (that is, the fit at $Y=1$); and `proc logistic` for $Y$ on $A$, $S$, $W$.
- **Linear case** with `ivreg` or any 2SLS routine, as in [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]].

## Examples

> [!example] Choosing a cell (illustrative, not from the paper)
> An analyst measures weekly orders per region ($Y$, count) after a TV flight ($A$). The available outcome proxy is whether the region's brand-search index rose above its median that week ($W$, binary), and $Z$ is the prior quarter's TV weight. The table's cell is row Binary, column Count: fit a logistic regression $W\sim A+Z+X$, take $S=\operatorname{logit}\hat P(W=1\mid A,Z,X)$, and fit a Poisson regression $Y\sim A+S+W+X$. The coefficient on $A$ is a log rate ratio. Standard errors come from the stacked sandwich or from resampling regions and refitting both stages. Here the proxy condition $W\perp\!\!\!\perp A\mid U,X$ is doubtful, because TV usually lifts brand search, which is the exclusion failure described in [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]].

## Connections

- The matched-link derivations behind the diagonal cells: [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]], [[Liu et al 2024 - Proximal Two-Stage Poisson Regression]], [[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]].
- The bootstrap results in the binary simulation: [[Liu et al 2024 - Simulation and RHC Application]].
- GLM links and score equations: [[Generalized Linear Models]].

## See Also

- [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] — the paper on one page.
- [[Shi et al 2021 - Post-Treatment Gap as a Time Series and GMM Inference]] — another stacked-estimating-equation treatment of a two-step proximal estimator.
