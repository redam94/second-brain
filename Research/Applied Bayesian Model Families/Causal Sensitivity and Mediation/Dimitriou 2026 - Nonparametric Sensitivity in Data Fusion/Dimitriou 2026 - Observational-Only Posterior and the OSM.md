---
title: "Dimitriou 2026 - Observational-Only Posterior and the OSM"
tags:
  - source/ingested
  - topic/causal-sensitivity
  - type/theorem
  - doc/paper
source: "[[raw/2611.37514 Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion.md]]"
source_location: "Sec. 3.3, Eq. (1), Cor. 3.2, p. 8; Web Appendix C.2, p. 22"
date_ingested: 2026-12-03
folder: "Applied Bayesian Model Families/Causal Sensitivity and Mediation/Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion"
doc_type: paper
status: ingested
depends_on:
  - "[[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]]"
used_by:
  - "[[Dimitriou 2026 - Simulation and PIONEER 6 Application]]"
aliases:
  - Outcome Sensitivity Model
  - OSM of Bonvini et al
  - observational-only Causal-ICM posterior
---

# Dimitriou 2026 - Observational-Only Posterior and the OSM

> [!summary]
> With only observational data, the likelihood depends on $\mu_{\mathrm o}$ alone, so the causal surface is learned only through the prior link: $\mu_{\mathrm e}(x_*)\mid\mathcal D_{\mathrm o}\sim\mathcal N(\rho\,m_{\mathrm o}(x_*),\,(1-\rho^2)k(x_*,x_*)+\rho^2V_{\mathrm o}(x_*))$ (Corollary 3.2). The mean shrinks the naive observational estimate toward the prior mean by $\rho$, and the variance never falls below $(1-\rho^2)k(x_*,x_*)$, the prior variance of the confounding bias: the Bayesian counterpart of the Outcome Sensitivity Model interval $\psi(a)\pm\delta$, which also does not shrink with sample size.

## Overview

Without a trial, nothing in the data distinguishes causal from confounded association. Frequentist sensitivity analyses respond with bounds indexed by a sensitivity parameter. The Outcome Sensitivity Model (OSM) of Bonvini et al. (2022) is the closest one to Causal-ICM because both put the sensitivity on departures of the observational *outcome regression* from the causal one, not on the treatment-assignment mechanism.

## Main Content

### The OSM (Bonvini et al. 2022), as stated in the paper

Single observational study; an unmeasured $U$ gives conditional exchangeability $Y(a)\perp A\mid X,U$; SUTVA and positivity $0<P(A=a\mid X,U)<1$. With $\mu(x,a)=\mathbb E[Y\mid X=x,A=a]$ and $\mu(x,u,a)=\mathbb E[Y\mid X=x,U=u,A=a]$ the model imposes

$$
|\Delta(a)|\le\delta,\qquad \Delta(a)=\int\{\mu(x,u,a)-\mu(x,a)\}\,dP(x,u),
$$

which gives the sharp bounds $\psi(a)-\delta\le\mathbb E[Y(a)]\le\psi(a)+\delta$ with $\psi(a)=\int\mu(x,a)\,dP(x)$. So $\delta$ caps the average absolute discrepancy on the outcome scale.

### Causal-ICM with observational data only

In Causal-ICM, $\rho$ plays the role of $\delta$. Setting $\mathcal D_{\mathrm e}=\emptyset$ in [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior|Proposition 3.1]], the data $y_{\mathrm o}=\mu_{\mathrm o}(X_{\mathrm o})+\varepsilon_{\mathrm o}$ have likelihood

$$
p(y_{\mathrm o}\mid\mu_{\mathrm e},\mu_{\mathrm o})=p(y_{\mathrm o}\mid\mu_{\mathrm o})=\mathcal N(y_{\mathrm o};\,\mu_{\mathrm o}(X_{\mathrm o}),\,\sigma^2I),
$$

so $y_{\mathrm o}\perp\mu_{\mathrm e}\mid\mu_{\mathrm o}$ (Eq. 1).

> [!theorem] Corollary 3.2: Observational-data-only posterior (Dimitriou 2026)
> Suppose only $\mathcal D_{\mathrm o}$ is observed and let $\Sigma_{\mathrm o}=k(X_{\mathrm o},X_{\mathrm o})+\sigma^2I$. The observational surface has posterior $\mu_{\mathrm o}(x_*)\mid\mathcal D_{\mathrm o}\sim\mathcal N(m_{\mathrm o}(x_*),V_{\mathrm o}(x_*))$ with
> $$
> m_{\mathrm o}(x_*)=k(x_*,X_{\mathrm o})\Sigma_{\mathrm o}^{-1}y_{\mathrm o},\qquad V_{\mathrm o}(x_*)=k(x_*,x_*)-k(x_*,X_{\mathrm o})\Sigma_{\mathrm o}^{-1}k(X_{\mathrm o},x_*).
> $$
> Under Causal-ICM the experimental (causal) surface has posterior
> $$
> \mu_{\mathrm e}(x_*)\mid\mathcal D_{\mathrm o}\sim\mathcal N\big(\rho\,m_{\mathrm o}(x_*),\;(1-\rho^2)k(x_*,x_*)+\rho^2V_{\mathrm o}(x_*)\big).
> $$

