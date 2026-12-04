---
title: "Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application"
tags:
  - source/ingested
  - topic/econometrics
  - topic/causal-inference
  - topic/difference-in-differences
  - type/application
  - doc/paper
source: "[[raw/2107.02637 Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment.md]]"
source_location: "Sec. 2, Figure 1, pp. 5-7; Sec. 6, Eq. (6.1), Figures 4-10, pp. 25-32"
date_ingested: 2026-12-03
folder: "Econometrics/Difference-in-Differences/Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment"
doc_type: paper
status: ingested
depends_on:
  - "[[Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies]]"
  - "[[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]]"
used_by: []
aliases:
  - Medicare PPS continuous DiD
  - Acemoglu Finkelstein reanalysis
---

# Callaway Goodman-Bacon SantAnna 2021 - Medicare PPS Application

> [!summary]
> The 1983 Medicare Prospective Payment System removed a labor subsidy proportional to each hospital's Medicare inpatient share $m$, raising the relative price of labor. Acemoglu and Finkelstein (2008) estimated its effect on capital-labor ratios with TWFE (1.138, s.e. 0.099). Reanalysed with the paper's estimators on 5881 hospitals, the average level effect is $\widehat{ATT}^{loc}=0.80$ (s.e. 0.05), about 18 percent of the 1983 mean, and $ATT(m|m)$ is positive for doses from 0.05 to 0.78. The causal-response function is positive at low shares and negative above $m=0.41$, so the dose-weighted $\widehat{ACRT}^{glob}=-0.08$ (s.e. 0.19) differs sharply from TWFE's 1.14, and negative responses plus a 1981 pre-trend cast doubt on strong parallel trends.

## Overview

The application illustrates three empirical motivations for continuous DiD named in Section 2: doses let you study a policy that touches nearly everyone (about 15 percent of hospitals were untreated because they serve non-Medicare populations such as children or psychiatric patients, which raises doubts about them as controls); a dose-response pattern is taken as evidence for a theory (the move to PPS should raise capital-labor ratios, more so for high-$m$ hospitals); and marginal effects map to economic primitives (here the elasticity of substitution).

## Main Content

### Setting (Sec. 2)

Before PPS, hospital $i$ faced input prices $(1-s_Lm_i)w$ for labor and $(1-s_Km_i)r$ for capital. PPS set $s_L=0$ and left $s_K$ unchanged, so the labor price rose from $(1-s_Lm_i)w$ to $w$. Among treated hospitals the mean of $m_i$ is 0.45 with standard deviation 0.15. Figure 1 reproduces AF's TWFE event study (outcome: depreciation share of total operating expenses, a measure of the capital-labor ratio; AHA data 1980-1986; 860 hospitals out of 6,741 dropped for missing outcomes), with small pre-period coefficients, rising post-period coefficients and a static TWFE coefficient of 1.138 (0.099). Such a picture would usually be read as strong causal evidence; what is missing is a statement of the causal parameter, the assumptions and a justification for the estimator.

### Model and parameters (Sec. 6, 6.1)

The balanced panel has 5881 hospitals; $t=1$ averages 1980-1983 and $t=2$ averages 1984-1986; the dose is $M$, the 1983 Medicare share. With a homothetic production function and net input prices, the capital-labor ratio depends only on the price ratio; writing it as $1+S_t(M)$ with $S_{t=2}(M)=s_{K,t=2}M/(1-s_{K,t=2}M)$ gives potential outcomes $Y_{t=1}=k^*_{t=1}(w/r)$ and $Y_{t=2}(M)=k^*_{t=2}\big((1+S_{t=2}(M))\,w/r\big)$. Hospitals with $M=0$, and all hospitals before PPS, face no distortion.

