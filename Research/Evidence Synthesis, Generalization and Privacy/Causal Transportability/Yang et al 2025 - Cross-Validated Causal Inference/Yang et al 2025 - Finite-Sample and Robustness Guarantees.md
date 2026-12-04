---
title: "Yang et al 2025 - Finite-Sample and Robustness Guarantees"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/theorem
  - doc/paper
source: "[[raw/2511.00727 Yang et al 2025 - Cross-Validated Causal Inference.md]]"
source_location: "Sec. 6.1-6.2 (Prop. 6.1, Assumptions LinATE and OBS, Eq. 12, Thm. 6.2, Cor. 6.3, Thm. 6.4), pp. 15-18; App. G (proofs, Lemmas G.1-G.6), pp. 44-61"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Yang et al 2025 - Cross-Validated Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Yang et al 2025 - CVCI Procedure and ERM Formulation]]"
used_by:
  - "[[Yang et al 2025 - Related Work and Discussion]]"
aliases:
  - CVCI non-asymptotic error bounds
  - CVCI minimax lower bound
---

# Yang et al 2025 - Finite-Sample and Robustness Guarantees

> [!summary]
> Three results. (1) Without covariates and with Gaussian data, CVCI's MSE is at most $(s_{\mathrm{exp}}\sqrt{g_K}+\Delta)^2$, where $\Delta$ combines the observational bias and the difference in standard errors, so CVCI beats both sample means when the bias is small (with equal standard errors $s$ and $K=5$, $\lvert\epsilon\rvert\le0.14\,s$ suffices). (2) Under a linearizable, $\sqrt N$-consistent experimental estimator and a strongly convex, smooth observational loss, CVCI's squared error is $O(\log(1/\delta)/N^{\mathrm{exp}})$ with high probability and $O(1/N^{\mathrm{exp}})$ in expectation, whatever the bias. (3) No estimator that is robust in this sense over biases in $[-1,1]$ can do better than order $1/N^{\mathrm{exp}}$ even when the bias is zero, so the rate is minimax optimal for the class.

## Overview

Section 6.1 shows when CVCI strictly improves on both sources; Section 6.2 shows that it never does worse than the experimental rate. The proofs (App. G) compare the cross-validation objective with the population experimental loss uniformly over $\lambda$.

## Main Content

### Improvement over both sample means (Sec. 6.1, App. G.1)

> [!theorem] Theorem: Improvement over both sample means (Yang et al 2025, Proposition 6.1)
> Let the samples be independent, $Y^{\mathrm{exp}}_1,\dots,Y^{\mathrm{exp}}_{N^{\mathrm{exp}}}\overset{iid}{\sim}N(\tau^\star,\sigma_{\mathrm{exp}}^2)$ and $Y^{\mathrm{obs}}_1,\dots,Y^{\mathrm{obs}}_{N^{\mathrm{obs}}}\overset{iid}{\sim}N(\tau^\star+\epsilon,\sigma_{\mathrm{obs}}^2)$, with standard errors $s_{\mathrm{exp}}=\sigma_{\mathrm{exp}}/\sqrt{N^{\mathrm{exp}}}$, $s_{\mathrm{obs}}=\sigma_{\mathrm{obs}}/\sqrt{N^{\mathrm{obs}}}$, and $\Delta^2=\epsilon^2+(s_{\mathrm{obs}}-s_{\mathrm{exp}})^2$. "For fixed folds of equal size, it holds that
> $$
> \mathbb E\big[(\hat\theta(\hat\lambda)-\tau^\star)^2\big]\le\big(s_{\mathrm{exp}}\sqrt{g_K}+\Delta\big)^2,
> $$
> where the expectation is taken over both samples, with constant $g_K\in(1/2,1)$ depending only on the number of folds $K\ge2$. If this bound is below $\min\{s_{\mathrm{exp}}^2,\ s_{\mathrm{obs}}^2+\epsilon^2\}$, CVCI improves on both sample means. In particular, when both means have the same standard error $s$, $\lvert\epsilon\rvert<(1-\sqrt{g_K})\,s$ suffices. If $K=5$, $g_5\approx0.739$, so $\lvert\epsilon\rvert\le0.14\,s$ suffices."

^thm-cvci-prop61-improvement

Proof idea (App. G.1). With the closed form $A+w(d)\,d$ from [[Yang et al 2025 - CVCI Procedure and ERM Formulation]], write the CVCI estimate as a map $T$ of the observational mean. $T$ is 1-Lipschitz. Compare with an ideal observational mean $O_0=\tau^\star+s_{\mathrm{exp}}U$ (no bias, same SE as the experiment): the midpoint $M=(A+O_0)/2$ is independent of $D=O_0-A$ and of $S$, which gives

$$
g_K=\frac{\mathbb E[(T(O_0)-\tau^\star)^2]}{s_{\mathrm{exp}}^2}=1-\frac{\mathbb E[w_0(1-w_0)D^2]}{s_{\mathrm{exp}}^2},
$$

