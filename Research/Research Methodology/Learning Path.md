---
title: Research Methodology - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/research-methodology
generated: true
date_updated: 2026-12-04
---

# Research Methodology - Learning Path

> [!summary]
> A reading order for the 76 notes of [[Research/Research Methodology/_Index|Research Methodology]], in 12 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Potential Outcomes Framework]] (Bayesian Statistics) — needed by 14 notes
- [[The Experimental Ideal]] (Econometrics) — needed by 9 notes
- [[The Selection Problem]] (Econometrics) — needed by 6 notes
- [[DAGs and Causal Identification]] (Econometrics) — needed by 4 notes
- [[Hierarchical Models]] (Bayesian Statistics) — needed by 3 notes
- [[Conditional Independence Assumption]] (Econometrics) — needed by 2 notes
- [[Directed Acyclic Graphs]] (Econometrics) — needed by 2 notes
- [[DML Estimators for ATE and the Interactive Model]] (Econometrics) — needed by 2 notes
- [[Omitted Variables Bias]] (Econometrics) — needed by 2 notes
- [[Propensity Score and the Balancing Property]] (Econometrics) — needed by 2 notes
- [[Regression and the CEF]] (Econometrics) — needed by 2 notes
- [[Causal Estimands]] (Bayesian Statistics) — needed by 1 note
- [[Cross-Fitting and Sample Splitting]] (Econometrics) — needed by 1 note
- [[Imai 2010 - Potential Outcomes Mediation Effects and Sequential Ignorability]] (Applied Bayesian Model Families) — needed by 1 note
- [[Instrumental Variables]] (Econometrics) — needed by 1 note
- [[Pearl 2014 - S-Admissibility and the Graphical Criterion]] (Evidence Synthesis, Generalization and Privacy) — needed by 1 note
- [[Randomization Inference - Overview]] (Econometrics) — needed by 1 note
- [[Research Questions in Econometrics]] (Econometrics) — needed by 1 note
- [[Ringlein et al 2025 - Outcome and Treatment Bridge Identification]] (Econometrics) — needed by 1 note
- [[Tchetgen Tchetgen 2020 - Introduction to Proximal Causal Learning - Overview]] (Econometrics) — needed by 1 note
- [[Tchetgen Tchetgen 2020 - Outcome Confounding Bridge and Proximal g-Formula]] (Econometrics) — needed by 1 note
- [[Tchetgen Tchetgen 2020 - Proximal g-Computation and Proximal 2SLS]] (Econometrics) — needed by 1 note
- [[Tchetgen Tchetgen 2020 - Proxy Types and Identifying Assumptions]] (Econometrics) — needed by 1 note
- [[Unidentified Parameters - Partial Identification and Bayesian Updating]] (Applied Bayesian Model Families) — needed by 1 note

## Stage 1

### Research Methodology

- [[Activity Bias in Advertising]] — Lewis, Rao, & Reiley (2011) demonstrate that observational methods massively overestimate the causal effects of online advertising.
- [[Garden of Forking Paths]] — Gelman & Loken (2013) argue that multiple comparisons can be a problem even when researchers perform only a single analysis and have their hypothesis in advance.
- [[Logic of Regression Adjustment]] — Regression adjustment uses measured confounders to identify the causal effect of a treatment by blocking backdoor paths in a DAG.
- [[Table 2 Fallacy]] — The Table 2 Fallacy is the practice of presenting regression confounders (nuisance parameters) alongside the treatment of interest and interpreting their coefficients as total causal effects.
- [[Within-Between Persons Distinction - Overview]] — Rohrer & Murayama (2023) clarify the relationship between the within-/between-persons distinction and causal inference in longitudinal data.

### Experimental Design / Surrogates and Long-Term Effects / Athey Chetty Imbens Kang 2016 - Surrogate Index

- [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]] — Athey, Chetty, Imbens and Kang (arXiv 2016, v5 2024) estimate a long-term treatment effect from an experiment that only observes short-term outcomes, by borrowing an observational sample that observes the short-term outcomes and the long-term outcome but not the treatment.

## Stage 2

