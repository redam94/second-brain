---
title: "Chen Lim 2026 - MMM Specification and Constrained Estimation"
tags:
  - source/ingested
  - topic/market-response
  - type/method
  - doc/paper
source: "[[raw/2611.06111 Chen Lim 2026 - When Predictive Fit Misleads.md]]"
source_location: "Sec. 4.1-4.3, Eqs. (6)-(9), Fig. 2, pp. 6-8; Appendix B.1-B.2, Eqs. (B.1)-(B.10), pp. 23-26"
date_ingested: 2026-12-03
folder: "Market Response Models/Bayesian Media Mix Modeling/Chen Lim 2026 - When Predictive Fit Misleads"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen Lim 2026 - Motivating Example Fit vs RoAS]]"
  - "[[Shape (Saturation) Effects]]"
  - "[[Carryover (Adstock) Functional Forms]]"
used_by:
  - "[[Chen Lim 2026 - RoAS-Focused Evaluation Framework]]"
  - "[[Chen Lim 2026 - Replicated Simulation Findings]]"
aliases:
  - Hill and Weibull saturation families
  - Weibull saturation curve
  - profiled constrained MLE for MMM
---

# Chen Lim 2026 - MMM Specification and Constrained Estimation

> [!summary]
> The candidate MMMs are multiplicative (log-sales) models with location-specific media coefficients, geometric adstock and one of four saturation curves: Hill or Weibull, each concave ($0<O\le1$, "C-shape") or sigmoidal ($O>1$, "S-shape"). They are fitted by bound-constrained maximum likelihood with nonnegative media effects; the linear coefficients are profiled out exactly so multi-start L-BFGS-B searches only over adstock, saturation and noise parameters. The four forms are all economically plausible but imply different average and marginal returns, especially at low spend.

## Overview

The paper keeps the candidate set deliberately narrow: every candidate shares the adstock, channels and controls and differs only in the saturation curve. That isolates the question "can sales fit choose the right response curve?" from other specification choices.

## Main Content

### Sales model (Sec. 4.1)

For location $l\in\{1,\dots,L\}$ and week $t\in\{1,\dots,T\}$ (Eq. 6):

$$
\log(y_{lt})=\beta_0+\sum_{j=2}^{L}\beta_{L,j}\mathbb 1\{l=j\}+\sum_{i=1}^{C}\Big(\beta_i+\sum_{j=2}^{L}\beta_{i,j}\mathbb 1\{l=j\}\Big)m_{i,lt}+X_{lt}'\gamma+\epsilon_{lt},\qquad \epsilon_{lt}\sim\mathcal N(0,\sigma^2)
$$

where $X_{lt}$ holds the controls (log price, discounts, macroeconomic indicators, holidays, seasonality) and $m_{i,lt}=f_{\text{sat}}(g_{\text{adstock}}(x_{i,lt};\alpha_i);K_i,O_i)$ (Eq. 7) with $x_{i,lt}$ spend in dollars.

### Adstock (Sec. 4.2.1)

> [!definition] Definition: Geometric adstock (Chen Lim 2026, Eq. 8)
> $$
> g_{\text{adstock}}(x_{i,lt};\alpha_i)=x_{i,lt}+\alpha_i\,g_{\text{adstock}}(x_{i,l(t-1)};\alpha_i),\qquad 0\le\alpha_i<1,
> $$
> initialised at $g_{\text{adstock}}(x_{i,l0};\alpha_i)=0$. A larger $\alpha_i$ means a longer-lasting effect.

^def-chen-lim-geometric-adstock

Unlike the normalised finite-window adstock of [[Carryover (Adstock) Functional Forms]], this recursion is unnormalised, so the scale of $z_{i,lt}$ grows with $\alpha_i$ and the saturation scale $K_i$ is on the dollar scale of adstocked spend.

### Saturation families (Sec. 4.2.2, App. B.1)

> [!definition] Definition: Hill and Weibull saturation (Chen Lim 2026, Eq. 9, B.1-B.6)
> For adstocked exposure $z=g_{\text{adstock}}(x;\alpha)$, scale $K>0$ and shape $O>0$:
> $$
> f_{\text{Hill}}(z;K,O)=\frac{z^{O}}{K^{O}+z^{O}},\qquad f_{\text{Weibull}}(z;K,O)=1-\exp\Big\{-\Big(\frac{z}{K}\Big)^{O}\Big\}.
> $$
> For $0<O\le1$ both are concave everywhere (**C-shape**); for $O>1$ both are sigmoidal (**S-shape**), convex at low spend then saturating. $K$ is the half-saturation point of the Hill curve ($f_{\text{Hill}}(K;K,O)=0.5$) and the point where the Weibull curve reaches $1-e^{-1}\approx0.632$.

^def-chen-lim-hill-weibull

For $O>1$ the inflection points differ:

$$
z^{\text{Hill}}_{\inf}=K\Big(\frac{O-1}{O+1}\Big)^{1/O},\qquad z^{\text{Weibull}}_{\inf}=K\Big(\frac{O-1}{O}\Big)^{1/O}.
$$

