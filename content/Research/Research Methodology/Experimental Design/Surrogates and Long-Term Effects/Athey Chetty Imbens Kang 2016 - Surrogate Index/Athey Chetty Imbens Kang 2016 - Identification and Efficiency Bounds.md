---
title: "Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/experimental-design
  - topic/causal-inference
  - type/theorem
  - doc/paper
source: "[[raw/1603.09326 Athey Chetty Imbens Kang 2016 - Surrogate Index.md]]"
source_location: "Sec. 4.1 (Eqs. 4.1-4.5, Theorem 1, Remarks 4-6), pp. 18-20; Sec. 4.2 (Theorems 2-3, Remarks 7-9), pp. 21-23; proof of Theorem 3, p. 57"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Surrogates and Long-Term Effects/Athey Chetty Imbens Kang 2016 - Surrogate Index"
doc_type: paper
status: ingested
depends_on:
  - "[[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]]"
  - "[[DML Estimators for ATE and the Interactive Model]]"
used_by:
  - "[[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]]"
  - "[[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]]"
  - "[[Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates]]"
  - "[[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]]"
aliases:
  - surrogate index identification theorem
  - efficiency bound with surrogates
  - value of the surrogacy assumption
---

# Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds

> [!summary]
> Under random sampling, Unconfoundedness, Surrogacy and Comparability, the experimental average treatment effect equals four functionals of the observed data: a nested-regression form $\tau^*$, a surrogate index form $\tau^{\mathrm E}$ (an average over the experiment), a surrogate score form $\tau^{\mathrm O}$ (a weighted average over the observational sample) and a doubly robust influence-function form $\tau^{\mathrm{O,E}}$ (Theorem 1). The four agree whatever the assumptions, and jointly the key assumptions have no testable implications. Theorem 2 gives the semiparametric efficiency bound in the two-sample setting; Theorem 3 shows that even with $Y$ observed in the experiment, imposing Surrogacy lowers the bound by $\Delta=\mathbb E[\sigma^2(S,X,\mathrm E)\rho(S,X)(1-\rho(S,X))/(\rho(X)^2(1-\rho(X))^2)]\ge 0$.

## Overview

The three representations mirror the three classical estimators under unconfoundedness (Imbens 2004): regression (needs the index, not the score), weighting (needs the score, not the index) and the doubly robust combination (needs both).

## Main Content

### Four representations of the estimand (Sec. 4.1)

Let $\mu(w,x)\equiv\mathbb E[\mu(S_i,X_i,\mathrm O)\mid W_i=w,X_i=x,P_i=\mathrm E]$ be the mean surrogate index by arm and covariate value.

Nested regression:

$$
\tau^*=\mathbb E\Big[\mathbb E\big[\mathbb E[Y_i\mid S_i,X_i,P_i=\mathrm O]\mid W_i=1,X_i,P_i=\mathrm E\big]-\mathbb E\big[\mathbb E[Y_i\mid S_i,X_i,P_i=\mathrm O]\mid W_i=0,X_i,P_i=\mathrm E\big]\;\Big|\;P_i=\mathrm E\Big]. \tag{4.1}
$$

Surrogate index representation, an inverse-propensity contrast of the imputed outcome in the experiment:

$$
\tau^{\mathrm E}=\mathbb E\left[\mu(S_i,X_i,\mathrm O)\frac{W_i}{\rho(X_i)}-\mu(S_i,X_i,\mathrm O)\frac{1-W_i}{1-\rho(X_i)}\;\middle|\;P_i=\mathrm E\right]. \tag{4.2}
$$

Surrogate score representation, a reweighting of the observed outcome in the observational sample:

$$
\tau^{\mathrm O}=\mathbb E\left[Y_i\frac{\rho(S_i,X_i)\,\varphi(S_i,X_i)(1-\varphi)}{\rho(X_i)\,(1-\varphi(S_i,X_i))\,\varphi}-Y_i\frac{(1-\rho(S_i,X_i))\,\varphi(S_i,X_i)(1-\varphi)}{(1-\rho(X_i))\,(1-\varphi(S_i,X_i))\,\varphi}\;\middle|\;P_i=\mathrm O\right]. \tag{4.3}
$$

The factor $\varphi(s,x)(1-\varphi)/((1-\varphi(s,x))\varphi)$ reweights the observational sample to look like the experiment in $(S,X)$; the factor $\rho(s,x)/\rho(x)$ (or its complement) then splits it into a pseudo-treated and pseudo-control population.

Influence function:

