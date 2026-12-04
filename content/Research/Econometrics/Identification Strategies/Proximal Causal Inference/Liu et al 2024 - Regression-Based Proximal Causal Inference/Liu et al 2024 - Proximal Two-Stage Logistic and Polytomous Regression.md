---
title: "Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/theorem
  - doc/paper
source: "[[raw/2402.00335 Liu et al 2024 - Regression-Based Proximal Causal Inference.md]]"
source_location: "Secs. 2.4-2.5, Eqs. (16)-(23), Results 3-4, pp. 6-7; Appendix A.4 and A.4.1, Assumption 3, Eqs. (34)-(44), Appendix pp. 8-10"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Liu et al 2024 - Regression-Based Proximal Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]]"
  - "[[Liu et al 2024 - Proximal Two-Stage Poisson Regression]]"
  - "[[Generalized Linear Models]]"
used_by:
  - "[[Liu et al 2024 - Link Combinations, Inference and Software]]"
  - "[[Liu et al 2024 - Simulation and RHC Application]]"
aliases:
  - proximal logistic regression
  - proximal two-stage logistic regression
---

# Liu et al 2024 - Proximal Two-Stage Logistic and Polytomous Regression

> [!summary]
> Binary outcomes are the case linear P2SLS cannot handle, and the logit link is not collapsible: averaging a logistic model over $U$ does not give a logistic model in $E[U\mid A,Z]$. The paper works instead with the joint law of $(Y,W)$ given $(A,Z,U)$ in an odds-ratio parametrization. Conditioning each variable on a **reference level of the other** makes its logit linear in a conditional mean of $U$. The recipe that results: fit a logistic regression $W\sim A+Z+Y$, evaluate its fitted logit at $Y=1$ to get the proximal control variable, and fit $Y\sim A+S+W$ by logistic regression. The coefficient on $A$ is the causal log odds ratio conditional on $(U,W)$. The same construction with generalized logits handles polytomous $Y$ and $W$.

## Overview

Two features distinguish the logit case from [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]] and [[Liu et al 2024 - Proximal Two-Stage Poisson Regression]]: $Y$ enters the first stage and $W$ enters the second, and the location-shift assumption on $U$ is imposed only in the baseline stratum $Y=0,W=0$.

## Main Content

### Why the logit case is different

For identity and log links, taking expectations over $U\mid A,Z$ does not entangle $U$ with $(A,Z)$ (collapsibility). For the logit link, $\operatorname{logit}\Pr(Y=1\mid A,Z)\ne E[\operatorname{logit}\Pr(Y=1\mid A,Z,U)\mid A,Z]$, so the structural models and the assumption on $U$ must be chosen to be compatible (Appendix A.4, citing Greenland on collapsibility). The paper uses the odds-ratio factorisation of a joint density (Chen 2007):

$$
f(A,B\mid C)=\frac{f(A\mid B=0,C)\,f(B\mid A=0,C)\,\mathrm{OR}(A,B\mid C)}{\iint f(a\mid B=0,C)\,f(b\mid A=0,C)\,\mathrm{OR}(a,b\mid C)\,da\,db}, \qquad (34)
$$

where $\mathrm{OR}(a,b\mid C)$ is the odds ratio of $(a,b)$ against the reference $(0,0)$.

### Binary $Y$ and $W$

> [!definition] Definition: logistic proximal models (Liu et al 2024, Eqs. 16-18; Appendix Assumption 3)
> $$
> \operatorname{logit}\Pr(Y=1\mid A,Z,W,U)=\beta_0+\beta_aA+\beta_uU+\beta_wW, \qquad (16)
> $$
> $$
> \operatorname{logit}\Pr(W=1\mid A,Z,Y,U)=\alpha_0+\alpha_uU+\alpha_yY, \qquad (17)
> $$
> $$
> U\mid A,Z,Y=0,W=0\sim E[U\mid A,Z,Y=0,W=0]+\varepsilon,\quad E[\varepsilon]=0,\quad\varepsilon\perp\!\!\!\perp(A,Z)\mid Y=0,W=0. \qquad (18)
> $$
> The distribution of $\varepsilon$ given $Y=0,W=0$ is otherwise unrestricted (its MGF is assumed to exist). Models (16) and (17) imply $\beta_w=\alpha_y$, since both are the log odds ratio between $Y$ and $W$ given $(A,Z,U)$.

