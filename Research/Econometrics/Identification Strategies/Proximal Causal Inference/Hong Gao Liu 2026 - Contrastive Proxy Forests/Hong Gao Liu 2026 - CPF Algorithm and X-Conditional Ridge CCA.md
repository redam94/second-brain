---
title: "Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA"
tags:
  - source/ingested
  - topic/causal-inference
  - topic/econometrics
  - type/method
  - doc/paper
source: "[[raw/2611.32708 Hong Gao Liu 2026 - Contrastive Proxy Forests.md]]"
source_location: "Sec. 4, Algorithm 1, Fig. 1b and Thm. 1 (pp. 3-4); App. A proof of Thm. 1 (p. 12); App. B Thm. 5, Prop. 3, Thm. 6 (pp. 15-16); App. H.2 Lemma H.4 and H.3 map list (pp. 32-33); App. G implementation (p. 26)"
date_ingested: 2026-12-03
folder: "Econometrics/Identification Strategies/Proximal Causal Inference/Hong Gao Liu 2026 - Contrastive Proxy Forests"
doc_type: paper
status: ingested
depends_on:
  - "[[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]]"
  - "[[Honest Trees and Causal Forests]]"
used_by:
  - "[[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]]"
  - "[[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]]"
  - "[[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]]"
aliases:
  - CPF algorithm
  - X-conditional ridge CCA
  - X-conditional spectral contrastive loss
  - label-free proxy selection by held-out canonical correlation
---

# Hong Gao Liu 2026 - CPF Algorithm and X-Conditional Ridge CCA

> [!summary]
> CPF has two stages. **Stage 1** uses only an unlabeled pool of $(M_z,M_w,X)$: build a raw-input dictionary for each modality (token one-hots for notes, log magnitude spectra for waveforms), residualize on $(1,X)$, and fit linear heads by an $X$-conditional spectral contrastive loss whose positive pairs are the two modalities of one unit and whose negatives draw the outcome-side modality independently at the same $X$. Theorem 1 shows this loss equals $\|K_\lambda-\tilde\Theta_z\tilde\Theta_w^\top\|_F^2-\|K_\lambda\|_F^2$, so its minimizer is **$X$-conditional ridge CCA** in closed form, with no optimization error. The bandwidth $B$ and ridge $\lambda$ are chosen label-free by held-out canonical correlation. **Stage 2** applies the frozen maps to the analysis sample and fits NC-CSF (survival) or NC-CF (continuous, binary).

## Overview

The setup and the requirements (exclusion and completeness) are in [[Hong Gao Liu 2026 - Multimodal Proxies, Style and the Two Requirements]]. This note covers what CPF computes and why its pieces are chosen as they are; the guarantees are in [[Hong Gao Liu 2026 - Exclusion Inheritance, Bridges and X-Conditioning]] and [[Hong Gao Liu 2026 - Completeness Inheritance and Failure of PCA]].

## Main Content

### Raw-input dictionaries

Pretrained embeddings capture high-variance style first and can lose a weak shared signal, so CPF starts from a dictionary built from the raw input:

- **Notes (tokens):** $D_z=[E_z,\ \text{position}\times\text{token one-hot}]$, where $E_z$ is an embedding block. One-hot columns with fewer than five occurrences in the pool are dropped.
- **Waveforms:** $D_w^{(B)}=[E_w,\ \log(1+|\mathrm{DFT}_{1..B}|)]$, the log magnitude of the first $B$ discrete Fourier coefficients. The magnitude spectrum does not depend on where a recording starts (Proposition 3 below).

Columns are standardized with pool statistics. In MIMIC-IV the notes dictionary is a frozen Bio_ClinicalBERT embedding plus TF-IDF (2,768 columns) and the ECG dictionary is a pool-fitted autoencoder plus per-lead log spectra (1,264 columns).

### The $X$-conditional contrastive loss

Let $R_z,R_w$ be the residuals of the dictionaries on $(1,X)$, with covariances $\Sigma_{zz},\Sigma_{ww}$ and cross-covariance $C$. Linear heads $f=\Theta_z^\top R_z$ and $g=\Theta_w^\top R_w$ give the critic $s=f^\top g$. A positive pair is the two modalities of one unit; a negative pair draws the outcome-side modality independently at the same $X$. Feature noise $\lambda I$ is added to each view. The loss is
$$
\mathcal L_\lambda=-2\,E_{\text{pos}}[s]+E_{\text{neg}}[s^2].
$$
Conditioning negatives on $X$ removes what the modalities share only through the covariates.

