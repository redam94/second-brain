---
title: "Yang et al 2025 - Simulation Comparisons"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/note
  - doc/paper
source: "[[raw/2511.00727 Yang et al 2025 - Cross-Validated Causal Inference.md]]"
source_location: "Sec. 4, Figs. 2-5, pp. 9-14; App. B (baselines and designs, Fig. 7), pp. 23-27; App. C (no-covariate, Figs. 8-9), pp. 27-30; App. D (linear, Figs. 10-13), pp. 30-35"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Yang et al 2025 - Cross-Validated Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Yang et al 2025 - CVCI Procedure and ERM Formulation]]"
used_by:
  - "[[Yang et al 2025 - Related Work and Discussion]]"
aliases:
  - CVCI simulation results
  - CVCI vs pre-test and soft threshold
---

# Yang et al 2025 - Simulation Comparisons

> [!summary]
> Across synthetic and semi-synthetic (IHDP, Tennessee STAR) designs with seven sources of observational bias, "No estimator performs universally well across settings." Relative to the experiment alone, CVCI cuts MSE by 10-35% when the bias is about 0.8 experimental standard errors, ties at about 1.2, and loses by a factor of 1.2-1.8 at about 2. Its distinctive strength is bias: it is less biased than the six combination rules in 93% of cells. In no-covariate and linear sweeps over the bias $\epsilon$, it beats at least one single-source estimator everywhere and is best at moderately low bias; with large bias it collapses to the experiment, except that a small experiment occasionally picks a small positive $\hat\lambda$ with a large error.

## Overview

Section 4.1 compares CVCI with eight estimators over a grid of designs and bias levels (Fig. 3). Sections 4.2-4.3 then trace MSE and $\hat\lambda$ as functions of the bias in the no-covariate and linear models. All runs draw a new dataset and one random split of the experimental sample.

## Main Content

### Baselines (Sec. 4.1.1, App. B.2)

With experimental and observational estimates $(\hat\tau^{\mathrm{exp}},v_e)$, $(\hat\tau^{\mathrm{obs}},v_o)$, let $V=v_e+v_o$, $w=v_e/V$, $\hat\Delta=\hat\tau^{\mathrm{obs}}-\hat\tau^{\mathrm{exp}}$ and $t=\hat\Delta/\sqrt V$.

| Baseline | Rule |
|---|---|
| Experiment-only | $\lambda=0$ |
| Observational-only | $\lambda=1$ |
| Pre-test | $\hat\tau^{\mathrm{exp}}$ if $\lvert t\rvert>1.96$, else $\hat\tau^{\mathrm{exp}}+w\hat\Delta$ |
| Soft threshold | $\hat\tau^{\mathrm{exp}}+c\,w\sqrt V\,\mathrm{sign}(\hat\Delta)$ if $\lvert t\rvert>c$, else $\hat\tau^{\mathrm{exp}}+w\hat\Delta$, with $c=1.96$ |
| Adaptive soft threshold (Armstrong, Kline & Sun 2025) | soft threshold with $c^\star$ minimizing worst-case MSE regret against an oracle that knows the bias size; $c^\star$ depends only on the correlation $-\sqrt{v_e/V}$ (e.g. $c^\star=0.64$ at $-0.77$), taken from the authors' table |
| Error-prone estimator (Yang & Ding 2020) | $\hat\tau_2-\Gamma V_{\mathrm{ep}}^{-1}(\hat\tau_{2,\mathrm{ep}}-\hat\tau_{1,\mathrm{ep}})$ with the experiment as validation sample and OLS on shared covariates as the error-prone procedure; biased by $(\Gamma/V_{\mathrm{ep}})b$ if the two error-prone limits differ by $b$ |
| Precision weighting | $\hat\tau^{\mathrm{exp}}+w\hat\Delta$ |
| Pooled OLS | treatment coefficient in $Y=\alpha+\tau W+Z^\top\theta_Z+\delta S+e$ on stacked samples with a study indicator $S$ |

In the no-covariate sweeps the baseline is a Gaussian t-test of equal means: reject gives $\lambda=0$, otherwise $\lambda=N^{\mathrm{obs}}/(N^{\mathrm{exp}}+N^{\mathrm{obs}})$.

### Bias designs (App. B.3-B.4)