The paper lists four differences between the families: **form** (rational versus exponential), **scale** (0.5 versus about 0.632 at $z=K$), **inflection points**, and **low spend**, where the curves can differ markedly and so imply different marginal RoAS. It attaches typical uses: Hill S for brand campaigns needing a threshold of awareness, Hill C for direct-response channels, Weibull C for mature channels such as search. The choice between them "should be guided by the data and, where available, by agreement with RoAS benchmarks that measure the same quantity." Figure 2 plots the four curves at $K=5000$ for several $O$.

**Curvature caveat.** These shape statements refer to $f$, i.e. to the log-sales scale. Under the exponential link expected sales $A\exp\{bf(z)\}$ with $b>0$ are locally convex wherever $bf'(z)^2>-f''(z)$, even when $f$ is concave, so diminishing returns in sales need further restrictions on the coefficient and the spend range.

### Estimation with sign and shape constraints (Sec. 4.3, App. B.2)

With $\tilde y_{lt}=\log y_{lt}$, linear predictor $\eta_{lt}(\Theta)$ (Eq. B.7) and $\tilde y_{lt}=\eta_{lt}(\Theta)+\varepsilon_{lt}$, $\varepsilon_{lt}\overset{\text{iid}}{\sim}\mathcal N(0,\sigma^2)$, the log-likelihood is (Eq. B.9)

$$
\ell(\Theta)=-\frac{LT}{2}\log(2\pi)-LT\log\sigma-\frac{1}{2\sigma^2}\sum_{l=1}^{L}\sum_{t=1}^{T}\big(\tilde y_{lt}-\eta_{lt}(\Theta)\big)^2 .
$$

The estimator (Eq. B.10) maximises $\ell(\Theta)$ subject to $\beta_i\ge0$, $\beta_i+\beta_{i,j}\ge0$, $0\le\alpha_i<1$, $K_i>0$, $0<O_i\le1$ (C-shape) or $O_i>1$ (S-shape), and $\sigma>0$. Implementation details (App. B.2):

- **Parameterisation.** The location-specific media effects $b_{i,l}=\beta_i+\beta_{i,l}$ (with $\beta_{i,1}=0$) are the free parameters, each bounded below by zero, so nonnegativity holds by construction. Spend enters in dollars without standardisation.
- **Penalty.** In the simulations the objective is $\ell(\Theta)-\frac{1}{2\kappa^2}\sum_i\sum_l(b_{i,l}-\bar b_i)^2$ with $\kappa^2=1$, a mild Gaussian shrinkage of location media effects toward the channel mean; with a single location (the application) it is zero.
- **Bounds.** $\alpha_i\in[0.01,0.99]$, $K_i\in[100,20000]$, $O_i\in[0.1,0.99]$ for C-shape and $[1.01,5]$ for S-shape, $\sigma\ge0.01$, nonnegative discount and holiday coefficients.
- **Profiling.** For fixed $(\alpha,K,O,\sigma)$ the problem is penalised least squares in the remaining coefficients with nonnegativity bounds, solved exactly (normal equations, or bounded-variable least squares when a bound binds). The numerical search is over $(\alpha,K,O,\sigma)$ only: "This changes the computation, not the estimator."
- **Starts and optimiser.** Five random starts in the simulations ($\alpha_i\sim U(0.2,0.7)$, $K_i\sim U(3000,10000)$, $O_i\sim U(0.4,0.9)$ or $U(1.5,3.5)$, $\sigma=0.05$), 20 in the application; L-BFGS-B with finite-difference gradients, at most 1,000 iterations per start. A start that raises a numerical error is skipped and the best start is kept whether or not the optimiser reports convergence.

The problem is non-convex because of the recursive adstock and the saturation functions, hence the multiple starts.

## Examples

> [!example] Example: Same scale, different low-spend returns
> Take $K=5000$, $O=0.5$ and $z=500$. Hill C gives $f=\sqrt{500}/(\sqrt{5000}+\sqrt{500})=22.4/(70.7+22.4)\approx0.24$. Weibull C gives $f=1-\exp(-\sqrt{0.1})=1-e^{-0.316}\approx0.27$. At $z=K$ they are $0.50$ and $0.63$. Two curves with the same named parameters thus attribute different contributions to the same spend, and the coefficients $\beta_i$ absorb the difference in level, which is why the two C-shape candidates can fit sales almost identically while splitting credit across channels differently.

## Connections

- Hill saturation and its identifiability problems in a Bayesian MMM: [[Shape (Saturation) Effects]], [[Jin 2017 MMM - Prior Sensitivity Experiments on Beta and Half-Saturation]].
- Carryover forms, including the delayed (peaked) adstock used in the paper's misspecification study: [[Carryover (Adstock) Functional Forms]].
- The Hill response in a simulator built for validating MMMs: [[AMSS Traditional Media Module (Reach, Frequency, Hill Effect)]].

## See Also

- [[Chen Lim 2026 - RoAS-Focused Evaluation Framework]] — how fitted candidates are compared.
- [[Chen Lim 2026 - Replicated Simulation Findings]] — estimation diagnostics (Tables C.2-C.3) for this estimator.
