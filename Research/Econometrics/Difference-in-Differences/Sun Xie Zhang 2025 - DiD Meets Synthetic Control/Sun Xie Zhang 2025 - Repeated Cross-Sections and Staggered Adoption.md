---
title: "Sun Xie Zhang 2025 - Repeated Cross-Sections and Staggered Adoption"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - topic/synthetic-control
  - type/method
  - doc/paper
source: "[[raw/2503.11375 Sun Xie Zhang 2025 - DiD Meets Synthetic Control.md]]"
source_location: "Secs. 4-5, Assumptions RCS, TI, NA-stg, PT-stg, SC-stg, Corollaries 5, 8, 9, Theorems 6-7, pp. 26-35"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Sun Xie Zhang 2025 - DiD Meets Synthetic Control"
doc_type: paper
status: ingested
depends_on:
  - "[[Sun Xie Zhang 2025 - Doubly Robust DiD-SC Moment]]"
  - "[[Sun Xie Zhang 2025 - Estimation, Asymmetric Asymptotics and Bootstrap]]"
  - "[[Group-Time Average Treatment Effects]]"
used_by:
  - "[[Sun Xie Zhang 2025 - Alaska Minimum Wage and Simulations]]"
aliases:
  - DiD-SC with repeated cross-sections
  - staggered DiD-SC
  - fixed donor pool for staggered synthetic control
---

# Sun Xie Zhang 2025 - Repeated Cross-Sections and Staggered Adoption

> [!summary]
> **Repeated cross-sections.** When each individual is observed once (as with CPS rotation), the moment is rebuilt from period-sampling indicators divided by period shares. This needs **time invariance**: the joint distribution of potential outcomes, covariates and group must not depend on which period an individual is sampled in, which rules out compositional change. Identification, asymptotics and bootstrap carry over (Corollaries 5 and 8, Theorems 6-7). **Staggered adoption.** Each treated group and event time is reduced to the one-treated-group, one-post-period problem: the outcome change runs from the group's last pre-period to the target period, and the controls are a **fixed donor pool** of groups untreated through the longest event time studied. Parallel trends is needed only for the post-treatment periods; synthetic control needs at least as many pre-periods as donors.

## Overview

Both extensions reuse the moment structure, its doubly robust identification and the estimation scheme of Section 3. Staggered adoption with repeated cross-sections is said to follow analogously.

## Main Content

### Repeated cross-sections (Sec. 4)

The observation is $S^{rc}=(Y,G,T,X)$ with sampling period $T\in\{1,\dots,\mathcal T\}$, indicators $\mathfrak T_t=\mathbf 1\{T=t\}$ and $Y=\sum_t\mathfrak T_tY_t$.

> [!definition] Definition: Assumption TI, time invariance (Sun Xie Zhang 2025, Sec. 4)
> $(Y_1(0),\dots,Y_{\mathcal T}(0),Y_{\mathcal T}(1),X,G)$ is independent of the sampling period $T$, and $\lambda_t=P(T=t)>0$.

^def-sxz-time-invariance

It mirrors Abadie's (2005) repeated cross-section assumption and excludes compositional change; allowing it, as in Sant'Anna and Xu (2026), is left for future work. Under TI, $\mu_{g,t}(x)=\mathbb E[\mathfrak T_tY\mid G=g,X=x]=\lambda_t\,m_{g,t}(x)$, so the panel objects are recovered by dividing by $\lambda_t$, and the SC weights solve the same system with $\mu$ in place of $m$ (the $\lambda_t$ cancel). The moment becomes

$$
\phi_{rc}=\frac{1}{\pi_1}\Big(\mathcal G_1-\sum_g\mathcal G_gw_g\frac{p_1}{p_g}\Big)\Big[\Big(\frac{\mathfrak T_{\mathcal T}}{\lambda_{\mathcal T}}-\frac{\mathfrak T_{\mathcal T-1}}{\lambda_{\mathcal T-1}}\Big)Y-\Big(\frac{\mu_{G\ne1,\mathcal T}}{\lambda_{\mathcal T}}-\frac{\mu_{G\ne1,\mathcal T-1}}{\lambda_{\mathcal T-1}}\Big)\Big].
$$