> [!theorem] Theorem 1: exact solution (Hong, Gao, Liu 2026, Sec. 5)
> Assume (A1) $E[D\mid X]$ is affine in $X$ and (A2) the conditional covariance of $D$ given $X$ does not depend on $X$, for both dictionaries. With $\tilde\Theta=(\Sigma+\lambda I)^{1/2}\Theta$ for each side and
> $$
> K_\lambda=(\Sigma_{zz}+\lambda I)^{-1/2}\,C\,(\Sigma_{ww}+\lambda I)^{-1/2},
> $$
> the loss is
> $$
> \mathcal L_\lambda(\Theta_z,\Theta_w)=\big\|K_\lambda-\tilde\Theta_z\tilde\Theta_w^\top\big\|_F^2-\|K_\lambda\|_F^2 .
> $$
> Its minimizers are $X$-conditional ridge CCA up to an invertible map: with $\Gamma_d,\Omega_d$ the top-$d$ singular vectors of $K_\lambda$,
> $$
> \Theta_z=(\Sigma_{zz}+\lambda I)^{-1/2}\Gamma_d,\qquad \Theta_w=(\Sigma_{ww}+\lambda I)^{-1/2}\Omega_d .
> $$
> The same holds for population and sample moments, so there is no optimization error.

^thm-exact-ridge-cca

**Proof idea (App. A).** Independent feature noise with covariance $\lambda I$ gives $E_{\text{pos}}[s]=\mathrm{tr}(\Theta_z^\top C\Theta_w)$. For negative pairs, conditional independence of the two draws given $X$ and (A1)-(A2) give $E[s^2\mid X]=\mathrm{tr}(\Theta_z^\top(\Sigma_{zz}+\lambda I)\Theta_z\Theta_w^\top(\Sigma_{ww}+\lambda I)\Theta_w)$. Combining yields the Frobenius form; Eckart-Young then gives the minimum $-\sum_{j\le d}\rho_j(\lambda)^2$, with $\rho_j(\lambda)$ the singular values of $K_\lambda$, attained by the top-$d$ singular pairs (unique up to an invertible $d\times d$ map when $\rho_d>\rho_{d+1}$). Only $\Sigma+\lambda I\succ0$ is used.

> [!theorem] Lemma H.4: ridge limits and monotonicity (Hong, Gao, Liu 2026, App. H.2)
> (i) As $\lambda\to0$, $K_\lambda\to K_0$ when $\Sigma_{zz},\Sigma_{ww}\succ0$, and CPF reduces to $X$-conditional CCA. (ii) As $\lambda\to\infty$, $\lambda K_\lambda\to C$ and the column spaces converge to the top-$d$ singular subspaces of $C$, that is, partial least squares (PLS-SVD) of the conditional cross-covariance. (iii) Each $\rho_j(\lambda)$ is non-increasing in $\lambda$.

^lem-ridge-limits

So the ridge interpolates between CCA (whitened, style-blind) and PLS (unwhitened). Without style the whitening matters little: in group B of the synthetic benchmark PLS ties CPF (−0.2%, $z=-0.5$).

### Algorithm 1

> [!definition] Algorithm 1: Contrastive Proxy Forests (Hong, Gao, Liu 2026, p. 4)
> **Input:** unlabeled pool $\mathcal P=\{(M_z,M_w,X)\}$; analysis sample $\mathcal A=\{(X,A,Y,M_z,M_w)\}$; proxy dimension $d$; grid $G$ of bandwidths $B$ and ridges $\lambda$.
>
> **Stage 1 (pool only; $A$ and $Y$ never used).** For each $(B,\lambda)\in G$: build $D_z$ and $D_w^{(B)}$; standardize and residualize on $(1,X)$ with pool statistics; fit ridge CCA (top-$d$ singular vectors of $K_\lambda$) on 80% of $\mathcal P$; score $J(B,\lambda)$ as the sum of the $d$ canonical correlations on the other 20%. Take $(\hat B,\hat\lambda)=\arg\max J$ and refit on all of $\mathcal P$ to get $\hat\Theta_z,\hat\Theta_w$. The proxy maps are
> $$
> a(m_z)=\hat\Theta_z^\top\big(D_z(m_z)-\bar D_z\big),\qquad b(m_w)=\hat\Theta_w^\top\big(D_w(m_w)-\bar D_w\big).
> $$
> **Stage 2.** Set $\tilde W_i=b(M_{w,i})$ and $\tilde Z_i=a(M_{z,i})$; fit NC-CSF (survival) or NC-CF (continuous, binary) on $(X_i,A_i,Y_i,\tilde W_i,\tilde Z_i)$; output $\hat\tau(x)$.

^alg-cpf

The selection is label-free: no treatment or outcome enters it, so one Stage-1 fit serves any proximal estimator and outcome type. In the real-data runs $d=8$ proxies per modality, $\lambda\in\{10^{-3},10^{-2},10^{-1},1\}$, and $B$ is chosen on an 80/20 split of the pool. The added computing cost is one closed-form CCA plus the selection, once per pool.

### Why the raw-input dictionary

