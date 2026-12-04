---
title: "Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/definition
  - doc/paper
source: "[[raw/2009.10982 Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning.md]]"
source_location: "Sec. 1, pp. 2-4; Sec. 2, Eqs. (3)-(6), Figure 1, pp. 4-6; Sec. 3, Figure 2, Eqs. (7)-(11), Remarks 1-3, pp. 6-8; Appendix Table A.1, p. 25"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]]"
  - "[[Potential Outcomes Framework]]"
  - "[[Conditional Independence Assumption]]"
used_by:
  - "[[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]"
  - "[[Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments]]"
  - "[[Shi et al 2021 - Interactive Fixed Effects and SC Identification]]"
  - "[[Liu et al 2024 - Proximal Control Variable and Linear Two-Stage Regression]]"
  - "[[Ringlein et al 2025 - Base PCI Assumptions and Proxy Roles]]"
  - "[[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]]"
  - "[[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]]"
aliases:
  - treatment-inducing confounding proxy
  - outcome-inducing confounding proxy
  - proximal control variable
  - proxy buckets
---

# Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions

> [!summary]
> Proximal causal learning sorts measured covariates $L=(X,Z,W)$ into common causes $X$ (type a), **treatment-inducing confounding proxies** $Z$ (type b) and **outcome-inducing confounding proxies** $W$ (type c), and replaces "no unmeasured confounding given $L$" with two conditional independences given the unmeasured confounder $U$: $Y\perp\!\!\!\perp Z\mid A,U,X$ and $W\perp\!\!\!\perp(A,Z)\mid U,X$. In earlier work these proxies were called negative control exposures and negative control outcomes. A linear structural model shows the payoff: regressing $Y$ on $A$, $X$ and a fitted value of $W$ given $(A,Z,X)$ recovers the causal slope, while adjusting for $W$ or $(W,Z)$ directly does not.

## Overview

The paper's starting point is that the "no unmeasured confounding" assumption is untestable and "must be taken on faith". Its proposal is to trade it for a different untestable assumption: that the analyst can correctly classify proxies. The authors view this classification as easier to reason about on subject-matter grounds.

## Main Content

### Standard identification (Sec. 2)

Observe i.i.d. $(A,L,Y)$ with treatment $A$, outcome $Y$ and covariates $L$. $Y_a$ is the potential outcome under $A=a$. The target is $\beta(a)=E(Y_a)$ and contrasts of it, e.g. $\beta(1)-\beta(0)$ or the risk ratio $\Pr(Y_1=1)/\Pr(Y_0=1)$.

- Consistency (3): $Y=Y_A$.
- Exchangeability, or no unmeasured confounding (NUC) (4): $Y_a\perp\!\!\!\perp A\mid L$.
- Positivity (5): $f(A=a\mid L)>0$.

Under (3)-(5) the **g-formula** (6) gives $\beta(a)=\sum_l E(Y\mid a,l)f(l)$ (Robins). Figure 1 of the paper shows several data generating mechanisms compatible with (4): $L$ a common cause (Fig. 1a); $L$ containing all causes of $A$ that share an unmeasured cause $U$ with $Y$ (type b, Fig. 1b); $L$ containing all causes of $Y$ that share an unmeasured cause with $A$ (type c, Fig. 1c); and all three together (Fig. 1d). In Fig. 1d exchangeability needs the unmeasured $U_1$ (behind $Z$) and $U_2$ (behind $W$) to be independent given $A,X,Z,W$. If they are linked through some $U_3$ (Fig. 1e), the back-door path $A-U_2-U_3-U_1-Y$ is open and (4) fails. Proximal learning keeps identification in that case, provided the buckets are correct.

### The three proxy buckets