### Research Methodology

- [[Estimands in Longitudinal Research]] — Rohrer & Murayama argue that researchers should begin with a well-defined theoretical estimand — a causal quantity that exists outside any statistical model — before choosing a longitudinal design or analysis.
- [[Nuisance Parameter Bias Simulation]] — A simulation study by A. Jordan Nafa (2022) demonstrates empirically that nuisance parameters in multivariable regression are almost never recoverable as causal effects, and that this bias does not shrink with sample size.
- [[Observational vs Experimental Methods in Advertising]] — The three experiments in [[Activity Bias in Advertising]] provide a powerful case study of observational methods failing spectacularly.
- [[Researcher Degrees of Freedom]] — The concept of "researcher degrees of freedom" describes how the many decision points in data analysis — each seemingly innocuous — create an enormous space of possible analyses.
- [[Within-Between Persons Causal Inference]] — The within/between-persons distinction matters for causal inference because different types of confounders operate at each level.

### Experimental Design / Surrogates and Long-Term Effects / Athey Chetty Imbens Kang 2016 - Surrogate Index

- [[Athey Chetty Imbens Kang 2016 - Surrogacy, Comparability and the Surrogate Index]] — The surrogate index is the conditional mean of the long-term outcome given the short-term surrogates and pre-treatment covariates, $\mu(s,x,p)=\mathbb E[Y_i\mid S_i=s,X_i=x,P_i=p]$, and the surrogate score is the probability of treatment given the surrogates and covariates in the experiment, $\rho(s,x)$.

## Stage 3

### Research Methodology

- [[Fixed-Effects Model]] — The fixed-effects (FE) model (equivalently: within-person mean centering) controls for unobserved time-invariant confounders by focusing only on within-person deviations from individual means.

### Experimental Design

- [[Power Analysis and Sample Size]] — Power analysis determines the minimum sample size needed to detect a meaningful effect.

### Experimental Design / Surrogates and Long-Term Effects / Athey Chetty Imbens Kang 2016 - Surrogate Index

- [[Athey Chetty Imbens Kang 2016 - Identification and Efficiency Bounds]] — Under random sampling, Unconfoundedness, Surrogacy and Comparability, the experimental average treatment effect equals four functionals of the observed data: a nested-regression form $\tau^*$, a surrogate index form $\tau^{\mathrm E}$ (an average over the experiment), a surrogate score form $\tau^{\mathrm O}$ (a weighted average over the observational sample) and a doubly robust influence-function form $\tau^{\mathrm{O,E}}$ (Theorem 1).
- [[Athey Chetty Imbens Kang 2016 - Surrogacy versus Mediation, IV and Missing Data]] — Surrogacy, mediation and instrumental variables share the chain treatment, middle variable, outcome, but ask different questions and rest on different assumptions.

### Experimental Design / Surrogates and Long-Term Effects / Hung Chen 2026 - Proximal Surrogate Index

- [[Hung Chen 2026 - Proximal Surrogate Index - Overview]] — Hung and Chen (arXiv 2026) keep the two-sample surrogate setting of [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]] (an experiment without the long-term outcome, an observational sample without the treatment) but allow an unobserved confounder $U$ of the surrogates and the long-term outcome.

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

### Experimental Design / Surrogates and Long-Term Effects / Athey Chetty Imbens Kang 2016 - Surrogate Index

- [[Athey Chetty Imbens Kang 2016 - Bias and Bounds When Surrogacy or Comparability Fail]] — With only Unconfoundedness, every surrogate-based estimator converges to the average effect of treatment on the surrogate index, $\underline\tau=\mathbb E[\mu(S(1),X,\mathrm O)-\mu(S(0),X,\mathrm O)\mid P=\mathrm E]$, which is still a causal effect on a principled aggregate of the short-term outcomes.
- [[Athey Chetty Imbens Kang 2016 - Surrogate Index Estimators]] — Four estimators follow from the representations of the estimand.

### Experimental Design / Surrogates and Long-Term Effects / Hung Chen 2026 - Proximal Surrogate Index