^def-liu-logistic-proximal-models

The models are compatible with DAG (2) of Figure 1, which allows $W\to Y$; the $\beta_wW$ and $\alpha_yY$ terms carry that association. The symmetry $\beta_w=\alpha_y$ is not needed with identity or log links. The causal parameter is $\beta_a$, the causal log odds ratio conditional on $(U,W)$. Models (16)-(17) exclude interactions of $(Y,W)$ with $U$; Appendix A.4.2 relaxes this (not read).

> [!theorem] Theorem: proximal logistic regression identity (Liu et al 2024, Result 3)
> Under (16)-(18), provided $\alpha_u\ne0$,
> $$
> \operatorname{logit}\Pr(Y=1\mid A,Z,W)=\beta_0^*+\beta_a^*A+\beta_u^*\operatorname{logit}\Pr(W=1\mid A,Z,Y=1)+\tilde\beta_wW, \qquad (19)
> $$
> with $\beta_a^*=\beta_a$, $\beta_u^*=\beta_u/\alpha_u$ and $\beta_0^*=\tilde\beta_0-\beta_u(\tilde\alpha_0+\tilde\alpha_y)/\alpha_u$; the shifted constants are given in Appendix A.4.1.

^thm-liu-result-3

**Proof idea (Appendix A.4.1, read in part).** Write $m(A,Z)=E[U\mid A,Z,Y=0,W=0]$. The models give $\mathrm{OR}(U,Y\mid A,Z,W)=e^{\beta_uUY}$, $\mathrm{OR}(U,W\mid A,Z,Y)=e^{\alpha_uUW}$ and $\mathrm{OR}(Y,W\mid A,Z,U)=e^{\beta_wYW}$. Applying (34) with the baseline-stratum location shift gives

$$
f(W\mid A,Z,Y=0)\propto\exp\{W(\tilde\alpha_0+\alpha_u m(A,Z))\},\qquad f(Y\mid A,Z,W=0)\propto\exp\{Y(\tilde\beta_0+\beta_aA+\beta_um(A,Z))\},
$$

with $\tilde\alpha_0=\alpha_0+\log M_\varepsilon(\alpha_u)$. A Bayes step, $f(U\mid A,Z,Y=1,W=0)=\exp\{\beta_0-\tilde\beta_0+\beta_u(U-m(A,Z))\}f(U\mid A,Z,Y=0,W=0)$ (44), then shows

$$
\operatorname{logit}\Pr(W=1\mid A,Z,Y=1)=\tilde\alpha_0+\tilde\alpha_y+\alpha_u m(A,Z),\qquad \tilde\alpha_y=\alpha_y+\log\frac{M_\varepsilon(\alpha_u+\beta_u)}{M_\varepsilon(\alpha_u)M_\varepsilon(\beta_u)},
$$

so $S=\operatorname{logit}\Pr(W=1\mid A,Z,Y=1)$ is a linear transformation of $m(A,Z)$, and substitution gives (19). The remaining steps of the proof are on appendix pages not read.

**Procedure.**

1. Specify a logistic model for $\Pr(W=1\mid A,Z,Y)$, say $W\sim A+Z+Y$.
2. Fit the first-stage logistic regression $W\sim A+Z+Y$.
3. Compute $\operatorname{logit}\hat\Pr(W=1\mid A,Z,Y=1)=\hat\alpha_0^*+\hat\alpha_a^*A+\hat\alpha_z^*Z+\hat\alpha_y^*$, the fitted logit with $Y$ set to 1 for every unit.
4. Fit the second-stage logistic regression $Y\sim A+\operatorname{logit}\hat\Pr(W=1\mid A,Z,Y=1)+W$; the coefficient on $A$ is $\hat\beta_a$.

