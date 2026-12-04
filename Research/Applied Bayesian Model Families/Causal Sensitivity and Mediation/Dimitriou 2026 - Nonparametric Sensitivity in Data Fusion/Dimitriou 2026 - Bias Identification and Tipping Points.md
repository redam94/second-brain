---
title: "Dimitriou 2026 - Bias Identification and Tipping Points"
tags:
  - source/ingested
  - topic/causal-sensitivity
  - type/theorem
  - doc/paper
source: "[[raw/2611.37514 Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion.md]]"
source_location: "Sec. 3.5, Prop. 3.6, pp. 10-11; Web Appendix B, pp. 20-21; Web Appendix C.5, pp. 25-26"
date_ingested: 2026-12-03
folder: "Applied Bayesian Model Families/Causal Sensitivity and Mediation/Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion"
doc_type: paper
status: ingested
depends_on:
  - "[[Dimitriou 2026 - Setup Assumptions and Confounding Bias]]"
  - "[[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]]"
  - "[[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]]"
used_by:
  - "[[Dimitriou 2026 - Simulation and PIONEER 6 Application]]"
  - "[[Dimitriou 2026 - Discussion Limitations and Marketing Use]]"
aliases:
  - Causal-ICM tipping point
  - posterior of the confounding bias
  - rho tipping point analysis
---

# Dimitriou 2026 - Bias Identification and Tipping Points

> [!summary]
> With a trial and Assumptions A1-A7, the OSM's average discrepancy $\Delta_{\mathrm{OSM}}(a)$, unidentified in a single observational study, equals $-\int d(x,a)\,dP(x\mid S=\mathrm o)$ and is identified; under Causal-ICM the bias $d(x_*,a)$ has the Gaussian posterior $\mathcal N(m_{\mathrm o\mid\mathcal D}-m_{\mathrm e\mid\mathcal D},\,V_{\mathrm o\mid\mathcal D}+V_{\mathrm e\mid\mathcal D}-2C_{\mathrm{eo}\mid\mathcal D})$ (Proposition 3.6). Appendix B turns the posterior surfaces into a credible interval $[L_\alpha(\rho),U_\alpha(\rho)]$ for the ATE at each $\rho$ and defines the tipping point $\rho^*$ as a value where an endpoint touches zero, found by a grid search and bisection.

## Overview

Two outputs make Causal-ICM a sensitivity analysis rather than just a fusion estimator: a posterior for the confounding bias itself, and a rule for reading the whole $\rho$-curve. This note covers both.

## Main Content

### Identification of the bias

For arm $a$, define the OSM discrepancy in the observational study,

$$
\Delta_{\mathrm{OSM}}(a)=\int\{\mu_{\mathrm o}(x,u,a)-\mu_{\mathrm o}(x,a)\}\,dP(x,u\mid S=\mathrm o).
$$

> [!theorem] Proposition 3.6: Identification and posterior of the confounding bias (Dimitriou 2026)
> Fix $a\in\{0,1\}$ and suppose A1-A7 hold. Then
> $$
> \Delta_{\mathrm{OSM}}(a)=-\int d(x,a)\,dP(x\mid S=\mathrm o).
> $$
> Under Causal-ICM, for any test point $x_*$,
> $$
> d(x_*,a)\mid\mathcal D\sim\mathcal N\Big(m_{\mathrm o\mid\mathcal D}(x_*)-m_{\mathrm e\mid\mathcal D}(x_*),\;V_{\mathrm o\mid\mathcal D}(x_*)+V_{\mathrm e\mid\mathcal D}(x_*)-2C_{\mathrm{eo}\mid\mathcal D}(x_*)\Big).
> $$

^thm-dimitriou-bias-posterior

**Proof sketch (Web Appendix C.5).** Split $\Delta_{\mathrm{OSM}}(a)$ into (1) $\int\mathbb E[Y\mid X=x,U=u,A=a,S=\mathrm o]\,dP(x,u\mid S=\mathrm o)$ minus (2) $\int\mathbb E[Y\mid X=x,A=a,S=\mathrm o]\,dP(x,u\mid S=\mathrm o)$. Term (2) integrates out $u$ and equals $\int\mu_{\mathrm o}(x,a)\,dP(x\mid S=\mathrm o)$, identified by A5. Term (1), by A1, A4 and A5 and iterated expectation, is $\int\mathbb E[Y(a)\mid X=x,S=\mathrm o]\,dP(x\mid S=\mathrm o)$, the mean of $Y(a)$ in the observational population; A6 replaces $S=\mathrm o$ with $S=\mathrm e$ inside the expectation and A1-A3 with A7 make it $\int\mu_{\mathrm e}(x,a)\,dP(x\mid S=\mathrm o)$. Subtracting gives $\Delta_{\mathrm{OSM}}(a)=\int\{\mu_{\mathrm e}-\mu_{\mathrm o}\}\,dP(x\mid S=\mathrm o)=-\int d\,dP$. Finally $d(x_*,a)=\mu_{\mathrm o}(x_*)-\mu_{\mathrm e}(x_*)$ is a linear function of the bivariate normal of [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior|Proposition 3.1]].

**Interpretation.** In the observational-only OSM, $\Delta_{\mathrm{OSM}}(a)$ is bounded by $\delta$; here it is learned from the data. $\rho=1$ forces $\mu_{\mathrm o}=\mu_{\mathrm e}$ and $d\equiv0$; smaller $\rho$ allows larger discrepancies. Under arm-specific independence, the posterior of $D(x_*)=d(x_*,1)-d(x_*,0)$ is Gaussian with mean the difference of the arm-specific posterior means and variance the sum of their posterior variances.