> [!definition] Definition: proxy types in proximal causal learning (Tchetgen Tchetgen et al 2020, Sec. 1 and Sec. 3)
> Partition the measured covariates as $L=(X,Z,W)$, with $U$ an unmeasured common cause of treatment $A$ and outcome $Y$:
> - **Type a, $X$:** common causes of $A$ and $Y$.
> - **Type b, treatment-inducing confounding proxies $Z$:** potential causes of the treatment that are related to the outcome only through the unmeasured common cause $U$ for which they are proxies.
> - **Type c, outcome-inducing confounding proxies $W$:** potential causes of the outcome that are related to the treatment only through $U$.
>
> Formally, $Z$ and $W$ qualify when they satisfy
> $$
> Y\perp\!\!\!\perp Z\mid A,U,X \qquad (10)
> $$
> $$
> W\perp\!\!\!\perp (A,Z)\mid U,X \qquad (11)
> $$
> $Z$ need not cause $A$ and $W$ need not cause $Y$, as long as both are $U$-relevant (associated with $U$). A proxy that causes neither may be put in bucket b or c at the analyst's discretion.

^def-proximal-proxy-types

The canonical DAG (Figure 2) has $U$ and $X$ pointing into $Z$, $A$, $W$ and $Y$, with optional edges $Z\to A$ and $W\to Y$ and no edge between $Z$ and $(Y,W)$ or between $W$ and $(A,Z)$ except through $U,X$.

### Primitive assumptions

The DAG in Figure 2 implies, for joint interventions on $(A,Z)$,

$$
(Y_{az},W_{az})\perp\!\!\!\perp(A,Z)\mid U,X \qquad (7)
$$

$$
Y_{az}=Y_a \qquad (8)
$$

$$
W_{az}=W \qquad (9)
$$

(7) says adjusting for $(X,U)$ would suffice to identify the joint effect of $(A,Z)$ on $(Y,W)$, which holds when $U$ is rich enough to include all common causes; $U$ is never required to be observed. (8) says $Z$ has no direct effect on $Y$ once $A$ is set; (9) says neither $A$ nor $Z$ affects $W$. (8) holds when $Z$ is correctly classified as type b, (9) when $W$ is correctly classified as type c. Together they imply (10)-(11). The authors prefer (10)-(11) as the primitive conditions because they do not require imagining an intervention on $Z$.

### Remarks 1-3: the negative control connection

- **Remark 1.** Variables satisfying (10)-(11) were previously called **negative control exposure** and **negative control outcome** variables, which an investigator would collect in addition to the main study. The proxy terminology stresses that covariates already measured, though not enough for exchangeability, can often be partitioned into such proxies, so no extra data collection is required (though appropriately chosen extra negative controls can enrich buckets b and c).
- **Remark 2.** Other DAGs are compatible with (10)-(11); the Appendix's Table A.1 catalogues them. A valid instrumental variable for $A$ can go in bucket a if it is also a valid instrument for $W$. Even an **invalid** instrument, one that fails IV independence, can serve as a type b proxy if (10)-(11) hold.
- **Remark 3.** Like (4), conditions (10)-(11) are untestable, since they are independence statements given the unobserved $U$. When $W$ and $Z$ are contemporaneous pre-treatment covariates, the exclusion $W_{za}=W$ holds automatically, because the treatment cannot affect the past. Post-outcome variables can sometimes go in $Z$, and pre-treatment measurements of the outcome can go in $W$ as negative control outcomes, provided no unblocked path links $(Y,W)$ and $Z$ given $U,X,A$. The example cited is air pollution and hospitalization time series (Miao and Tchetgen Tchetgen): air pollution measured after hospitalization as $Z$, hospitalization measured before the pollution as $W$.

### Table A.1: which graphs give valid proxies

For $Z$ relative to $A$ and $U$:

| $Z$-$U$ relation | $Z\to A$ (pre-treatment) | $A\to Z$ (post-treatment) | $Z\perp\!\!\!\perp A$ |
|---|---|---|---|
| no arrow between $U$ and $Z$ | instrumental variable (valid) | violates (13) | violates (13) |
| $U\to Z$ | invalid IV (valid proxy) | post-treatment proxy of $U$ | surrogate of $U$ |
| $Z\to U$ | may violate (11) if there is $W\to U$ | same | same |

For $W$ relative to $Y$ and $U$: with no arrow between $U$ and $W$, completeness (16) fails; $Y(a)\to W$ violates (11); $U\to W$ is valid when $W\to Y(a)$ or $Y(a)\perp\!\!\!\perp W\mid(U,X)$; $W\to U$ may violate (11) if there is $Z\to U$. Conditions (13) and (16) are the completeness conditions in [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]].