If $W$ is known not to cause $Y$ (DAG 1), no modification is needed. The paper's SAS code builds the control variable the same way, adding the $Y$ coefficient to the fitted linear predictor.

### Polytomous $Y$ and $W$

Let $W$ have categories $0,\dots,K$ and $Y$ categories $0,\dots,T$, with 0 the reference and generalized logits $\operatorname{logit}\Pr(W=k)=\log\{\Pr(W=k)/\Pr(W=0)\}$; $U$ is scalar.

$$
\operatorname{logit}\Pr(Y=t\mid A,Z,W,U)=\beta_{0t}+\beta_{at}A+\beta_{ut}U+\sum_k\beta_{wtk}I(W=k), \qquad (20)
$$

$$
\operatorname{logit}\Pr(W=k\mid A,Z,Y,U)=\alpha_{0k}+\alpha_{uk}U+\sum_t\alpha_{ykt}I(Y=t), \qquad (21)
$$

with the baseline-stratum location shift (22) as in (18). Then $\beta_{wtk}=\alpha_{ykt}$.

> [!theorem] Theorem: proximal polytomous regression identity (Liu et al 2024, Result 4)
> Under (20)-(22),
> $$
> \operatorname{logit}\Pr(Y=t\mid A,Z,W)=\beta_{0t}^*+\beta_{at}^*A+\beta_{ut}^*\sum_k\operatorname{logit}\Pr(W=k\mid A,Z,Y=0)+\sum_k\tilde\beta_{wtk}I(W=k), \qquad (23)
> $$
> with $\beta_{at}^*=\beta_{at}$.

^thm-liu-result-4

The procedure fits a polytomous logistic regression $W\sim A+Z+Y$, computes $\sum_k\operatorname{logit}\hat\Pr(W=k\mid A,Z,Y=0)=\sum_k(\hat\alpha_{0k}^*+\hat\alpha_{ak}^*A+\hat\alpha_{zk}^*Z)$, and fits a polytomous logistic regression $Y\sim A+\text{(that sum)}+W$; the coefficient on $A$ for category $t$ is $\hat\beta_{at}$. With multidimensional $U$, the paper states, the result generalizes under rank conditions for high-dimensional $(Z,W)$ (Appendix A.4.3, not read).

**Reference level.** Result 3 evaluates the first-stage fit at $Y=1$; Result 4 and the polytomous rows of the Appendix A.1 table evaluate it at $Y=0$. The note reproduces both as printed. For the binary case the A.1 table and the SAS code agree on $Y=1$; the RHC application, which has binary $Y$ and polytomous $W$, uses $Y=0$.

## Examples

> [!example] Conversion with an unmeasured purchase intent (illustrative, not from the paper)
> $Y$: the user converts within 7 days; $A$: the user saw a retargeting ad; $U$: unmeasured purchase intent, which also raises ad exposure through targeting. Take $W$: the user opened an unrelated newsletter that week (driven by engagement, not by the ad), and $Z$: number of product-page visits in the week before the campaign started, which reflects intent but does not cause conversion given intent. Fit `glm(W ~ A + Z + Y, binomial)`, set $Y=1$ for everyone and take the fitted logit as $S$, then fit `glm(Y ~ A + S + W, binomial)`. The coefficient on $A$ is the log odds ratio of the ad conditional on intent and $W$. The proxy conditions are strong here: $Z$ must not affect conversion except through intent, and $W$ must not be affected by the ad or by prior page visits except through intent.

## Connections

- The linear and Poisson cases, which are collapsible: [[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]], [[Liu et al 2024 - Proximal Two-Stage Poisson Regression]].
- Every link combination, covariates and variance: [[Liu et al 2024 - Link Combinations, Inference and Software]].
- The simulation of this estimator and the RHC re-analysis with polytomous $W$: [[Liu et al 2024 - Simulation and RHC Application]].
- Logistic and multinomial models as GLMs: [[Generalized Linear Models]].

## See Also

- [[Liu et al 2024 - Regression-Based Proximal Causal Inference - Overview]] — the paper on one page.
- [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]] — the linear estimator this note generalises to binary outcomes.