True ATE $\tau^\star=0.5$. Linear designs use $Z\sim N(0,I_5)$, fresh coefficient draws per run, $W^{\mathrm{exp}}\sim\mathrm{Bern}(0.5)$, noise $N(0,1)$.

| Design | Mechanism |
|---|---|
| Constant bias | observational effect $\tau^\star+\epsilon$ (also with heavy-tailed $\epsilon(1+T)$, $T\sim t_3$) |
| Heterogeneous bias | observational effect $\tau^\star+0.5Z_1+\epsilon(1+Z_2)$ vs $\tau^\star+0.5Z_1$ |
| Misspecified observational model | true outcome has $m(Z_1^2-1)$; linear working model omits it; observational treatment depends on $Z_1$ |
| Missing covariates | observational treatment depends on $Z_4+Z_5$ which the observational data omit; bias sign varies across runs |
| Missing covariates, confounded assignment | same, with shared coefficients and confounded assignment in both samples (the error-prone estimator's premise holds) |
| Unmeasured confounding | $U\sim N(0,1)$ enters both outcomes and the observational treatment, $W^{\mathrm{obs}}\sim\mathrm{Bern}(\mathrm{sigmoid}(-1+\gamma U))$ |
| IHDP (747 children, 25 covariates, Hill 2011) and STAR (3,730 students, 7 covariates, Krueger 1999) | residual-resampling semi-synthetic; either 20% of the trial is kept as the experiment and the rest is confounded by selection on the outcome residual ($\gamma\in\{0.1,0.2,0.3\}$), or treatment is confounded through, and the observational data omit, the $k$ most predictive covariates ($k=5$ IHDP, 2 STAR; $\gamma\in\{0.2,0.4,0.8\}$) |

Confounding strengths are tuned so the bias is about 0.8, 1.2 or 2.0 experimental standard errors; designs run at $(N^{\mathrm{exp}},N^{\mathrm{obs}})=(50,500)$ in Fig. 3 and $(1000,2000)$ in Fig. 7, 5,000 runs each.

### Grid results (Sec. 4.1.2, Fig. 3)

- "Relative to the experimental-only estimate, CVCI lowers the mean squared error (MSE) by 10% to 35% when the bias level is small (about 0.8 experimental standard errors), matches it when the bias level is intermediate (about 1.2), and loses by a factor of 1.2 to 1.8 when the bias level is high (about 2)."
- "The CVCI estimate has a clear advantage in its bias: in 93% of the cells, it is less biased than the baselines, by a factor of 1.5 to 5 against the rules that keep a fixed or capped weight on the observational data (precision weighting, pooled OLS, the soft threshold, and the error-prone estimator outside the confounded-assignment designs where its premise holds)."
- Against the adaptive soft threshold, which minimizes worst-case MSE and has the smaller MSE "as it should be", "CVCI instead keeps consistency while aiming to reduce variance—it is less biased in 51 of 63 cells, typically by 10% to 25%."
- At high bias CVCI has lower MSE than every other combination rule, "often by half or more", except the error-prone estimator where its premise holds; there (Fig. 3 columns 12, 24, 25) the error-prone estimator's "MSE is smaller than CVCI's by a factor of 1.4 to 4.4." At intermediate bias CVCI matches or beats every combination rule, and the pre-test is at its worst.
- The individual cell values of Fig. 3 are too small to read in the PDF; only the summaries above are recorded. Fig. 7 (larger samples) shows experiment-only MSE ratios of roughly 0.83-0.89, 0.97-1.03 and 1.07-1.32 at the three bias levels (read approximately).

### Run-level view (Fig. 2)

In the linear design of Fig. 3 column 5, "CVCI has a lower or equal error in 81%, 69% and 57% of the runs, when bias is 0.2, 0.6 and 1.0 experimental standard errors, respectively", with MSE ratios to experiment-only of 0.52, 0.67 and 0.98.

### No-covariate sweeps (Sec. 4.2, App. C; values read approximately from Figs. 4, 8, 9)

$Y^{\mathrm{exp}}\sim N(\tau^\star,\sigma^2)$, $Y^{\mathrm{obs}}\sim N(\tau^\star+\epsilon,\sigma^2)$, leave-one-out CV.

| Panel | Setting | Pattern |
|---|---|---|
| Fig. 4a | $N^{\mathrm{exp}}=100$, $N^{\mathrm{obs}}=5000$, $\sigma^2=1$, $\epsilon\in[0,0.2]$ | experiment-only flat near 0.010; CVCI starts near 0.002 and rises to about 0.015; observational-only to about 0.040; t-test to about 0.025 |
| Fig. 4b | $N^{\mathrm{obs}}=200$ | CVCI about 0.013 at $\epsilon=0.2$ against 0.010 for experiment-only |
| Fig. 4c | $\epsilon$ up to 2 | mean $\hat\lambda$ falls toward 0 as $\epsilon$ grows; MSE ratio above 1 at small $\epsilon$, dips below 1 at intermediate, returns to about 1 |
| Fig. 4d | $\epsilon=0.1$, varying $N^{\mathrm{obs}}$ | CVCI falls below experiment-only as observational data are added |

"When observational data are scarce or less reliable, cross-validation leans more heavily on experimental data." With $\sigma^2=100$ (Fig. 9) MSEs scale by about 100 and the threshold beyond which biased data lose their value moves "from $\epsilon\approx0.125$ in Figures 4a and 4b to $\epsilon\approx1.25$ in Figures 9a and 9b."

### Linear sweeps (Sec. 4.3, App. D; values read approximately from Figs. 5, 10-13)

Experimental $Y=Z^\top\theta^{\mathrm{exp}}+W\tau^\star+\xi$; observational $Y=Z^\top\theta^{\mathrm{obs}}+W(\tau^\star+\epsilon)+\xi$; 5-fold CV, AIPW experimental estimator.

- Fig. 5a ($N^{\mathrm{exp}}=50$, $N^{\mathrm{obs}}=100$): experiment-only about 0.21; CVCI about 0.11 at $\epsilon=0$ rising to about 0.25 at $\epsilon=0.6$, crossing the experiment near $\epsilon\approx0.5$; observational-only from about 0.14 to about 0.50.
- "our method consistently outperforms at least one of the baselines relying on one data source alone. When the bias is moderately low, our method achieves the most accurate causal estimates."
- The range of $\epsilon$ over which CVCI beats the experiment "narrows from about 0.5 at $N^{\mathrm{exp}}=50$ to about 0.1 at $N^{\mathrm{exp}}=1000$" (Fig. 10).
- Large bias, $N^{\mathrm{exp}}=1000$ (Fig. 5b): CVCI "reliably converges to the experimental estimates, as cross-validation consistently selects $\hat\lambda=0$." With $N^{\mathrm{exp}}=50$ (Figs. 5c-d, 12b, 13) $\hat\lambda$ is near zero but occasionally small and positive, and "a large $\epsilon$ would amplify the error for very small $\hat\lambda$"; at $\epsilon=200$, $\hat\lambda>0.1$ "occurred only a handful of times" in 5,000 runs. Still, the plotted MSE ratio at $N^{\mathrm{exp}}=50$ stays below one instead of returning to one as it does at $N^{\mathrm{exp}}=500$ and 1000 (Fig. 12; read here, as in Fig. 4c, as experiment-only over CVCI, so CVCI is worse there). "While the method is not immune to error under severe confounding for small $N^{\mathrm{exp}}$, it exhibits robust behavior in the majority of cases."
- Results are the same whether $\theta^{\mathrm{exp}}=\theta^{\mathrm{obs}}$ or not: "only estimated treatment effects, not raw covariates or outcome models, are shared across data sources."

## Examples

> [!example] Example: Why a tiny weight can still hurt
> In the linear design with $N^{\mathrm{exp}}=50$ and $\epsilon=200$, suppose one run selects $\hat\lambda=0.02$. If the combined treatment coefficient moves roughly in proportion to $\lambda$ times the observational bias, it shifts by about $0.02\times200=4$, against an experimental MSE near 0.21 (standard error about 0.46). One such run contributes a squared error near 16, which is how a handful of runs can dominate the MSE in Fig. 13. The proportionality is a simplification and the run is invented; only the design values come from the paper.

## Connections

- The pre-test and shrinkage family of combination rules: [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]], [[James-Stein Estimator]].
- The IHDP semi-synthetic benchmark: [[Dorie 2019 - ACIC 2016 Causal Inference Competition - Overview]].
- STAR also anchors the sister paper's application: [[Athey Chetty Imbens 2020 - Class Size and Graduation Application]].

## See Also

- [[Yang et al 2025 - LaLonde Case Study]] — the real-data test.
- [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]]