$$
\begin{aligned}
\psi(y,s,w,x,p)={}&\frac{\mathbf 1_{p=\mathrm E}}{\varphi}\left(\frac{w\,(\mu(s,x,\mathrm O)-\mu(1,x))}{\rho(x)}-\frac{(1-w)(\mu(s,x,\mathrm O)-\mu(0,x))}{1-\rho(x)}\right)+\frac{\mathbf 1_{p=\mathrm E}}{\varphi}\big(\mu(1,x)-\mu(0,x)-\tau\big)\\
&+\frac{\mathbf 1_{p=\mathrm O}}{\varphi}\,\frac{\varphi(s,x)}{1-\varphi(s,x)}\,\big(y-\mu(s,x,\mathrm O)\big)\,\frac{\rho(s,x)-\rho(x)}{\rho(x)(1-\rho(x))},
\end{aligned} \tag{4.4}
$$

$$
\tau^{\mathrm{O,E}}=\mathbb E\big[\psi(Y_i,S_i,W_i,X_i,P_i)+\tau\big]. \tag{4.5}
$$

**Remark 4.** An earlier version of the paper had an error in the influence function, pointed out by Chen and Ritzwoller (2023); (4.4) is the corrected form.

> [!theorem] Theorem 1: identification (Athey Chetty Imbens Kang 2016)
> (i) Under Assumption 1 (random sampling), with finite expectations, $\tau^*=\tau^{\mathrm E}=\tau^{\mathrm O}=\tau^{\mathrm{O,E}}$.
> (ii) Under Assumptions 1-4 (random sampling, Unconfoundedness, Surrogacy, Comparability),
> $$
> \tau=\mathbb E[Y_i(1)-Y_i(0)\mid P_i=\mathrm E]=\tau^*=\tau^{\mathrm E}=\tau^{\mathrm O}=\tau^{\mathrm{O,E}}.
> $$
> (iii) Jointly, Assumptions 1, 2(i), 3(i) and 4(i) have no testable implications.

^thm-acik-theorem-1

- **Remark 5.** The four functionals of the joint distribution of $(\mathbf 1_{P=\mathrm O}Y,S,\mathbf 1_{P=\mathrm E}W,X,P)$ are identical whether or not the assumptions hold; the assumptions only give them a causal meaning.
- **Remark 6 (double robustness).** $\psi$ has mean zero if the outcome functions $\mu(s,x,\mathrm O)$ and $\mu(w,x)$ are correct, whatever the scores $\rho(s,x)$, $\rho(x)$, $\varphi(s,x)$; or if the scores are correct, whatever the outcome functions (Newey 1994; Chernozhukov et al. 2016). This is the same structure as [[DML Estimators for ATE and the Interactive Model]] and [[Q - The Common Structure of Doubly-Robust Estimators]].

### Two-sample efficiency bound (Sec. 4.2)

> [!theorem] Theorem 2: semiparametric efficiency bound (Athey Chetty Imbens Kang 2016)
> Under Assumptions 1-4, (i) the bound for $\sqrt N(\hat\tau-\tau)$ is $\mathbb V=\mathbb E[\psi^2]$:
> $$
> \begin{aligned}
> \mathbb V=\mathbb E\Bigg[&\frac{1-\varphi(S,X)}{\varphi^2}\left(\frac{\varphi(S,X)}{1-\varphi(S,X)}\,\frac{\rho(S,X)-\rho(X)}{\rho(X)(1-\rho(X))}\right)^2\sigma^2(S,X,\mathrm O)+\frac{\varphi(X)}{\varphi^2}\big(\mu(1,X)-\mu(0,X)-\tau\big)^2\\
> &+\frac{\varphi(S,X)}{\varphi^2}\left(\frac{(1-\rho(S,X))(\mu(S,X,\mathrm O)-\mu(0,X))^2}{(1-\rho(X))^2}+\frac{\rho(S,X)(\mu(S,X,\mathrm O)-\mu(1,X))^2}{\rho(X)^2}\right)\Bigg].
> \end{aligned}
> $$
> (ii) If the observational sample is large relative to the experiment ($\sup_{s,x}\varphi(s,x)\to 0$), the bound normalised by $\mathbb E[N_{\mathrm E}]=\varphi N$ becomes
> $$
> \mathbb E\left[\big(\mu(1,X)-\mu(0,X)-\tau\big)^2+\frac{(1-W)(\mu(S,X,\mathrm O)-\mu(0,X))^2}{(1-\rho(X))^2}+\frac{W(\mu(S,X,\mathrm O)-\mu(1,X))^2}{\rho(X)^2}\;\middle|\;P=\mathrm E\right].
> $$

^thm-acik-theorem-2

The paper notes that the bound is essentially shown in Chen and Ritzwoller (2023).

**Remark 7.** The limit in (ii) is smaller than Hahn's (1998) bound for an experiment that observes $Y$ but no surrogates,

