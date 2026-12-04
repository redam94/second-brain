---
title: "Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/theorem
  - doc/paper
source: "[[raw/2009.10982 Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning.md]]"
source_location: "Sec. 4, Eqs. (18)-(24), Figure 3, Result 1, pp. 10-12; Appendix, proof of Result 1, pp. 21-22"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning"
doc_type: paper
status: ingested
depends_on:
  - "[[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]]"
  - "[[Time-Varying Treatments and G-computation]]"
used_by:
  - "[[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]"
aliases:
  - longitudinal proximal g-formula
  - proximal Result 1
---

# Tchetgen Tchetgen 2020 - Proximal Identification with Time-Varying Treatments

> [!summary]
> With treatments $A(0),A(1)$ and covariates split each period into $(Z(j),W(j),X(j))$, sequential randomization can be replaced by longitudinal proxy conditions, completeness conditions and two nested bridge functions: $H_1(\bar a)=h_1(\bar W,\bar a,\bar X)$ solving $E(Y\mid\bar z,\bar a,\bar x)=E(H_1\mid\bar z,\bar a,\bar x)$ and $H_0(\bar a)=h_0(W(0),\bar a,X(0))$ matching $H_1$ given period-0 data. **Result 1** then gives $\beta(\bar a)=E(Y_{\bar a})=E\{h_0(W(0),\bar a,X(0))\}$. The paper describes these time-varying results as new to the literature; the Appendix proves them for any number of periods by backward induction.

## Overview

The longitudinal version follows the structure of Robins' g-formula for time-varying treatments, which identifies the effect of a treatment regime under sequential exchangeability. Here exchangeability at each time is allowed to fail because of time-varying unmeasured confounders $U(j)$, and proxies at each time take their place.

## Main Content

### Standard longitudinal set-up

Two follow-up visits $j=0,1$ record $\{L(j),A(j)\}$, with $L(j)$ preceding $A(j)$; the outcome $Y$ is measured at $j=2$. Overbars denote histories ($\bar L=\{L(0),L(1)\}$). $Y_{\bar a}=Y_{a(0),a(1)}$ is the potential outcome under regime $\bar a$, and the target is $\beta(\bar a)=E(Y_{\bar a})$. Robins' assumptions:

- consistency $Y=Y_{\bar A}$;
- sequential randomization (SRA) (18): $Y_{\bar a}\perp\!\!\!\perp A(0)\mid L(0)$ and $Y_{\bar a}\perp\!\!\!\perp A(1)\mid A(0)=a(0),\bar L$;
- positivity: if $f(\bar L(j),\bar A(j-1))>0$ then $f(a(j)\mid\bar L(j),\bar A(j-1))>0$, $j=0,1$, with $A(-1)\equiv0$.

They give the longitudinal g-formula $\beta(\bar a)=\sum_{\bar l}E(Y\mid\bar a,\bar l)\prod_jf(l(j)\mid\bar l(j-1),\bar a(j-1))$.

### Proximal assumptions

Partition $L(j)=(Z(j),W(j),X(j))$, $j=0,1$, and suppose

$$
(\bar Z,A(1))\perp\!\!\!\perp(\bar W,Y(a_1))\mid\bar U,A(0),\bar X \qquad (19)
$$

$$
(Z(0),A(0))\perp\!\!\!\perp(W(0),Y(\bar a))\mid U(0),X(0) \qquad (20)
$$

(printed as shown; these generalise (7) to the longitudinal setting). Figure 3 of the paper shows a DAG with $Z_0,U_0,W_0,A_0,Z_1,U_1,W_1,A_1,Y$ satisfying them. Completeness, generalising (13):

$$
E(\nu(\bar U)\mid\bar a,\bar z,\bar x)=0\iff\nu(\bar U)=0 \qquad (21)
$$

$$
E(\nu(U(0))\mid a(0),z(0),x(0))=0\iff\nu(U(0))=0 \qquad (22)
$$

> [!definition] Definition: nested outcome confounding bridges (Tchetgen Tchetgen et al 2020, Eqs. 23-24)
> Functions $H_1(\bar a)=h_1(\bar W,\bar a,\bar X)$ and $H_0(\bar a)=h_0(W(0),\bar a,X(0))$ such that
> $$
> E(Y\mid\bar z,\bar a,\bar x)=E(H_1(\bar a)\mid\bar z,\bar a,\bar x) \qquad (23)
> $$
> $$
> E(H_1(\bar a)\mid z(0),\bar a,x(0))=E(H_0(\bar a)\mid z(0),\bar a,x(0)) \qquad (24)
> $$
> Equation (23) is the point-treatment bridge equation (12) with $(\bar W,\bar Z,\{\bar X,A_0\})$ in place of $(W,Z,X)$ and $A(1)$ in place of $A$. Equation (24) has no point-treatment analogue.