- [[Hung Chen 2026 - Confounded Surrogates and the Front-Door View]] — The surrogate index fails in three distinct ways when an unobserved $U$ is present (Fig. 1).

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

### Experimental Design / Surrogates and Long-Term Effects / Athey Chetty Imbens Kang 2016 - Surrogate Index

- [[Athey Chetty Imbens Kang 2016 - GAIN Job Training Validation]] — In the Riverside arm of California's GAIN welfare-to-work experiment, the long-term effect over nine years is known (0.064 in mean quarterly employment, \$249 in mean quarterly earnings).

### Experimental Design / Surrogates and Long-Term Effects / Hung Chen 2026 - Proximal Surrogate Index

- [[Hung Chen 2026 - Proxies, Unconfoundedness and Transportability]] — The data are an experiment (treatment $A$, surrogates $S$, covariates $X$, proxy $W$) and an observational sample (long-term outcome $Y$, $S$, $X$, $W$, proxy $Z$); the confounder $U$ is never seen.

### Experimental Design / Surrogates and Long-Term Effects / Zhang et al 2023 - Surrogate Index at Netflix

- [[Zhang et al 2023 - Surrogate Index at Netflix - Overview]] — Zhang, Zhao, Dimakopoulou, Le and Kallus (arXiv 2023, v2 2024) ask whether a surrogate index read after 14 days leads to the same decisions as the directly measured day-63 effect.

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

### Experimental Design / Surrogates and Long-Term Effects / Hung Chen 2026 - Proximal Surrogate Index

- [[Hung Chen 2026 - Outcome and Surrogate Bridge Identification]] — The **outcome bridge** $h_0(W,S,X)$ solves $\mathbb E[Y\mid Z,S,X,G=\mathrm O]=\mathbb E[h_0(W,S,X)\mid Z,S,X,G=\mathrm O]$ in the observational sample.

### Experimental Design / Surrogates and Long-Term Effects / Zhang et al 2023 - Surrogate Index at Netflix

- [[Zhang et al 2023 - Auto-Surrogate Index and Training Designs]] — An **auto-surrogate** index predicts a unit's long-term average of a daily metric from that same metric's first $T$ daily values, $\mu_i=\beta_0+\sum_{t=1}^T\beta_tY_{it}+\epsilon_i$, and the long-term effect is estimated as the difference in mean predicted values between arms.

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

### Experimental Design / Online Experimentation / Jia Kallus Yu 2023 - Clustered Switchback Designs

- [[Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview]] — Jia, Kallus and Yu (Cornell; arXiv 2023, v6 2026) analyse experiments with spillover between units (a graph), carryover over time (rapidly mixing, non-stationary Markov states that are never observed) and arbitrary non-stationarity.

### Experimental Design / Online Experimentation / Yang et al 2024 - Spatially Randomized Designs

- [[Yang et al 2024 - Spatially Randomized Designs - Overview]] — Yang, Shi, Yao, Wang and Zhu (arXiv 2024, v2 2025) ask whether a platform that tests a city-wide policy (a subsidy, a dispatch rule) should switch the whole city at once (the *global* design) or randomize treatment across the city's $R$ spatial units, unit by unit or cluster by cluster.

### Experimental Design / Online Experimentation / Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover

- [[Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover - Overview]] — Yu, Ma and Liu (Tsinghua and Renmin; arXiv 2025) extend Bojinov, Simchi-Levi and Zhao's minimax switchback design from one unit to $N$ units that interfere.

### Experimental Design / Surrogates and Long-Term Effects / Hung Chen 2026 - Proximal Surrogate Index

- [[Hung Chen 2026 - Job Corps Application]] — The Job Corps randomised evaluation is split at random into an "experimental" half with the year-4 outcome hidden and an "observational" half with treatment hidden, so the true effect is known.
- [[Hung Chen 2026 - Multiply Robust Estimation and Efficiency]] — The moment $\varphi=\varphi_{\mathrm E}+\varphi_{\mathrm O}$ combines an augmented outcome-bridge term on the experiment with a surrogate-bridge-weighted residual on the observational sample.

