---
title: "Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/theorem
  - doc/paper
source: "[[raw/2006.09676 Athey Chetty Imbens 2020 - Experimental Selection Correction.md]]"
source_location: "Sec. 3.1-3.3, Assumptions 1-4, Lemmas 1-2, Theorem 1, Remarks 1-2, pp. 11-16; Appendix A (proofs), pp. 27-28"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Athey Chetty Imbens 2020 - Experimental Selection Correction"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens 2020 - Setup and Linear Control Function]]"
  - "[[Potential Outcomes Framework]]"
used_by:
  - "[[Athey Chetty Imbens 2020 - Estimators and Inference]]"
  - "[[Athey Chetty Imbens 2020 - Class Size and Graduation Application]]"
  - "[[Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work]]"
aliases:
  - latent unconfoundedness
  - ESC identification theorem
---

# Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification

> [!summary]
> In the general nonparametric case the estimand is the average effect on the primary outcome in the observational population. Random assignment in the experiment, conditional external validity of the experiment and the observational sample being the population of interest are **not** enough to point-identify it (Lemma 1). Adding **latent unconfoundedness**, i.e. treatment in the observational sample is unconfounded for the primary outcome once one conditions on the secondary potential outcome, gives point identification without functional-form assumptions (Theorem 1). The control variable is the unit's rank in the experimental distribution of the secondary outcome; the structure mirrors the Imbens-Newey control function for nonparametric IV, and it implies a missing-at-random condition for the primary outcome (Lemma 2).

## Overview

Section 3 generalizes Section 2 to nonlinear models and to several secondary outcomes. The estimands are

$$
\tau_g^t\equiv\mathbb{E}\big[Y_i^t(1)-Y_i^t(0)\,\big|\,G_i=g\big],\qquad t\in\{\mathrm{S},\mathrm{P}\},\ g\in\{\mathrm{O},\mathrm{E}\},
$$

with the primary estimand $\tau\equiv\tau_{\mathrm{O}}^{\mathrm{P}}$, the average effect on the primary outcome in the population behind the observational study (Eqs. 3.1-3.2). Effects of covariate-based assignment policies could also be targeted; the paper focuses on the ATE.

## Main Content

### Three maintained assumptions (Sec. 3.1)

> [!definition] Definition: Assumptions 1-3 (Athey Chetty Imbens 2020, Sec. 3.1)
> **Assumption 1 (External validity of the observational study).** "The observational sample is a random sample of the population of interest."
>
> **Assumption 2 (Internal validity of the experimental sample).** For $w=0,1$,
> $$
> W_i\perp\big(Y_i^{\mathrm{P}}(w),Y_i^{\mathrm{S}}(w)\big)\;\big|\;X_i,\,G_i=\mathrm{E}.
> $$
> **Assumption 3 (Conditional external validity).** The experiment has conditional external validity if
> $$
> G_i\perp\big(Y_i^{\mathrm{P}}(0),Y_i^{\mathrm{P}}(1),Y_i^{\mathrm{S}}(0),Y_i^{\mathrm{S}}(1)\big)\;\big|\;X_i.
> $$

^def-aci-maintained-assumptions

Internal validity is guaranteed by design; external validity is not. Under Assumption 3, any systematic difference between samples in the treated-minus-control outcome gap, conditional on covariates, must come from failure of unconfoundedness in the observational sample.

> [!theorem] Theorem: Lemma 1, no point identification from Assumptions 1-3 (Athey Chetty Imbens 2020, Lemma 1)
> "The combination of Assumptions 1-3 is not sufficient for point-identification of $\tau^{\mathrm{P}}$." They imply non-trivial identified sets in the sense of Manski (1990).

^thm-aci-lemma1-not-identified

Proof idea (App. A): the data cannot recover the distribution of $Y^{\mathrm{P}}(1)$ given $X$ and $G=\mathrm{E}$, because

$$
f_{Y^{\mathrm{P}}(1)\mid X,G=\mathrm{E}}(y\mid x)=f_{Y^{\mathrm{P}}(1)\mid W=1,X,G=\mathrm{E}}(y\mid x)\,p(W=1\mid x,\mathrm{E})+f_{Y^{\mathrm{P}}(1)\mid W=0,X,G=\mathrm{E}}(y\mid x)\,p(W=0\mid x,\mathrm{E}),
$$

