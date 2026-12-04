---
title: "Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds"
tags:
  - source/ingested
  - topic/causal-sensitivity
  - type/theorem
  - doc/paper
source: "[[raw/2611.37514 Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion.md]]"
source_location: "Sec. 3.4, Cor. 3.3, Props. 3.4-3.5, pp. 9-10; Web Appendix A (Prop. A.1), p. 20; Web Appendix C.3-C.4, pp. 23-25"
date_ingested: 2026-12-03
folder: "Applied Bayesian Model Families/Causal Sensitivity and Mediation/Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion"
doc_type: paper
status: ingested
depends_on:
  - "[[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]]"
used_by:
  - "[[Dimitriou 2026 - Bias Identification and Tipping Points]]"
  - "[[Dimitriou 2026 - Simulation and PIONEER 6 Application]]"
  - "[[Dimitriou 2026 - Discussion Limitations and Marketing Use]]"
aliases:
  - observational shift bound
  - Causal-ICM variance floor
  - trial-only plus shift decomposition
---

# Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds

> [!summary]
> With trial data, the Causal-ICM posterior of the causal surface is the trial-only posterior plus a mean shift $C(x_*;\rho)=\rho\,q\Sigma_{\mathrm{eo}}^{-1}r_{\mathrm o}$ and minus a variance reduction $R(x_*;\rho)=\rho^2q\Sigma_{\mathrm{eo}}^{-1}q^\top\ge0$ (Corollary 3.3). Proposition 3.4 shows the shift stays $O_{P}(\rho\sqrt{V_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*)})$ as $n_{\mathrm o}\to\infty$, uniformly over observational designs; Proposition 3.5 shows $V_{\mathrm e\mid\mathcal D}\ge(1-\rho^2)V_{\mathrm e\mid\mathcal D_{\mathrm e}}$. The same bounds hold after integrating over a target covariate distribution (Appendix A), so they apply to the ATE.

## Overview

The worry with pooling a huge observational study into a small trial is that the observational likelihood dominates and produces overconfident, confounded estimates. This note collects the results that bound how much damage (or help) the observational data can do at a given $\rho$: how far they can move the mean and how much uncertainty they can remove.

## Main Content

### Decomposition

> [!theorem] Corollary 3.3: Posterior of the experimental surface (Dimitriou 2026)
> Under Causal-ICM, $\mu_{\mathrm e}(x_*)\mid\mathcal D\sim\mathcal N(m_{\mathrm e\mid\mathcal D}(x_*),V_{\mathrm e\mid\mathcal D}(x_*))$ with
> $$
> m_{\mathrm e\mid\mathcal D}(x_*)=m_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*)+\rho\,q(x_*)\Sigma_{\mathrm{eo}}^{-1}r_{\mathrm o},\qquad
> V_{\mathrm e\mid\mathcal D}(x_*)=V_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*)-\rho^2q(x_*)\Sigma_{\mathrm{eo}}^{-1}q(x_*)^\top,
> $$
> where $m_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*)=k(x_*,X_{\mathrm e})\Sigma_{\mathrm e}^{-1}y_{\mathrm e}$ and $V_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*)=k(x_*,x_*)-k'(x_*,x_*)$ are the trial-only posterior mean and variance.

^thm-dimitriou-trial-plus-shift

Proof: the first component of the bivariate normal in [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior|Proposition 3.1]]. In the paper's notation,

$$
m_{\mathrm e\mid\mathcal D}=m_{\mathrm e\mid\mathcal D_{\mathrm e}}+C(x_*;\rho),\qquad V_{\mathrm e\mid\mathcal D}=V_{\mathrm e\mid\mathcal D_{\mathrm e}}-R(x_*;\rho),
$$

with $C(x_*;\rho)=\rho\,q(x_*)\Sigma_{\mathrm{eo}}^{-1}r_{\mathrm o}$ and $R(x_*;\rho)=\rho^2q(x_*)\Sigma_{\mathrm{eo}}^{-1}q(x_*)^\top\ge0$. The shift pulls the trial-only mean toward the observational outcomes in proportion to what they reveal about $\mu_{\mathrm e}(x_*)$ once the trial is conditioned on: $r_{\mathrm o}$ is the part of $y_{\mathrm o}$ the trial does not predict, weighted by its posterior covariance with $\mu_{\mathrm e}(x_*)$. $R$ is larger when observational covariates lie close to $x_*$ and are poorly covered by the trial.

### Bounded mean shift

