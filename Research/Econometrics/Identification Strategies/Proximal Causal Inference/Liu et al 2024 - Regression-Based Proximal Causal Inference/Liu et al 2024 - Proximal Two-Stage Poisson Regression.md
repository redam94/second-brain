---
title: "Liu et al 2024 - Proximal Two-Stage Poisson Regression"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/theorem
  - doc/paper
source: "[[raw/2402.00335 Liu et al 2024 - Regression-Based Proximal Causal Inference.md]]"
source_location: "Sec. 2.3, Eqs. (12)-(15), Result 2, pp. 5-6; Appendix A.3, Assumption 2, Eqs. (29)-(33), Appendix pp. 6-7"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Liu et al 2024 - Regression-Based Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]]"
  - "[[Generalized Linear Models]]"
used_by:
  - "[[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]]"
  - "[[Liu et al 2024 - Link Combinations, Inference and Software]]"
aliases:
  - proximal Poisson regression
  - proximal two-stage Poisson
---

# Liu et al 2024 - Proximal Two-Stage Poisson Regression

> [!summary]
> For count outcomes and count proxies, replace both linear stages by Poisson regressions with log links. Fit $W\sim A+Z$ by Poisson regression, take the fitted **log** mean $\log\hat E[W\mid A,Z]$ as the proximal control variable, and fit a second Poisson regression $Y\sim A+\log\hat E[W\mid A,Z]$. The coefficient on $A$ is the log rate ratio of treatment conditional on $U$. The step that makes this work is an assumption on the unmeasured confounder: $U$ given $(A,Z)$ is its conditional mean plus an error independent of $(A,Z)$ (a location shift), so the moment generating function of that error only shifts the intercepts.

## Overview

Section 2.3 is the first extension beyond the linear case. Because the log link is collapsible, averaging $\exp(\alpha_uU)$ over $U\mid A,Z$ factorises under the location-shift assumption, and the logic of [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]] goes through on the log scale.

## Main Content

### Structural models

> [!definition] Definition: log-linear proximal models (Liu et al 2024, Eqs. 12-14; Appendix Assumption 2)
> $$
> \log E[Y\mid A,Z,U]=\beta_0+\beta_aA+\beta_uU, \qquad (12)
> $$
> $$
> \log E[W\mid A,Z,U]=\alpha_0+\alpha_uU, \qquad (13)
> $$
> $$
> U\mid A,Z\sim E[U\mid A,Z]+\varepsilon,\quad E[\varepsilon]=0,\quad \varepsilon\perp\!\!\!\perp(A,Z). \qquad (14)
> $$
> The marginal distribution of $\varepsilon$ is otherwise unrestricted; the appendix adds that its moment generating function $M_\varepsilon(\cdot)$ exists for every real argument.

^def-liu-log-linear-proximal-models

The target is the multiplicative effect conditional on $U$:

$$
\log\frac{E[Y^{a=1}\mid U]}{E[Y^{a=0}\mid U]}=\beta_a.
$$

### Result 2 and its proof

> [!theorem] Theorem: proximal Poisson regression identity (Liu et al 2024, Result 2)
> Under (12)-(14), provided $\alpha_u\ne0$,
> $$
> \log E[Y\mid A,Z]=\beta_0^*+\beta_a^*A+\beta_u^*\log E[W\mid A,Z], \qquad (15)
> $$
> with $\beta_a^*=\beta_a$, $\beta_u^*=\beta_u/\alpha_u$ and $\beta_0^*=\tilde\beta_0-\beta_u\tilde\alpha_0/\alpha_u$, where $\tilde\alpha_0=\alpha_0+\log M_\varepsilon(\alpha_u)$ and $\tilde\beta_0=\beta_0+\log M_\varepsilon(\beta_u)$.

^thm-liu-result-2

The proof (Appendix A.3) is one line per stage. By (13) and (14),