> [!theorem] Proposition 3: random-phase waveforms (Hong, Gao, Liu 2026, App. B)
> Let $x_t=\mu(L,X)\sin(2\pi f t/N+\varphi)+s_t(L,X)+\xi_t$ for $t=0,\dots,N-1$, with $f=f(L,X)$, $E[\xi\mid L,X]=0$ and phase $\varphi\sim\mathrm{Unif}[0,2\pi)$ independent. (a) $E[x_t\mid L,X]=s_t(L,X)$, so $\mathrm{Cov}(c^\top x,g(L,X))=\mathrm{Cov}(c^\top s,g(L,X))$: no linear function of the raw samples sees the amplitude $\mu$ or frequency $f$. (b) The magnitude spectrum with zero-padding factor $q$ satisfies $F_k\approx\tfrac{|\mu|}{2}|D_N(f-k/q)|$ plus bounded terms, a main term that depends on $(L,X)$ only.

^prop-random-phase

Numerically, the out-of-sample $R^2$ for $U$ was .97 with 48 spectral bins and at most .00 with 64 raw samples.

> [!theorem] Theorem 5: dictionary monotonicity (Hong, Gao, Liu 2026, App. B)
> Let $D$ be a compression of $D'$ ($D_z=T_zD'_z$, $D_w=T_wD'_w$ for fixed matrices; a column subset is a row selection of the identity). (a) $\rho_j(D)\le\rho_j(D')$ for every $j$, and for column subsets $\rho_j(\lambda;D)\le\rho_j(\lambda;D')$ for every $\lambda>0$. (b) The optimal contrastive loss is no larger on $D'$, and the linear confounding information $I_z(D)\preceq I_z(D')$; under (F) for $D'$, $k$ CCA proxies of $D'$ attain $I_z(D')$. (c) In the linear proximal model for $D'$, $V^*(D')\le V^*(D)$ and CPF on $D'$ attains $V^*(D')$. (d) PCA has no such property: adding a single column can drop the relevance of PCA-1 from $R^2=0.5$ to 0, while the canonical correlation stays at 0.5.

^thm-dictionary-monotonicity

So enlarging the dictionary never hurts CPF in population; the price is paid in finite pools.

### Finite pools and the ridge

> [!theorem] Theorem 6: finite pool and label-free selection (Hong, Gao, Liu 2026, App. B)
> Let the pool have $m$ rows, residualize on $[1,X]$, and set $m'=m-\mathrm{rank}[1,X]$. (a) If $\mathrm{rank}\,r_z+\mathrm{rank}\,r_w>m'$, at least $\mathrm{rank}\,r_z+\mathrm{rank}\,r_w-m'$ unregularized sample canonical correlations equal 1 under every law, independence included. (b) Every $\hat\rho_j(\lambda)$ is non-increasing in $\lambda$, and
> $$
> \hat\rho_1(\lambda)\le\frac{\|S_{zw}\|}{\sqrt{(\lambda_{\min}(S_{zz})+\lambda)(\lambda_{\min}(S_{ww})+\lambda)}}\le\frac{\|S_{zw}\|}{\lambda}.
> $$
> (c) The selected $\hat c$ and the final maps are functions of the pool and seeds, so Theorem 2 holds whatever the selection chose. (d) With probability at least $1-\delta$, $J(\hat c)\ge\max_c J(c)-2d\eta$, where $\eta\le c_0\kappa^2\big(\sqrt{\ell/m_{va}}+\ell/m_{va}\big)$, $\ell=\log(10|G|d/\delta)$ and $m_{va}$ is the validation size.

^thm-finite-pool

Part (a) is why CCA without a ridge is not enough: with dictionaries of thousands of columns, unregularized CCA finds perfect correlations in pure noise.

## Examples

> [!example] Worked check (computed here, not from the paper): what the ridge does to one canonical correlation
> Take scalar standardized residuals with $\Sigma_{zz}=\Sigma_{ww}=1$ and cross-covariance $C=0.6$. Then $K_\lambda=0.6/(1+\lambda)$. At $\lambda=0$ the canonical correlation is 0.6; at $\lambda=1$ the ridge-shrunk value is $0.6/2=0.3$. Shrinkage lowers the reported correlation but, in one dimension, not the direction. With many columns the ridge also changes which directions are chosen, moving them from CCA toward PLS (Lemma H.4).

## Connections

- The Stage-2 estimators NC-CSF and NC-CF are proximal versions of causal survival forests and generalized random forests ([[Honest Trees and Causal Forests]], [[Generalized Random Forests - Local Moment Equations]]).
- The linear estimator behind the efficiency results is proximal 2SLS ([[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]]).

## See Also

- [[Hong Gao Liu 2026 - Contrastive Proxy Forests - Overview]]
- [[Hong Gao Liu 2026 - Synthetic Benchmarks and Ablations]] — what happens when CCA is replaced by PCA, the dictionary by embeddings, or the closed form by InfoNCE heads.