> [!theorem] Proposition 3.4: Bounds on the observational shift (Dimitriou 2026)
> Fix $\mathcal D_{\mathrm e}$, $x_*$, arm $a$ and $\rho\in[0,1]$. Let $\mathcal H_k$ be the RKHS of $k$, $P_{\mathrm o}^\star$ the true observational sampling law, $\mu_{\mathrm o}(x)=\mathbb E^\star[Y\mid X=x,A=a,S=\mathrm o]$ the observational regression under it, and $\varepsilon_{\mathrm o}=y_{\mathrm o}-\mu_{\mathrm o}(X_{\mathrm o})$. Assume
> - **(B1)** $\mu_{\mathrm o}\in\mathcal H_k$;
> - **(B2)** the errors $\varepsilon_{\mathrm o}$ are i.i.d. with finite variance $\sigma_\varepsilon^2$ and independent of $(X_{\mathrm o},\mathcal D_{\mathrm e})$.
>
> If $\rho>0$ and $V_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*)>0$, then
> $$
> C(x_*;\rho)=O_{P_{\mathrm o}^\star}\Big(\rho\sqrt{V_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*)}\Big)\quad\text{as } n_{\mathrm o}\to\infty,
> $$
> conditional on the fixed trial and uniformly over observational designs. If $\rho=0$ or $V_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*)=0$, then $C(x_*;\rho)=0$ for every observational outcome vector.

^thm-dimitriou-shift-bound

**Proof sketch (Web Appendix C.3).** Write $K_{st}=k(X_s,X_t)$.
1. *Variance reduction.* With $T=K_{\mathrm{oe}}\Sigma_{\mathrm e}^{-1}K_{\mathrm{eo}}\succeq0$ and $S_0=K_{\mathrm{oo}}-T+\sigma^2I$ (a Schur complement, so PSD), $\Sigma_{\mathrm{eo}}=S_0+(1-\rho^2)T\succeq S_0\succeq\sigma^2I$. A second Schur-complement argument at $\rho=1$ gives $qS_0^{-1}q^\top\le V$, hence $0\le R\le\rho^2qS_0^{-1}q^\top\le\rho^2V$ (Eq. 2). Cauchy-Schwarz gives $|C|\le\sqrt R\,(r_{\mathrm o}^\top\Sigma_{\mathrm{eo}}^{-1}r_{\mathrm o})^{1/2}$.
2. *Bias part.* Under (B1), $h=\mu_{\mathrm o}-\rho\,m_{\mathrm e\mid\mathcal D_{\mathrm e}}\in\mathcal H_k$, and $B_h^2=\|h\|_{\mathcal H_k}^2+\sigma^{-2}\|h(X_{\mathrm e})\|_2^2$ is finite and independent of $X_{\mathrm o}$ and $n_{\mathrm o}$. Splitting $r_{\mathrm o}=b+\varepsilon_{\mathrm o}$ with $b=h(X_{\mathrm o})$, the reproducing property and Cauchy-Schwarz give $b^\top\Sigma_{\mathrm{eo}}^{-1}b\le B_h^2$, so $|wb|\le\sqrt R\,B_h$.
3. *Noise part.* By (B2), $\operatorname{Var}(w\varepsilon_{\mathrm o})\le(\sigma_\varepsilon^2/\sigma^2)R$.
4. *Combine.* $\{\mathbb E^\star[C^2\mid X_{\mathrm o},\mathcal D_{\mathrm e}]\}^{1/2}\le\sqrt R\,(B_h^2+\sigma_\varepsilon^2/\sigma^2)^{1/2}\le\rho\sqrt V\,(B_h^2+\sigma_\varepsilon^2/\sigma^2)^{1/2}$, and Markov's inequality gives $P_{\mathrm o}^\star(|C|>t\rho\sqrt V)\le(B_h^2+\sigma_\varepsilon^2/\sigma^2)/t^2$, free of $n_{\mathrm o}$ and $X_{\mathrm o}$.

**Interpretation (paper).** The root-mean-square change in the posterior mean at $x_*$ is bounded uniformly as the observational sample grows; its scale is $\rho$ times the trial-only posterior standard deviation, with a multiplier that grows with the discrepancy $B_h$ between the observational regression and the trial-based prediction and with the noise ratio $\sigma_\varepsilon^2/\sigma^2$. Large discrepancies can still move the mean substantially. Unmeasured confounding affects the bound through $\mu_{\mathrm o}$, hence through the bias term, even with independent errors.

**Remark (Gaussian predictive law).** If $y_{\mathrm o}\mid X_{\mathrm o},\mathcal D_{\mathrm e}$ follows the Causal-ICM predictive law at the analysis $\rho$, then $C(x_*;\rho)\mid X_{\mathrm o},\mathcal D_{\mathrm e}\sim\mathcal N(0,R(x_*;\rho))$, so for $0<\alpha<1$, $\Pr(|C|\le z_{1-\alpha/2}\,\rho\sqrt{V_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*)})\ge1-\alpha$. Before seeing observational outcomes, the updated mean averages to the trial-only mean, and the variance removed ($R$) is exactly the predictive variance of the shift: a design that removes more uncertainty also allows a larger expected shift.

