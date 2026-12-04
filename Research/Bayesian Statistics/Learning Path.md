---
title: Bayesian Statistics - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/bayesian-statistics
generated: true
date_updated: 2026-12-04
---

# Bayesian Statistics - Learning Path

> [!summary]
> A reading order for the 221 notes of [[Research/Bayesian Statistics/_Index|Bayesian Statistics]], in 29 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Directed Acyclic Graphs]] (Econometrics) — needed by 6 notes
- [[Approximate Bayesian Computation for ABMs]] (Agent-Based Modeling) — needed by 2 notes
- [[ABM Calibration Overview]] (Agent-Based Modeling) — needed by 1 note
- [[DAGs and Causal Identification]] (Econometrics) — needed by 1 note
- [[Differences-in-Differences]] (Econometrics) — needed by 1 note
- [[Local Average Treatment Effects]] (Econometrics) — needed by 1 note
- [[Multiple Comparisons - Bayesian Perspective]] (Research Methodology) — needed by 1 note
- [[The Selection Problem]] (Econometrics) — needed by 1 note
- [[Type S and Type M Errors]] (Research Methodology) — needed by 1 note
- [[Unidentified Parameters - Partial Identification and Bayesian Updating]] (Applied Bayesian Model Families) — needed by 1 note

## Stage 1

### Bayesian Statistics

- [[BDA3 - Overview]] — The definitive textbook on Bayesian statistics by Gelman, Carlin, Stern, Dunson, Vehtari, and Rubin (2013, updated 2025).
- [[Statistical Rethinking - Overview]] — A pedagogical Bayesian course that teaches statistical modeling as **golem engineering** — building and understanding statistical models as purposeful machines, not black boxes.

### Causal Inference / Foundations

- [[Potential Outcomes Framework]] — The potential outcomes framework (Rubin causal model) defines causal effects as comparisons of counterfactual outcomes under different treatment conditions for the same unit.

### Causal Inference / Knowledge Elicitation

- [[BN Construction Methods Comparison]] — Three approaches to constructing a Bayesian network are compared on the Sleep Health and Lifestyle dataset: (I) human expert knowledge, (II) information-criteria-based structure learning (BIC/MIIC), and (III) LLM-based expert elicitation.
- [[Causal Model - Cause Precondition Effect]] — Yamashita et al. propose a causal model with three elements — cause, precondition, and effect — that can represent indirect causal relationships mediated by enabling conditions.
- [[Shaposhnyk 2025 - Overview]] — Shaposhnyk, Zahorska & Yanushkevich (2025) investigate whether LLMs (GPT-4o + Claude) can replace or augment human expert elicitation for constructing Bayesian networks.
- [[Yamashita 2020 - Overview]] — Yamashita, Kanno & Furuta (2020) propose an interactive workshop method for eliciting local causal knowledge from non-experts to build large causal networks for disaster scenario creation.

### Causal Inference / Time Series Causal Inference / State-Space and Kalman Filter

- [[State-Space Models and the Kalman Filter - Overview]] — A **state-space model** describes a time series through a hidden Markov state that evolves over time (the *transition equation*) and is observed only noisily (the *observation equation*).

### Inference Fundamentals

- [[Probability and Bayesian Inference]] — Chapter 1 of BDA3 establishes the three steps of Bayesian data analysis and the notation used throughout the book.
- [[Statistical Rethinking - The Golem of Prague]] — Chapter 1 of Statistical Rethinking argues that statistical models are like golems — powerful but mindless constructs that follow instructions literally.

### Inference Fundamentals / Empirical Bayes

- [[Robbins Formula and Poisson Empirical Bayes]] — **Robbins' formula** is the foundational *nonparametric* empirical Bayes result: in the Poisson model, the Bayes posterior mean of an unobserved rate can be expressed **entirely through the marginal density** $f$ of the observed counts, with no need to specify the prior $g$.

### Synthetic Likelihood

- [[Chaos and Phase-Insensitive Statistics]] — Why conventional likelihood-based inference collapses for chaotic dynamic models, and how to fix it.

### Workflow

- [[Data-Averaged Posterior Self-Consistency]] — The foundational identity behind SBC: for *any* model, the average of the exact posterior over data generated from the Bayesian joint distribution equals the prior.

## Stage 2

### Causal Inference / Foundations

- [[Causal Estimands]] — Causal estimands are the target quantities in causal inference — specific comparisons of potential outcomes that answer "what is the effect of the treatment?"

### Causal Inference / Knowledge Elicitation

- [[Entropy-Based BN Evaluation]] — Entropy of each node's posterior marginal distribution is used as an information-theoretic measure of structural quality across Bayesian networks.
- [[Interactive Knowledge Elicitation Method]] — The interactive method uses a GUI-based workshop procedure to elicit causal knowledge from non-experts about disaster scenarios.
- [[NLP Causal Extraction Methods]] — Two NLP methods extract causal relationships from Japanese free-text input.

### Causal Inference / Time Series Causal Inference

- [[Brodersen 2015 - Overview]] — Brodersen, Gallusser, Koehler, Remy & Scott (2015) propose a Bayesian state-space model for inferring the causal impact of a market intervention on a time series outcome.

### Causal Inference / Time Series Causal Inference / State-Space and Kalman Filter

- [[Linear-Gaussian State-Space Models]] — A state-space model pairs a **state transition (dynamic) equation** describing how a hidden Markov state $\mathbf{x}_k$ evolves with an **observation (measurement) equation** describing how each measurement $\mathbf{y}_k$ depends on the current state.

### Inference Fundamentals

- [[Garden of Forking Data]] — Chapter 2 of Statistical Rethinking introduces Bayesian inference through the metaphor of a "garden of forking data" — counting the ways data could have been produced under each possible parameter value.
- [[Single-Parameter Models]] — Chapter 2 of BDA3 develops Bayesian inference for one-parameter models — the simplest cases where the posterior can often be computed analytically.

### Inference Fundamentals / Empirical Bayes

- [[James-Stein Estimator]] — The **James-Stein (JS) estimator** shrinks the vector of observed values $\boldsymbol{z}$ toward a center by an empirically estimated factor: $\hat\mu^{(JS)} = \left(1 - \frac{N-2}{S}\right)\boldsymbol{z}$ with $S=\|\boldsymbol{z}\|^2$.

### Workflow

- [[Rank Statistics and Uniformity]] — The core SBC theorem: if a prior draw $\tilde\theta$ and its posterior sample $\{\theta_1,\dots,\theta_L\}$ come from a correctly computed analysis, then the **rank** of any one-dimensional function of $\tilde\theta$ among the posterior values is *uniformly distributed* over the integers $0,\dots,L$.

## Stage 3

### Causal Inference

