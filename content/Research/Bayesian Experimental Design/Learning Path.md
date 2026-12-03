---
title: Bayesian Experimental Design - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/bayesian-experimental-design
generated: true
date_updated: 2026-12-03
---

# Bayesian Experimental Design - Learning Path

> [!summary]
> A reading order for the 28 notes of [[Research/Bayesian Experimental Design/_Index|Bayesian Experimental Design]], in 8 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Probability and Bayesian Inference]] (Bayesian Statistics) — needed by 4 notes
- [[Introduction to Bayesian Computation]] (Bayesian Statistics) — needed by 1 note
- [[The Global Optimisation Problem]] (Probabilistic Numerics) — needed by 1 note

## Stage 1

### Foundations

- [[Lindley's Information Measure]] — **Lindley (1956), *On a Measure of the Information Provided by an Experiment* (Annals of Mathematical Statistics).**

### Multi-Armed Bandits and Thompson Sampling

- [[Multi-Armed Bandits and Thompson Sampling - Overview]] — The **multi-armed bandit (MAB)** problem formalizes sequential decision-making under uncertainty: a set of actions ("arms") with unknown reward distributions is played repeatedly, and the agent must balance **exploiting** arms known to pay well against **exploring** arms that might pay better.

## Stage 2

### Foundations

- [[Expected Information Gain]] — The **expected information gain (EIG)** is the objective function of Bayesian experimental design: the expected reduction in entropy (uncertainty) about the latent variable $\theta$ from running an experiment with design $\xi$, averaged over not-yet-observed outcomes $y$.

### Multi-Armed Bandits and Thompson Sampling

- [[Bernoulli Bandit and Thompson Sampling Algorithm]] — The **Beta-Bernoulli bandit** is the tutorial's running example: $K$ arms, each paying 1 (success) with unknown probability $\theta_k$, learned via a conjugate **Beta** posterior over each $\theta_k$.

## Stage 3

### Bayesian Experimental Design

- [[Bayesian Experimental Design - Overview]] — **Bayesian experimental design (BED / BOED)** chooses experiment designs $\xi$ that maximize the **expected information gain (EIG)** about latent variables $\theta$ — the expected reduction in posterior entropy, equivalently the mutual information $\mathrm{MI}_\xi(\theta; y)$.

### Foundations

- [[Nested Estimation and Nested Monte Carlo]] — Because the EIG is a *nested* expectation — an outer expectation over $(\theta,y)$ of a log-ratio whose inner term ($p(y\mid\xi)$ or $p(\theta\mid y,\xi)$) is itself an intractable expectation — it cannot be estimated by conventional Monte Carlo.
- [[Sequential and Adaptive BED]] — **Bayesian adaptive design (BAD)** extends BED to a sequence of $T$ experiment steps, choosing each design $\xi_t$ after seeing the history $h_{t-1}=\{(\xi_k,y_k)\}_{k<t}$.

### Multi-Armed Bandits and Thompson Sampling

- [[Contextual and Linear Bandits]] — The general Thompson-sampling algorithm (Algorithm 4.2, [[Bernoulli Bandit and Thompson Sampling Algorithm]]) extends far past independent Bernoulli arms: rewards can be **linear** or **logistic (generalized linear)** functions of a parameter vector, actions can carry **side information/context** observed before each decision, and the parameter space can be a **matrix** (product assortment) rather than a vector.
- [[UCB and Greedy Algorithms for Bandits]] — Before Thompson sampling, two other families of exploration rules dominate the bandit literature.

## Stage 4

### Modern BED Review

- [[Modern Bayesian Experimental Design - Overview]] — **Rainforth, Foster, Ivanova & Bickford Smith (2023), *Modern Bayesian Experimental Design* (Statistical Science).**

### Multi-Armed Bandits and Thompson Sampling

- [[Approximate Thompson Sampling and Practical Extensions]] — Exact conjugate posteriors (Beta-Bernoulli, Gaussian-linear) are the exception, not the rule.
- [[Regret Bounds for Thompson Sampling]] — **Regret** measures the cumulative reward lost to not knowing $\theta$ in advance.

### Variational EIG Estimators

- [[Variational BOED - Overview]] — **Foster et al. (2019), *Variational Bayesian Optimal Experimental Design* (NeurIPS).**

## Stage 5

### Gradient-Based Unified BOED

- [[Unified SGD BOED - Overview]] — **Foster et al. (2020), *A Unified Stochastic Gradient Approach to Designing Bayesian-Optimal Experiments* (AISTATS).**

### Modern BED Review

- [[Information-Theoretic Design Objectives]] — The review's case for the EIG and for a *Bayesian* approach to design.
- [[The Computational Revolution in EIG Estimation]] — The review's §3 organizes the recent breakthroughs in EIG estimation into three threads, all aimed at escaping nested Monte Carlo's biased, $\mathcal{O}(C^{-1/3})$ trap.

### Variational EIG Estimators

- [[Convergence Rates and Estimator Selection]] — The variational EIG estimators converge at $\mathcal{O}(T^{-1/2})$ in total cost $T=\mathcal{O}(N+K)$ — matching ordinary Monte Carlo and beating NMC's $\mathcal{O}(T^{-1/3})$ — *when the variational family contains the target*.
- [[Variational NMC Estimator]] — The **variational nested Monte Carlo (VNMC)** estimator $\hat\mu_{\text{VNMC}}$ combines a learned posterior proposal $q_v(\theta\mid y,d)$ with importance-sampled NMC.
- [[Variational Posterior Estimator (Barber-Agakov)]] — The **variational posterior estimator** $\hat\mu_{\text{post}}$ learns an amortized approximation $q_p(\theta\mid y,d)$ to the true posterior and substitutes it into the EIG.

## Stage 6

### Gradient-Based Unified BOED

- [[Adaptive Contrastive Estimation (ACE)]] — **Adaptive Contrastive Estimation (ACE)** is Foster 2020's recommended EIG lower bound.

### Modern BED Review

- [[Optimization and Gradient Schemes for BED]] — Estimating the EIG is only half the job — the goal is to *optimize* it over designs.

### Variational EIG Estimators

- [[Variational Marginal Estimator]] — The **variational marginal estimator** $\hat\mu_{\text{marg}}$ learns an approximation $q_m(y\mid d)$ to the intractable marginal likelihood $p(y\mid d)$ and substitutes it into the likelihood form of the EIG.

## Stage 7

### Gradient-Based Unified BOED

- [[Prior Contrastive Estimation (PCE)]] — **Prior Contrastive Estimation (PCE)** is the simplification of [[Adaptive Contrastive Estimation (ACE)|ACE]] that draws the contrastive samples from the **prior** $p(\theta)$ instead of a learned inference network $q_\phi$.

### Modern BED Review

- [[From Designs to Policies (Deep Adaptive Design)]] — The review's signature "what's new" contribution: replace per-step design *optimization* with a pre-trained design **policy**.

### Variational EIG Estimators

- [[Implicit Likelihood Estimator]] — The **implicit-likelihood estimator** $\hat\mu_{m+\ell}$ handles models whose likelihood $p(y\mid\theta,d)$ can be **sampled but not evaluated** (e.g. random-effects / nuisance-variable models, where $p(y\mid\theta,d)=\mathbb{E}_{p(\psi\mid\theta)}[p(y\mid\theta,\psi,d)]$ is intractable).

## Stage 8

### Gradient-Based Unified BOED

- [[High-Dimensional Design Applications]] — The five experiments of Foster 2020 demonstrate that one-stage gradient BOED scales where two-stage methods fail.
- [[Likelihood-Free ACE and Gradient Estimation]] — Two extensions that make ACE deployable.

### Modern BED Review

- [[Open Challenges and Future Directions]] — The review's §5 lays out where BED should go next: **(1) Policy-based BAD** is powerful but fledgling — scaling and better architectures/objectives are the frontier.
