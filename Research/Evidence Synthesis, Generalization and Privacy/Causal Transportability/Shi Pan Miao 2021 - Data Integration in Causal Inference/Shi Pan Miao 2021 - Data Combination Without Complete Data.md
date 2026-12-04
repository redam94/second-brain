---
title: "Shi Pan Miao 2021 - Data Combination Without Complete Data"
tags:
  - source/ingested
  - topic/causal-transportability
  - type/method
  - doc/paper
source: "[[raw/2110.01106 Shi Pan Miao 2021 - Data Integration in Causal Inference.md]]"
source_location: "Sec. 4 intro and Sec. 4.1 (4.1.1-4.1.3), pp. 12-15, eqs. (9)-(10); Sec. 4.3, pp. 17-18; Table 2, p. 37"
date_ingested: 2026-12-03
folder: "Evidence Synthesis, Generalization and Privacy/Causal Transportability/Shi Pan Miao 2021 - Data Integration in Causal Inference"
doc_type: paper
status: ingested
depends_on:
  - "[[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]]"
  - "[[Shi Pan Miao 2021 - Generalizability and Transportability Estimators]]"
  - "[[Missing Data Models]]"
  - "[[Bareinboim 2016 - Transportability and Data Fusion]]"
used_by:
  - "[[Shi Pan Miao 2021 - Two-Sample IV and Mendelian Randomization]]"
aliases:
  - data combination with moment restrictions
  - statistical matching (data fusion)
  - regression with data fusion
---

# Shi Pan Miao 2021 - Data Combination Without Complete Data

> [!summary]
> Section 4.1 treats the case where no sample holds every variable. Sample $S=1$ observes $(Z,Y)$, sample $S=0$ observes $(Z,X)$, and only $Z$ is shared. A parameter defined by moment conditions on the joint distribution can still be identified if selection is ignorable given $Z$. Doubly robust, locally efficient estimators then exist (Graham, Pinto & Egel 2016; Shu & Tan 2020). This is immediate when the moment separates into a $Y$ part and an $X$ part. Without separability, identification needs **conditional independence** $Y\perp X\mid Z$, which also justifies **statistical matching**. For a regression of $Y$ on $(Z,X)$, Evans et al. give a doubly robust estimator. Section 4.3 adds two cases: only the treatment is shared, which yields sharp bounds; and $K$ datasets each carrying one covariate block, where summary statistics identify a linear ATE.

## Main Content

### Moment restrictions with data combination (Sec. 4.1.1)

The merged sample is $(Y_iS_i,\;Z_i,\;X_i(1-S_i),\;S_i)$, with $S=1$ drawn from the population of interest and $S=0$ an independent auxiliary sample. The parameter $\theta\in\mathbb R^k$ is the unique solution of
$$
\mathbb E[m(Y,X,Z;\theta)\mid S=1]=0,
$$
which covers maximum likelihood and GMM. Two examples from the paper:

- **ATT.** Let $S$ be a binary treatment indicator, $(Y,X)$ the potential outcomes under treatment and control, $Z$ pre-treatment covariates, and $m=Y-X-\theta$. The "missing" $X$ in the treated sample is the counterfactual control outcome.
- **Two-sample IV.** $Z$ instruments, $X$ the treatment, $Y$ the outcome, and $m=Z(Y-\theta_0X-\theta_1^\top Z)$.

Assumptions: selection exchangeability $S\perp(Y,X)\mid Z$ and positivity $P(S=s\mid Z)>0$.

> [!theorem] AIPW for the case with no $Y$ (eq. (9), Shu & Tan 2020 via Chen, Hong & Tarozzi 2008)
> When the moment involves only $(X,Z)$ and $X$ is missing in $S=1$, solve $n^{-1}\sum_i\hat U=0$ with
> $$
> U(S,X,Z;m,\theta)=S\,\mathbb E[m(X,Z;\theta)\mid Z]+(1-S)\frac{P(S=1\mid Z)}{P(S=0\mid Z)}\Big\{m(X,Z;\theta)-\mathbb E[m(X,Z;\theta)\mid Z]\Big\}.
> $$
> It is consistent if either $P(S=1\mid Z)$ or $\mathbb E[m\mid Z]$ is correct. Setting $\mathbb E[m\mid Z]\equiv0$ gives IPW; setting the odds to zero gives outcome regression.

^thm-aipw-data-combination-shi