- [[Li et al 2022 - Overview]] — Li, Ding, and Mealli (2022) provide a comprehensive critical review of the Bayesian perspective on causal inference within the potential outcomes framework.

### Causal Inference / Bayesian Inference

- [[General Structure of Bayesian CI]] — Bayesian causal inference treats the missing potential outcomes as parameters to be imputed.

### Causal Inference / Dynamic Treatment Regimes

- [[Dynamic Treatment Regimes Framework]] — The conceptual framework for optimal dynamic treatment regimes (DTRs).

### Causal Inference / Foundations

- [[Frequentist Causal Estimation]] — Three main Frequentist estimator classes exist under the potential outcomes framework: outcome modeling (regression), inverse probability weighting (IPW), and doubly-robust (DR) estimators.

### Causal Inference / Knowledge Elicitation

- [[LLM Expert Elicitation for Bayesian Networks]] — The dual-LLM approach uses two LLMs sequentially: LLM-1 (GPT-4o) proposes causal relationships from domain knowledge, and LLM-2 (Claude) verifies those relationships, identifies confounders, and flags inconsistencies.

### Causal Inference / Time Series Causal Inference

- [[Bayesian Structural Time-Series Model]] — The Bayesian Structural Time-Series (BSTS) model is a state-space model that decomposes a time series into a local trend, seasonal components, and a regression on contemporaneous covariates (control series).

### Causal Inference / Time Series Causal Inference / State-Space and Kalman Filter

- [[The Kalman Filter]] — The **Kalman filter** is the closed-form solution to the Bayesian filtering equations for a [[Linear-Gaussian State-Space Models|linear-Gaussian state-space model]].

### Causal Inference / Treatment Effect Estimation

- [[Künzel 2019 - Overview]] — Künzel, Sekhon, Bickel & Yu (2019) introduce a unified framework of **metalearners** for estimating the Conditional Average Treatment Effect (CATE) using any supervised machine learning method as a base learner.
- [[Metalearners for CATE]] — A **metalearner** (or meta-algorithm) is any algorithm that takes base ML learners as inputs and combines them to estimate the CATE.

### Inference Fundamentals

- [[Multiparameter Models]] — Chapter 3 of BDA3 extends Bayesian inference to models with multiple parameters.
- [[Posterior Sampling and Summarization]] — Chapter 3 of Statistical Rethinking shows how to work with posterior distributions using samples.

### Inference Fundamentals / Empirical Bayes

