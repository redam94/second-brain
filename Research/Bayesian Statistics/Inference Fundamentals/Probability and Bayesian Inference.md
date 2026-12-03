---
title: "Probability and Bayesian Inference"
tags:
  - source/ingested
  - topic/bayesian-statistics
  - topic/probability
  - type/concept
  - doc/textbook
source: "[[raw/BDA3.pdf]]"
date_ingested: 2026-04-08
folder: "Bayesian Statistics/Inference Fundamentals"
aliases:
  - "Bayes' theorem"
  - "Bayesian inference"
doc_type: textbook
source_location: "BDA3 Ch.1, pp. 3-28"
depends_on:
  - "[[raw/BDA3.pdf]]"
used_by:
  - "[[Single-Parameter Models]]"
  - "[[Garden of Forking Data]]"
  - "[[Statistical Rethinking - The Golem of Prague]]"
  - "[[Decision Analysis]]"
  - "[[BDA3 - Overview]]"
  - "[[Q - Differences Between Frequentist and Bayesian Statistics]]"
  - "[[Transformers and LLM Foundations - Overview]]"
  - "[[Autoregressive Language Modeling and Pretraining]]"
  - "[[Expected Information Gain]]"
  - "[[Lindley's Information Measure]]"
  - "[[Bernoulli Bandit and Thompson Sampling Algorithm]]"
  - "[[Multi-Armed Bandits and Thompson Sampling - Overview]]"
  - "[[Approximation Methods]]"
  - "[[Introduction to Bayesian Computation]]"
  - "[[MCMC Basics]]"
  - "[[Asymptotics and Frequentist Connections]]"
  - "[[Hierarchical Models]]"
  - "[[Multiparameter Models]]"
  - "[[Posterior Sampling and Summarization]]"
  - "[[Data Collection Models]]"
  - "[[Model Checking]]"
  - "[[Bayesian Linear Regression]]"
  - "[[Linear Models in Statistical Rethinking]]"
  - "[[Spurious Association and Confounds]]"
  - "[[Bayesian Workflow - Overview]]"
  - "[[Choosing and Building Models]]"
  - "[[Bioassay - A First Probabilistic Program]]"
  - "[[Why Bayes - Benefits, Costs, and Borders]]"
---

# Probability and Bayesian Inference

> [!summary]
> Chapter 1 of BDA3 establishes the three steps of Bayesian data analysis and the notation used throughout the book. Bayesian inference treats all unknowns as random variables with probability distributions.

## The Three Steps of Bayesian Data Analysis

1. **Set up a full probability model** — a joint distribution $p(\theta, y)$ for all observable and unobservable quantities, consistent with domain knowledge
2. **Condition on observed data** — compute the posterior distribution $p(\theta \mid y)$
3. **Evaluate model fit** — check whether the model is adequate via [[Model Checking|posterior predictive checks]] and sensitivity analysis

## Core Formula

Bayes' theorem is the foundation:

$$
p(\theta \mid y) = \frac{p(y \mid \theta)\, p(\theta)}{p(y)} \propto p(y \mid \theta)\, p(\theta)
$$

where $p(\theta)$ is the **prior**, $p(y \mid \theta)$ is the **likelihood**, and $p(\theta \mid y)$ is the **posterior**.

## Key Concepts

- **Notation**: joint density $p(\theta, y) = p(\theta) \, p(y \mid \theta)$ — conditioning on the model $H$ is always implicit
- **Prediction**: posterior predictive distribution $p(\tilde{y} \mid y) = \int p(\tilde{y} \mid \theta)\, p(\theta \mid y)\, d\theta$
- **Law of total variance**: $\text{var}(u) = \text{E}(\text{var}(u \mid v)) + \text{var}(\text{E}(u \mid v))$
- **Computation**: simulation-based inference — draw $S$ samples from the posterior and use sample statistics as estimates (see [[Introduction to Bayesian Computation]])
- Uses R and Stan for computation (Appendix C)

## See Also

- [[Single-Parameter Models]] — first concrete applications of Bayes' theorem
- [[Hierarchical Models]] — modeling with multiple levels of uncertainty
- [[Bayesian Workflow - Overview]] — the full iterative workflow beyond these three steps
- [[Overfitting and Information Criteria]] — KL divergence and the information-theoretic score criteria are built on the probability framework here