^thm-dimitriou-obs-only-posterior

**Proof (Web Appendix C.2).** In Proposition 3.1 with $\mathcal D_{\mathrm e}=\emptyset$: $k'\equiv0$, $q=a_{\mathrm o}=k(x_*,X_{\mathrm o})$, $\Sigma_{\mathrm{eo}}=\Sigma_{\mathrm o}$, $r_{\mathrm o}=y_{\mathrm o}$. Directly: $\operatorname{Cov}(\mu_{\mathrm e}(x_*),y_{\mathrm o})=\rho\,k(x_*,X_{\mathrm o})$, so $\mathbb E[\mu_{\mathrm e}(x_*)\mid\mathcal D_{\mathrm o}]=\rho\,m_{\mathrm o}(x_*)$ and $\operatorname{Var}=k(x_*,x_*)-\rho^2k(x_*,X_{\mathrm o})\Sigma_{\mathrm o}^{-1}k(X_{\mathrm o},x_*)=(1-\rho^2)k(x_*,x_*)+\rho^2V_{\mathrm o}(x_*)$, using $k(x_*,X_{\mathrm o})\Sigma_{\mathrm o}^{-1}k(X_{\mathrm o},x_*)=k(x_*,x_*)-V_{\mathrm o}(x_*)$.

### Three consequences (parallels to the OSM)

1. **Mean.** The causal posterior mean is $\rho\,m_{\mathrm o}(x_*)$, where $m_{\mathrm o}$ is what one would report treating the regression as causal. As $\rho\to1$ the two coincide (full borrowing); as $\rho\to0$ the estimate is pulled to the prior mean.
2. **Variance floor.** If $x_*$ is in the support of the observational covariates, $n_{\mathrm o}\to\infty$ sends $V_{\mathrm o}(x_*)$ to some $c(x_*)\ge0$ ($c=0$ for the RBF kernel used in Sec. 4.1), so the causal posterior variance converges to $(1-\rho^2)k(x_*,x_*)+\rho^2c(x_*)$, positive for $\rho<1$. The term $(1-\rho^2)k(x_*,x_*)$ is the prior variance of the confounding bias given $\mu_{\mathrm o}$, which observational data cannot reduce. Smaller $\rho$ behaves like larger $\delta$.
3. **Learning only through the prior.** Because $y_{\mathrm o}\perp\mu_{\mathrm e}\mid\mu_{\mathrm o}$, $\pi(\mu_{\mathrm e}\mid\mu_{\mathrm o},\mathcal D_{\mathrm o})=\pi(\mu_{\mathrm e}\mid\mu_{\mathrm o})$: without a trial nothing is learned about $\mu_{\mathrm e}$ beyond what $\rho$ transmits from $\mu_{\mathrm o}$.

### Differences from the OSM

The OSM widens an interval around a *fixed* point estimate as $\delta$ grows. In Causal-ICM both the point estimate and the band move with $\rho$, because $\rho$ changes the posterior itself; it returns a full posterior rather than a bound. In the observational-only comparisons of Section 4 and Appendix D, the prior mean for both arms is the overall observational mean, so as $\rho\to0$ the ATE posterior is centred near zero (see [[Dimitriou 2026 - Simulation and PIONEER 6 Application]]).

## Examples

> [!example] Example: The variance floor in numbers
> Take $k(x_*,x_*)=1$ and a very large observational study so that $V_{\mathrm o}(x_*)\approx0$. Then $\operatorname{Var}(\mu_{\mathrm e}(x_*)\mid\mathcal D_{\mathrm o})\approx1-\rho^2$: $0.19$ at $\rho=0.9$, $0.75$ at $\rho=0.5$, and the prior variance $1$ at $\rho=0$. If $m_{\mathrm o}(x_*)=2$, the posterior mean is $1.8$, $1.0$ and $0$ respectively. More data never takes the posterior standard deviation below $\sqrt{1-\rho^2}$.

## Connections

- The same "variance that does not vanish with $n$" appears for any partially identified parameter: [[Unidentified Parameters - Partial Identification and Bayesian Updating]].
- Other sensitivity models: treatment-assignment bounds in [[Rosenman 2020 - Sensitivity Analysis and Implied Gamma]]; partial-$R^2$ summaries in [[Cinelli Hazlett 2020 - Robustness Value and Extreme Scenarios]]; Tukey-factorization priors in [[Franks 2019 - Flexible Sensitivity Analysis Without Observable Implications - Overview]].

## See Also

- [[Sensitivity Analysis in Observational Studies]]
- [[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]] — what changes once trial data are added.