### Experimental Design / Surrogates and Long-Term Effects / Zhang et al 2023 - Surrogate Index at Netflix

- [[Zhang et al 2023 - Distribution of Surrogate and Direct Effect Estimates]] — Across the 1,098 arms, both auto-surrogate indices (Pre-Test and Similar Test) give a distribution of estimated long-term effects that is narrower than the distribution of direct 63-day reads, as the theory predicts.

## Stage 8

### Research Methodology

- [[Gelman Loken 2013 - Four Testing Procedures and the Data-Contingent Decision Variable]] — Section 1 sets up the paper's only formal device: a decision variable $\varphi$ that indexes every analysis choice (controls, transformations, coding and exclusion rules, which effect to focus on).
- [[Gelman Loken 2013 - Front Matter, Borges Epigraph and References]] — This note records the parts of the paper that are not argument: the title and its literary source, the Borges epigraph, the abstract, the author affiliations and acknowledgments (p. 1), and the full reference list of **31 entries** (pp. 15-17).

### Experimental Design / Online Experimentation / Jia Kallus Yu 2023 - Clustered Switchback Designs

- [[Jia Kallus Yu 2023 - Spatio-temporal Interference Model and GATE]] — Jia, Kallus and Yu model $N$ units observed for $T$ rounds whose mean outcomes depend on a hidden Markov state and on the treatments of their graph neighbourhood, with state transitions that also depend on the neighbourhood's treatments, may change arbitrarily over units and time, and mix rapidly at rate $t_{\text{mix}}$.

### Experimental Design / Online Experimentation / Yang et al 2024 - Spatially Randomized Designs

- [[Yang et al 2024 - Spatial Designs and Mean-field Interference Models]] — A city is split into $R$ spatial units observed over $N$ independent days.

### Experimental Design / Online Experimentation / Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover

- [[Yu Ma Liu 2025 - Two-stage Time-series Design and Effect Definitions]] — $N$ units are observed for $T$ periods.

### Experimental Design / Surrogates and Long-Term Effects / Zhang et al 2023 - Surrogate Index at Netflix

- [[Zhang et al 2023 - Decision Agreement, Precision and Recall]] — Each arm is classified as significantly positive, not significant or significantly negative by the 63-day direct read and by the 14-day surrogate index read.

## Stage 9

### Research Methodology

- [[Gelman Loken 2013 - Main Effects vs Interactions Case Studies]] — Section 2 shows how the choice between reporting a **main effect** and an **interaction** is itself a fork.

### Experimental Design / Online Experimentation / Jia Kallus Yu 2023 - Clustered Switchback Designs

- [[Jia Kallus Yu 2023 - Clustered Switchback Design and Truncated HT Estimator]] — The design partitions units into spatial clusters and rounds into time blocks of length $\ell$, and flips one fair coin for each cluster-block cell.

### Experimental Design / Online Experimentation / Yang et al 2024 - Spatially Randomized Designs

- [[Yang et al 2024 - MSE, Power and Optimal Cluster Size]] — With treatment probability $1/2$, the OLS estimator under unit-level randomization has MSE at most $(r+1)^2/\nu$ times that of the global design, where $r$ is the largest neighbourhood size and $\nu$ measures how much of the total noise variance is cross-unit covariance; this is $O(r^2/R)$ when covariance grows linearly with $R$.

### Experimental Design / Online Experimentation / Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover

- [[Yu Ma Liu 2025 - Minimax Optimal Decision Points]] — The design minimises the worst case, over bounded potential outcomes, of $\psi_d\{\text{risk}^d(q_1)+\text{risk}^d(q_2)\}+\psi_s\{\text{risk}^s(1)+\text{risk}^s(0)\}$.

### Experimental Design / Surrogates and Long-Term Effects / Zhang et al 2023 - Surrogate Index at Netflix

- [[Zhang et al 2023 - Throughput versus Long-Term Accuracy]] — Moving from a 2-month to a 2-week testing cycle could at most raise experimentation capacity by 300%.

## Stage 10

### Research Methodology