a constant depending only on $K$. The Lipschitz property bounds $\mathbb E[(T(\bar Y^{\mathrm{obs}})-T(O_0))^2]$ by $\Delta^2$, and the $L^2$ triangle inequality finishes. The paper notes a similar result holds in the linear case "under proper conditions".

### Assumptions for the general case (Sec. 6.2)

> [!definition] Definition: Assumption (LinATE), linearizable experimental estimator (Yang et al 2025, Sec. 6.2)
> There is $\bar h$ with $\mathbb E[\bar h(X_1)]=0$ and $\lVert\bar h\rVert_\infty\le B_{\bar h}$, and constants such that for any index set $J$ with $\lvert J\rvert\ge B_{\tau^\star,\mathrm{num}}\log(1/\delta)$, $\delta\in(0,1/2)$, with probability at least $1-\delta$: (a) $\lvert\tau^\star\rvert\le B_{\tau^\star}$; (b) $\lvert\hat\tau^{\mathrm{exp}}(X_J)-\tau^\star\rvert\le B_{\tau^\star,0}\sqrt{\log(1/\delta)}/\sqrt{\lvert J\rvert}$; (c)
> $$
> \Big\lvert\hat\tau^{\mathrm{exp}}(X_J)-\tau^\star-\lvert J\rvert^{-1}\sum_{j\in J}\bar h(X_j)\Big\rvert\le B_{\tau^\star,1}\frac{\log(1/\delta)}{\lvert J\rvert}.
> $$
> In words, the experimental estimator "is $\sqrt{N^{\mathrm{exp}}}$-consistent and admits a linear approximation."

^def-cvci-assumption-linate

> [!definition] Definition: Assumption (OBS), regular observational loss (Yang et al 2025, Sec. 6.2)
> $\Theta\subset\mathbb R^{d_\theta}$ with $\lVert\theta\rVert_2\le B_\Theta$, $\beta(\theta)=\theta_1$, and
> $$
> b_{\mathrm{obs},2}\,I\preceq\nabla^2L^{\mathrm{obs}}(\theta;D^{\mathrm{obs}})\preceq B_{\mathrm{obs},2}\,I,\qquad\lVert\nabla^3L^{\mathrm{obs}}\rVert_{\mathrm{op}}\le B_{\mathrm{obs},3}:
> $$
> the observational loss is strongly convex with smooth higher derivatives. $\beta(\theta)=\theta_1$ generalizes to any linear function of $\theta$.

^def-cvci-assumption-obs

(LinATE) holds in the linear setting. A sufficient condition is that the experimental estimator is a Z-estimator (first coordinate of the root of an estimating equation) with a smooth score and a nonsingular Jacobian at the truth (Assumption Z-est and Lemmas G.5-G.6); OLS with a correctly specified linear outcome, and IPW with a logistic propensity fitted by logistic regression, qualify. The sample size must satisfy

$$
\sqrt{N^{\mathrm{exp}}}\ge C\,K\big(\log^{1.5}K+\log^{0.5}(1/\delta)\big),\qquad(12)
$$

with constants polynomial in the assumption parameters.

### Robustness (Sec. 6.2, App. G.3-G.4)

> [!theorem] Theorem: High-probability error bound (Yang et al 2025, Theorem 6.2)
> "Suppose Assumptions (OBS) and (LinATE) hold and the experimental sample size satisfies (12). Then there exists some constant $C'>0$ such that, with probability at least $1-\delta$,"
> $$
> \big(\beta(\hat\theta(\hat\lambda))-\tau^\star\big)^2\le C'\min\Big\{\frac{\log(1/\delta)}{N^{\mathrm{exp}}},\,1\Big\}.
> $$

^thm-cvci-thm62-high-probability

