---
title: Research Methodology - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/research-methodology
generated: true
date_updated: 2026-12-03
---

# Research Methodology - Learning Path

> [!summary]
> A reading order for the 42 notes of [[Research/Research Methodology/_Index|Research Methodology]], in 11 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Potential Outcomes Framework]] (Bayesian Statistics) — needed by 9 notes
- [[The Experimental Ideal]] (Econometrics) — needed by 9 notes
- [[The Selection Problem]] (Econometrics) — needed by 6 notes
- [[DAGs and Causal Identification]] (Econometrics) — needed by 3 notes
- [[Hierarchical Models]] (Bayesian Statistics) — needed by 3 notes
- [[Conditional Independence Assumption]] (Econometrics) — needed by 2 notes
- [[Directed Acyclic Graphs]] (Econometrics) — needed by 2 notes
- [[Omitted Variables Bias]] (Econometrics) — needed by 2 notes
- [[Regression and the CEF]] (Econometrics) — needed by 2 notes
- [[Causal Estimands]] (Bayesian Statistics) — needed by 1 note
- [[Instrumental Variables]] (Econometrics) — needed by 1 note
- [[Randomization Inference - Overview]] (Econometrics) — needed by 1 note
- [[Research Questions in Econometrics]] (Econometrics) — needed by 1 note

## Stage 1

### Research Methodology

- [[Activity Bias in Advertising]] — Lewis, Rao, & Reiley (2011) demonstrate that observational methods massively overestimate the causal effects of online advertising.
- [[Garden of Forking Paths]] — Gelman & Loken (2013) argue that multiple comparisons can be a problem even when researchers perform only a single analysis and have their hypothesis in advance.
- [[Logic of Regression Adjustment]] — Regression adjustment uses measured confounders to identify the causal effect of a treatment by blocking backdoor paths in a DAG.
- [[Table 2 Fallacy]] — The Table 2 Fallacy is the practice of presenting regression confounders (nuisance parameters) alongside the treatment of interest and interpreting their coefficients as total causal effects.
- [[Within-Between Persons Distinction - Overview]] — Rohrer & Murayama (2023) clarify the relationship between the within-/between-persons distinction and causal inference in longitudinal data.

## Stage 2

### Research Methodology

- [[Estimands in Longitudinal Research]] — Rohrer & Murayama argue that researchers should begin with a well-defined theoretical estimand — a causal quantity that exists outside any statistical model — before choosing a longitudinal design or analysis.
- [[Nuisance Parameter Bias Simulation]] — A simulation study by A. Jordan Nafa (2022) demonstrates empirically that nuisance parameters in multivariable regression are almost never recoverable as causal effects, and that this bias does not shrink with sample size.
- [[Observational vs Experimental Methods in Advertising]] — The three experiments in [[Activity Bias in Advertising]] provide a powerful case study of observational methods failing spectacularly.
- [[Researcher Degrees of Freedom]] — The concept of "researcher degrees of freedom" describes how the many decision points in data analysis — each seemingly innocuous — create an enormous space of possible analyses.
- [[Within-Between Persons Causal Inference]] — The within/between-persons distinction matters for causal inference because different types of confounders operate at each level.

## Stage 3

### Research Methodology

- [[Fixed-Effects Model]] — The fixed-effects (FE) model (equivalently: within-person mean centering) controls for unobserved time-invariant confounders by focusing only on within-person deviations from individual means.

### Experimental Design

- [[Power Analysis and Sample Size]] — Power analysis determines the minimum sample size needed to detect a meaningful effect.

### Pre-registration and Open Science

- [[Pre-registration and Open Science - Overview]] — Pre-registration is the practice of committing to research questions and an analysis plan **before** observing the research outcomes.

## Stage 4

### Research Methodology

- [[Cross-Lagged and Dynamic Panel Models]] — The cross-lagged panel model (CLPM) and dynamic panel model (DPM) both target **lagged reciprocal** causal effects in longitudinal data.

### Experimental Design

- [[Multiple Testing Corrections]] — When performing many statistical tests simultaneously, the probability of false positives increases dramatically.
- [[Survival Analysis]] — Survival analysis studies the time until an event of interest occurs.

### Experimental Design / Online Experimentation

- [[Online Experimentation - Overview]] — **Online controlled experiments (OCEs, "A/B tests")** are randomized experiments run on live traffic at very large scale: thousands of experiments per year, millions of units per experiment, results streaming into a dashboard in near real time.

### Pre-registration and Open Science

- [[Prediction vs Postdiction]] — **Prediction** (confirmatory research) acquires new data to *test* an idea about what will occur; **postdiction** (exploratory research) uses existing data to *generate* an explanation for what occurred.

## Stage 5

### Research Methodology

- [[Forking Paths and Bayesian Approaches]] — The [[Garden of Forking Paths]] problem is fundamentally about frequentist p-values being invalid when analysis is data-contingent.
- [[Multiple Comparisons - Bayesian Perspective]] — Gelman, Hill & Yajima (2009) argue that classical multiple comparisons corrections (Bonferroni, FDR) are often unnecessary because **multilevel models naturally handle multiplicity** through partial pooling.

### Experimental Design / Delayed and Censored Feedback

- [[Delayed and Censored Feedback - Overview]] — Many experimentation and measurement settings reward you with a **label that arrives late, and sometimes never**: a display ad click may lead to a purchase weeks later (or not at all); a bandit action's payoff may only be revealed after a stochastic delay that can exceed how long you're willing to wait.

### Experimental Design / Online Experimentation

