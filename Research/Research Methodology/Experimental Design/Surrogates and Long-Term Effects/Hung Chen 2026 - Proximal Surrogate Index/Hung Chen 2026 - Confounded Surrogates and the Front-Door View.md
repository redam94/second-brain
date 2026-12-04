---
title: "Hung Chen 2026 - Confounded Surrogates and the Front-Door View"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/concept
  - doc/paper
source: "[[raw/2601.17712 Hung Chen 2026 - Proximal Surrogate Index.md]]"
source_location: "Sec. 1 paras. 1-3, p. 1; Sec. 3.1 Eq. (2) and Sec. 3.2 with Fig. 1 and Table 2, pp. 4-5"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Hung Chen 2026 - Proximal Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Hung Chen 2026 - Proximal Surrogate Index - Overview]]"
  - "[[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]]"
  - "[[Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data]]"
  - "[[DAGs and Causal Identification]]"
used_by:
  - "[[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]]"
aliases:
  - unobserved confounding of surrogates
  - surrogate index as a front-door problem
---

# Hung Chen 2026 - Confounded Surrogates and the Front-Door View

> [!summary]
> The surrogate index fails in three distinct ways when an unobserved $U$ is present (Fig. 1). (a) $U$ affects treatment and outcome: conditioning on the surrogates opens the collider path $G\to A\leftarrow U\to Y$, so Comparability fails; the structure resembles the front-door setting. (b) $U$ affects surrogates and outcome: conditioning on $S$ opens $A\to S\leftarrow U\to Y$, so Surrogacy fails (and Comparability too); the structure resembles instrumental variables. (c) A direct effect of treatment on outcome that bypasses $S$: this is not identified at all, because treatment and outcome are never observed together. The paper's strategy handles (a) and (b): identify $A\to S$ from the experiment and $S\to Y$ from the confounded observational sample with proxies for $U$.

## Overview

This note covers the paper's diagnosis of why the standard surrogate index breaks, and how the surrogate problem compares with front-door, IV and mediation designs (Sec. 3).

## Main Content

### The standard result being generalised (Sec. 3.1)

The paper restates the three assumptions of Athey, Chetty, Imbens and Kang (cited as the 2025 *Review of Economic Studies* version; see [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]]) in its own notation, with treatment $A$ and sample indicator $G$:

- Unconfoundedness: $A\perp\!\!\!\perp(Y(a),S(a))\mid X,G=\mathrm E$;
- Surrogacy: $A\perp\!\!\!\perp Y\mid S,X,G=\mathrm E$;
- Comparability: $G\perp\!\!\!\perp Y\mid S,X$.

Under these,

$$
\mathbb E[Y(a)\mid G=\mathrm E]=\mathbb E\big[\,\mathbb E[\mu(S,X,\mathrm O)\mid A=a,X,G=\mathrm E]\;\big|\;G=\mathrm E\big],\qquad \mu(S,X,g)=\mathbb E[Y\mid S,X,G=g]. \tag{2}
$$

Motivating examples from the introduction: unobserved ability affects both participation in a training programme and long-term earnings; unobserved health consciousness confounds short-term behaviours and long-term health.

### Three ways unobserved confounding enters (Fig. 1)

All three DAGs share $X\to A,S,Y$, $G\to A$, $G\to S$, and $A\to S\to Y$.

| Panel | Extra edges | What breaks | Analogy |
|---|---|---|---|
| (a) | $U\to A$, $U\to Y$ | Comparability: conditioning on $S$ (a descendant of $A$) opens $G\to A\leftarrow U\to Y$, so $G$ and $Y$ are associated given $S$ | front-door (Pearl 1995) |
| (b) | $U\to S$, $U\to Y$ | Surrogacy: $S$ is a collider, so conditioning on it opens $A\to S\leftarrow U\to Y$; Comparability also fails; this is the source of the surrogate paradox (Chen et al. 2007) | instrumental variables, with $A$ as instrument for $S$ |
| (c) | $A\to Y$ directly | treatment affects outcome other than through $S$ | mediation |

Panel (c) is "fundamentally unidentified" in this design, so the proximal approach also assumes it away (Assumption 2 in [[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]]). Panel (a) matters even though $A$ is randomised in the experiment: in the observational sample treatment is not randomised and is unobserved, and the pooled graph carries $U\to A$.

### Comparison of designs (Table 2)

| | Surrogacy | Front-door | IV | Mediation |
|---|---|---|---|---|
| Role of $A$ | treatment | treatment | instrument | treatment |
| Role of $S$ | surrogate | mediator | treatment | mediator |
| Target | $A\to Y$ | $A\to Y$ | $S\to Y$ | $A\to Y$ and $A\to S\to Y$ |
| Feasible without joint $(A,Y)$ | yes | no | no | no |
| Allows unobserved $A$-$Y$ confounding | no | yes | no | no |
| Allows unobserved $S$-$Y$ confounding | no | no | yes | no |
| Allows direct effect $A\to Y$ | no | no | no | yes |

The surrogate design is the only one that works without ever seeing treatment and outcome together, and it pays for that by allowing none of the other complications.

### The strategy

The paper treats the problem as a front-door problem split across two samples:

1. $A\to S$ is identified in the experiment by randomisation.
2. $S\to Y$ is identified in the observational sample, where it is confounded by $U$, using proxies $W$ and $Z$ for $U$, as in [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]], with $S$ in the role of the treatment.
3. The two pieces are combined under transportability given $U$.

This differs from the bounds of [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]], which give up point identification when Surrogacy fails; here point identification is restored at the cost of proxy and completeness assumptions.

## Examples

> [!example] Example: the sign of the bias in a job training case (illustrative, not from the paper)
> **Setup.** Training lowers year-2 earnings (time spent in training) but raises year-4 earnings. Unobserved ability $U$ raises both year-2 and year-4 earnings.
>
> **Observational slope.** In non-experimental data, people with higher year-2 earnings also have higher ability, so the regression of year-4 on year-2 earnings is steeply positive even if, causally, a lower year-2 income spent training would not lower year-4 income.
>
> **Imputation.** Applied to the experiment, the index sees the treated group's lower year-2 earnings and predicts lower year-4 earnings, understating the true benefit.
>
> **Direction.** This is the panel (b) structure; the paper's Job Corps explanation is of this kind ([[Hung Chen 2026 - Job Corps Application]]).

## Connections

- Surrogacy versus mediation and IV in the original paper: [[Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data]].
- Graphical identification basics: [[DAGs and Causal Identification]]; [[Instrumental Variables]] for the IV analogy.
- The assumptions that restore identification: [[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]].

## See Also

- [[Zhang et al 2023 - Decision Agreement, Precision and Recall]] — slowly emerging harms missed by an early-metric index are another failure of Surrogacy.