and nothing identifies $Y^{\mathrm{P}}(1)$ among experimental controls; Assumption 3 links it to observational controls, but they are uninformative about it too.

**An assumption the paper does not make.** Unconfoundedness in the observational sample, $W_i\perp(Y_i^{\mathrm{S}}(w),Y_i^{\mathrm{P}}(w))\mid X_i,G_i=\mathrm{O}$ (Eq. 3.5), as in Rosenman et al. (2018), would suffice but would make the experiment unnecessary for identification (it could still improve precision). If the data reject Assumptions 2-3 together with (3.5), and the experiment is internally valid, the paper (like much applied work) keeps conditional external validity and reads the rejection as evidence that (3.5) fails.

### Latent unconfoundedness (Sec. 3.2)

The idea is compared to difference-in-differences, where pre-treatment differences between groups adjust post-treatment differences, and more specifically to changes-in-changes (Athey and Imbens 2006), which avoids functional-form assumptions: "Here initial differences in treatment effects between an experimental and observational study are used to adjust subsequent treatment effects for the observational study."

> [!definition] Definition: Latent unconfoundedness (Athey Chetty Imbens 2020, Assumption 4, Eq. 3.6)
> For $w\in\{0,1\}$,
> $$
> W_i\perp Y_i^{\mathrm{P}}(w)\;\big|\;X_i,\,Y_i^{\mathrm{S}}(w),\,G_i=\mathrm{O}.
> $$
> The paper calls it "both novel as well as critical in the current discussion".

^def-aci-latent-unconfoundedness

- **Remark 1.** Relative to ordinary unconfoundedness this adds $Y_i^{\mathrm{S}}(w)$ to the conditioning set, which is "not innocuous". To get $\mathbb{E}[Y^{\mathrm{P}}(1)\mid G=\mathrm{O}]$ one would estimate $\mu(y^{\mathrm{S}},x)=\mathbb{E}[Y^{\mathrm{P}}(1)\mid Y^{\mathrm{S}}(1)=y^{\mathrm{S}},W=1,X=x,G=\mathrm{O}]$ and average it over the marginal distribution of $(Y^{\mathrm{S}}(1),X)$ in the observational population. But the observational sample only shows $(Y^{\mathrm{S}}(1),X)$ among the treated, which differs from the marginal because unconfoundedness fails. "To address this, we need to exploit the presence of the experimental sample."
- **Remark 2.** Like the weak unconfoundedness of Imbens (2000), it is stated separately for each $w$, which is weaker than independence of the full set $(Y^{\mathrm{P}}(0),Y^{\mathrm{P}}(1))$ in Rosenbaum and Rubin (1983).

**Control-function reading.** Write $Y_i^{\mathrm{P}}(w)=h^{\mathrm{P}}(w,\nu_i,X_i)$ and $Y_i^{\mathrm{S}}(w)=h^{\mathrm{S}}(w,\eta_i,X_i)$ with $h^{\mathrm{S}}$ strictly monotone in $\eta_i$. Latent unconfoundedness becomes $W_i\perp\nu_i\mid X_i,\eta_i,G_i=\mathrm{O}$: treatment is not exogenous for $\nu_i$ on its own, but conditioning on $\eta_i$ restores exogeneity.

| | Imbens and Newey (2009) nonparametric IV | ESC |
|---|---|---|
| Outcome model | $Y^{\mathrm{P}}(w)=h^{\mathrm{P}}(w,\nu,X)$ | same |
| Auxiliary model | endogenous regressor on instrument, $W(z)=r(z,\eta,X)$ | secondary outcome on endogenous regressor, $Y^{\mathrm{S}}(w)=h^{\mathrm{S}}(w,\eta,X)$ |
| Monotonicity | $r$ strictly monotone in $\eta$ | $h^{\mathrm{S}}$ strictly monotone in $\eta$ |
| Key condition | $W\perp\nu\mid X,\eta$ | $W\perp\nu\mid X,\eta,G=\mathrm{O}$ |

"This comparison shows one of the limitations of the approach: the unobserved confounder $\eta_i$ cannot have a dimension higher than that of the secondary outcome." Several secondary outcomes allow a richer confounder.