### Bounded variance reduction

> [!theorem] Proposition 3.5: Posterior variance bound (Dimitriou 2026)
> For $\rho\in(0,1)$,
> $$
> V_{\mathrm e\mid\mathcal D}(x_*)\ge(1-\rho^2)\,V_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*).
> $$

^thm-dimitriou-variance-floor

Proof (Web Appendix C.4): from $V_{\mathrm e\mid\mathcal D}=V_{\mathrm e\mid\mathcal D_{\mathrm e}}-R$ and $R\le\rho^2V_{\mathrm e\mid\mathcal D_{\mathrm e}}$ (Eq. 2). The paper attributes this bound to the earlier Causal-ICM paper (Dimitriou et al. 2026). Since also $R\ge0$,

$$
(1-\rho^2)V_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*)\le V_{\mathrm e\mid\mathcal D}(x_*)\le V_{\mathrm e\mid\mathcal D_{\mathrm e}}(x_*).
$$

So observational data remove at most a fraction $\rho^2$ of the trial-only variance; the bound is $0$ at $\rho=1$, $V_{\mathrm e\mid\mathcal D_{\mathrm e}}$ at $\rho=0$, and does not depend on $n_{\mathrm o}$: the variance does not go to $0$ as $n_{\mathrm o}\to\infty$. The paper's example: at $\rho=1/2$ at least three quarters of the trial-only variance remains. The actual reduction can be smaller, depending on where the observational covariates sit.

### Integrating over a target population (Appendix A)

Under A6, $\mathbb E_{X\sim P}[\nu_{\mathrm e}(X,a)]=\mathbb E_{X\sim P}[\nu_{\mathrm o}(X,a)]$. The target-population estimate is $\int m_{\mathrm e\mid\mathcal D}\,dP=\int m_{\mathrm e\mid\mathcal D_{\mathrm e}}\,dP+\int C(x;\rho)\,dP$, and similarly $\int V_{\mathrm e\mid\mathcal D}\,dP=\int V_{\mathrm e\mid\mathcal D_{\mathrm e}}\,dP-\int R\,dP$.

> [!theorem] Proposition A.1: Integrated variance bound (Dimitriou 2026)
> For $\rho\in(0,1)$,
> $$
> \int_{\mathcal X}V_{\mathrm e\mid\mathcal D}(x)\,dP(x)\ge(1-\rho^2)\int_{\mathcal X}V_{\mathrm e\mid\mathcal D_{\mathrm e}}(x)\,dP(x),
> $$
> and, since $\int R\,dP\ge0$, $\int V_{\mathrm e\mid\mathcal D}\,dP\le\int V_{\mathrm e\mid\mathcal D_{\mathrm e}}\,dP$.

^thm-dimitriou-integrated-variance-bound

Proof: integrate Proposition 3.5 pointwise against $P$.

## Examples

> [!example] Example: How much can a huge observational study help?
> Suppose the trial-only posterior SD of the ATE is $0.20$. With $\rho=0.8$, Proposition 3.5 allows the variance to fall to at least $(1-0.64)(0.04)=0.0144$, i.e. SD $0.12$, however large $n_{\mathrm o}$ is. With $\rho=0.5$ the floor is SD $0.20\sqrt{0.75}=0.173$. A team that believes the observational panel only moderately ($\rho\approx0.5$) should not expect it to cut the trial's interval width by more than about 13%. (The pointwise statement is used here for illustration; for an ATE, the relevant quantity is the posterior variance of the integrated functional of Appendix B, which this note does not bound beyond Proposition A.1.)

## Connections

- Compare the Stein-shrinkage guarantee of [[Rosenman 2020 - Unbiased Risk Estimate and Common Shrinkage]]: there the data choose the shrinkage; here $\rho$ is swept and the guarantee is a bound on influence.
- Power-likelihood and tempering approaches (Lin, Tarp & Evans 2025, cited by the paper) also cap the influence of the observational data; Causal-ICM does it through the prior correlation.
- RKHS background: [[Gaussian Process Regression]].

## See Also

- [[Dimitriou 2026 - Bias Identification and Tipping Points]]
- [[Dimitriou 2026 - Simulation and PIONEER 6 Application]] — the bounds in action: the posterior mean moves sharply between $\rho=1$ and $\rho=0.99$ and is nearly flat below.
