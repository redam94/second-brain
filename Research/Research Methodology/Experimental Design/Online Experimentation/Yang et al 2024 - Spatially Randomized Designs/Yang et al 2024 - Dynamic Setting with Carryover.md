---
title: "Yang et al 2024 - Dynamic Setting with Carryover"
tags:
  - source/ingested
  - topic/research-methodology
  - topic/online-experimentation
  - topic/interference
  - topic/experimental-design
  - type/method
  - doc/paper
source: "[[raw/2403.11400 Yang et al 2024 - Spatially Randomized Designs.md]]"
source_location: "Sec. 3: dynamic ATE, p. 12; Sec. 3.1: models (13)-(14), Proposition 3.1, DRL estimator, mean-field assumptions, p. 12-13; Algorithm 2, p. 14; Sec. 3.2: temporal designs, Theorem 3.2, Assumption 3.3, Theorem 3.4, pp. 14-15"
date_ingested: 2026-12-03
folder: "Research Methodology/Experimental Design/Online Experimentation/Yang et al 2024 - Spatially Randomized Designs"
doc_type: paper
status: ingested
depends_on:
  - "[[Yang et al 2024 - Spatial Designs and Mean-field Interference Models]]"
  - "[[Yang et al 2024 - MSE, Power and Optimal Cluster Size]]"
  - "[[Switchback Experiment Design and Analysis]]"
used_by:
  - "[[Yang et al 2024 - Simulations and Didi Subsidy Experiment]]"
aliases:
  - spatio-temporal spatially randomized design
  - Yang et al 2024 double reinforcement learning estimator
  - direct and delayed indirect effect decomposition
---

# Yang et al 2024 - Dynamic Setting with Carryover

> [!summary]
> Within each day every unit receives $M$ treatments in sequence, and past treatments affect current outcomes through an autoregressive state (carryover). With a linear outcome model and a first-order state autoregression, the ATE of "always treat" vs "never treat" is the sum of a direct effect $\gamma+\theta$ and a delayed indirect effect $c^\top(\Gamma+\Theta)$ carried by the state (Proposition 3.1). A semiparametric version uses double reinforcement learning with mean-field state summaries. Crossed with constant, independent or switchback timing, spatial randomization keeps the same efficiency gains over the global design as in the static case (Theorems 3.2 and 3.4).

## Overview

The dynamic setting is where the paper meets switchbacks: time is the second axis of randomization, and the state equation is the carryover channel. The authors deliberately avoid a full potential-outcomes formulation here (pointing to Luckett et al. and Shi et al. for one) and work with policy values.

## Main Content

### Estimand

> [!definition] Dynamic ATE (Yang et al 2024, Sec. 3)
> With data $(A_{i\iota t},O_{i\iota t},Y_{i\iota t})$ for day $i$, unit $\iota$ and interval $t=1,\dots,M$, days i.i.d.,
> $$
> \tau=\sum_{t=1}^M\sum_{\iota=1}^R\big[\mathbb E_1(Y_{\iota t})-\mathbb E_0(Y_{\iota t})\big],
> $$
> where $\mathbb E_1$ and $\mathbb E_0$ are expectations under the non-dynamic policies that always assign 1 and always assign 0.

^yang2024-dynamic-ate

### Parametric model

> [!definition] Outcome and state models (Yang et al 2024, Eqs. 13-14)
> $$
> Y_{i\iota t}=\alpha_{\iota t}+O_{i\iota t}^\top\beta_{\iota t}+\gamma_{\iota t}A_{i\iota t}+\theta_{\iota t}\bar A_{i\iota t}+e_{i\iota t},
> $$
> $$
> O_{i\iota,t+1}=\Lambda_{\iota t}+B_{\iota t}O_{i\iota t}+\Gamma_{\iota t}A_{i\iota t}+\Theta_{\iota t}\bar A_{i\iota t}+E_{i\iota t},
> $$
> with $\bar A_{i\iota t}=n_\iota^{-1}\sum_{k\in\mathcal N_\iota}A_{ikt}$, errors mean zero, correlated across units within a time point and independent over time and of the states. Under the global design $\gamma^g=\gamma+\theta$ and $\Gamma^g=\Gamma+\Theta$.

^yang2024-dynamic-model

Errors independent over time rule out the time-dependent endogeneity that serial correlation would create (left to future work). Adding a neighbour-average state $\bar O$ would propagate dependence to higher-order neighbours but keep the ATE linear in the coefficients, so the authors expect the same qualitative efficiency patterns and keep only $O$.

