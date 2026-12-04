---
title: "Dimitriou 2026 - Causal-ICM Prior and Joint Posterior"
tags:
  - source/ingested
  - topic/causal-sensitivity
  - type/method
  - doc/paper
source: "[[raw/2611.37514 Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion.md]]"
source_location: "Sec. 3.1-3.2, Prop. 3.1, pp. 6-7; Web Appendix C.1, pp. 21-22"
date_ingested: 2026-12-03
folder: "Applied Bayesian Model Families/Causal Sensitivity and Mediation/Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion"
doc_type: paper
status: ingested
depends_on:
  - "[[Dimitriou 2026 - Setup Assumptions and Confounding Bias]]"
  - "[[Gaussian Process Regression]]"
used_by:
  - "[[Dimitriou 2026 - Observational-Only Posterior and the OSM]]"
  - "[[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]]"
  - "[[Dimitriou 2026 - Bias Identification and Tipping Points]]"
  - "[[Dimitriou 2026 - Simulation and PIONEER 6 Application]]"
aliases:
  - Causal-ICM
  - rho-coupled joint prior
  - intrinsic coregionalization model for data fusion
---

# Dimitriou 2026 - Causal-ICM Prior and Joint Posterior

> [!summary]
> Causal-ICM writes the trial surface as $\mu_{\mathrm e}=u_1$ and the observational regression as $\mu_{\mathrm o}=\rho u_1+\sqrt{1-\rho^2}\,u_2$ with $u_1,u_2$ i.i.d. $\mathcal{GP}(0,k)$, so the coregionalisation matrix is the $2\times2$ correlation matrix with off-diagonal $\rho\in[0,1]$. Proposition 3.1 gives the joint posterior of $(\mu_{\mathrm e}(x_*),\mu_{\mathrm o}(x_*))$ in closed form for any $\rho$, obtained by conditioning on the trial outcomes first and then on the residualised observational outcomes $r_{\mathrm o}$.

## Overview

The sensitivity parameter must be something a model can carry all the way to a posterior. Causal-ICM chooses the prior correlation between two Gaussian processes, one per study, for each treatment arm separately. Large $\rho$ says "the observational regression is nearly the causal surface"; small $\rho$ lets them drift apart. Everything downstream (the observational-only posterior, the fusion bounds, the bias posterior) is read off Proposition 3.1.

## Main Content

### Multi-task GP preliminaries (Sec. 3.1)

For each arm (index dropped), $\boldsymbol\mu=(\mu_{\mathrm e}(x),\mu_{\mathrm o}(x))^\top\sim\mathcal{GP}(\mathbf 0,K)$ with a matrix-valued kernel $K:\mathcal X\times\mathcal X\to\mathbb R^{2\times2}$, $K_{ss'}(x,x')=\operatorname{Cov}\{\mu_s(x),\mu_{s'}(x')\}$. The off-diagonal blocks $K_{\mathrm{eo}},K_{\mathrm{oe}}$ encode how much the studies share. The observation model is Gaussian,

$$
y_{\mathrm e,i}=\mu_{\mathrm e}(x_i)+\varepsilon_{\mathrm e,i},\qquad y_{\mathrm o,j}=\mu_{\mathrm o}(x_j)+\varepsilon_{\mathrm o,j},\qquad \varepsilon\sim\mathcal N(0,\sigma^2),
$$

with a common noise variance across studies for simplicity. The Intrinsic Coregionalization Model (ICM) writes each task as a linear combination of $Q$ shared independent latent functions $u_q\sim\mathcal{GP}(0,k)$: $\mu_s(x)=\sum_q\alpha_{s,q}u_q(x)$, giving the separable kernel $K(x,x')=B\otimes k(x,x')$ with $B_{ss'}=\sum_q\alpha_{s,q}\alpha_{s',q}$. The paper sets $Q=2$.

> [!definition] Definition: Causal-ICM prior (Dimitriou 2026, Sec. 3.2)
> Fix the ICM coefficients as
> $$
> \begin{pmatrix}\alpha_{\mathrm e,1}&\alpha_{\mathrm e,2}\\ \alpha_{\mathrm o,1}&\alpha_{\mathrm o,2}\end{pmatrix}=\begin{pmatrix}1&0\\ \rho&\sqrt{1-\rho^2}\end{pmatrix},\qquad \rho\in[0,1],
> $$
> so that $\mu_{\mathrm e}(x)=u_1(x)$ and $\mu_{\mathrm o}(x)=\rho\,u_1(x)+\sqrt{1-\rho^2}\,u_2(x)$, and the coregionalisation matrix is the correlation matrix $B=\begin{pmatrix}1&\rho\\ \rho&1\end{pmatrix}$. $\rho$ is the pointwise prior correlation between the experimental and observational outcome functions at every $x$.