- **Level question:** did PPS raise capital-labor ratios? $ATT(m|m)$, and $ATT^{loc}$ for "on average".
- **Causal-response question:** which subsidy levels produce the largest responses? $ACRT(m)=\mathbb E[Y'_{t=2}(m)|M>0]$, which (Eq. 6.1) is proportional to the elasticity of substitution $\sigma_{i,t}(m)$; with two inputs that elasticity must be positive.

### Results

| Finding | Value as printed |
|---|---|
| Untreated hospitals' mean change in capital-labor ratio (Fig. 4, bins of 2 percentage points) | 0.37 |
| Sieve dimension chosen | $\hat K=4$ |
| Doses where zero is rejected (Fig. 5) | 0.05 to 0.78, containing 96 percent of treated hospitals; no detectable effect below 5 percent |
| Significant $\widehat{ATT}(m\mid m)$ range | about 0.44 percentage points at $m=0.1$ to 0.88 percentage points at $m=0.41$ |
| $\widehat{ATT}^{loc}$ | 0.80 (s.e. 0.05), about 18 percent of the 1983 mean outcome of 4.5 |
| Treated observations | 4987; only 57 above 0.75, 20 above 0.80 and 3 above 0.90 |
| TWFE coefficient | 1.14 |
| Eq. (3.1) numerator / weighted distance | 0.60 / 0.53 |
| Event-study average post-treatment $ATT$ (Fig. 8) | 0.755 (0.048) |
| $ACRT(m)$ negative | above $m=0.41$, a range with 71 percent of treated hospitals |
| $\widehat{ACRT}^{glob}$ | $-0.08$ (s.e.=0.19) |
| Event-study average post-treatment $ACRT$ (Fig. 10) | 0.220 (0.170) |

**Parametric vs nonparametric (Fig. 6).** A quadratic in dose gives much more precise estimates, especially where data are scarce (above 0.75), because it extrapolates; its uniform band is uniform only over dose, a narrower kind of uncertainty than CCK's honest bands. The authors caution against using the nonparametric results to pick a parametric form (a pre-testing problem) and keep the nonparametric estimates.

**Why TWFE (1.14) is close to $ATT^{loc}$ (0.80) by luck.** In Eq. (3.1), slightly more than half the weight in the "effective comparison group" falls on treated hospitals, biasing the numerator (0.60) down; the weighted distance in the denominator (0.53) biases the ratio up. The two biases roughly offset. Recoding the dose from 0-1 to 0-100 turns $\beta^{twfe}$ into 0.0114 with $ATT^{loc}$ unchanged.

**Why TWFE and $ACRT^{glob}$ diverge.** Both average the same $\widehat{ACRT}(m)$, but TWFE uses $\hat w_1^{acrt}(m)$ and $ACRT^{glob}$ uses the dose density $\hat f_{M|M>0}(m)$ (Fig. 7). The weighting schemes differ a lot and $ACRT(m)$ is very heterogeneous. The authors conclude that articulating a target parameter matters more than checking that weights are positive and sum to one, the usual dividing line between "reasonable" and "unreasonable" weighting (Angrist 1998; de Chaisemartin and D'Haultfoeuille 2020; Blandhol et al. 2025).

**Event studies (Figs. 8 and 10).** $ATT^{es}_{loc}(e)$ with 1983 as base resembles AF's TWFE event study, with a negative 1982 coefficient (PPS passed in April 1983 and partly took effect that year) and effects growing each year as PPS phased in over three years. The $ACRT$ event study rejects zero in 1981, a pre-treatment year; since PT and SPT both imply that outcome changes should not differ across adjacent doses before treatment, this is evidence against SPT.

### Interpretation

- **Policy:** under SPT, marginal increases in the subsidy ratio raise capital intensity only at low subsidy levels; Medicare could have achieved similar or greater capital investment with lower subsidies, and capping subsidies might not change input choices.
- **Economics:** negative $ACRT(m)$ contradicts AF's two-factor model, since with $s_k=0.75$ the implied elasticities of substitution are not all positive (the uniform bands do not reject an average elasticity of zero). A three-factor or non-homothetic model could explain this.
- **Caveat:** without SPT, a negative slope of $ATT(m|m)$ may only mean that high-share hospitals have systematically lower effect functions (selection bias), not that subsidies have negative marginal effects.

Overall the results support AF's conclusion that PPS led hospitals to favor capital, but warn against policy or production-function conclusions about which subsidy levels matter most.

## Examples

> [!example] Example: reading the level and slope results together (vault reasoning)
> Level effects of 0.44 to 0.88 percentage points across doses, with a hump peaking at $m=0.41$, say every treated group gained. The slope of that hump is positive below 0.41 and negative above. Under PT alone, the negative part could be selection: hospitals with large Medicare shares might have smaller effects of any given price change. The same pattern in a geo test (lift rises with spend, then falls in the heaviest markets) would more likely mean the heaviest markets were different markets than that more spend hurts.

## Connections

- The estimators used: [[Callaway Goodman-Bacon SantAnna 2021 - Estimators, Staggered Timing and Event Studies]].
- The TWFE weights in Figure 7: [[Callaway Goodman-Bacon SantAnna 2021 - TWFE Decompositions with a Continuous Dose]].
- The pre-trend evidence and its limits: [[Pre-Trend Testing and Its Pitfalls]].

## See Also

- [[Callaway Goodman-Bacon SantAnna 2021 - DiD with a Continuous Treatment - Overview]] — the paper on one page.
- [[Callaway Goodman-Bacon SantAnna 2021 - Strong Parallel Trends and Global Parameters]] — the assumption the application puts in doubt.