- [[Gelman Loken 2013 - Data Exclusion, Coding and Pooling Forks in the Red-Pink Study]] — §3 analyses one paper in depth: Beall & Tracy (2013), which reported that women at peak fertility were **three times** more likely to wear red or pink.
- [[Gelman Loken 2013 - Three Reactions and the Bayesian Reading of Bem's 53 Percent]] — Researchers told their analysis was data-contingent can respond in three ways.

### Experimental Design / Online Experimentation / Jia Kallus Yu 2023 - Clustered Switchback Designs

- [[Jia Kallus Yu 2023 - MSE Bound for Clustered Switchback Designs]] — Theorem 1 bounds the MSE of the radius-$r$ truncated HT estimator under a Bernoulli clustered switchback design by a squared-bias term $4e^{-2r/t_{\text{mix}}}$ plus a variance term $8(1+\sigma^2)\frac{r+\ell}{T}\cdot\frac{1}{N^2}\sum_{i\not\perp\!\!\!\perp i'}(p^{\min}_ip^{\min}_{i'})^{-1/2}$.

### Experimental Design / Online Experimentation / Yang et al 2024 - Spatially Randomized Designs

- [[Yang et al 2024 - Dynamic Setting with Carryover]] — Within each day every unit receives $M$ treatments in sequence, and past treatments affect current outcomes through an autoregressive state (carryover).

### Experimental Design / Online Experimentation / Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover

- [[Yu Ma Liu 2025 - Asymptotics and Carryover Order Testing]] — Under the minimax design, the HT estimators of direct and spillover effects are asymptotically normal as $NT\to\infty$, provided their scaled variances stay positive and no single center holds too many units (Theorem 3).

## Stage 11

### Research Methodology

- [[Gelman Loken 2013 - Way Forward - Preregistration, Replication and Analyzing All Comparisons]] — The discussion argues that p-values must be judged by **averaging over the whole garden of paths**, which the authors compare to Feynman path diagrams.

### Experimental Design / Online Experimentation / Jia Kallus Yu 2023 - Clustered Switchback Designs

- [[Jia Kallus Yu 2023 - Special Cases and Choosing Clusters and Blocks]] — Specialising Corollary 1 recovers known rates: $\tilde O(t_{\text{mix}}/T)$ for a pure switchback (Hu and Wager), and, with spatial clustering, $\tilde O(t_{\text{mix}}/(TN))$ without interference, $\tilde O(t_{\text{mix}}h^2/(TN))$ on a 2D lattice with interference radius $h$, and $\tilde O(t_{\text{mix}}D^3\kappa^5/(TN))$ on restricted-growth graphs with randomized 1-hop-max clustering.

### Experimental Design / Online Experimentation / Yang et al 2024 - Spatially Randomized Designs

- [[Yang et al 2024 - Simulations and Didi Subsidy Experiment]] — On triangular, square and hexagonal grids ($r=3,4,6$; $R=36,81,144$; clusters of 9), both spatial designs beat the global design in MSE in almost every cell, with ratios falling as $R$ and the noise correlation $\rho$ grow (for example 0.062 for the DR estimator under unit-level randomization at $R=144$, $r=3$, $\rho=0.9$).

### Experimental Design / Online Experimentation / Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover

- [[Yu Ma Liu 2025 - Simulations and Trading Application]] — In simulations with $q_1=0.6$, $q_2=0.4$, the minimax design had the lowest combined risk in every scenario, on average 19.7% below re-randomizing every period and 3.7% below blocks of $p+1$, with $\mathbb T_1^*$ or $\mathbb T_2^*$ winning exactly where $\theta^*$ predicts.

## Stage 12

### Experimental Design / Online Experimentation / Jia Kallus Yu 2023 - Clustered Switchback Designs

- [[Jia Kallus Yu 2023 - Hotel Network Simulations]] — In a simulated hotel-booking platform where letting a hotel post high-resolution photos raises its own bookings and lowers its neighbours', the clustered switchback with the HT estimator reached a best MSE of 0.054, against 0.130 for a pure switchback (2.39 times higher) and 1.534 for pure spatial clustering (28.2 times higher), on a 100-hotel synthetic network over $T=10{,}000$ rounds.