### The motivating linear model (Sec. 1)

> [!definition] Definition: proximal control variable (Tchetgen Tchetgen et al 2020, Eqs. 1-2)
> Suppose
> $$
> E(Y\mid A,Z,X,U)=\beta_0+\beta_aA+\beta_uU+\beta_x'X,\qquad E(W\mid A,Z,X,U)=\eta_0+\eta_uU+\eta_x'X,
> $$
> with $\eta_u\neq0$, so that the first equation does not involve $Z$ and the second involves neither $A$ nor $Z$. The causal parameter is $\beta_a=E(Y_{a+1}-Y_a\mid U,X)$. Taking expectations given $(A,Z,X)$ and eliminating $E(U\mid A,Z,X)$,
> $$
> E(Y\mid A,Z,X)=\beta_0^*+\beta_aA+\beta_u^*E(W\mid A,Z,X)+\beta_x^{*\prime}X,
> $$
> with $\beta_0^*=\beta_0-\beta_u\eta_0/\eta_u$, $\beta_u^*=\beta_u/\eta_u$ and $\beta_x^*=\beta_x-\beta_u\eta_x/\eta_u$. If $\widehat W$ estimates $E(W\mid A,Z,X)$ without bias and $E(U\mid A,Z,X)$ depends on $Z$, the least squares regression of $Y$ on $(A,X,\widehat W)$ gives a consistent $\hat\beta_a$. The authors call $\widehat W$ a **proximal control variable**.

^def-proximal-control-variable

Removing $\widehat W$, or replacing it with $W$ or $(W,Z)$, generally gives a biased $\hat\beta_a$, because exchangeability holds neither given $X$, nor $(X,W)$, nor $(X,W,Z)$. Linearity and no interactions are not necessary; the rest of the paper relaxes them.

### Clinical examples of the buckets (Sec. 1)

In observational studies of HIV antiretroviral therapy (ART), baseline CD4 count is used by physicians to decide on treatment but is only an error-prone snapshot of immune status: a type b proxy. Health-seeking behaviour and physician preferences, hard to measure, leave residual confounding even after adjusting for CD4. The Mini-Mental State Examination (a 30-point questionnaire; a score of 24 or less is a common cut-off for possible mild cognitive impairment) is an imperfect proxy of cognitive impairment, which may affect both willingness to start and adhere to ART and later disease progression: a type c proxy. Age, gender and years of education may be genuine common causes (type a).

## Examples

> [!example] Why the fitted proxy removes the bias (worked from the paper's linear model)
> Take $\beta_u=2$, $\eta_u=1$ and no $X$. Then $E(Y\mid A,Z)=\beta_0+\beta_aA+2E(U\mid A,Z)$ and $E(W\mid A,Z)=\eta_0+E(U\mid A,Z)$. Substituting $E(U\mid A,Z)=E(W\mid A,Z)-\eta_0$ gives $E(Y\mid A,Z)=(\beta_0-2\eta_0)+\beta_aA+2E(W\mid A,Z)$: the coefficient on $A$ is the causal $\beta_a$. The regression needs $E(W\mid A,Z)$ to vary with $Z$ separately from $A$; that is why $Z$ must be associated with $U$. Regressing on the raw $W=\eta_0+U+\text{noise}$ instead leaves the noise as measurement error in the confounder, so part of the confounding passes into the coefficient on $A$.

## Connections

- The completeness conditions and the general nonparametric identification result: [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]].
- Exchangeability and its role in standard adjustment: [[Conditional Independence Assumption]], [[Potential Outcomes Framework]], [[DAGs and Causal Identification]].
- Instrumental variables, which Remark 2 relates to type a and type b proxies: [[Instrumental Variables]].
- Marketing analogues of proxies of latent demand: [[Activity Bias in Advertising]], [[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]].

## See Also

- [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] — the paper on one page.
- [[Omitted Variables Bias]] — the bias that adjusting for a noisy proxy leaves behind.