$$
\mathbb E\left[\big(\mu(1,X)-\mu(0,X)-\tau\big)^2+\frac{(1-W)(Y-\mu(0,X))^2}{(1-\rho(X))^2}+\frac{W(Y-\mu(1,X))^2}{\rho(X)^2}\;\middle|\;P=\mathrm E\right],
$$

by $\mathbb E\big[(1-W)(Y-\mu(S,X,\mathrm O))^2/(1-\rho(X))^2+W(Y-\mu(S,X,\mathrm O))^2/\rho(X)^2\mid P=\mathrm E\big]$. Replacing the realised $Y$ by its prediction from the surrogates removes the outcome noise not explained by them (Day and Duffy 1996 noted this for binary outcomes).

### Single sample: what Surrogacy is worth (Theorem 3)

Now everything, including $Y$, is observed in the experiment ($P_i=\mathrm E$ for all units).

> [!theorem] Theorem 3: efficiency gain from Surrogacy in a single sample (Athey Chetty Imbens Kang 2016)
> Under Assumptions 2 and 3:
> (i) Without imposing Surrogacy, the bound is
> $$
> \mathbb V_{\mathrm{ns}}=\mathbb E\left[\sigma^2(S,X,\mathrm E)\left(\frac{\rho(S,X)}{\rho(X)^2}+\frac{1-\rho(S,X)}{(1-\rho(X))^2}\right)+\big(\mu(1,X)-\mu(0,X)-\tau\big)^2+\frac{\rho(S,X)}{\rho(X)^2}(\mu(S,X,\mathrm E)-\mu(1,X))^2+\frac{1-\rho(S,X)}{(1-\rho(X))^2}(\mu(S,X,\mathrm E)-\mu(0,X))^2\right].
> $$
> (ii) Imposing Surrogacy gives $\mathbb V_{\mathrm s}$, equal to $\mathbb V_{\mathrm{ns}}$ with the first term replaced by $\sigma^2(S,X,\mathrm E)\big((\rho(S,X)-\rho(X))/(\rho(X)(1-\rho(X)))\big)^2$, and the gain is
> $$
> \Delta=\mathbb V_{\mathrm{ns}}-\mathbb V_{\mathrm s}=\mathbb E\left[\frac{\sigma^2(S,X,\mathrm E)\,\rho(S,X)(1-\rho(S,X))}{\rho(X)^2(1-\rho(X))^2}\right]\ge 0.
> $$

^thm-acik-theorem-3

- **Remark 8.** $\mathbb V_{\mathrm{ns}}$ is Hahn's (1998) bound rewritten in terms of the surrogates.
- **Remark 9.** Theorem 2(ii) assumes an infinite observational sample, so the surrogate-outcome relation is known without error; Theorem 3(ii) isolates the value of the Surrogacy assumption itself.
- The gain is large when the outcome is noisy given the surrogates ($\sigma^2$ large) and the surrogates do not reveal treatment ($\rho(S,X)$ near $\rho(X)$). In GAIN with six quarters of surrogates, the standard error under Surrogacy is $0.33$ times the one without it.

## Examples

> [!example] Example (illustrative, not from the paper): why a surrogate index tightens a lift estimate
> **Setup.** A randomised ad test has $\rho(X)=1/2$; the 90-day purchase outcome is binary with mean around 0.1, so $\sigma^2(S,X)$ is large relative to the effect.
>
> **Without surrogacy.** The first term of $\mathbb V_{\mathrm{ns}}$ is $\sigma^2(S,X)(\rho(S,X)/(1/4)+(1-\rho(S,X))/(1/4))=4\sigma^2(S,X)$.
>
> **With surrogacy.** It becomes $\sigma^2(S,X)\big((\rho(S,X)-1/2)/(1/4)\big)^2=16\sigma^2(S,X)(\rho(S,X)-1/2)^2$, which is zero wherever the surrogates carry no information about the arm and at most $4\sigma^2(S,X)$ when they reveal it fully.
>
> **Interpretation.** Most of the outcome noise drops out when short-term behaviour is only weakly diagnostic of the arm, which is the usual case for a modest ad effect.

## Connections

- Definitions of $\mu$, $\rho$, $\varphi$: [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]].
- Estimators built from (4.2)-(4.5): [[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]].
- What the representations equal when the assumptions fail: [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]].
- Doubly robust structure: [[DML Estimators for ATE and the Interactive Model]], [[Q - The Common Structure of Doubly-Robust Estimators]].
- Reweighting one sample to another's covariate distribution, as in (4.3), is the transport step of [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]].

## See Also

- [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] — the 0.33 ratio of standard errors.