> [!theorem] Proposition 3.1: direct plus delayed effect (Yang et al 2024)
> Let $c_{\iota t}^\top=\sum_{k=t+1}^M\beta_{\iota k}^\top\big(\prod_{j=t+1}^{k-1}B_{\iota j}\big)$. Under models (13)-(14),
> $$
> \tau=\sum_{\iota=1}^R\sum_{t=1}^M\big(\gamma^g_{\iota t}+c_{\iota t}^\top\Gamma^g_{\iota t}\big)=\sum_{\iota=1}^R\sum_{t=1}^M\big\{\gamma_{\iota t}+\theta_{\iota t}+c_{\iota t}^\top(\Gamma_{\iota t}+\Theta_{\iota t})\big\}.
> $$
> The first term is the immediate (direct) effect; the second is the delayed effect of today's treatment on later outcomes through $O_{t+1}$.

^yang2024-prop31

The OLS estimator plugs fitted coefficients into this expression.

### Semiparametric model: double reinforcement learning

Following Kallus and Uehara's double reinforcement learning (DRL) in a time-varying MDP, with $\pi_a$ the policy that sets every action to $a$:
- **Q-function:** $Q^a_{\iota t}(\boldsymbol O_t,\boldsymbol A_t)=\sum_{k=t}^M\mathbb E_a(Y_{\iota k}\mid\boldsymbol O_t,\boldsymbol A_t)$.
- **Density ratio:** $\mu^a_{\iota t}=\frac{[\prod_\iota\mathbb I(A_{\iota t}=a)]\,p_a(\boldsymbol O_t)}{P(\cap_\iota\{A_{\iota t}=a\}\mid\boldsymbol O_t)\,p_b(\boldsymbol O_t)}$, correcting both the action probabilities and the policy-induced state distribution ($p_a$, $p_b$ the state densities under target and behaviour policies).

These depend on the full $2Rd$-dimensional state-action, and the DRL variance can grow exponentially with the dimension (akin to the curse of horizon). The fix is a mean-field reduction.

> [!definition] Mean-field DRL estimator (Yang et al 2024, Sec. 3.1)
> Let $X_{\iota t}=(O_{\iota t},A_{\iota t},m_\iota(\boldsymbol O_t,\boldsymbol A_t))$, where $m_\iota$ summarises the neighbourhood (for example neighbour averages), and assume (i) $Q^a_{\iota t}$ and $\mathbb E(Y_{\iota t}\mid\boldsymbol O_t,\boldsymbol A_t)$ depend only on $X_{\iota t}$, and (ii) $O_{\iota,t+1}$ and $m_\iota$ are conditionally independent of the past given $X_{\iota t}$ (both testable). Then the DRL estimator equals in expectation
> $$
> \hat\tau_{DRL}=\frac1N\sum_{a=0}^1(-1)^{a+1}\sum_{i=1}^N\sum_{\iota=1}^R\Big\{Q^a_{\iota1}(X^a_{i\iota1})+\sum_{t=1}^M\mu^a_{\iota t}(X_{i\iota t})\big[Y_{i\iota t}+Q^a_{\iota,t+1}(X^a_{i\iota,t+1})-Q^a_{\iota t}(X_{i\iota t})\big]\Big\},
> $$
> with $X^a_{\iota t}=(O_{\iota t},a,m_\iota(\boldsymbol O_t,a))$; its inputs are low-dimensional and its variance does not grow exponentially.

^yang2024-drl

**Algorithm 2.** Split days into $K\ge2$ folds. On the other folds, estimate $Q^a$ by backward induction (Murphy 2003): fit $Q^a_{\iota M}=\mathbb E(Y_{\iota M}\mid X_{\iota M})$, then $Q^a_{\iota t}=\mathbb E[Y_{\iota t}+\hat Q^a_{\iota,t+1}(X^a_{\iota,t+1})\mid X_{\iota t}]$ for $t=M-1,\dots,1$ by kernel smoothing or splines; estimate $\mu^a$ by minimax learning (details in the supplement). Evaluate the score on the held-out fold and average.

### Temporal designs and efficiency

> [!definition] Temporal designs (Yang et al 2024, Sec. 3.2)
> Crossed with any of the three spatial designs:
> - **Constant:** $A_{i\iota1}=\dots=A_{i\iota M}$ (one arm per unit per day).
> - **Independent:** all $A_{i\iota t}$ independent across $t$ and $\iota$.
> - **Switchback:** $A_{i\iota1}=1-A_{i\iota2}=A_{i\iota3}=\cdots$, the first treatment of each day random.