^def-causal-icm

### Joint posterior

Write $\mathcal D=(y_{\mathrm e},X_{\mathrm e},y_{\mathrm o},X_{\mathrm o})$ and let $x_*$ be a test point.

> [!theorem] Proposition 3.1: Joint posterior of $\boldsymbol\mu(x_*)$ under Causal-ICM (Dimitriou 2026)
> Let
> $$
> \Sigma_{\mathrm e}=k(X_{\mathrm e},X_{\mathrm e})+\sigma^2I,\qquad \Sigma_{\mathrm{eo}}=k(X_{\mathrm o},X_{\mathrm o})-\rho^2k(X_{\mathrm o},X_{\mathrm e})\Sigma_{\mathrm e}^{-1}k(X_{\mathrm e},X_{\mathrm o})+\sigma^2I,
> $$
> $$
> r_{\mathrm o}=y_{\mathrm o}-\rho\,k(X_{\mathrm o},X_{\mathrm e})\Sigma_{\mathrm e}^{-1}y_{\mathrm e},\qquad k'(x_*,x)=k(x_*,X_{\mathrm e})\Sigma_{\mathrm e}^{-1}k(X_{\mathrm e},x),
> $$
> $$
> q(x_*)=k(x_*,X_{\mathrm o})-k'(x_*,X_{\mathrm o}),\qquad a_{\mathrm o}(x_*)=k(x_*,X_{\mathrm o})-\rho^2k'(x_*,X_{\mathrm o}).
> $$
> Then $\boldsymbol\mu(x_*)\mid\mathcal D$ is bivariate normal with
> $$
> \begin{aligned}
> m_{\mathrm e\mid\mathcal D}(x_*)&=k(x_*,X_{\mathrm e})\Sigma_{\mathrm e}^{-1}y_{\mathrm e}+\rho\,q(x_*)\Sigma_{\mathrm{eo}}^{-1}r_{\mathrm o},\\
> m_{\mathrm o\mid\mathcal D}(x_*)&=\rho\,k(x_*,X_{\mathrm e})\Sigma_{\mathrm e}^{-1}y_{\mathrm e}+a_{\mathrm o}(x_*)\Sigma_{\mathrm{eo}}^{-1}r_{\mathrm o},\\
> V_{\mathrm e\mid\mathcal D}(x_*)&=k(x_*,x_*)-k'(x_*,x_*)-\rho^2q(x_*)\Sigma_{\mathrm{eo}}^{-1}q(x_*)^\top,\\
> V_{\mathrm o\mid\mathcal D}(x_*)&=k(x_*,x_*)-\rho^2k'(x_*,x_*)-a_{\mathrm o}(x_*)\Sigma_{\mathrm{eo}}^{-1}a_{\mathrm o}(x_*)^\top,\\
> C_{\mathrm{eo}\mid\mathcal D}(x_*)&=\rho\{k(x_*,x_*)-k'(x_*,x_*)\}-\rho\,q(x_*)\Sigma_{\mathrm{eo}}^{-1}a_{\mathrm o}(x_*)^\top.
> \end{aligned}
> $$

^thm-causal-icm-joint-posterior

**Proof sketch (Web Appendix C.1).** Write $m_{\mathrm e\mid\mathcal D_{\mathrm e}}=k(x_*,X_{\mathrm e})\Sigma_{\mathrm e}^{-1}y_{\mathrm e}$ and $V_{\mathrm e\mid\mathcal D_{\mathrm e}}=k(x_*,x_*)-k'(x_*,x_*)$ for the trial-only posterior. The vector $(\mu_{\mathrm e}(x_*),\mu_{\mathrm o}(x_*),y_{\mathrm o})$ is jointly Gaussian with $y_{\mathrm e}$; its prior covariances follow from $\operatorname{Cov}(\mu_s(x),\mu_{s'}(x'))=B_{ss'}k(x,x')$, e.g. $\operatorname{Cov}(\mu_{\mathrm o}(x_*),y_{\mathrm e})=\rho k(x_*,X_{\mathrm e})$ and $\operatorname{Cov}(y_{\mathrm o},y_{\mathrm e})=\rho k(X_{\mathrm o},X_{\mathrm e})$. Conditioning on $y_{\mathrm e}$ gives means $(m_{\mathrm e\mid\mathcal D_{\mathrm e}},\rho m_{\mathrm e\mid\mathcal D_{\mathrm e}})$, cross-covariances with $y_{\mathrm o}$ equal to $\rho q$ and $a_{\mathrm o}$, and $\operatorname{Var}(y_{\mathrm o}\mid y_{\mathrm e})=\Sigma_{\mathrm{eo}}\succeq\sigma^2I$ (invertible); the residual is $y_{\mathrm o}-\mathbb E[y_{\mathrm o}\mid y_{\mathrm e}]=r_{\mathrm o}$. Conditioning again on $y_{\mathrm o}$ adds $(\rho q,a_{\mathrm o})^\top\Sigma_{\mathrm{eo}}^{-1}r_{\mathrm o}$ to the mean and subtracts $(\rho q,a_{\mathrm o})^\top\Sigma_{\mathrm{eo}}^{-1}(\rho q,a_{\mathrm o})$ from the covariance; reading off entries gives the proposition.

The paper stresses that once the causal quantities are identified under its assumptions, Proposition 3.1 is a purely statistical result: it follows from the prior and the Gaussian likelihood with no further causal assumptions.

### Reading the formulas

- $r_{\mathrm o}$ is the part of the observational outcomes that the trial does not already predict (scaled by $\rho$).
- $q(x_*)$ is the posterior covariance, given the trial alone, between $\mu_{\mathrm e}(x_*)$ and the latent function at the observational inputs: large when observational covariates sit near $x_*$ in a region the trial covers poorly.
- At $\rho=0$ the trial block reduces to the trial-only GP; at $\rho=1$, $\mu_{\mathrm o}=\mu_{\mathrm e}$ and both datasets are pooled into one GP.
- Hyperparameters of $k$ and $\sigma^2$ are fixed at plug-in values in the paper (Sec. 4), so credible bands are conditional on them as well as on $\rho$.

## Examples

> [!example] Example: One trial and one observational outcome at the same point
> Put all inputs at $x_*$ with $k(x_*,x_*)=1$, $\sigma^2=1$, trial outcome $y_{\mathrm e}=1$ and observational outcome $y_{\mathrm o}=3$.
> - Trial only: $\Sigma_{\mathrm e}=2$, $k'=0.5$, so $m_{\mathrm e\mid\mathcal D_{\mathrm e}}=0.5$ and $V_{\mathrm e\mid\mathcal D_{\mathrm e}}=0.5$.
> - $q=1-0.5=0.5$, $\Sigma_{\mathrm{eo}}=2-0.5\rho^2$, $r_{\mathrm o}=3-0.5\rho$.
> - $\rho=1$: $m_{\mathrm e\mid\mathcal D}=0.5+0.5(2.5)/1.5=1.333$ and $V_{\mathrm e\mid\mathcal D}=0.5-0.25/1.5=0.333$, which is the pooled posterior (precision $1+2=3$, mean $4/3$).
> - $\rho=0.5$: $m_{\mathrm e\mid\mathcal D}=0.5+0.25(2.75)/1.875=0.867$ and $V_{\mathrm e\mid\mathcal D}=0.5-0.0625/1.875=0.467$, above the floor $(1-\rho^2)\times0.5=0.375$ of [[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds|Proposition 3.5]].
> - $\rho=0$: back to $0.5$ and $0.5$.
>
> The observational value pulls the trial estimate up, by an amount that grows with $\rho$.

## Connections

- Single-task GP conditioning: [[Gaussian Process Regression]]; GP priors for causal response surfaces: [[Research/Bayesian Statistics/Advanced Models/Nonparametric Causal Inference|Bayesian Non-parametric Causal Inference]].
- The two-step conditioning (trial first, then the residual $r_{\mathrm o}$) mirrors the structure of shrinkage toward a biased study in [[Rosenman 2020 - Variance-Weighted Shrinkage and Practical Estimation]], with the GP kernel replacing stratum variances.
- The paper builds on Alaa & van der Schaar (2017) and Witty et al. (2020) for GP causal models and on an earlier Causal-ICM paper by the same group (Dimitriou et al. 2026), not in the vault.

## See Also

- [[Dimitriou 2026 - Observational-Only Posterior and the OSM]] — the special case $\mathcal D_{\mathrm e}=\emptyset$.
- [[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]] — the trial-only plus shift decomposition and its bounds.
