---
title: "Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/concept
  - doc/paper
source: "[[raw/1603.09326 Athey Chetty Imbens Kang 2016 - Surrogate Index.md]]"
source_location: "Sec. 3.4 (Table 3, Figs. 2.A-2.C, Eq. 3.2), pp. 15-18; Online App. A (Table 8), p. 45; Online App. B (Assumptions 5-8, Propositions 3-4), pp. 45-49"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Athey Chetty Imbens Kang 2016 - Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]]"
  - "[[Imai 2010 - Potential Outcomes Mediation Effects and Sequential Ignorability]]"
used_by:
  - "[[Hung Chen 2026 - Confounded Surrogates and the Front-Door View]]"
aliases:
  - surrogacy and mediation
  - augmented missing at random
  - no direct effect assumption for surrogates
---

# Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data

> [!summary]
> Surrogacy, mediation and instrumental variables share the chain treatment, middle variable, outcome, but ask different questions and rest on different assumptions. Surrogacy needs no direct effect of treatment on the outcome and no unobserved confounder of surrogate and outcome, and it never observes all three variables together. In potential-outcome terms, three mediation-style assumptions (unconfounded assignment, no surrogate-outcome confounding given treatment, no direct effect) imply Unconfoundedness and Surrogacy (Proposition 3). Read as a missing-data problem, the "augmented MAR" condition $P\perp\!\!\!\perp Y\perp\!\!\!\perp W\mid S,X$ implies both Surrogacy and Comparability and is untestable (Proposition 4).

## Overview

The section is labelled "not essential" for the method but places the Prentice criterion inside the frameworks most readers already know. Variables are named L (left), M (middle) and R (right).

## Main Content

### Three settings with the same chain (Table 3)

| | Surrogacy | Mediation | Instrumental variables |
|---|---|---|---|
| Left, middle, right | $W$, $S$, $Y$ | $W$, $M$, $Y$ | $Z$, $W$, $Y$ |
| Estimand | effect of L on R | direct and indirect effects of L on R | effect of M on R |
| Direct effect of L on R allowed | No | Yes | No |
| Unobserved confounding of L and M allowed | No | No | No |
| Unobserved confounding of M and R allowed | No | No | Yes |
| All three observed for the same units | No | Yes | Yes |

### The DAG reading (Figs. 2.A-2.C)

- **2.A surrogacy.** $W\to S\to Y$, with no arrow $W\to Y$ and no unobserved confounder of $S$ and $Y$. This graph implies Assumption 3.
- **2.B mediation.** Adds a direct arrow $W\to Y$. Any direct effect violates Surrogacy.
- **2.C instrumental variables.** An unobserved confounder of the middle and right variables violates Surrogacy even with no direct effect (Frangakis and Rubin 2002; Rosenbaum 1984; Joffe and Greene 2009; VanderWeele 2015). In IV the interest is the effect of the middle variable; the surrogacy estimand would be the intention-to-treat effect of the instrument. If the marginal distribution of the treatment differs across samples, such a confounder also breaks Comparability.
- The "no direct effect" part of Surrogacy is what the IV literature calls the exclusion restriction (Angrist, Imbens and Rubin 1996).

### Mediation in potential outcomes (Online App. B)

Write potential outcomes as functions of treatment and surrogate, $Y_i(w,s)$, with $Y_i(w)=Y_i(w,S_i(w))$. In mediation all of $(Y,S,W,X)$ is observed in one experiment, and the total effect splits into natural indirect and direct effects:

$$
\tau^{\mathrm{total}}=\underbrace{\mathbb E\big[Y_i(1,S_i(1))-Y_i(1,S_i(0))\big]}_{\tau^{\mathrm{nie}}}+\underbrace{\mathbb E\big[Y_i(1,S_i(0))-Y_i(0,S_i(0))\big]}_{\tau^{\mathrm{nde}}}.
$$

The identifying assumptions resemble Assumptions 2 and 3: no unmeasured treatment-surrogate or treatment-outcome confounders, and none between surrogate and outcome ([[Imai 2010 - Potential Outcomes Mediation Effects and Sequential Ignorability]]).