> [!theorem] Theorem: Robustness in expectation (Yang et al 2025, Corollary 6.3)
> "Under Assumptions (OBS) and (LinATE), there exist some constants $C,C'>0$ such that when $K\le C\sqrt{N^{\mathrm{exp}}}/\log^{1.5}N^{\mathrm{exp}}$, the estimation error of $\tau^\star$ is
> $$
> \mathbb E\big[(\beta(\hat\theta(\hat\lambda))-\tau^\star)^2\big]\le\frac{C'}{N^{\mathrm{exp}}},
> $$
> where the expectation is taken over the experimental samples."

^thm-cvci-cor63-expectation

"Theorem 6.2 and Corollary 6.3 indicate that our estimator $\beta(\hat\theta(\hat\lambda))$ is robust to the choice of observational samples—it achieves an $O(1/N^{\mathrm{exp}})$ error rate regardless of the level of bias in observational data." The rate is what AIPW attains on the experiment alone (Hahn 1998), and without further assumptions on the observational data no faster rate is possible.

**Proof structure (App. G.3).** Lemma G.1 shows the cross-validation objective is uniformly in $\lambda$ within $C\log(1/\delta)/N^{\mathrm{exp}}+C\sqrt{\log(1/\delta)/N^{\mathrm{exp}}}\cdot\sqrt{L^{\mathrm{exp}}}$ of the average population loss $(\beta-\tau^\star)^2$ of the fold-wise fits, up to a term $V$ that does not depend on $\lambda$. Lemma G.2 bounds the gap between the fold-wise fits and the full-data fit in the same way. The oracle $\lambda=0$ already has population loss $O(\log(1/\delta)/N^{\mathrm{exp}})$, so the CV minimizer has CV value no larger, and "solving a quadratic inequality" transfers the bound to $\hat\lambda$. The lemmas rest on a first-order expansion of the ERM solution in the experimental estimate,

$$
\beta(\hat\theta(\lambda;D_{-i}))-\beta(\hat\theta(\lambda;D^{\mathrm{obs}}))\approx2(1-\lambda)(\hat\tau^{\mathrm{exp}}_{-i}-\tau^\star)\,e_1^\top T(\lambda)^{-1}e_1,\qquad T(\lambda)=\lambda\nabla^2L^{\mathrm{obs}}+(1-\lambda)\nabla^2L^{\mathrm{exp}},
$$

with $\sup_\lambda(1-\lambda)e_1^\top T(\lambda)^{-1}e_1\le C$ (via a Schur-complement argument), on the stability bound of Lemma G.3 and on the concentration of fold estimates in Lemma G.4. Corollary 6.3 takes $\delta=1/N^{\mathrm{exp}}$ and integrates the tail (App. G.4).

### Minimax lower bound (Sec. 6.2, App. G.5)

> [!theorem] Theorem: Minimax lower bound in the no-covariate setting (Yang et al 2025, Theorem 6.4)
> Let $N^{\mathrm{exp}}$ experimental samples be iid $N(\tau^\star,1)$ and $N^{\mathrm{obs}}$ observational samples iid $N(\tau^\star+\epsilon,1)$, with $\tau^\star,\epsilon\in[-1,1]$. For $c_1>0$ let $\mathcal M_{c_1}$ be the estimators $\hat\mu$ with $\mathbb E[(\hat\mu-\tau^\star)^2]\le c_1/N^{\mathrm{exp}}$ for every $\tau^\star\in[-1,1]$ and $\epsilon\in[-1,1]$. For an absolute constant $\tilde c_1>0$ and any $c_1\in[\tilde c_1,N^{\mathrm{exp}}/8]$ there is $c_2>0$ depending only on $c_1$ with
> $$
> \inf_{\hat\mu\in\mathcal M_{c_1}}\ \sup_{\tau^\star\in[-1,1]}\ \mathbb E_{\epsilon=0}\big[(\hat\mu-\tau^\star)^2\big]\ge\frac{c_2}{N^{\mathrm{exp}}},
> $$
> where the expectation is over both samples drawn iid from $N(\tau^\star,1)$, that is, with no bias (the subscript $\epsilon=0$ is this note's shorthand).

^thm-cvci-thm64-minimax

"no robust estimator (i.e., one with an error rate of order $O(1/N^{\mathrm{exp}})$ uniformly over $\epsilon\in[-1,1]$) can achieve an error rate better than $O(1/N^{\mathrm{exp}})$, even when $\epsilon$ is zero." The proof is a two-point argument: if an estimator had error $L/N^{\mathrm{exp}}$ with small $L$ when $\epsilon=0$, then shifting the experimental mean by $2\Delta$ with $\Delta\approx\sqrt{\log(1/L)/N^{\mathrm{exp}}}$ while leaving the observational data unchanged would be too hard to detect (the KL divergence is $2N^{\mathrm{exp}}\Delta^2$), so the estimator would miss by order $\Delta^2$, and could not stay in $\mathcal M_{c_1}$.

## Examples

> [!example] Example: Reading Proposition 6.1 for a geo test
> Suppose a geo experiment estimates incremental sales per store with a standard error of \$2.00, and an observational model has the same standard error. With $K=5$, Proposition 6.1 guarantees that CVCI beats both if the observational bias is at most $0.14\times2.00=0.28$, i.e. 28 cents per store. If instead the observational standard error were \$0.50, then $\Delta^2=\epsilon^2+(0.50-2.00)^2$, so $\Delta\ge1.50$ and the bound is at least $(2.00\sqrt{0.739}+1.50)^2\approx(1.72+1.50)^2\approx10.4$, which exceeds $s_{\mathrm{exp}}^2=4$: the proposition then says nothing, though the procedure may still help. The scenario and numbers are invented; only $g_5$ and the formula come from the paper.

## Connections

- The predictive-aggregation results this adapts (stacking, aggregation, super learner): [[Stacking and Predictive Model Averaging]].
- An unbiased-risk-estimate approach to choosing a shrinkage weight between the same two sources: [[Rosenman 2020 - Unbiased Risk Estimate and Common Shrinkage]].

## See Also

- [[Yang et al 2025 - CVCI Procedure and ERM Formulation]] — the procedure analysed here.
- [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]]
