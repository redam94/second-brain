---
title: "Chen et al 2023 - Supergeo Size, Robustness and Inference"
tags:
  - source/ingested
  - topic/market-response
  - topic/geo-experiments
  - type/method
  - doc/paper
source: "[[raw/2301.12044 Chen et al 2023 - Supergeo Design.md]]"
source_location: "Appendix C (Choosing supergeo sizes), Eq. (8), C.1, Tables 4-5, Figures 6-7, pp. 26-33; Appendix D (Inference), D.1-D.2, pp. 30-32"
date_ingested: 2026-12-03
folder: "Market Response Models/Geo-Experiment Methodology/Chen et al 2023 - Supergeo Design"
doc_type: paper
status: ingested
depends_on:
  - "[[Chen et al 2023 - NP-Hardness and MIP Formulation]]"
  - "[[Fisher Randomization Test and the Sharp Null]]"
used_by: []
aliases:
  - choosing supergeo sizes
  - supergeo adversarial noise
  - supergeo permutation inference
---

# Chen et al 2023 - Supergeo Size, Robustness and Inference

> [!summary]
> Bigger supergeos fit the pretest data better but not the test data, and they leave fewer random assignments. With adversarial per-geo noise bounded by $\eta Z_g$ and chosen after the design is seen, the worst-case variance of the empirical estimator gains a term $\eta^2\sum_k(Z_{G_{k,+}}+Z_{G_{k,-}})^2$ that grows as pairs get larger and fewer. On a 40-geo synthetic dataset, test loss and RMSE bottom out at a maximum pair size of 3 or 4, which is why the paper caps pairs at 4. The paper develops no new inference method; it points to Trimmed Match's $t$-approximation and to permutation tests of the sharp null, inverted for intervals. Plug-in 80% intervals undercover badly in the 40-geo study (62-85%).

## Overview

Appendix C supplies the theory and evidence behind the size cap $u$ of [[Chen et al 2023 - NP-Hardness and MIP Formulation]]. Appendix D says how to test and build intervals after a supergeo experiment.

## Main Content

### Why many smaller pairs: an adversarial view (Appendix C)

In the spirit of Banerjee et al. (2020), the design is shown to a potentially adversarial audience. An "over-optimised" design, for example two large supergeos with only two possible assignments, lets an adversary posit an unobserved confounder that differs between the two supergeos and correlates with the outcome. When the assignment comes from many independent draws, as with many small supergeo pairs, that is much harder.

**Model.** Keep the fixed budget and homogeneous $\theta$ of Section 2.1, and add adversarial noise to the outcome:

$$
R_g=\theta\cdot S_g+Z_g+\delta_g,
$$

where the adversary picks the $\delta_g$ after seeing the supergeo pairs but before the random assignment is realised, subject to $\lvert\delta_g\rvert\le\eta\cdot Z_g$ for a constant $\eta$. With $\delta_G:=\sum_{g\in G}\delta_g$,

$$
\hat\theta=\theta+\frac1B\sum_kA_k\big(Z_{G_{k,+}}+\delta_{G_{k,+}}-Z_{G_{k,-}}-\delta_{G_{k,-}}\big),
$$

which remains unbiased whatever the $\delta_g$, since the $A_k$ are independent of the noise, with variance $B^{-2}\sum_k(Z_{G_{k,+}}+\delta_{G_{k,+}}-Z_{G_{k,-}}-\delta_{G_{k,-}})^2$.

> [!theorem] Result: worst-case variance under bounded adversarial noise (Chen et al 2023, Eq. 8)
> Assuming without loss of generality $Z_{G_{k,+}}\ge Z_{G_{k,-}}$, the adversary maximises the variance with $\delta_{G_{k,+}}=\eta Z_{G_{k,+}}$ and $\delta_{G_{k,-}}=-\eta Z_{G_{k,-}}$, giving
> $$
> \max_{\{\delta_g\}}\operatorname{var}\big[\hat\theta(\{\delta_g\})\big]=\frac1{B^2}\sum_k\Big(\big(Z_{G_{k,+}}-Z_{G_{k,-}}\big)^2+2\eta\big\lvert Z^2_{G_{k,+}}-Z^2_{G_{k,-}}\big\rvert+\eta^2\big(Z_{G_{k,+}}+Z_{G_{k,-}}\big)^2\Big).\qquad(8)
> $$
> The third term penalises supergeo pairs that are too large, which motivates building many smaller pairs.

^thm-supergeo-adversarial-variance

### Empirical results on choosing the size (Appendix C.1)

Because large subset sizes are computationally expensive, these experiments use a synthetic dataset of 40 geos generated as in Section 5.1 of Chen et al. (2021).