> [!theorem] Theorem: Point identification under latent unconfoundedness (Athey Chetty Imbens 2020, Theorem 1)
> "Suppose that Assumptions 1-4 hold, so that the experimental study is unconfounded and has conditional external validity, and the observational study has latent unconfoundedness. Then the average effect of the treatment on the primary outcome in the observational study is point-identified."

^thm-aci-theorem1-identification

### The identification formula (proof of Theorem 1, App. A, Eqs. A.1-A.9)

For the treated arm (the control arm is symmetric), define

$$
h(y^{\mathrm{S}},x)\equiv\mathbb{E}\big[Y^{\mathrm{P}}\,\big|\,Y^{\mathrm{S}}=y^{\mathrm{S}},W=1,X=x,G=\mathrm{O}\big],\qquad k(x)\equiv\mathbb{E}\big[h(Y^{\mathrm{S}},X)\,\big|\,W=1,X=x,G=\mathrm{E}\big].
$$

Then

$$
\mathbb{E}\big[Y^{\mathrm{P}}(1)\,\big|\,G=\mathrm{O}\big]=\mathbb{E}\big[k(X)\,\big|\,G=\mathrm{O}\big].
$$

The chain: iterated expectations over $X$ in the observational population (A.1); Assumption 3 to swap in the experimental population (A.2); iterate over $Y^{\mathrm{S}}(1)$ (A.3); Assumption 3 again to move the inner regression back to the observational population (A.4); Assumption 4 to add $W=1$ (A.5); replace potential by realized outcomes (A.6-A.7); Assumption 2 to condition on $W=1$ in the experiment (A.8-A.9). So $h$ is learned from treated observational units, its average over the experimental treated distribution of $Y^{\mathrm{S}}$ gives $k$, and $k$ is averaged over observational covariates. Footnote 12 thanks Nathan Kallus and Xiaojie Mao for pointing out a mistake in an earlier version of the proof.

### Missing at random (Sec. 3.3)

> [!theorem] Theorem: Lemma 2, MAR for the primary outcome (Athey Chetty Imbens 2020, Lemma 2, Eq. 3.7)
> Suppose Assumptions 1-4 hold. Then
> $$
> G_i\perp Y_i^{\mathrm{P}}\;\big|\;W_i,X_i,Y_i^{\mathrm{S}}.
> $$
> Since $G_i=\mathrm{E}$ is exactly the indicator that $Y_i^{\mathrm{P}}$ is missing and $(W_i,X_i,Y_i^{\mathrm{S}})$ are always observed, this is missing at random (Rubin 1976).

^thm-aci-lemma2-mar

The converse does not hold. MAR alone has no testable implications, but Assumptions 1-3 with Assumption 4 imply some inequality restrictions on the observed-data distribution. Kallus and Mao (2020) instead start from MAR plus unconfoundedness on the full sample.

## Examples

> [!example] Example: Why the treated-only observational data are not enough
> Suppose the observational treated group (small classes) is drawn from weaker students. Then $h(y,x)$, the graduation rate given a third-grade score $y$ among treated observational students, may be fine (latent unconfoundedness says that, given the score, the treated are comparable), but averaging it over the treated observational score distribution would average over the weaker students' scores. Theorem 1 averages $h$ over the *experimental* treated score distribution instead, which by Assumptions 2-3 is, given covariates, the score distribution all students in the population would have under treatment. This is an illustration of Remark 1 in words, not an example from the paper.

## Connections

- The linear special case: [[Athey Chetty Imbens 2020 - Setup and Linear Control Function]].
- Control functions and nonparametric IV: [[Instrumental Variables]].
- The DiD and CIC analogy: [[Differences-in-Differences - Synthesis]].
- MAR and missing-data mechanisms: [[Missing Data Models]].
- Identification conditions for transporting a trial: [[Dahabreh 2020 - Identifiability Conditions and Identification]]; when latent confounders are only partly identified: [[Franks 2019 - Identified Sensitivity Parameters and Latent Confounder Pitfalls]].

## See Also

- [[Athey Chetty Imbens 2020 - Estimators and Inference]] — turning Theorem 1 into estimators.
- [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]]