$$
E[W\mid A,Z]=e^{\alpha_0}E\big[e^{\alpha_u(E[U\mid A,Z]+\varepsilon)}\mid A,Z\big]=\exp\{\alpha_0+\alpha_uE[U\mid A,Z]\}\,M_\varepsilon(\alpha_u),
$$

so $\log E[W\mid A,Z]=\tilde\alpha_0+\alpha_uE[U\mid A,Z]$ (32). The same calculation for $Y$ gives $\log E[Y\mid A,Z]=\tilde\beta_0+\beta_aA+\beta_uE[U\mid A,Z]$ (33). Solving (32) for $E[U\mid A,Z]$ and substituting into (33) gives (15). The proximal control variable $S=\log E[W\mid A,Z]$ is therefore a linear transformation of $E[U\mid A,Z]$. Independence of $\varepsilon$ from $(A,Z)$ is what lets $E[e^{\alpha_u\varepsilon}\mid A,Z]$ be a constant; without it the shift would depend on $(A,Z)$ and contaminate the coefficient on $A$.

### The procedure

1. Specify a log-linear model for $E[W\mid A,Z]$, say $W\sim A+Z$.
2. Fit the first-stage Poisson regression $W\sim A+Z$.
3. Compute $\log\hat E[W\mid A,Z]$, the fitted linear predictor.
4. Fit the second-stage Poisson regression $Y\sim A+\log\hat E[W\mid A,Z]$; the coefficient on $A$ is $\hat\beta_a$.

The paper calls this **proximal two-stage Poisson regression**. With overdispersion, the variance can be estimated by a sandwich (robust) estimator or by fitting a Negative Binomial model in either stage; both options are in the authors' R package `pci2s`. Only the conditional mean models matter for the point estimate, so a Poisson fit is a quasi-likelihood estimator here and the outcomes need not be Poisson. See [[Generalized Linear Models]] for the log link and canonical-link score equations.

### Mixed types

If only one of $Y$ and $W$ is a count, the matching first or second stage switches link and the rest is unchanged: $W$ continuous and $Y$ count gives a linear first stage and a Poisson second stage with $S=E[W\mid A,Z]$; $W$ count and $Y$ continuous gives a Poisson first stage and a linear second stage with $S=\log E[W\mid A,Z]$ (Appendix A.1, Figure 2; derivations in A.5, which were not read for this note). The full table is in [[Liu et al 2024 - Link Combinations, Inference and Software]].

## Examples

> [!example] Store visits and an unmeasured local demand shock (illustrative, not from the paper)
> Let $Y$ be weekly store visits after a local radio campaign $A$, and $U$ an unmeasured local demand level that also drove which areas got the campaign. A proxy $W$ is the count of visits to a competitor category the campaign cannot affect, and $Z$ is the prior-year campaign intensity, which reflects local demand but does not affect this year's visits given current demand. With true $\beta_a=\log 1.10$ (a 10% lift) and $\beta_u=0.6$, $\alpha_u=0.4$, the second-stage coefficient on $\log\hat E[W\mid A,Z]$ estimates $0.6/0.4=1.5$, and the coefficient on $A$ estimates $\log 1.10\approx0.095$. If $E[U\mid A,Z]=\gamma_0+\gamma_aA+\gamma_zZ$, a Poisson regression of $Y$ on $A$ and $Z$ without the control variable would estimate $\log1.10+0.6\gamma_a$ on $A$, by (33). The location-shift assumption says the spread of local demand around its predicted level is the same in campaign and non-campaign areas.

## Connections

- The linear template and the definition of the proximal control variable: [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]].
- Logit links, where collapsibility fails and the argument needs odds ratios: [[Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression]].
- Counts in proximal synthetic control through a multiplicative bridge: [[Shi et al 2021 - Nonparametric Confounding Bridge for SC]].

## See Also

- [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] — the paper on one page.
- [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]] — the general bridge function, of which these regression identities are parametric cases.