### Tipping-point analysis (Appendix B)

Fix $\rho$ and arm $a$. Let the posterior experimental surface have mean $m_{\mathrm e\mid\mathcal D}(x;\rho,a)$ and covariance $K_{\mathrm e\mid\mathcal D}(x,x';\rho,a)$. For a target distribution $P$ define $\psi(\rho;a)=\int\mu_{\mathrm e}(x;\rho,a)\,dP(x)$. As a linear functional of a GP,

$$
\psi(\rho;a)\mid\mathcal D\sim\mathcal N\big(\mu_\psi(\rho;a),\sigma_\psi^2(\rho;a)\big),\quad
\mu_\psi=\int m_{\mathrm e\mid\mathcal D}\,dP,\quad
\sigma_\psi^2=\iint K_{\mathrm e\mid\mathcal D}(x,x')\,dP(x)\,dP(x').
$$

With independently modelled arm-specific surfaces, the ATE functional $\Psi(\rho)=\psi(\rho;1)-\psi(\rho;0)$ satisfies $\Psi(\rho)\mid\mathcal D\sim\mathcal N(\mu_\Psi(\rho),\sigma_\Psi^2(\rho))$ with $\mu_\Psi=\mu_\psi(\rho;1)-\mu_\psi(\rho;0)$ and $\sigma_\Psi^2=\sigma_\psi^2(\rho;1)+\sigma_\psi^2(\rho;0)$. The two-sided $100(1-\alpha)\%$ credible interval is

$$
L_\alpha(\rho)=\mu_\Psi(\rho)-z_{1-\alpha/2}\sigma_\Psi(\rho),\qquad U_\alpha(\rho)=\mu_\Psi(\rho)+z_{1-\alpha/2}\sigma_\Psi(\rho).
$$

> [!definition] Definition: Tipping point (Dimitriou 2026, Web Appendix B)
> The set of tipping points is
> $$
> \mathcal T=\{\rho\in[0,1]:L_\alpha(\rho)=0\ \text{or}\ U_\alpha(\rho)=0\}.
> $$
> With one tipping point it is written $\rho^*$; with several, each is reported with the conclusion on either side. If the interval excludes zero only for $\rho>\rho^*$, $\rho^*$ is the degree of borrowing above which the posterior supports a nonzero effect; if only for $\rho<\rho^*$, borrowing beyond $\rho^*$ removes that support. For a negative effect the relevant endpoint is $U_\alpha$; for a positive one, $L_\alpha$.

^def-dimitriou-tipping-point

**Computation.** Evaluate $\mu_\Psi(\rho)$ and $\sigma_\Psi(\rho)$ on a grid over $[0,1]$, locate sign changes in $L_\alpha$ or $U_\alpha$, and refine by bisection; $L_\alpha,U_\alpha$ are continuous in $\rho$ wherever the covariance matrices are positive definite. For an empirical $P$ with points $\tilde x_1,\dots,\tilde x_M$ and weights $w_i$ summing to one,

$$
\mu_\psi(\rho;a)=w^\top m_{\mathrm e\mid\mathcal D},\qquad \sigma_\psi^2(\rho;a)=w^\top K_{\mathrm e\mid\mathcal D}\,w,
$$

with $m_{\mathrm e\mid\mathcal D}$ and $K_{\mathrm e\mid\mathcal D}$ the posterior mean vector and covariance matrix at the target points.

The paper's reporting recommendation (Sec. 5): report the whole curve in $\rho$ from the trial-only analysis ($\rho=0$) to full pooling ($\rho=1$), with any tipping point, rather than deciding whether to pool.

## Examples

> [!example] Example: Finding $\rho^*$ on a grid
> Suppose a fusion analysis gives $\mu_\Psi(\rho)$ and $\sigma_\Psi(\rho)$ at $\rho=1,0.95,0.9,0.85$ of $(1.00,0.20)$, $(0.85,0.25)$, $(0.75,0.30)$, $(0.68,0.36)$. With $z_{0.975}=1.96$, $L_{0.05}$ is $0.61$, $0.36$, $0.16$, $-0.03$. The sign change lies in $(0.85,0.90)$; bisection at $0.875$ would locate $\rho^*$. The conclusion "positive effect" holds only when the observational data are trusted above roughly $\rho=0.86$, which is the shape of the paper's simulation result ([[Dimitriou 2026 - Simulation and PIONEER 6 Application]]). These numbers are invented for illustration.

## Connections

- The tipping point plays the role of the robustness value in [[Cinelli Hazlett 2020 - Robustness Value and Extreme Scenarios]] and of the "implied $\Gamma$" in [[Rosenman 2020 - Sensitivity Analysis and Implied Gamma]]: a single number saying how much violation the conclusion tolerates.
- Bias identified by a trial, then used to correct observational estimates, is the idea behind the Kallus et al. (2018) and Wu & Yang (2022) estimators the paper cites; Causal-ICM gives it a posterior.
- [[Degtiar 2023 - Doubly Robust and Combined Methods]] reviews frequentist combined estimators for trial plus observational data.

## See Also

- [[Dimitriou 2026 - Setup Assumptions and Confounding Bias]] — definition of $d(x,a)$ and $D(x)$.
- [[Unidentified Parameters - Keeping the Answer on the Question]]