^def-nested-proximal-bridges

### Result 1

> [!theorem] Theorem: longitudinal proximal identification (Tchetgen Tchetgen et al 2020, Result 1)
> Under assumptions (19)-(24),
> $$
> E(Y_{a(1)}\mid a(0),\bar u,\bar x)=E(H_1(\bar a)\mid a(0),\bar u,\bar x),\qquad E(Y_{\bar a}\mid u(0),x(0))=E\{H_0(\bar a)\mid u(0),x(0)\},
> $$
> and therefore
> $$
> E(Y_{a(1)}\mid a(0),\bar x)=E(H_1(\bar a)\mid a(0),\bar x),\qquad E(Y_{\bar a}\mid x(0))=E\{H_0(\bar a)\mid x(0)\},
> $$
> $$
> \beta(\bar a)=E(Y_{\bar a})=E\{H_0(\bar a)\}=E\{h_0(W(0),\bar a,X(0))\}.
> $$
> As in the point-treatment case, $H_1$ and $H_0$ need not be unique for $\beta(\bar a)$ to be uniquely identified.

^thm-proximal-result-1

### General follow-up length (Appendix)

The Appendix proves a general result that implies Result 1. Suppose for $j=J-1,\dots,0$:

- $(\bar Z(j),A(j))\perp\!\!\!\perp(\bar W(j),Y(\bar a))\mid\bar U(j),\bar A(j-1)=\bar a(j-1),\bar X(j)$;
- $E(\nu(\bar U(j))\mid\bar a(j),\bar z(j),\bar x(j))=0\Rightarrow\nu(\bar U(j))=0$;
- there exist $H_j(\bar a)=h_j(\bar a,\bar W(j),a_0)$ (as printed) with $E(H_{j+1}(\bar a)\mid\bar z(j),\bar a,\bar x(j))=E(H_j(\bar a)\mid\bar z(j),\bar a,\bar x(j))$, where $H_J=Y$.

Then $E\{Y_{\bar a}\mid\bar x(j),\bar a(j-1)\}=E\{h_j(\bar a,\bar W(j),\bar X(j))\mid\bar x(j),\bar a(j-1)\}$, the same holds conditional on $\bar u(j)$ as well, and $E\{Y_{\bar a}\}=E\{h_0(\bar a,W(0),X(0))\}$.

**Proof idea.** Start at $j=J-1$. The bridge equation gives $0=E(Y-h_{J-1}\mid\bar a,\bar z,\bar x)$. Iterating expectations over $\bar U$ and using the conditional independence to replace $Y$ by the potential outcome $Y_{a(J-1)}$ and drop the conditioning on $\bar z$, completeness turns a statement that holds for all $\bar z$ into one that holds for all $\bar U$: $E\{Y_{a(J-1)}-h_{J-1}\mid\bar U,\bar a(J-2),\bar x\}=0$. Hence $E\{Y_{a(J-1)}\mid\bar a(J-2),\bar x\}=E\{h_{J-1}\mid\bar a(J-2),\bar x\}$. The next step applies the same argument to $h_{J-1}-h_{J-2}$, using the second bridge equation in place of the first, and so on back to $j=0$, ending at $E\{Y_{\bar a}-h_0(\bar a,W(0),X(0))\}=0$.

## Examples

> [!example] Reading Result 1 as a two-step recipe
> 1. At the last period, treat $A(1)$ as a point treatment with proxies $\bar Z$ and $\bar W$ and "covariates" $(\bar X,A(0))$. Solve (23) for $H_1$: it is a pseudo-outcome whose conditional mean given the confounders matches that of $Y_{a(1)}$.
> 2. At period 0, treat $H_1$ as the outcome and $A(0)$ as the treatment, with proxies $Z(0)$, $W(0)$ and covariates $X(0)$. Solve (24) for $H_0$.
> 3. Average $h_0(W(0),\bar a,X(0))$ over the sample. This mirrors the iterated-conditional-expectation form of the g-formula, where each step regresses the previous step's prediction on the earlier history; here each step is a bridge equation instead of a regression.

## Connections

- The point-treatment bridge and proximal g-formula that each step uses: [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]].
- The standard time-varying g-formula under sequential randomization: [[Time-Varying Treatments and G-computation]].
- Estimation by parametric proximal g-computation and proximal recursive least squares: [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]].
- The methotrexate application with two treatment times: [[Tchetgen Tchetgen 2020 - RHC and Methotrexate Applications]].

## See Also

- [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] — the paper on one page.