- [[CUPED and Regression-Adjusted Variance Reduction]] — **CUPED** (Controlled-experiment Using Pre-Experiment Data; Deng, Xu, Kohavi & Walker, WSDM 2013) imports the Monte Carlo **control variate** trick into A/B testing.
- [[Interference and Marketplace Experiments]] — The difference-in-means estimator is unbiased for the average treatment effect only under **SUTVA**: a unit's outcome may not depend on anyone else's assignment.
- [[Sample Ratio Mismatch and Trustworthiness Checks]] — A **sample ratio mismatch (SRM)** occurs when the observed split of units across variants differs significantly from the configured split (say 50/50).
- [[The Peeking Problem and Optional Stopping]] — A fixed-horizon $p$-value is only valid at the sample size chosen **before** looking at data.

### Pre-registration and Open Science

- [[Pre-analysis Plans and the Open Science Ecosystem]] — A **pre-analysis plan (PAP)** is the document that makes pre-registration concrete: it pins down the research questions and every analytic decision before the data are seen.
- [[Pre-registration vs Registered Reports]] — Pre-registration and Registered Reports are **two distinct mechanisms** for committing to a plan before seeing results.

## Stage 6

### Experimental Design

- [[Type S and Type M Errors]] — Type S (sign) and Type M (magnitude) errors reframe statistical error beyond the classical Type 1/Type 2 dichotomy.

### Experimental Design / Delayed and Censored Feedback

- [[Delayed Feedback Model for Conversion Prediction]] — Chapelle (2014) models **post-click conversion probability** in display advertising, where conversions can occur up to 30 days after a click.

### Experimental Design / Online Experimentation

- [[Always-Valid p-values and the mSPRT]] — Johari, Pekelis & Walsh (2015; *Operations Research* 2022) keep the familiar $p$-value interface but change its guarantee: an **always-valid $p$-value process** $(p_n)$ satisfies $\mathbb P_{\theta_0}(p_T \le s) \le s$ at **every stopping time** $T$, so users may watch the dashboard continuously and stop whenever they like.
- [[Switchback Experiment Design and Analysis]] — A **switchback experiment** treats an entire market (a city, a marketplace, a set of SKUs) as *one* unit and randomizes it between treatment and control **over time**.

### Pre-registration and Open Science

- [[Limits and Objections to Pre-registration]] — Pre-registration **reduces but does not eliminate** bias.

## Stage 7

### Research Methodology

- [[Gelman Loken 2013 - Garden of Forking Paths - Overview]] — Gelman & Loken argue that a multiple-comparisons problem exists **even when a researcher runs only one analysis and had a research hypothesis in advance**: if the details of data exclusion, coding, subgroup choice and main-effect-vs-interaction focus would have been different had the data been different, the analysis is $T(y;\varphi(y))$, not a pre-registered $T(y;\varphi)$.

### Experimental Design / Delayed and Censored Feedback

- [[Bandit Models with Delayed and Censored Feedback]] — Vernade, Cappé & Perchet (2017) embed Chapelle's conversion/delay structure into a **stochastic multi-armed bandit**: pulling arm $k$ triggers a Bernoulli "will it convert" indicator $C_t$ and a stochastic delay $D_t$ (known CDF $\tau$), and the reward actually credited at each round is the running sum of conversions that have arrived by then.
- [[EM and Gradient Optimization for the Delayed Feedback Model]] — Chapelle (2014) fits the joint classifier-plus-delay model of [[Delayed Feedback Model for Conversion Prediction]] two equivalent ways: (1) an **EM algorithm** that infers the latent conversion indicator $C$ and reduces to a weighted logistic regression + a weighted censored exponential regression at each M-step, or (2) **direct gradient descent** on the (non-convex) regularized negative log-likelihood.

### Experimental Design / Online Experimentation

- [[Confidence Sequences]] — A $(1-\alpha)$ **confidence sequence** is a sequence of intervals $(\mathrm{CI}_t)_{t \ge 1}$ with $\mathbb P(\forall t \ge 1: \theta_t \in \mathrm{CI}_t) \ge 1 - \alpha$: the coverage statement holds *simultaneously for all sample sizes*, hence at any data-dependent stopping time.

## Stage 8

### Research Methodology

- [[Gelman Loken 2013 - Four Testing Procedures and the Data-Contingent Decision Variable]] — Section 1 sets up the paper's only formal device: a decision variable $\varphi$ that indexes every analysis choice (controls, transformations, coding and exclusion rules, which effect to focus on).
- [[Gelman Loken 2013 - Front Matter, Borges Epigraph and References]] — This note records the parts of the paper that are not argument: the title and its literary source, the Borges epigraph, the abstract, the author affiliations and acknowledgments (p. 1), and the full reference list of **31 entries** (pp. 15-17).

## Stage 9

### Research Methodology

- [[Gelman Loken 2013 - Main Effects vs Interactions Case Studies]] — Section 2 shows how the choice between reporting a **main effect** and an **interaction** is itself a fork.

## Stage 10

### Research Methodology

- [[Gelman Loken 2013 - Data Exclusion, Coding and Pooling Forks in the Red-Pink Study]] — §3 analyses one paper in depth: Beall & Tracy (2013), which reported that women at peak fertility were **three times** more likely to wear red or pink.
- [[Gelman Loken 2013 - Three Reactions and the Bayesian Reading of Bem's 53 Percent]] — Researchers told their analysis was data-contingent can respond in three ways.

## Stage 11

### Research Methodology

- [[Gelman Loken 2013 - Way Forward - Preregistration, Replication and Analyzing All Comparisons]] — The discussion argues that p-values must be judged by **averaging over the whole garden of paths**, which the authors compare to Feynman path diagrams.