**Separable moments.** When $\mathbb E[m\mid S=1]=\mathbb E[m_1(Y,Z;\theta)-m_0(X,Z;\theta)\mid S=1]$, the $m_1$ part is estimated directly in $S=1$. The $m_0$ part is handled by eq. (9). The combined estimating function is $U_1=S\,m_1(Y,Z;\theta)-U(S,X,Z;m_0,\theta)$. Both examples above are separable.

**Conditional independence.** Without separability, an alternative is $Y\perp X\mid Z$ (Ridder & Moffitt 2007). Then
$$
f(Y,X,Z)=f(Y\mid Z)\,f(X,Z)=f(X\mid Z)\,f(Y,Z),
$$
and each factor is estimable from one sample. The review cites Ridder & Moffitt (2007) and Ogburn et al. (2020) for this route.

### Statistical matching (Sec. 4.1.2)

- When enough units appear in both files, linking them is **record linkage**. The review leaves this out of scope.
- When the files are from the same population with no common units, **statistical matching** pairs records on $Z$ and imputes each record's missing variable from its match. It is valid under $Y\perp X\mid Z$, in which case matching on $Z$ is enough.

### Regression with data fusion (Sec. 4.1.3)

The target is the coefficient $\theta$ of a correctly specified $\mathbb E[Y\mid Z,X;\theta]$, with both samples iid from the same population. Selection exchangeability and positivity are assumed; neither separability nor conditional independence is. Identification is hard even for linear models.

> [!theorem] Doubly robust estimating function for regression with data fusion (eq. (10), Evans et al. 2018)
> $$
> U=g(Z)\Big\{\frac{S}{P(S=1\mid Z)}\big(Y-\mathbb E[Y\mid Z;\theta]\big)+\frac{1-S}{P(S=0\mid Z)}\big(\mathbb E[Y\mid Z;\theta]-\mathbb E[Y\mid Z,X;\theta]\big)\Big\},
> $$
> with $g$ of the same dimension as $\theta$. It is consistent if either $f(X\mid Z)$ or $P(S=1\mid Z)$ is correctly specified. Misspecifying $f(X\mid Z)$ so that $\mathbb E[Y\mid Z]\to0$ gives an IPW estimator; setting $P(S=1\mid Z)\to0.5$ gives an imputation estimator.

^thm-dr-regression-fusion-shi

### Other settings (Sec. 4.3)

- **Only the treatment is shared** (ref. [98]). One file has $(A,Y)$, another $(A,X)$, so $\mathbb E[Y\mid A,X]$ cannot be identified without more assumptions. Bounding the IPW form $\mathbb E[I(A=a)Y/P(A=a\mid X)]$ with a continuous version of the monotone rearrangement inequality gives **sharp bounds** on $\mathbb E[Y(a)]$.
- **$K+1$ datasets** (Li, Miao et al. 2020, ref. [63]). Covariates split into blocks $X=(X_1,\dots,X_K)$. Dataset $k$ has $(A,Y,X_k)$ and dataset $K+1$ has all of $X$. Assume $Y(a)\perp A\mid X$, $S$ randomly assigned, and a linear additive $\mathbb E[Y\mid A,X;\beta]$. Then the coefficient of $A$, the ATE under that model, is identifiable from **summary-level statistics** alone.

## Examples

> [!example] Example: exposure and sales in separate files
> (Illustration, not from the paper.) A publisher has ad exposure $X$ by household with demographics $Z$. A retailer has purchases $Y$ by household with the same demographics $Z$. A clean room forbids a household-level join. Two routes follow from this note. Under $Y\perp X\mid Z$, statistical matching on $Z$ creates a fused file. But that assumption says exposure carries no information about purchases beyond demographics, which is exactly the causal question, so it assumes the answer away. The $K+1$ result is closer to useful: if the advertiser's own experiment records $(A,Y)$ with some covariate blocks, and the partner supplies the others, linear-model summary statistics can be combined without row-level sharing.

## Connections

- The graphical theory of fusing heterogeneous datasets: [[Bareinboim 2016 - Transportability and Data Fusion]].
- Missing-at-random reasoning behind selection exchangeability given $Z$: [[Missing Data Models]].
- The IV special case in depth: [[Shi Pan Miao 2021 - Two-Sample IV and Mendelian Randomization]].
- Multiply robust estimators under several working models: [[Hung Chen 2026 - Multiply Robust Estimation and Efficiency]].

## See Also

- [[Shi Pan Miao 2021 - Distributed, Bayesian and Causal Discovery Settings]] — sharing only summaries across sites.
- [[Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview]]