- **Pretest loss vs test loss (Figure 6).** As the maximum pair size goes from 2 to 8, the Eq. (7) loss computed with $R^{\mathrm{pre}}_g$ keeps falling (log scale), but the loss computed with $R^{\mathrm{test}}_g$ reaches its minimum at size 4 and stays roughly flat beyond. This confirms that large subsets overfit the pretest data.
- **No adversarial noise (Table 4).** Repeating the Section 4.1 evaluation with $\theta_g=1$: RMSE is minimised at size 4 or 3 depending on the estimator and does not fall further. Coverage is for nominal 80% intervals from the Student's $t$ approximation of Chen & Au (2022, Sec. 5.2); bias is close to zero and not reported.

| Max size | # pairs | Empirical RMSE | Empirical cov. | Trimmed RMSE | Trimmed cov. |
|---|---|---|---|---|---|
| 2 | 20 | 0.554 | 76% | 0.326 | 70% |
| 3 | 14 | 0.163 | 85% | **0.059** | 76% |
| 4 | 10 | **0.100** | 76% | 0.099 | 62% |
| 5 | 8 | 0.104 | 76% | 0.105 | 67% |
| 6 | 7 | 0.165 | 75% | 0.139 | 63% |
| 7 | 6 | 0.105 | 78% | 0.114 | 75% |
| 8 | 5 | 0.113 | 69% | 0.120 | 63% |

- **With adversarial noise (Table 5).** Given a design with $Z_{G_{k,+}}\ge Z_{G_{k,-}}$, set $Z_{G_{k,+}}\to(1+\eta)Z_{G_{k,+}}$ and $Z_{G_{k,-}}\to(1-\eta)Z_{G_{k,-}}$, with $\eta\in\{0.05,0.07\}$. RMSE of the empirical estimator first falls with size, because the first two terms of Eq. (8) reward better-matched pairs, then rises, because the third term grows as the number of pairs drops. Figure 7 shows histograms for $\eta=0.07$, which become visibly lumpier at the largest sizes.

| Max size | RMSE, $\eta=0.05$ | RMSE, $\eta=0.07$ |
|---|---|---|
| 2 | 0.79 | 0.90 |
| 3 | 0.44 | 0.55 |
| 4 | **0.39** | **0.52** |
| 5 | 0.42 | 0.55 |
| 6 | 0.50 | 0.63 |
| 7 | 0.47 | 0.61 |
| 8 | 0.50 | 0.65 |

### Inference (Appendix D)

The paper does not develop new inference for matched pairs designs but outlines two routes.

1. **Student's $t$ approximation (D.1).** Use the interval of Section 5.2 of Chen & Au (2022) for $\theta$ ([[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]]). It needs at least two pairs and improves with more.
2. **Permutation-based inference (D.2).**

> [!definition] Definition: permutation test and interval for a supergeo experiment (Chen et al 2023, App. D.2)
> Under the sharp null of zero treatment effect in every geo, assignment does not matter and $\hat\theta$ is a random draw from $\{\hat\theta_a\}_{a\in\mathcal A}$, $\mathcal A$ the set of all possible assignments. Approximate that distribution by re-drawing assignments and recomputing $\hat\theta_a$; reject if the observed $\hat\theta$ falls beyond chosen quantiles (for example 10% or 90%). To get an interval, for each candidate $\theta^*$ and $H_0:\theta=\theta^*$, remove the effect $\theta^*$ from the treated units' responses, re-draw an assignment $a$, inject the effect into the newly treated units, re-estimate $\hat\theta_a$, repeat to build the null distribution, and test as for $\theta^*=0$. The interval is the set of $\theta^*$ not rejected. The authors note this inversion needs additional assumptions.

^def-supergeo-permutation-inference

With $K$ supergeo pairs there are only $2^K$ assignments, so the attainable significance levels depend on $K$: two big supergeos (one pair) give just two assignments, which is why the size cap also serves inference.

## Examples

> [!example] Example: how few pairs limits a permutation test
> With the Table 4 design at maximum size 8 there are 5 pairs and $2^5=32$ assignments, so the smallest attainable one-sided p-value is $1/32\approx0.031$, and a two-sided 5% test is impossible. At maximum size 4, 10 pairs give $2^{10}=1024$ assignments, ample for conventional levels.

## Connections

- Exact randomization tests and the sharp null: [[Fisher Randomization Test and the Sharp Null]], [[Permutation Tests and Exact Inference]], [[Randomization Inference - Overview]].
- Test inversion for intervals in a matched-pair geo design, with symmetric residuals: [[Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives]].
- Undercoverage of Trimmed Match's plug-in intervals was already noted in [[Chen Au 2019 - Trim Rate Selection and Simulation Study]] (86-92% at nominal 90% with 50 pairs); here, with 5-20 pairs, it is worse.
- Exact, finite-sample alternatives for synthetic-control designs: [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]].

## See Also

- [[Chen et al 2023 - Supergeo Design - Overview]] — the paper on one page.
- [[Chen et al 2023 - Empirical Evaluation on DMA Data]] — the 210-DMA results using size cap 4.