> [!definition] Assumptions 5-7: mediation-style conditions (Athey Chetty Imbens Kang 2016)
> **Assumption 5 (unconfounded assignment).** (i) $W_i\perp\!\!\!\perp\big(S_i(0),S_i(1),Y_i(0,S_i(0)),Y_i(1,S_i(1))\big)\mid X_i,P_i=\mathrm E$; (ii) overlap.
>
> **Assumption 6 (no surrogate-outcome confounding).** $S_i\perp\!\!\!\perp\big(Y_i(W_i,s)\big)_{s\in\mathbb S}\mid W_i,X_i,P_i$, so comparisons of $Y$ across values of $S$ with the same $W$ and $X$ are causal.
>
> **Assumption 7 (no direct effect).** For all units and all $w,w',s$: $Y_i(w,s)=Y_i(w',s)$.

^def-acik-mediation-assumptions

> [!theorem] Proposition 3: mediation conditions imply surrogacy (Athey Chetty Imbens Kang 2016)
> Assumptions 5, 6 and 7 together imply Assumptions 2 (Unconfoundedness) and 3 (Surrogacy).

^thm-acik-prop-3

At the heart of surrogacy, then, is a causal relation between surrogate and outcome that fully mediates the treatment effect.

### Missing-data reading (Sec. 3.4.2 and App. B)

Treat the complete data as the quintuple $(Y_i,S_i,W_i,X_i,P_i)$ with $P_i$ as a stochastic missingness indicator: $Y$ is missing in E and $W$ is missing in O. Missing at random (Rubin 1976; Little and Rubin 2019) and data fusion (Rässler 2004, 2012; Gelman, King and Liu 1998; Ridder and Moffitt 2007; Graham, Pinto and Egel 2016) are the relevant literatures.

> [!definition] Assumption 8: augmented missing at random (Athey Chetty Imbens Kang 2016)
> $P_i$, $Y_i$ and $W_i$ are jointly independent given $(S_i,X_i)$:
> $$
> P_i\perp\!\!\!\perp Y_i\perp\!\!\!\perp W_i\mid S_i,X_i. \tag{3.2}
> $$
> This is stronger than standard MAR, which would only require $P\perp\!\!\!\perp Y\mid S,X$ and/or $P\perp\!\!\!\perp W\mid S,X$.

^def-acik-augmented-mar

> [!theorem] Proposition 4: the missing-data model (Athey Chetty Imbens Kang 2016)
> (i) Assumption 8 implies Surrogacy ($Y\perp\!\!\!\perp W\mid S,X$) and Comparability ($P\perp\!\!\!\perp Y\mid S,X$). (ii) Assumption 8 has no testable implications.

^thm-acik-prop-4

Under (3.2), one can impute $Y$ in the experiment from its conditional distribution in the observational sample, and $W$ in the observational sample from the experiment. Unconfoundedness is still needed because the target involves missing potential outcomes, not just missing realised values.

### How different the two samples can be (Online App. A, Table 8)

In the GAIN application the samples differ sharply in covariates, which is what makes Comparability a live concern:

| Covariate | Riverside (E, $N=5{,}445$) | Other three counties (O, $N=13{,}725$) | t-stat |
|---|---|---|---|
| White | 0.519 | 0.305 | 27.4 |
| Black | 0.158 | 0.341 | -28.6 |
| Age | 33.6 | 35.4 | -13.1 |
| Aid, lag 1 quarter | 0.774 | 0.837 | -9.8 |
| Earnings, lag 10 quarters (\$) | 729 | 573 | 5.5 |
| Female | 0.88 | 0.88 | |

## Examples

> [!example] Example (illustrative, not from the paper): a promotion's direct path breaks surrogacy
> **Setup.** A promotion (W) raises week-one engagement (S); long-run spend (Y) is the target.
>
> **Mediation view.** If the promotion also changes spend through a channel that never shows up in engagement, such as a coupon that is redeemed in month three, there is an arrow $W\to Y$ (Fig. 2.B) and Assumption 7 fails.
>
> **IV view.** If an unobserved trait (deal-seeking) drives both engagement and spend, the graph is Fig. 2.C: no direct effect, yet Surrogacy fails.
>
> **Remedy.** Add surrogates that capture the coupon channel (redemption intent, saved offers) or proxies for the trait, which is the multiple-surrogates argument of Figs. 1.a-1.d.

## Connections

- Built on the definitions in [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]].
- The mediation decomposition and sequential ignorability come from [[Imai 2010 - Potential Outcomes Mediation Effects and Sequential Ignorability]]; principal strata are compared in [[Imai 2010 - Identification Compared with Pearl Robins and Principal Strata]].
- The data-fusion view is shared with [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]].
- When Assumption 6 fails because of an unobserved confounder, [[Hung Chen 2026 - Proximal Surrogate Index - Overview]] uses proxies in its place.

## See Also

- [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]] — how large the bias is when the direct path or the confounder is present.