- [[Empirical Bayes Interpretation of Shrinkage]] — Shrinkage estimators are **Bayes estimators with an estimated prior**.
- [[Stein's Paradox and Risk Dominance]] — **Stein's paradox** (1955-1961): for $N \geq 3$, the James-Stein estimator **everywhere dominates** the MLE $\hat{\boldsymbol{\mu}}^{(MLE)} = \boldsymbol{z}$ in total squared-error risk — its risk is strictly smaller for *every* value of $\boldsymbol{\mu}$, making the century-old MLE **inadmissible** in dimension $\geq 3$.

### Workflow

- [[The SBC Algorithm]] — The SBC procedure: for each of $N$ replications, draw a ground truth from the prior, simulate data from it, fit the algorithm to get $L$ posterior draws, then compute the rank of the prior draw within those draws for each one-dimensional quantity of interest.

## Stage 4

### Causal Inference / Bayesian Inference

- [[Bayesian Outcome Models]] — The outcome model $\mu_z(x) = \mathbb{E}[Y \mid Z=z, X=x]$ is the central component in Bayesian causal inference.

### Causal Inference / Dynamic Treatment Regimes

- [[Optimal Regime via Dynamic Programming]] — The optimal dynamic treatment regime $d^{\text{opt}}$ is characterized by **backward induction** (dynamic programming).
- [[Q- and A-learning - Overview]] — Schulte, Tsiatis, Laber & Davidian (2014) is a self-contained review of the two main statistical approaches — **Q-learning** ("quality") and **A-learning** ("advantage"/contrast) — for estimating **optimal dynamic treatment regimes (DTRs)** from clinical-trial or observational data.

### Causal Inference / Foundations

- [[Zeng 2025 - Overview]] — Zeng et al. (2025) introduce the problem of *causal DAG summarization* — reducing a high-dimensional causal DAG to a smaller, interpretable summary DAG that preserves its causal inference utility.

### Causal Inference / Knowledge Elicitation

- [[Liu 2025 - Overview]] — Liu et al. (2025) demonstrate that code prompts using `if`/`elif` conditional statements significantly improve LLM causal reasoning on abductive and counterfactual tasks.
- [[LLM-BN Decision Support Application]] — The LLM-generated Bayesian network is applied as a decision support tool for the Sleep Health and Lifestyle dataset.

### Causal Inference / Sensitivity and Complex Mechanisms

- [[Instrumental Variables and Principal Stratification]] — Instrumental variables (IV) are used when unconfoundedness is untenable — they provide an exogenous source of variation in treatment assignment.
- [[Sensitivity Analysis in Observational Studies]] — Unconfoundedness is untestable in observational studies.

### Causal Inference / Time Series Causal Inference

- [[Local Linear Trend and Seasonality]] — The BSTS model decomposes trend as a local linear trend with a stochastic slope (random walk with drift) and seasonality as a sum-to-zero constraint over $S$ seasons.
- [[Spike-and-Slab Prior for Covariate Selection]] — The spike-and-slab prior enables automatic selection of which control time series to include in the regression component of the BSTS model.

### Causal Inference / Time Series Causal Inference / State-Space and Kalman Filter

- [[Marginal Likelihood via the Kalman Filter]] — Running the [[The Kalman Filter|Kalman filter]] not only estimates the state — it also evaluates the **marginal likelihood** $p(\mathbf{y}_{1:T}\mid\boldsymbol\theta)$ of the model parameters $\boldsymbol\theta$, *for free*, as a by-product.
- [[The RTS Smoother]] — The **Rauch–Tung–Striebel (RTS) smoother** (a.k.a. the **Kalman smoother**) is the closed-form solution to the Bayesian *smoothing* problem for a [[Linear-Gaussian State-Space Models|linear-Gaussian model]]: it computes $p(\mathbf{x}_k \mid \mathbf{y}_{1:T})$, the posterior of each state given the **entire** data record, not just the past.

### Causal Inference / Treatment Effect Estimation

- [[S-Learner]] — The S-learner (single learner) estimates the CATE by fitting a single regression model $\hat{\mu}(x, w)$ on all data with the treatment indicator $W$ included as a feature.
- [[T-Learner and Minimax Rate]] — The T-learner (two-learner) fits separate base learners for the treatment and control response functions, then estimates CATE as their difference.

### Computation

- [[Introduction to Bayesian Computation]] — Chapter 10 of BDA3 introduces the fundamental computational methods for Bayesian inference: numerical integration, direct simulation, and importance sampling.

### Inference Fundamentals

- [[Asymptotics and Frequentist Connections]] — Chapter 4 of BDA3 shows that under regularity conditions, the posterior distribution converges to a normal distribution centered at the MLE as $n \to \infty$.
- [[Hierarchical Models]] — Chapter 5 of BDA3 introduces hierarchical (multilevel) models — the workhorse of applied Bayesian statistics.

### Inference Fundamentals / Empirical Bayes

- [[Empirical Bayes - Overview]] — **Empirical Bayes (EB)** estimates the prior distribution from the data itself, made possible when we face many similar problems simultaneously.

### Workflow

- [[Interpreting SBC Histograms]] — The diagnostic power of SBC is that the *shape* of the deviation from uniformity tells you *how* the computed posterior is wrong.

## Stage 5

### Causal Inference / Bayesian Inference

- [[Propensity Score in Bayesian CI]] — The propensity score $e(x) = \Pr(Z=1 \mid X=x)$ is central to Frequentist causal inference for ensuring balance, but under ignorability it drops from the Bayesian likelihood.

### Causal Inference / Dynamic Treatment Regimes

- [[Q-learning]] — Q-learning ("Q" for quality; Watkins 1989) estimates the optimal dynamic treatment regime by **directly modeling the Q-functions** and fitting them by backward-recursive regression.

### Causal Inference / Foundations

- [[Summary Causal DAGs]] — A summary causal DAG is a smaller DAG obtained from a causal DAG by grouping (contracting) nodes into clusters, producing a graph with fewer nodes while preserving causal inference utility.

### Causal Inference / Knowledge Elicitation

- [[LLM Causal Reasoning Tasks]] — Liu et al. study two unsupervised causal reasoning tasks — Abductive NLG (generate a plausible connecting hypothesis given premise and ending) and Counterfactual Reasoning (minimally edit an ending to accommodate a counterfactual event).

### Causal Inference / Sensitivity and Complex Mechanisms

- [[Time-Varying Treatments and G-computation]] — Time-varying treatments involve sequential assignment over $T$ time points, where intermediate confounders are affected by past treatment.

### Causal Inference / Sensitivity and Complex Mechanisms / Tian et al 2026 - Cross-World Correlation Bounds

- [[Tian et al 2026 - Cross-World Correlation Bounds - Overview]] — Tian, Liu, Liu and Wu use one number, the **cross-world correlation** $\rho=\mathrm{Corr}(T(0),T(1))$ between a unit's treatment status under each instrument value, as the sensitivity parameter for randomized experiments with imperfect compliance and a binary outcome.

### Causal Inference / Time Series Causal Inference

- [[MCMC Inference for CausalImpact]] — Posterior inference in the BSTS model uses a Gibbs sampler that alternates between a data-augmentation step (sampling states $\alpha$ given parameters $\theta$, using the Kalman filter and fast mean smoother) and a parameter-simulation step (sampling $\theta$ given states, with the spike-and-slab Gibbs draw for variable selection).

### Causal Inference / Treatment Effect Estimation

- [[X-Learner]] — The X-learner is a two-stage metalearner that **imputes** individual treatment effects (ITEs) by cross-applying fitted response functions, then regresses the imputed ITEs on covariates.

### Computation

- [[MCMC Basics]] — Chapter 11 of BDA3 introduces Markov chain Monte Carlo — the workhorse of Bayesian computation.

### Inference Fundamentals

- [[Partial Pooling as Multiple Comparisons Correction]] — In a hierarchical model, partial pooling shrinks group-level estimates toward the grand mean.

### Workflow

- [[SBC Case Studies]] — The paper's experiments (Sec. 6) show SBC catching real, distinct failure modes across four algorithm/model combinations: a misspecified prior (correct code, wrong model → ∪-shape), biased HMC on a centered hierarchical model (8-schools funnel → sloped + autocorrelation spikes), a grossly biased ADVI variational approximation, and a subtle INLA bias in spatial disease mapping detectable only via the ECDF difference.

### Workflow / Foundations

- [[Why Bayes - Benefits, Costs, and Borders]] — The case for Bayes in this book is not philosophical but operational: because a Bayesian model specifies the joint distribution $p(y, \theta) = p(\theta)p(y|\theta)$, it can be run **forward** ($\theta \to y$, simulation) as well as **backward** ($y \to \theta$, inference).

## Stage 6

### Causal Inference / Dynamic Treatment Regimes

- [[A-learning and Robustness]] — A-learning ("A" for advantage; Blatt, Murphy & Zhu 2004) exploits the fact that deducing the optimal regime needs only the treatment **contrast** $C_k(\bar s_k, \bar a_{k-1}) = Q_k(\cdot, 1) - Q_k(\cdot, 0)$, not the full Q-function.

### Causal Inference / Foundations

- [[Canonical Causal DAGs]] — The *canonical causal DAG* $\mathcal{G}_\mathcal{H}$ of a summary DAG $\mathcal{H}$ is obtained by decomposing the summary DAG's cluster nodes back into distinct nodes connected by edges.

### Causal Inference / Knowledge Elicitation

- [[Code Prompts for Causal Structure]] — Liu et al. encode causal reasoning tasks as Python programs where events become functions and causal dependencies become `if`/`elif` conditional flows.

### Causal Inference / Sensitivity and Complex Mechanisms / Tian et al 2026 - Cross-World Correlation Bounds

- [[Tian et al 2026 - Cross-World Correlation and Principal Strata]] — With binary instrument $Z$, treatment $T$ and outcome $Y$, the joint law of $(T(0),T(1))$ is unidentified, but its two marginals $\lambda_0=\Pr(T=1\mid Z=0)$ and $\lambda_1=\Pr(T=1\mid Z=1)$ are.

### Causal Inference / Time Series Causal Inference

- [[Counterfactual Impact Estimation]] — Given posterior predictive samples of the counterfactual time series, causal impact is estimated as the difference between observed outcomes and predicted counterfactuals.

### Causal Inference / Treatment Effect Estimation

- [[Metalearner Simulation Results]] — Two real-data applications validate the metalearner framework: (1) a social pressure mailer experiment on voter turnout in Michigan (n = 38,218 treatment, n = 191,243 control — highly unbalanced), and (2) a door-to-door canvassing experiment on reducing transphobia.

### Computation

- [[Efficient MCMC]] — Chapter 12 of BDA3 covers advanced MCMC methods, especially Hamiltonian Monte Carlo (HMC), which uses gradient information to make large, efficient moves through parameter space.

### Synthetic Likelihood

- [[Synthetic Likelihood Construction]] — The core estimator.

### Workflow

- [[Bayesian Workflow - Overview]] — Bayesian workflow extends far beyond Bayesian inference ($p(\theta|y) \propto p(\theta)p(y|\theta)$).

### Workflow / Foundations

- [[Varieties of Bayesian Theory]] — The authors situate themselves explicitly: they **reject the globally Bayesian "M-closed" framework** in which the joint distribution is correct and candidate models are assigned probabilities inside a super-model.

## Stage 7

### Causal Inference / Foundations

- [[CaGReS Algorithm]] — CaGReS (Causal Greedy Summarization) is a bottom-up greedy algorithm for causal DAG summarization.
- [[s-Separation in Summary DAGs]] — *s-Separation* extends d-separation to summary causal DAGs.

### Causal Inference / Knowledge Elicitation

- [[Code vs Text Prompt Evaluation]] — Across zero-shot and one-shot settings on abductive (αNLG) and counterfactual (TimeTravel) tasks, code prompts outperform text prompts for most models (+5.1% BLEU, +5.3% BERTScore average in zero-shot).

### Causal Inference / Sensitivity and Complex Mechanisms / Tian et al 2026 - Cross-World Correlation Bounds

- [[Tian et al 2026 - Sharp ATE Bounds and the Balke-Pearl Threshold]] — At a fixed cross-world correlation $\rho$, the sharp ATE bounds are a max and a min of nine linear expressions in the cell probabilities $p_{yt|z}$ (Theorem 1).

### Causal Inference / Time Series Causal Inference

- [[CausalImpact Empirical Application]] — Brodersen et al. demonstrate CausalImpact on a Google advertiser's online advertising campaign: 6-week geo-targeted campaign across US designated market areas (DMAs).

### Computation

- [[Approximation Methods]] — Chapter 13 of BDA3 covers deterministic approximations to the posterior — faster alternatives to MCMC that trade exactness for speed.
- [[HMC and Stan in Practice]] — Chapter 8 of Statistical Rethinking introduces Markov chain Monte Carlo through the King Markov parable, then covers Hamiltonian Monte Carlo (HMC) as implemented in Stan.

### Regression Models

- [[Bayesian Linear Regression]] — Chapter 14 of BDA3 presents the Bayesian approach to linear regression.
- [[Linear Models in Statistical Rethinking]] — Chapter 4 of Statistical Rethinking builds Bayesian linear regression from scratch.

### Synthetic Likelihood

- [[Synthetic Likelihood - Overview]] — Wood (2010) introduces the **synthetic likelihood**: a simulation-based, likelihood-free method for fitting and comparing **noisy nonlinear dynamic models** in the chaotic and near-chaotic regimes, where conventional likelihood collapses.

### Workflow

- [[Bayesian Workflow Book - Overview]] — The full-length textbook expansion of the 2020 arXiv paper [[Bayesian Workflow - Overview|*Bayesian Workflow*]].
- [[Choosing and Building Models]] — Before fitting a model, the Bayesian workflow involves choosing a starting point, constructing the model modularly, scaling parameters for interpretability, performing prior predictive checks, and deciding on the generative scope of the model.
- [[Simulation-Based Calibration - Overview]] — Simulation-Based Calibration (SBC) is a general procedure for validating that a Bayesian computational algorithm samples the *correct* posterior for an assumed model.

### Workflow / Foundations

- [[From Inference to Data Analysis to Workflow]] — Three nested concepts: **Bayesian inference** is conditional probability; **Bayesian data analysis** adds model building, checking, and improvement; **Bayesian workflow** adds the comparison of multiple models under realistic computation — comparison not for model choice but to *understand* the models.
- [[There Is No Safe Haven]] — There is no set of statistical choices that is universally defensible.

## Stage 8

### Causal Inference / Foundations

- [[Do-Calculus in Summary Causal DAGs]] — Section 6 proves that Pearl's do-calculus rules remain sound (Theorem 6.1) and complete (Theorem 6.2) when applied to summary causal DAGs.

### Causal Inference / Knowledge Elicitation

- [[Code Prompt Aspects Analysis]] — Section 6 of Liu et al. runs a systematic intervention study on four aspects of code prompts — information, structure, format, and language — to isolate what drives performance gains.

### Causal Inference / Sensitivity and Complex Mechanisms / Tian et al 2026 - Cross-World Correlation Bounds

- [[Tian et al 2026 - Sharp LATE Bounds, Point Identification and Wald Breakdown]] — At a fixed $\rho$ the sharp LATE bounds are nine-term max and min expressions divided by the complier share $\pi_c(\rho)=\Delta_T+\pi_d(\rho)$ (Theorem 2).

### Computation / Variational Inference

- [[Variational Inference - Overview]] — **Variational inference (VI)** approximates an intractable posterior $p(z \mid x)$ by *optimization* rather than sampling: posit a family of densities $\mathcal Q$ and find the member closest to the posterior in Kullback-Leibler divergence, $q^* = \arg\min_{q\in\mathcal Q}\mathrm{KL}(q(z)\,\|\,p(z\mid x))$ (Blei, Kucukelbir & McAuliffe 2017, Eq. 1).

### Model Assessment

- [[Model Checking]] — Chapter 6 of BDA3 presents posterior predictive checking as the primary tool for assessing Bayesian model fit.

### Regression Models

- [[Hierarchical Linear Models]] — Chapter 15 of BDA3 extends [[Hierarchical Models]] to the regression setting.
- [[Spurious Association and Confounds]] — Chapter 5 of Statistical Rethinking covers multivariate regression — using multiple predictors to distinguish genuine causal effects from spurious correlations.

### Regression Models / Shrinkage Priors

- [[Global-Local Shrinkage Priors]] — Global-local shrinkage priors write each regression coefficient as a zero-mean Gaussian whose variance is a product of a single **global** scale $\tau$ (shrinks everything toward zero) and a **local** scale $\lambda_j$ (lets individual coefficients escape).

### Synthetic Likelihood

- [[Nicholson's Blowfly Application]] — The flagship application of the [[Synthetic Likelihood - Overview|synthetic likelihood]]: resolving a decades-old question about Nicholson's classic sheep-blowfly experiments.

### Workflow

- [[Fitting and Validating Computation]] — Sections 3--4 of Gelman et al. (2020) cover how to fit Bayesian models using MCMC (particularly HMC), validate that the computation is correct, and use simulated data to diagnose problems before touching real data.

### Workflow / Appendices

- [[Statistical and Computational Workflow for Bayesians and Non-Bayesians]] — Appendix A argues that **every key idea in the book has a non-Bayesian counterpart** and should be part of any statistical or machine-learning workflow.

### Workflow / Foundations

- [[Computational Tools and Probabilistic Programming]] — The toolchain that makes the workflow of this book practical: a **probabilistic programming framework** (model description language + inference engine) plus a surrounding ecosystem of diagnostic and checking packages.
- [[Four Modeling Scenarios]] — A four-rung ladder from cleanest to most problematic, which replaces the unanswerable question "is my model true?"

## Stage 9

### Causal Inference / Knowledge Elicitation

- [[Fine-tuning on Conditional Statements]] — Section 7 shows that fine-tuning 7B models (LLaMA-2, QWEN1.5, DeepSeek-LLM) on a ~4,000-instance corpus of conditional-statement code (filtered from CodeAlpaca-20k) improves causal reasoning on both abductive and counterfactual tasks — and crucially, the gains transfer to text-prompted evaluation.

### Causal Inference / Sensitivity and Complex Mechanisms / Tian et al 2026 - Cross-World Correlation Bounds

- [[Tian et al 2026 - Four Randomized Encouragement Applications]] — The paper runs a three-step workflow (check monotonicity compatibility and compute thresholds; report baseline Balke-Pearl and LATE bounds plus the Wald ratio; trace the correlation-restricted bounds over a grid of $\rho$) on four studies with binary instrument, treatment and outcome.

### Computation / Variational Inference

- [[The ELBO and KL Divergence Minimization]] — The variational objective $\mathrm{KL}(q(z)\,\|\,p(z\mid x))$ cannot be computed because it contains the log evidence $\log p(x)$.

### Model Assessment

- [[Data Collection Models]] — Chapter 8 of BDA3 addresses how the data collection process affects Bayesian inference.
- [[Model Comparison]] — Chapter 7 of BDA3 covers methods for evaluating, comparing, and expanding models based on predictive accuracy.

### Regression Models / Shrinkage Priors

- [[The Horseshoe Prior]] — The horseshoe prior (Carvalho, Polson & Scott, 2009/2010) is the global-local shrinkage prior with **half-Cauchy local scales** $\lambda_j\sim\mathrm{C}^{+}(0,1)$.

### Workflow

- [[Computational Troubleshooting]] — Section 5 of Gelman et al. (2020) addresses what to do when MCMC computation goes wrong.

### Workflow / Appendices

- [[How to Get the Most Out of Bayesian Data Analysis]] — A chapter-by-chapter reading guide to **Bayesian Data Analysis, third edition** (BDA3), marking which sections still matter for learning Bayesian workflow with Stan and which have been superseded.

### Workflow / Building Models

- [[Choosing an Initial Model]] — Where to begin.

## Stage 10

### Advanced Models

- [[Nonparametric Models Overview]] — Part V of BDA3 (Chapters 19-23) covers Bayesian approaches to flexible, nonparametric modeling — from splines and Gaussian processes to mixture models and Dirichlet processes.

### Computation / Variational Inference

- [[Mean-Field Family and Coordinate Ascent VI (CAVI)]] — The **mean-field family** assumes the latent variables are mutually independent under $q$: $q(z)=\prod_{j=1}^m q_j(z_j)$.

### Model Assessment

- [[Overfitting and Information Criteria]] — Chapter 6 of Statistical Rethinking covers the bias-variance tradeoff using the metaphors of Scylla (overfitting) and Charybdis (underfitting).

### Regression Models

- [[Missing Data Models]] — Chapter 18 of BDA3 presents the Bayesian framework for handling missing data.

### Regression Models / Shrinkage Priors

- [[Choosing the Global Scale and Effective Nonzeros]] — The single most consequential hyperparameter of the horseshoe is the global scale $\tau$, and there was no principled way to set it.

### Workflow

- [[Evaluating Fitted Models]] — Section 6 of Gelman et al. (2020) covers how to evaluate a fitted Bayesian model through posterior predictive checks, cross validation, sensitivity analysis of priors, and graphical exploration.

### Workflow / Building Models

- [[Expressing a Bayesian Model with Probability Distributions]] — How `~` notation, joint densities, and Stan's `target` relate.
- [[Relating a Model to Subject-Matter Assumptions]] — A line-by-line audit of the **8 schools** model: six assumptions, why each is defensible, and — for each — the concrete setting in which its violation would matter enough to justify expanding the model.

## Stage 11

### Computation / Variational Inference

- [[Stochastic and Black-Box Variational Inference]] — Two independent sources of stochasticity turned VI from a model-by-model derivation into a general-purpose tool.

### Model Assessment

- [[Decision Analysis]] — Chapter 9 of BDA3 connects Bayesian inference to decision-making.

### Regression Models

- [[Generalized Linear Models]] — Chapter 16 of BDA3 covers the Bayesian treatment of GLMs — logistic, Poisson, and other models with non-normal likelihoods.

### Regression Models / Shrinkage Priors

- [[Regularized Horseshoe (Finnish Horseshoe)]] — The regularized horseshoe multiplies each local scale by a soft truncation that caps it at a **slab scale** $c$, via $\tilde\lambda_j^2 = c^2\lambda_j^2/(c^2+\tau^2\lambda_j^2)$.

### Workflow

- [[Iterative Model Improvement]] — Sections 7--8 of Gelman et al. (2020) cover the iterative heart of Bayesian workflow: modifying models in response to data, failures, and new understanding, then comparing and combining multiple models.
- [[Modeling as Software Development]] — Section 9 of Gelman et al. (2020) argues that developing a statistical model in a probabilistic programming language is a form of software development, and practitioners should adopt software engineering best practices: version control, testing, reproducibility, and readable/maintainable code.

### Workflow / Building Models

- [[A Data Model Is Not Just a Likelihood]] — The same expression $p(y|\theta)$ serves two different roles — as a distribution over data, and as a function of parameters — and conflating them costs you the ability to do workflow.

### Workflow / Computational Workflow

- [[The Typical Set and the Log Posterior Density]] — The geometric concept that explains why **optimization and sampling are different problems**.

## Stage 12

### Advanced Models

- [[Factor Analysis and PPCA]] — Factor analysis (FA) is a probabilistic model for identifying low-rank structure in multivariate data via latent variables.
- [[Monsters and Mixtures]] — Chapters 9–11 of Statistical Rethinking cover generalized linear models (GLMs) through the lens of maximum entropy, then extend to "monster" models: zero-inflated Poisson, beta-binomial, gamma-Poisson (negative binomial), and ordered categorical outcomes.
- [[Spatial Models - BYM]] — The BYM model is the standard Bayesian approach for **areal spatial data** (counties, census tracts, etc.).

### Regression Models

- [[Counterfactual Inference]] — Counterfactual inference asks "what would have happened under an alternative scenario?"
- [[Moderation Analysis]] — Moderation analysis tests whether the relationship between a predictor $x$ and outcome $y$ changes as a function of a third variable $m$ (the moderator).

### Regression Models / Shrinkage Priors

- [[Horseshoe and Regularized Horseshoe Priors]] — Piironen & Vehtari (2017) fix two long-standing problems with the horseshoe prior for sparse Bayesian regression: (1) there was no principled way to set the global shrinkage scale $\tau$, and (2) the horseshoe leaves large coefficients completely unregularized, which is harmful under weak likelihoods (e.g. separable logistic regression).

### Workflow / Building Models

- [[Generative and Partially Generative Models]] — **Bayesian inference does not require a generative model — Bayesian data analysis does.**

### Workflow / Foundations

- [[Bioassay - A First Probabilistic Program]] — The smallest complete end-to-end example in the book: four data points, twenty rats, one logistic regression.

## Stage 13

### Advanced Models

- [[Confirmatory Factor Analysis and SEM]] — CFA and SEM are latent variable models developed for psychometrics.
- [[Copula Estimation]] — Copulas separate the correlation structure of a joint distribution from its marginal distributions.
- [[Hilbert Space Gaussian Processes]] — HSGPs approximate a full Gaussian Process as a linear combination of basis functions derived from the spectral decomposition of the Laplace operator.
- [[Nonparametric Causal Inference]] — Non-parametric Bayesian methods (especially BART) offer flexible causal inference without strong functional form assumptions.

### Computation / Variational Inference

- [[Reparameterization Trick and Variational Autoencoders]] — Kingma & Welling (2013) make two contributions that bridge Bayesian VI and deep generative modeling.

### Regression Models

- [[Missing Data - Statistical Rethinking]] — Richard McElreath's Statistical Rethinking treatment of missing data, framed through the lens of causal DAGs.

### Workflow / Building Models

- [[Prior Distributions]] — The longest section in the book (11 pages), and the authors say so — but its headline advice is **"don't overthink it": "when analyzing $n$ data points, the prior comes in once and the likelihood enters the posterior $n$ times."**

### Workflow / Foundations

- [[Multiple-Choice Exam - A Full Workflow Walkthrough]] — The book's flagship introductory example: **eight successive models** fit to a 24-question, 32-student final exam, ending in an item-response model with guessing and discrimination.

## Stage 14

### Advanced Models

- [[Bayesian Inverse Probability Weighting]] — Propensity scores and inverse probability treatment weights (IPTW) cannot be naively inserted into a Bayesian model because weights are not part of the data-generating likelihood.
- [[Social Network Models]] — Social network analysis in the Statistical Rethinking framework models **dyadic relationships** between individuals as latent generalized social states.

### Computation / Variational Inference

- [[Automatic Differentiation Variational Inference (ADVI)]] — **ADVI** (Kucukelbir, Tran, Ranganath, Gelman & Blei 2017) turns VI into a generic algorithm for any *differentiable probability model*: the user writes the model (e.g. in Stan) and nothing else.

### Workflow / Building Models

- [[Constructing Priors for Effect Sizes]] — Four concrete routes to a prior for a treatment effect: **reason it out from the structure of the experiment** (the cancer-tumor dialogue), **center at zero on equilibrium grounds**, **extrapolate from historical fits** (election coefficients), and **estimate it by meta-analysis** — the last of which produces reusable, off-the-shelf priors: a two-component mixture fit to 178 Cochrane medical trials and 86 Open Science Collaboration psychology experiments, expressed in **scale-free signal-to-noise ratios** so they transfer across topics.
- [[Joint Priors and Covariance Matrices]] — Independent priors are the default for convenience and interpretability, but three situations break them: **the piranha principle** (many large effects cannot coexist, motivating joint priors like the regularized horseshoe, R2D2, and ARR2), **data-dependent priors** (which are not generative and should be understood as approximations to hierarchical models), and **covariance matrices** (where the positive-definiteness constraint makes independence impossible).
- [[Specifying the Data Model and the Prior]] — The section's thesis in one line: **"Many writers on statistics strain at the gnat of the prior distribution while swallowing the camel of the likelihood."**

### Workflow / Computational Workflow

- [[Initial Values, Adaptation, and Warmup]] — Where to start an iterative algorithm and how long to spend getting oriented.

## Stage 15

### Computation / Variational Inference

- [[Normalizing Flows for Variational Inference]] — The quality of VI is capped by the family $\mathcal Q$: with mean-field or Gaussian families "no solution is ever able to resemble the true posterior distribution," so, "unlike other inferential methods such as MCMC, even in the asymptotic regime we are unable [to] recover the true posterior" (Rezende & Mohamed 2015, Sec. 1).

### Workflow / Building Models

- [[Modeled and Unmodeled Data]] — A short but load-bearing section: a **five-way taxonomy** of the variables in a Stan program, and the **strict order** in which they must be fixed or simulated to produce a prior predictive draw.
- [[Tail Behavior and Prior-Likelihood Conflict]] — What happens when the prior and the data disagree — and why **the normal-normal model hides the disagreement entirely.**

### Workflow / Computational Workflow

- [[Chains, Iterations, and Effective Sample Size]] — How many chains, how long, and how to know when to stop.

## Stage 16

### Workflow / Building Models

- [[Prior Predictive Checking]] — Simulate from the prior, push through the data model, and look at the implied datasets.
- [[Simulation to Express Uncertainty]] — The operating rule: **"simulate first and summarize last."**

### Workflow / Computational Workflow

- [[Effective Sample Size and Monte Carlo Standard Error]] — The formal definitions behind `ess_bulk`, `ess_tail`, and `mcse_*` in every Stan summary.
- [[Fit Fast, Fail Fast]] — A goal that the algorithms literature almost entirely ignores: **"There is a large literature on approximate algorithms to fit the desired model fast, but little on algorithms designed to waste as little time as possible on the models that we will ultimately abandon."**

## Stage 17

### Workflow / Building Models

- [[Designing Simulated-Data Experiments]] — Why you fit models to data you made up.
- [[Point Estimates and Uncertainties]] — How to collapse posterior draws into numbers, and when not to.
- [[Poststratification]] — Generalizing from the sample you have to the population you care about.

### Workflow / Computational Workflow

- [[Failure Modes and Steps Forward]] — The book's diagnostic catalogue: **eight named computational pathologies**, each with the symptom, the diagnosis, and the fix.

## Stage 18

### Workflow / Building Models

- [[Simulating an Underlying Process, Data Collection, and Inference]] — An extended simulation study in which the *design* varies, not just the parameters.

### Workflow / Case Studies

- [[Coding a Series of Models - Movie Ratings]] — The book's opening case study, deliberately clean: **all data are simulated**, so every model can be checked against known truth.
- [[Model Building with Latent Variables - Animal Movement]] — A **hidden Markov model** for white shark movement in Gansbaii, South Africa: 14 sharks tracked at 5-minute intervals, with step lengths and turning angles clustered into latent behavioral states.

### Workflow / Computational Workflow

- [[How Many Digits to Report]] — An underrated practical question with a clean answer: **decide how many digits you can defend, then check the MCSE supports them.**
- [[Modeling Ideas to Address Computing Problems]] — **"Usually we think of computation being in the service of modeling … But things can go the other way, too."**

### Workflow / Evaluating and Comparing

- [[Big Data Need Big Models]] — The opening argument of the model-comparison chapter, and a direct rebuttal of a common belief: **"It is frequently assumed that big data can alleviate the need for careful modeling.
- [[Visualizing High-Dimensional Inference]] — Convergence is not evidence that a model is fit for purpose.

### Workflow / Simulation-Based Calibration

- [[SBC in the Workflow]] — The book's Chapter 14, which updates the [[Simulation-Based Calibration - Overview|Talts et al. (2018) treatment]] already in this vault with the **Modrák et al. (2025) variant** and situates it in the workflow.

## Stage 19

### Workflow / Building Models

- [[Causal Inference as Generalization]] — Causal inference is framed here as **two levels of generalization** — sample to population, and control to treatment — computed by simulation rather than by formula.

### Workflow / Case Studies

- [[Incremental Development and Testing - Black Cat Adoptions]] — **22,356 cats** from the Austin Animal Center, of which **11,005 are right-censored**.

### Workflow / Computational Workflow

- [[Statistical Modeling as Software Development]] — The book's expansion of the 2020 paper's software section (most of which, the acknowledgments note, was written by Bob Carpenter).
- [[What to Do About Convergence Problems]] — The decision procedure when $\hat{R} > 1.01$.

### Workflow / Evaluating and Comparing

- [[Posterior Predictive Checking]] — Simulate replicated data from the posterior and compare to the observed data.
- [[Topology of Models]] — A precise reason the book talks about a **topology** rather than a probability space over models: **"Our interest here is not in averaging over models but in navigating among them."**

## Stage 20

### Workflow / Building Models

- [[From Inference to Decision]] — Why the significance threshold is the wrong decision rule, and what to use instead.

### Workflow / Case Studies

- [[Simulation-Based Calibration Checking in Model Development Workflow]] — A worked account of using SBC as a **subroutine of the full workflow**: given a precise mathematical description of a two-component Poisson mixture with covariate-dependent mixing ratio, produce a Stan program you trust.

### Workflow / Evaluating and Comparing

- [[Comparing Models Visually]] — **"The key aspect of Bayesian workflow, which takes it beyond Bayesian data analysis, is that we are fitting many models while working on a single problem"** — and the point is not selection or averaging but **understanding how an inference for a fixed quantity of interest moves as adjustments are added.**
- [[Cross Validation Checking]] — Posterior predictive checking uses the same data twice, which can make a flexible model look either better or worse than it is.

## Stage 21

### Computation / Variational Inference

- [[Diagnosing Variational Inference (PSIS k-hat and VSBC)]] — "While it's always possible to compute a variational approximation to a posterior distribution, it can be difficult to discover problems with this approximation" (Yao, Vehtari, Simpson & Gelman 2018).

### Workflow / Case Studies

- [[Using a Fitted Model for Decision Analysis - Classification Competition]] — A short, self-contained case study that runs a Bayesian analysis **all the way through to a decision**: should you pay $10 to enter a $100,000 contest?

### Workflow / Computational Workflow

- [[Approximate Algorithms and Approximate Models]] — The chapter's organizing idea is a reframing that dissolves most of the anxiety about approximation: **"an approximate algorithm [can be understood] as an exact algorithm for an approximate model."**

### Workflow / Evaluating and Comparing

- [[Influence of Individual Data Points]] — Not "does the model fit?"
- [[Model Selection Using Predictive Performance]] — The quantitative machinery for comparing models: the **expected log predictive density (elpd)** estimated by LOO-CV, its **standard error**, and a **normal approximation** to the difference that yields "the probability that one model is better."

## Stage 22

### Workflow / Case Studies

- [[Debugging a Model - World Cup Football]] — The book's designated **debugging** case study, and the bug is beautifully mundane: Stan has no `sign()` function, so the code used `step(dif) - 0.5`, which returns $\pm 0.5$ rather than $\pm 1$ — **a missing factor of 2**.
- [[LOO Model Checking and Comparison - Roaches]] — The book's deepest treatment of **cross-validation computation and its failure modes**.
- [[Posterior Predictive Checking - Stochastic Learning in Dogs]] — Built around **Bush and Mosteller (1955)**, one of the earliest simulation-based graphical model checks in statistics — they simulated 30 "**stat-dogs**" and compared them by eye to 30 real dogs.
- [[Sampling Problems with Latent Variables - No Vehicles in the Park]] — A "statistically simple but computationally not simple" item-response model — 51,953 yes/no responses from 2,409 people to 27 questions about whether something violates a park's "No vehicles" rule.

### Workflow / Computational Workflow

- [[Approximations Based on Joint and Conditional Posterior Modes]] — When the posterior is close to normal, a **normal approximation at the mode** with covariance from the second derivatives of the log density can be enough — and it comes with a **checkable diagnostic**: draw from the fitted normal, form the ratio of target to approximate density, and read the **Pareto $\hat{k}$**.
- [[Divide-and-Conquer Algorithms]] — Two related problems: **data arriving over time** (how to update a posterior without refitting) and **data too large to fit at once** (how to split it up).
- [[Fitting Simpler Models for Computational Purposes]] — **"If you can't bring the computation to the model, sometimes you can bring the model to the computation."**
- [[Simulation-Based and Amortized Inference]] — What to do when **the likelihood has no analytic form** — only the ability to simulate parameter-data pairs.

### Workflow / Evaluating and Comparing

- [[Influence of Likelihood and Prior]] — Sensitivity analysis without refitting.
- [[Model Selection and Overfitting]] — The book's honest confrontation with the central objection to iterative workflow: **the final model depends on the data, which "violates the principle of generative modeling."**

## Stage 23

### Computation / Neural Simulation-Based Inference

- [[Neural Simulation-Based Inference - Overview]] — **Simulation-based inference (SBI)** is statistical inference for models that exist only as a *simulator*: a program you can run forward to draw $x \sim p(x \mid \theta)$ but whose likelihood $p(x\mid\theta) = \int p(x, z\mid\theta)\,dz$ is an intractable integral over every latent execution path.

### Workflow / Case Studies

- [[Building Up to a Hierarchical Model - Coronavirus Testing]] — A reanalysis of the **Santa Clara County SARS-CoV-2 antibody study** (Bendavid et al. 2020), which reported a prevalence of 2.5%-4.2% from **50 positive tests out of 3330**.
- [[Models for Regression Coefficients - Student Grades]] — Predicting Portuguese high-school students' median exam grades (math $n=382$, Portuguese $n=657$) from 26 mixed predictors.
- [[Predictive Model Checking and Comparison - Clinical Trial]] — A clinical trial of **nabiximols** for reducing cannabis use, 128 participants, days-of-use in the past 28 days measured at weeks 0, 4, 8, 12.
- [[Prior Specification for Regression Models - Sleep Study]] — A prior-specification walkthrough on `lme4`'s **`sleepstudy`** data: 18 people, 7 nights of sleep deprivation, reaction times in milliseconds.

### Workflow / Computational Workflow

- [[Variational Inference and Pathfinder]] — Variational inference replaces integration with optimization: find the closest member of a tractable family $\mathcal{Q}$ to the target.

### Workflow / Evaluating and Comparing

- [[Stacking and Predictive Model Averaging]] — Why the book prefers **stacking** over Bayesian model averaging by marginal likelihood, with a devastatingly concrete argument: **changing the prior from $\text{normal}(0,10)$ to $\text{normal}(0,100)$ divides the marginal likelihood by roughly $10^k$ while leaving all predictions essentially unchanged.**
- [[Statistical and Scientific Inference]] — The book's most conceptually ambitious chapter opens with the **Portuguese man o' war** — a colony of specialized animals, none of which makes sense alone — as the image for Bayesian data analysis: **"Each component can function and pass all diagnostic checks, but still not make sense as part of the whole."**

## Stage 24

### Computation / Neural Simulation-Based Inference

- [[Neural Ratio Estimation]] — **Neural ratio estimation (NRE)** converts Bayesian inference for a simulator into **binary classification**.
- [[Normalizing Flows as Conditional Density Estimators]] — A **normalizing flow** defines a flexible density by pushing a simple base variable $u\sim p_u$ through an invertible, differentiable map $x = T(u)$ with a cheap Jacobian determinant, so that $p_x(x) = p_u(T^{-1}(x))\,|\det J_{T^{-1}}(x)|$ is *exact*, evaluable, and sampleable.

### Workflow / Case Studies

- [[Challenge of Multimodality - Differential Equation for Planetary Motion]] — A mechanistic ODE model of a planet orbiting a star, fit to simulated data, where HMC fails dramatically: chains stick in local modes, runtimes range from ~2 seconds to ~2000 seconds, and $\hat{R} > 2$.
- [[Model Building - Time-Series Decomposition for Birthdays]] — Twenty years of U.S. daily birth counts (1969-1988), decomposed by **Hilbert-space-approximated Gaussian processes** into a slow trend, an annual cycle, day-of-week effects that grow over time, and **366 day-of-year effects**.

### Workflow / Evaluating and Comparing

- [[Model Expansion - Predictive Consistency and Coherence]] — Four ideas about how to grow a model.
- [[Software Assisted Workflow]] — A short section with a specific proposal: existing pipeline tools (`targets` and similar) track which inputs changed and which outputs need updating, but **an entangled workflow "goes beyond this by asking for additional links and inputs that are not technically required for a successful final summary."**
- [[The Replication Crisis and Multiple Levels of Variation]] — The diagnosis: **classical methods "devised to protect against random variation have not done their job, instead providing implicit endorsement to claims supported by weak evidence."**

## Stage 25

### Computation / Neural Simulation-Based Inference

- [[Neural Posterior Estimation (NPE)]] — **NPE** trains a conditional density estimator $q_\phi(\theta \mid x)$ on simulated pairs $(\theta_n, x_n)$ by maximum likelihood, then reads off the posterior as $q_\phi(\theta\mid x_o)$.

### Workflow / Case Studies

- [[Model Building and Expansion - Golf Putting]] — The book's showcase for **building a model from first principles**: a **one-parameter geometric model** — the ball goes in if the shot angle is within $\sin^{-1}((R-r)/x)$, with angles normally distributed — fits far better than logistic regression.

### Workflow / Evaluating and Comparing

- [[Simulated-Data Experimentation as Virtual Replication]] — **"Redoing an experiment, or even an observational study, can be expensive.

## Stage 26

### Computation / Neural Simulation-Based Inference

- [[Neural Likelihood Estimation and Sequential Neural Likelihood]] — **Neural likelihood estimation (NLE)** fits a conditional density estimator $q_\phi(x\mid\theta)$, in the SNL paper a conditional **Masked Autoregressive Flow**, to simulated pairs, then runs ordinary MCMC on the surrogate posterior $\hat p(\theta\mid x_o)\propto q_\phi(x_o\mid\theta)\,p(\theta)$.

## Stage 27

### Computation / Neural Simulation-Based Inference

- [[Amortized vs Sequential Inference]] — An **amortized** estimator is trained once on simulations from the *prior* and then answers $p(\theta\mid x)$ for **any** $x$ at the cost of a forward pass: "after a (computationally expensive) upfront simulation and training phase, new data can be evaluated very efficiently."

## Stage 28

### Computation / Neural Simulation-Based Inference

- [[Benchmarking and Diagnosing SBI (SBC, Coverage, C2ST)]] — A neural posterior has no $\hat R$, no divergences, no effective sample size: a badly trained network returns a smooth, confident, wrong answer.

## Stage 29

### Computation / Neural Simulation-Based Inference

- [[Neural SBI for Agent-Based and Economic Models]] — Dyer, Cannon, Farmer & Schmon (2022) test [[Neural Posterior Estimation (NPE)|NPE]] and [[Neural Ratio Estimation|NRE]] as calibration tools for economic agent-based models, where the output is a (multivariate) time series and each run is expensive.

## Cycles

Each line is a loop of prerequisites, read as "depends on" from left to right. The last link of each loop was ignored when ordering.

- [[Generalized Linear Models]] → [[Hierarchical Linear Models]] → [[Generalized Linear Models]]
- [[Hilbert Space Gaussian Processes]] → [[Spatial Models - BYM]] → [[Hilbert Space Gaussian Processes]]
- [[LLM Causal Reasoning Tasks]] → [[Liu 2025 - Overview]] → [[LLM Expert Elicitation for Bayesian Networks]] → [[LLM Causal Reasoning Tasks]]
- [[Synthetic Likelihood - Overview]] → [[Chaos and Phase-Insensitive Statistics]] → [[Synthetic Likelihood - Overview]]
- [[Empirical Bayes - Overview]] → [[Empirical Bayes Interpretation of Shrinkage]] → [[Empirical Bayes - Overview]]
- [[Empirical Bayes - Overview]] → [[Empirical Bayes Interpretation of Shrinkage]] → [[James-Stein Estimator]] → [[Empirical Bayes - Overview]]
- [[Empirical Bayes - Overview]] → [[Empirical Bayes Interpretation of Shrinkage]] → [[James-Stein Estimator]] → [[Robbins Formula and Poisson Empirical Bayes]] → [[Empirical Bayes - Overview]]
- [[Empirical Bayes - Overview]] → [[Stein's Paradox and Risk Dominance]] → [[Empirical Bayes - Overview]]