^yang2024-temporal-designs

> [!theorem] Theorem 3.2: OLS ratios in the dynamic setting (Yang et al 2024)
> Let $u_{i\iota t}=c_{\iota t}^\top E_{i\iota t}+e_{i\iota t}$ (composite noise including delayed effects), $\mathbb V^u_{\iota\iota't}=\mathrm{cov}(u_{\iota t},u_{\iota't})$ and $\eta=\sum_t\sum_{\iota,\iota'}\mathbb V^u_{\iota\iota't}/\sum_t\sum_\iota\mathbb V^u_{\iota\iota t}$. Under constant, independent or switchback timing,
> $$
> \frac{N\cdot\mathrm{MSE}(\hat\tau^i_{OLS})-\sigma^2_{OLS}}{N\cdot\mathrm{MSE}(\hat\tau^g_{OLS})-\sigma^2_{OLS}}\lesssim\frac{(r+1)^2}{\eta},
> $$
> and under Assumption 2.1 the cluster ratio is $O\big(\sum_j\sum_{\iota,\iota'\in\mathcal C_j\cup\mathcal N_{\mathcal C_j}}\mathbb V^u_{\iota\iota'}/\sum_{\iota,\iota'}\mathbb V^u_{\iota\iota'}\big)$. If indirect effects are weak (e.g. $\Gamma_{\iota t}=O(R^{-1/2})$) or state noise is correlated only within neighbourhoods, $\sigma^2_{OLS}$ is negligible, and with bounded covariances $\mathrm{MSE}(\hat\tau^i_{OLS})/\mathrm{MSE}(\hat\tau^g_{OLS})=O(r^2/R)$ and $\mathrm{MSE}(\hat\tau^c_{OLS})/\mathrm{MSE}(\hat\tau^g_{OLS})=O(c/R+mr^2/R^2)$.

^yang2024-thm32

> [!theorem] Theorem 3.4: DRL ratios in the dynamic setting (Yang et al 2024)
> Assume bounded rewards and density ratios and finite fold estimates (Assumption 3.3), $m_\iota=(n_\iota^{-1}\sum_{k\in\mathcal N_\iota}O_{kt},n_\iota^{-1}\sum_{k\in\mathcal N_\iota}A_{kt})$, $r$ finite, and noise covariances $C_{\iota_1\iota_2t}$ nonnegative with a substantial share clearly positive. With $\sigma^2_{DRL}=\mathrm{Var}\{\sum_\iota(Q_{\iota1}(\mathbf 1_{RM})-Q_{\iota1}(\mathbf 0_{RM}))\}$, as $N\to\infty$ the individual/global ratio of $N\cdot\mathrm{MSE}-\sigma^2_{DRL}$ is printed as $O(r2^r/R^2)$, and under Assumption 2.3 the cluster/global ratio is $O\big(\frac{cr\,r_c2^{r_c}}{\nu_1}+\frac{cr}{\nu_2}\big)$.

^yang2024-thm34

Asymptotic normality for finite $M$ is Theorem S.4 (supplement); the testing results are omitted from the main text, and the individual-vs-cluster patterns of the static case carry over.

## Examples

*Interpretive illustration, not from the paper.* In a weekly geo test of a media campaign, let $O$ be a market's brand-search volume. Model (13) says this week's spend lifts this week's sales directly ($\gamma$) and lifts next week's search volume ($\Gamma$), which lifts next week's sales through $\beta$. A switchback that alternates weeks and reads only same-week contrasts captures $\gamma+\theta$ and misses $c^\top(\Gamma+\Theta)$; Proposition 3.1 adds the missing piece back by modelling the state.

## Connections

- Temporal designs are those of [[Switchback Experiment Design and Analysis]]; the paper adds the spatial layer and correlated spatial noise.
- [[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator]] handles the same problem design-based, without a state model, by truncating to cells with a stable recent exposure history.
- The direct-plus-carryover split is the experimental counterpart of adstock in [[Carryover (Adstock) Functional Forms]].
- Q-functions, backward induction and density ratios: [[Dynamic Treatment Regimes Framework]], [[Q - A Map of Sequential Decision Methods from Bandits to RLHF]].

## See Also

- [[Yang et al 2024 - Spatially Randomized Designs - Overview]]
- [[Q - How Adstock Breaks Switchback and Sequential Test Assumptions]]