- **Corollary 5**: under PT the moment identifies $\theta$ with any $\tilde w$, and either correct $p$ or correct $\mu$; under SC with any $\mu$ but correct $p$ and $w$.
- **Theorems 6-7**: asymptotic normality under PT and under SC, with conditions parallel to Theorems 2-3 (the SC case again needs $o_p(n^{-1/4})$ rates, undersmoothing and a well-conditioned $M_{rc}$).
- **Corollary 8**: the multiplier bootstrap, with $\hat\lambda^*_t$ computed from the weighted sample, is valid under either.

### Staggered adoption (Sec. 5)

Treatment is irreversible and adopted group by group at time $\gamma(G)$ ($\infty$ for never treated, $\gamma\ge2$ for the others). Assumption NA-stg rules out anticipation; targets are $ATT(g,t)=\mathbb E[Y_t(\gamma(g))-Y_t(\infty)\mid G=g]$ for $t\ge\gamma(g)$, organized by event time $e=t-\gamma(g)$ up to $\bar e$, and the event-study average $ES(e)$ weights them by group shares, following Baker et al.'s (2026) practitioner's guide.

> [!definition] Definition: fixed donor pool and staggered assumptions (Sun Xie Zhang 2025, Sec. 5)
> For group $g$ and horizon $\bar e$, the donor pool is $\mathcal D_{g,\bar e}=\{g':\gamma(g')>\gamma(g)+\bar e\}$, held fixed across $e\le\bar e$ (as in Ben-Michael, Feller and Rothstein 2022). **PT-stg**: for every $g'\in\mathcal D_{g,\bar e}$, conditional on $X$, untreated one-period changes are equal for $g$ and $g'$ for $\gamma(g)\le t\le\gamma(g)+\bar e$. **SC-stg**: weights $w^g$ over $\mathcal D_{g,\bar e}$ summing to one reproduce $g$'s untreated conditional means for $t=1,\dots,\gamma(g)+\bar e$, with $\gamma(g)\ge|\mathcal D_{g,\bar e}|\ge2$.

^def-sxz-staggered

The moment for $(g,e)$ replaces $\Delta Y$ by $Y_{\gamma(g)+e}-Y_{\gamma(g)-1}$, the controls by $\mathcal D_{g,\bar e}$, $\pi_1$ by $\pi_g$, and $m_\Delta$ by the donor pool's mean long difference. **Corollary 9**: it identifies $ATT(g,\gamma(g)+e)$ under PT-stg (doubly robust in outcome and propensity models, weights irrelevant) or under SC-stg (true $p$ and $w^g$ needed). Like Callaway and Sant'Anna (2021), PT is imposed only from the last pre-period on, not over the whole pre-period.

## Examples

> [!example] Worked example: staggered market launches (illustration, not from the paper)
> A brand enters markets A in month 7 and B in month 10; markets C, D and E never get it. To study A's effect for months 7-9 ($\bar e=2$), the fixed donor pool is every market still untreated through month 9: B, C, D and E. SC-stg needs at least four pre-periods for A, which months 1-6 supply. For B's effect in months 10-12 the pool shrinks to C, D and E. Changing $\bar e$ changes the pool, so event-time estimates should be reported for one fixed $\bar e$.

## Connections

- [[Group-Time Average Treatment Effects]], [[Baker et al 2025 - Staggered Adoption, Comparison Groups and TWFE]] — the $ATT(g,t)$ framework and not-yet-treated comparisons.
- [[Baker et al 2025 - Forward-Engineering Checklist and Extensions]] — the stationarity issue for repeated cross-sections (Appendix A.5).
- [[Synthetic Control Extensions]] — staggered synthetic control.

## See Also

- [[Sun Xie Zhang 2025 - Alaska Minimum Wage and Simulations]] — an application treating CPS as repeated cross-sections.
