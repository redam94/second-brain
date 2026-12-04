---
title: "Dream: Research Gaps"
tags:
  - type/index
  - type/dream
date_updated: 2026-12-04
---

# Dream: Research Gaps

> [!abstract] Purpose
> This index tracks knowledge gaps — topics referenced or implied by existing Research notes that lack dedicated coverage. Updated each weekly cleanup run.

---

## Suggested Topics

### 1. Propensity Score Methods and Inverse Probability Weighting
**Status:** 🍂 covered

**Why it was a gap:**
[[Activity Bias in Advertising]] explicitly states that "propensity score matching and regression with controls cannot fix" activity bias, but there was no note explaining what propensity score methods are, when they succeed, and why they fail here. The [[Conditional Independence Assumption]] note covers the theoretical requirement for selection-on-observables identification, and [[The Selection Problem]] motivates the challenge. The Bayesian side is covered by [[Bayesian Inverse Probability Weighting|Bayesian Propensity Scores and IPW]]; the frequentist IPW and DR estimators are in [[Frequentist Causal Estimation]] (added 2026-04-10). The remaining hole — the classical Rosenbaum & Rubin matching framework and its diagnostics (covariate balance, overlap/common support, caliper matching) — is now filled.

**Adjacent notes:** [[Bayesian Inverse Probability Weighting|Bayesian Propensity Scores and IPW]], [[Frequentist Causal Estimation]], [[Conditional Independence Assumption]], [[The Selection Problem]], [[Omitted Variables Bias]], [[Activity Bias in Advertising]]

**Covered by:** [[Propensity Score Matching - Overview]], [[Propensity Score and the Balancing Property]], [[Matching Methods and Distance Measures]], [[Covariate Balance Diagnostics]], [[Common Support and Overlap]] (all in `Econometrics/Identification Strategies/Propensity Score Matching/`, ingested 2026-06-28 from Stuart 2010); plus synthesis notes [[Matching Algorithms and Caliper]] and [[Covariate Balance and Matching Diagnostics]] in `Econometrics/Identification Strategies/`

---

### 2. Synthetic Control Methods
**Status:** 🍂 covered

**Why it was a gap:**
[[Differences-in-Differences]] covers panel data strategies with multiple control units, but there was no note on synthetic control (Abadie, Diamond & Hainmueller 2010) — the method for settings with a single treated unit and no natural control group.

**Covered by:** [[Synthetic Control]] (created 2026-04-10)

---

### 3. Pre-registration and Open Science Practices
**Status:** 🍂 covered

**Why it was a gap:**
[[Forking Paths and Bayesian Approaches]] explicitly recommends "Pre-register analyses to reduce (but not eliminate) forking paths" and [[Garden of Forking Paths]] motivates why pre-registration matters — but neither note explained *how* to pre-register or the ecosystem around it (OSF, AEA RCT Registry, registered reports, pre-analysis plans). [[Researcher Degrees of Freedom]] catalogs what pre-registration is meant to constrain. The practical implementation layer — the prediction/postdiction distinction, pre-registration vs registered reports, pre-analysis plans, and the registry ecosystem — is now covered.

**Adjacent notes:** [[Forking Paths and Bayesian Approaches]], [[Garden of Forking Paths]], [[Researcher Degrees of Freedom]], [[The Experimental Ideal]]

**Covered by:** [[Pre-registration and Open Science - Overview]], [[Prediction vs Postdiction]], [[Pre-registration vs Registered Reports]], [[Pre-analysis Plans and the Open Science Ecosystem]], [[Limits and Objections to Pre-registration]] (all in `Research Methodology/Pre-registration and Open Science/`, ingested 2026-06-28 from Nosek et al. 2018)

---

### 4. Causal Directed Acyclic Graphs (DAGs)
**Status:** 🍂 covered

**Why it was a gap:**
DAG-based reasoning was implicitly present throughout the vault but had no dedicated note. [[Spurious Association and Confounds]] invoked fork/pipe/collider logic from Statistical Rethinking. [[Missing Data - Statistical Rethinking]] is described as "DAG-based missing data analysis." [[Nonparametric Causal Inference]] uses propensity scores that implicitly rely on a DAG's back-door criterion.

**Covered by:** [[Directed Acyclic Graphs]] (exists in `Econometrics/Foundations/`)

---

### 5. Heterogeneous Treatment Effects and CATE Estimation
**Status:** 🍂 covered

**Why it was a gap:**
[[Local Average Treatment Effects]] explicitly discusses the policy-relevance problem: LATE ≠ ATE, and different instruments identify different complier subgroups. [[Nonparametric Causal Inference]] estimates aggregate ATE/ATT using BART but does not cover conditional ATE (CATE). Machine learning metalearners were absent.

**Covered by:** [[Metalearners for CATE]], [[X-Learner]], [[T-Learner and Minimax Rate]], [[S-Learner]], [[Künzel 2019 - Overview]] (all in `Bayesian Statistics/Causal Inference/Treatment Effect Estimation/`, discovered 2026-04-12)

---

### 6. Simulation-Based Calibration (SBC)
**Status:** 🍂 covered

**Why it was a gap:**
[[Fitting and Validating Computation]] explicitly covers SBC (Cook et al., 2006; Talts et al., 2020) as a key computational validation tool: draw $\theta$ from the prior, simulate data, fit the model, and check that the rank statistic of the true $\theta$ within posterior samples is uniform. This is described as "more comprehensive than single-point fake-data checks" and detects both computational errors and model specification issues. However, there is no dedicated note that covers the procedure, its software implementations (SBC R package, `arviz`), and the failure modes it can detect (miscalibration, label-switching, non-identifiability). The procedure sits at the junction of Bayesian workflow, MCMC diagnostics, and prior predictive checking.

**Adjacent notes:** [[Fitting and Validating Computation]], [[Computational Troubleshooting]], [[MCMC Basics]], [[Choosing and Building Models]], [[Bayesian Workflow - Overview]]

**Suggested sources / search terms:**
- Talts et al. (2020) — "Validating Bayesian Inference Algorithms with Simulation-Based Calibration" (*arXiv*)
- Cook, Gelman & Rubin (2006) — "Validation of Software for Bayesian Models Using Posterior Quantiles"
- Säilynoja, Bürkner & Vehtari (2022) — "Graphical test for discrete uniformity and its applications" (ECDF-based SBC)
- Search: "simulation-based calibration", "SBC R package", "rank statistic", "Bayesian validation"

**Covered by:** [[Simulation-Based Calibration - Overview]], [[Data-Averaged Posterior Self-Consistency]], [[Rank Statistics and Uniformity]], [[The SBC Algorithm]], [[Interpreting SBC Histograms]], [[SBC Case Studies]] (all in `Bayesian Statistics/Workflow/`, discovered 2026-06-22)

---

### 7. Permutation and Randomization Inference
**Status:** 🍂 covered

**Why it was a gap:**
[[Synthetic Control]] uses Fisher's exact test / placebo tests as its primary inference method when asymptotic inference is unavailable (small $J$). The p-value is the fraction of placebo effects more extreme than the treated-unit effect. This is introduced in the context of synthetic control but is a general principle: randomization inference assumes that treatment assignment was random and asks how extreme the observed statistic is under permutations of the treatment label. It connects to [[The Experimental Ideal]] (randomisation as the gold standard) and [[Power Analysis and Sample Size]], and provides a non-parametric alternative to asymptotic frequentist inference. The general theory — Fisher's sharp null, the distinction from Neyman's weak null, and studentized tests valid for both — is now covered.

**Adjacent notes:** [[Synthetic Control]], [[The Experimental Ideal]], [[Power Analysis and Sample Size]], [[Differences-in-Differences]], [[Multiple Testing Corrections]]

**Covered by:** [[Randomization Inference - Overview]], [[Fisher Randomization Test and the Sharp Null]], [[Sharp vs Weak Null Hypotheses]], [[Studentized Randomization Tests]], [[Permutation Tests and Exact Inference]] (all in `Econometrics/Foundations/Randomization Inference/`, ingested 2026-06-28 from Wu & Ding 2021)

---

### 8. Factor Copulas and High-Dimensional Copula Architectures
**Status:** 🍂 covered

**Covered by:** Factor copulas — [[Factor Copulas - Overview]] + cluster (2026-06-22). Vine/pair copulas — [[Vine Copulas - Overview]], [[Pair-Copula Constructions]], [[C-vines, D-vines, and Regular Vines]], [[The Simplifying Assumption]], [[Estimation and Structure Selection for Vines]] (all in `Econometrics/Dependence Modeling/Vine Copulas/`, ingested 2026-06-28 from Aas 2016). Both major high-dimensional copula architectures are now documented.

**Earlier note (2026-06-22):** The `Econometrics/Dependence Modeling/` subfolder has 6 notes covering factor copulas comprehensively: [[Factor Copulas - Overview]], [[Factor Copula Construction]], [[Multi-Factor and Block Dependence Structures]], [[Tail Dependence in Factor Copulas]], [[SMM Estimation of Factor Copulas]], [[Factor Copula Application - S&P 100 and Systemic Risk]]. Vine/pair copulas (C-vine, D-vine) were the remaining hole — now filled.

**Why it was a gap:**
[[Dependence Measures for Copulas]] includes a tail dependence table listing "Factor copula (Oh & Patton)" alongside Normal, Clayton, Gumbel, and Student-t copulas — but no note explains what a factor copula *is* architecturally, or how it solves the curse of dimensionality for high-dimensional dependence modeling. [[Copula Estimation]] covers Bayesian Gaussian copula estimation (bivariate). [[SMM Estimator for Copulas]] covers estimation of the factor copula model without explaining the model structure itself. Vine (pair) copulas — a flexible alternative for high-dimensional settings — are entirely absent. This gap leaves practitioners unable to choose between copula architectures for their specific application.

**Adjacent notes:** [[Dependence Measures for Copulas]], [[Copula Estimation]], [[SMM Estimator for Copulas]], [[SMM Copula Simulation and Application]], [[Factor Analysis and PPCA]]

**Suggested sources / search terms:**
- Oh & Patton (2017) — "Modelling dependence in high dimensions with factor copulas" (*JBES*)
- Aas et al. (2009) — "Pair-copula constructions of multiple dependence" (*Insurance: Mathematics and Economics*)
- Czado (2019) — *Analyzing Dependent Data with Vine Copulas*, Springer
- Search: "factor copula model", "vine copula", "pair copula construction", "high-dimensional dependence", "C-vine D-vine"

---

### 9. Causal Structure Learning from Data
**Status:** 🍂 covered

**Covered by:** NOTEARS (continuous optimization) — [[NOTEARS - Overview]] + cluster. Constraint-/score-based/FCM methods — [[Causal Discovery - Overview]], [[Markov and Faithfulness Assumptions]], [[PC Algorithm and Constraint-Based Discovery]], [[GES and Score-Based Discovery]], [[Functional Causal Models (LiNGAM, ANM)]] (all in `Causal Discovery/Constraint and Score-Based Discovery/`, ingested 2026-06-28 from Glymour, Zhang & Spirtes 2019). The PC/FCI, GES, and FCM families that were absent are now covered alongside NOTEARS.

**Earlier note (2026-06-22):** The `Causal Discovery/` subfolder covered NOTEARS comprehensively ([[NOTEARS - Overview]], [[DAG Structure Learning Problem]], [[Smooth Characterization of Acyclicity]], [[NOTEARS Algorithm]], [[NOTEARS Experiments]]); the constraint-based (PC) and score-based (GES) families were the remaining hole — now filled.

**Why it was a gap:**
The vault has extensive coverage of DAG *reasoning* (d-separation, back-door criterion, do-calculus — [[Directed Acyclic Graphs]], [[Canonical Causal DAGs]], [[Summary Causal DAGs]]) and DAG *construction* from expert knowledge ([[LLM Expert Elicitation for Bayesian Networks]], [[BN Construction Methods Comparison]], [[Interactive Knowledge Elicitation Method]]). But there is no note on how to *learn* a causal DAG from observational data. The PC algorithm (constraint-based, uses conditional independence tests), GES (Greedy Equivalence Search, score-based), and NOTEARS (continuous optimization, differentiable structure learning) are all absent. This gap is especially salient given the vault's ABM work: ABM outputs can be used as observational data for structure learning, and the Zeng 2025 DAG summarization work (§4 of [[Summary Causal DAGs]]) assumes the DAG is given — structure learning is what precedes summarization.

**Adjacent notes:** [[Directed Acyclic Graphs]], [[Summary Causal DAGs]], [[LLM Expert Elicitation for Bayesian Networks]], [[BN Construction Methods Comparison]], [[Approximate Bayesian Computation for ABMs]]

**Suggested sources / search terms:**
- Spirtes, Glymour & Scheines (2000) — *Causation, Prediction, and Search* (PC algorithm)
- Chickering (2002) — "Optimal structure identification with greedy search" (*JMLR*) — GES
- Zheng et al. (2018) — "DAGs with NO TEARS: Continuous optimization for structure learning" (*NeurIPS*)
- Search: "PC algorithm structure learning", "GES causal discovery", "NOTEARS", "constraint-based causal discovery"

---

### 10. Global Sensitivity Analysis
**Status:** 🍂 covered

**Why it was a gap:**
[[ABM Validation Challenges]] identifies "sensitivity analysis to distinguish robust from fragile results" as one of three core validation strategies, and [[Population Initialization and Parameter Sensitivity]] covers local sensitivity (one-at-a-time parameter variation). [[Uncertainty Quantification for ABM Calibration]] applies UQ ensembles. But *global* sensitivity analysis (GSA) — quantifying how much of the model output variance is attributable to each input across the full parameter space (Sobol indices, Morris screening, FAST) — was absent. It is now covered.

**Adjacent notes:** [[ABM Validation Challenges]], [[Population Initialization and Parameter Sensitivity]], [[Uncertainty Quantification for ABM Calibration]], [[Approximate Bayesian Computation for ABMs]], [[History Matching for ABMs]]

**Covered by:** [[Global Sensitivity Analysis - Overview]], [[Variance-Based Sensitivity and Sobol Indices]], [[Morris Elementary Effects Screening]], [[Sampling and Estimation for Sobol Indices]], [[Local vs Global Sensitivity Analysis]] (all in `Agent-Based Modeling/Calibration and Validation/Sensitivity Analysis/`, ingested 2026-06-28 from the GSA Methods Review 2024)

---

---

### 11. ABM Software Platforms and Tooling
**Status:** 🌱 new

**Why it's a gap:**
[[CUBES Simulator Architecture]] explicitly uses the Swarm simulation engine, and the CUBES project's viability depends on platform capabilities (concurrent agent execution, spatial representation). [[ABM Methodology and Principles]] describes the paradigm but not the software ecosystem. [[ABM Calibration Case Studies]] and [[HM-ABC Calibration Framework]] both tie calibration workflows to specific software (Python scripts, R wrappers) but assume readers know which platforms exist. The ABM applications notes (CUBES, Karakaya, Bonabeau flow/organization/market simulations) span three different toolkits without any note explaining the landscape: Mesa (Python, graph-based), NetLogo (purpose-built, Logo-dialect, GIS extensions), Repast Simphony (Java, Eclipse IDE), AnyLogic (commercial, multi-paradigm), Swarm (Objective-C/Java, now mostly historical). Practitioners choosing a platform for new research — especially the Python-fluent ABM + Bayesian workflow practitioners implied by this vault — have no guide.

**Adjacent notes:** [[CUBES Simulator Architecture]], [[ABM Methodology and Principles]], [[ABM Calibration Overview]], [[ABM vs Equation-Based Modeling]], [[Approximate Bayesian Computation for ABMs]]

**Suggested sources / search terms:**
- Railsback & Grimm (2019) — *Agent-Based and Individual-Based Modeling: A Practical Introduction, 2nd Ed.* (uses NetLogo throughout)
- Kazil, Masad & Crooks (2020) — "Utilizing Python for Agent-Based Modeling: The Mesa Framework" (*SBP-BRiMS 2020*)
- Axtell (2000) — "Why Agents? On the Varied Motivations for Agent Computing in the Social Sciences" (Brookings Working Paper)
- Search: "Mesa Python ABM", "NetLogo vs Mesa", "Repast Simphony", "AnyLogic agent-based", "ABM platform comparison"

---

### 12. Empirical Bayes Methods and Shrinkage Estimation
**Status:** 🍂 covered

**Why it was a gap:**
[[Partial Pooling as Multiple Comparisons Correction]] explicitly cites two foundational empirical Bayes results: (1) the James-Stein estimator (Efron & Morris, 1975) as a frequentist analogue of Bayesian shrinkage — pooled estimates dominate unpooled ones in ≥3 dimensions; (2) Efron (2006), which draws connections between empirical Bayes, hierarchical Bayes, and FDR. [[Hierarchical Models]] covers the Bayesian hierarchical model as the principled solution, and [[Multiple Comparisons - Bayesian Perspective]] covers the applied multiple-testing context. But the empirical Bayes *methodology* — estimating the prior from marginal likelihood (parametric EB), or non-parametrically via Robbins' formula — was absent. The Robbins formula, the James-Stein estimator, Stein's paradox / risk dominance, and the empirical-Bayes view of shrinkage (with the bridge to regularization) are now covered.

**Adjacent notes:** [[Partial Pooling as Multiple Comparisons Correction]], [[Hierarchical Models]], [[Multiple Comparisons - Bayesian Perspective]], [[Asymptotics and Frequentist Connections]], [[Multiple Testing Corrections]], [[Overfitting and Information Criteria]]

**Covered by:** [[Empirical Bayes - Overview]], [[Robbins Formula and Poisson Empirical Bayes]], [[James-Stein Estimator]], [[Stein's Paradox and Risk Dominance]], [[Empirical Bayes Interpretation of Shrinkage]] (all in `Bayesian Statistics/Inference Fundamentals/Empirical Bayes/`, ingested 2026-06-28 from Efron, *Large-Scale Inference* Ch. 1)

---

### 13. State-Space Models and the Kalman Filter
**Status:** 🍂 covered

**Why it was a gap:**
[[Bayesian Structural Time-Series Model]] uses a general state-space representation as its foundation, and MCMC inference exploits the Kalman filter/smoother for the forward pass — but the Kalman filter itself was never explained in the vault. [[Single Marketing Time Series]] covers ARIMA, [[Carryover Effects and Distributed Lags]] covers ADL models, and [[Local Linear Trend and Seasonality]] describes specific state-space components. The general machinery — the Kalman filter recursion (predict-update), the RTS smoother (backward pass), and the marginal likelihood via the prediction-error decomposition — is now covered. (Non-linear/non-Gaussian extensions such as particle filters remain a possible future addition.)

**Adjacent notes:** [[Bayesian Structural Time-Series Model]], [[Local Linear Trend and Seasonality]], [[MCMC Inference for CausalImpact]], [[Single Marketing Time Series]], [[Carryover Effects and Distributed Lags]], [[Hilbert Space Gaussian Processes]]

**Covered by:** [[State-Space Models and the Kalman Filter - Overview]], [[Linear-Gaussian State-Space Models]], [[The Kalman Filter]], [[The RTS Smoother]], [[Marginal Likelihood via the Kalman Filter]] (all in `Bayesian Statistics/Causal Inference/Time Series Causal Inference/State-Space and Kalman Filter/`, ingested 2026-06-28 from Särkkä 2013)

---

### 14. Bayesian Marketing Mix Modeling (MMM)
**Status:** 🍂 covered

**Why it was a gap:**
[[Advertising and Promotion Effects]] gives the canonical empirical generalizations (short-run ad elasticity ≈ 0.10, duration interval 6–9 months), and [[Functional Forms in Marketing]] covers the ADBUDG saturation curve and multiplicative forms used in media response. [[Activity Bias in Advertising]] explains *why* passive observational data fails to measure advertising effects, and [[Observational vs Experimental Methods in Advertising]] documents the scale of the problem. But no note covers the end-to-end Bayesian MMM workflow as practiced in industry: hierarchical media response priors (geometric adstock, Hill saturation curves), the Robyn/Meridian/pymc-marketing frameworks, budget optimization under posterior uncertainty, or the model comparison step for selecting carryover vs saturation specifications. This gap sits precisely at the intersection of the vault's Market Response Models and Bayesian Statistics sections, and is the applied synthesis that practitioners reaching for these notes actually need.

**Adjacent notes:** [[Advertising and Promotion Effects]], [[Functional Forms in Marketing]], [[Carryover Effects and Distributed Lags]], [[Shape of the Marketing Response Function]], [[Optimal Marketing Decisions and Forecasting]], [[Activity Bias in Advertising]], [[Bayesian Workflow - Overview]], [[Hierarchical Models]]

**Suggested sources / search terms:**
- Jin et al. (2017) — "Bayesian Methods for Media Mix Modeling with Carryover and Shape Effects" (Google Research)
- Lightweight MMM (Google), Meridian (Google, 2024), Robyn (Meta), pymc-marketing
- Search: "Bayesian marketing mix model", "media mix modeling adstock", "Hill saturation curve MMM", "Robyn MMM", "Meridian Google MMM"

**Covered by:** [[Bayesian Media Mix Modeling - Overview]], [[Carryover (Adstock) Functional Forms]], [[Shape (Saturation) Effects]], [[Bayesian Estimation and Priors for MMM]], [[ROAS, mROAS, and Optimal Media Mix]], [[MMM Model Selection and Application]] (all in `Market Response Models/Bayesian Media Mix Modeling/`, discovered 2026-06-22)

---

### 15. Panel Data Econometrics (Random Effects, Hausman Test, Arellano-Bond GMM)
**Status:** 🌱 new

**Why it's a gap:**
[[Within-Between Persons Distinction - Overview]] contrasts fixed-effects and random-effects designs conceptually, and [[Fixed-Effects Model]] covers the within-person FE estimator. [[Cross-Lagged and Dynamic Panel Models]] covers the dynamic panel from a research methods perspective. But the *econometric estimation* toolkit for panel data is absent: the random-effects GLS estimator, the Hausman specification test (FE vs RE; tests whether individual effects are correlated with regressors), the Mundlak–Chamberlain device for RE with correlated effects, and Arellano-Bond GMM for dynamic panels (instrumented with lagged levels to address the "dynamic panel bias" from lagged dependent variables). This gap means a reader of [[Within-Between Persons Distinction - Overview]] cannot move to estimation without leaving the vault.

**Adjacent notes:** [[Fixed-Effects Model]], [[Within-Between Persons Distinction - Overview]], [[Cross-Lagged and Dynamic Panel Models]], [[Differences-in-Differences]], [[Standard Errors and Clustering]], [[Instrumental Variables]], [[Method of Simulated Moments]]

**Suggested sources / search terms:**
- Wooldridge (2010) — *Econometric Analysis of Cross Section and Panel Data*, Chs. 10–11
- Arellano & Bond (1991) — "Some Tests of Specification for Panel Data" (*Review of Economic Studies*)
- Mundlak (1978) — "On the Pooling of Time Series and Cross Section Data" (*Econometrica*)
- Search: "Hausman test fixed effects random effects", "Arellano Bond GMM", "Mundlak device", "dynamic panel bias", "within estimator"

---

### 16. Latent Class Models and Market Segmentation
**Status:** 🌱 new

**Why it's a gap:**
[[Heterogeneity in Agent Models]] motivates the core idea: real populations consist of diverse individuals with different preference profiles, and ABM encodes this diversity explicitly. [[Monsters and Mixtures]] covers finite mixture models (Gaussian mixtures, zero-inflated models) in the Bayesian Statistics context. [[Factor Analysis and PPCA]] covers continuous latent structure. But the bridge between these — *discrete* latent class models for market segmentation — is missing. Latent class analysis (LCA), finite mixture regression (where segment membership governs response coefficients), and their connection to the random-coefficients market response models in [[Functional Forms in Marketing]] (Eq 3.44) are absent. Nor does any note cover the choice between continuous (factor analysis, PPCA) and discrete (LCA, mixture regression) latent structures, or the Bayesian estimation approaches (collapsed Gibbs sampler, variational EM). This gap is especially salient for the vault's marketing focus: customer segmentation is the most common application of these methods in the Market Response Models domain.

**Adjacent notes:** [[Heterogeneity in Agent Models]], [[Monsters and Mixtures]], [[Factor Analysis and PPCA]], [[Functional Forms in Marketing]], [[Parameter Estimation in Market Response]], [[Hierarchical Models]], [[Generalized Linear Models]]

**Suggested sources / search terms:**
- Wedel & Kamakura (2000) — *Market Segmentation: Conceptual and Methodological Foundations*, 2nd Ed., Kluwer
- Goodman (1974) — "Exploratory Latent Structure Analysis Using Both Identifiable and Unidentifiable Models" (*Biometrika*)
- Collins & Lanza (2010) — *Latent Class and Latent Transition Analysis*
- Search: "latent class analysis", "finite mixture regression market segmentation", "Bayesian latent class", "discrete choice latent segments", "mixture of regressions"

---

### 17. LKJ Distribution and Correlation Structure Priors
**Status:** 🌱 new

**Why it's a gap:**
[[Copula Estimation]] uses `LKJCholeskyCov` in its PyMC code and contains an explanatory callout referencing the LKJ distribution — but the wikilink `[[LKJ distribution]]` points to a note that does not exist. [[Hierarchical Linear Models]] also uses `LKJCholeskyCov` for correlation among random effects. The LKJ distribution (Lewandowski, Kurowicka & Joe 2009) is the standard prior for correlation matrices in Stan and PyMC, controlled by the concentration parameter `eta`: `eta=1` is uniform over valid correlations, `eta>1` concentrates mass near the identity (independence), `eta<1` pushes toward stronger correlations. No note in the vault explains what LKJ is, why it is preferred over the inverse-Wishart prior for correlation matrices, the Cholesky parameterization for computational stability, or the separation strategy (fitting standard deviations and correlations separately). This gap blocks understanding of any multivariate Bayesian model using correlated random effects or copula structures.

**Adjacent notes:** [[Copula Estimation]], [[Hierarchical Linear Models]], [[Factor Analysis and PPCA]], [[Social Network Models]], [[Bayesian Linear Regression]]

**Suggested sources / search terms:**
- Lewandowski, Kurowicka & Joe (2009) — "Generating random correlation matrices based on vines and extended onion method" (*Journal of Multivariate Analysis*)
- Stan Development Team — *Stan Reference Manual*, § Correlation Matrix Priors
- Barnard, McCulloch & Meng (2000) — "Modeling covariance matrices in terms of standard deviations and correlations" (*Statistica Sinica*)
- Search: "LKJ distribution Stan", "LKJCholeskyCov PyMC", "correlation matrix prior Bayesian", "separation strategy covariance prior"

---

### 18. Dynamic Treatment Regimes and Optimal Policy
**Status:** 🍂 covered

**Covered by:** [[Q- and A-learning - Overview]], [[Dynamic Treatment Regimes Framework]], [[Optimal Regime via Dynamic Programming]], [[Q-learning]], [[A-learning and Robustness]] (all in `Bayesian Statistics/Causal Inference/Dynamic Treatment Regimes/`; already present — status corrected 2026-09-18)

**Why it's a gap:**
[[Time-Varying Treatments and G-computation]] explicitly flags this boundary: "Optimal dynamic treatment regimes require combining causal inference + decision theory + reinforcement learning" — but the vault has no notes that go there. Dynamic treatment regimes (DTRs) are sequences of decision rules that individualize treatment at each time point based on the patient/subject's evolving history. The `Q-learning` algorithm (backwards induction using regression on potential outcomes) and `A-learning` (advantage function learning) are the canonical estimation approaches. These connect causal inference (the g-formula identifies the value of a regime) to decision theory (maximizing expected potential outcomes) to reinforcement learning (MDPs and policy optimization). The vault covers the observational causal identification problem (g-formula in Time-Varying Treatments) and the decision analysis context ([[Decision Analysis]]) but the synthesis — how to estimate and optimize DTRs — is absent. This is increasingly relevant in personalized medicine, digital marketing (adaptive ad sequencing), and A/B testing with adaptive stopping.

**Adjacent notes:** [[Time-Varying Treatments and G-computation]], [[Potential Outcomes Framework]], [[Decision Analysis]], [[Causal Estimands]], [[Bayesian Outcome Models]], [[Metalearners for CATE]]

**Suggested sources / search terms:**
- Murphy (2003) — "Optimal dynamic treatment regimes" (*JRSS-B*)
- Schulte et al. (2014) — "Q- and A-learning methods for estimating optimal dynamic treatment regimes" (*Statistical Science*)
- Laber & Murphy (2011) — "Adaptive confidence intervals for the test error in classification" (*JASA*)
- Search: "dynamic treatment regime Q-learning", "A-learning optimal DTR", "adaptive treatment strategy", "reinforcement learning causal inference"

---

---

### 19. Staggered Treatment and Heterogeneous DiD (Callaway-Sant'Anna, Goodman-Bacon)
**Status:** 🍂 covered

**Why it was a gap:**
[[Synthetic Control]] explicitly compares DiD and synthetic control for different data structures, and [[Differences-in-Differences]] covers the basic 2×2 DiD design. But neither note addresses the major 2018–2022 econometric literature showing that the canonical two-way fixed effects (TWFE) DiD estimator is **biased under staggered treatment timing** when treatment effects are heterogeneous. In a staggered adoption setting (different units treated at different calendar times), OLS TWFE uses already-treated units as implicit controls for later-treated units — contaminating the estimate when effects grow over time or vary across cohorts. Callaway & Sant'Anna (2021) propose cohort-time ATT aggregation; Goodman-Bacon (2021) decomposes the TWFE estimate into all 2×2 DiD comparisons; Sun & Abraham (2021) propose an interaction-weighted estimator. The vault's DiD note is unaware of these developments, leaving readers who adopt staggered panels without guidance.

**Adjacent notes:** [[Differences-in-Differences]], [[Bayesian Difference in Differences]], [[Synthetic Control]], [[Fixed-Effects Model]], [[Generalized Synthetic Control Method]], [[Local Average Treatment Effects]]

**Suggested sources / search terms:**
- Callaway & Sant'Anna (2021) — "Difference-in-Differences with multiple time periods" (*Journal of Econometrics*)
- Goodman-Bacon (2021) — "Difference-in-differences with variation in treatment timing" (*Journal of Econometrics*)
- Sun & Abraham (2021) — "Estimating dynamic treatment effects in event studies with heterogeneous treatment effects" (*Journal of Econometrics*)
- Baker, Larcker & Wang (2022) — "How much should we trust staggered difference-in-differences estimates?" (*Journal of Financial Economics*)
- Search: "staggered DiD", "heterogeneous treatment effects TWFE", "Callaway Sant'Anna DiD", "event study staggered adoption", "did R package"

**Covered by:** [[Difference-in-Differences with Multiple Time Periods - Overview]], [[Group-Time Average Treatment Effects]], [[Identifying Assumptions for Staggered DiD]], [[Doubly-Robust Estimands for ATT(g,t)]], [[Aggregating Group-Time Effects]], [[Simultaneous Inference via Multiplier Bootstrap]] (all in `Econometrics/Difference-in-Differences/`, discovered 2026-06-22)

---

### 20. Shrinkage Priors: Horseshoe and Regularized Horseshoe
**Status:** 🍂 covered

**Why it was a gap:**
[[Bayesian Linear Regression]] explicitly names the **horseshoe prior** as "heavy-tailed, allows large signals while shrinking noise — state of the art for sparse problems" — but provided no explanation of what it is, why it outperforms the Gaussian (ridge) or Laplace (lasso) priors, or how to set it in practice. [[Spike-and-Slab Prior for Covariate Selection]] exists but only in the context of BSTS covariate selection ([[Bayesian Structural Time-Series Model]]), not as a general methodology. The global-local shrinkage prior family — horseshoe (Carvalho et al. 2010), regularized horseshoe (Piironen & Vehtari 2017) — is now covered, including the shrinkage-factor view, the effective number of nonzeros, choosing the global scale, and the Stan/PyMC parameterization. (R2-D2 priors remain a possible future extension.)

**Adjacent notes:** [[Bayesian Linear Regression]], [[Spike-and-Slab Prior for Covariate Selection]], [[Hierarchical Linear Models]], [[Overfitting and Information Criteria]], [[Partial Pooling as Multiple Comparisons Correction]], [[Fitting and Validating Computation]]

**Covered by:** [[Horseshoe and Regularized Horseshoe Priors]], [[Global-Local Shrinkage Priors]], [[The Horseshoe Prior]], [[Choosing the Global Scale and Effective Nonzeros]], [[Regularized Horseshoe (Finnish Horseshoe)]] (all in `Bayesian Statistics/Regression Models/Shrinkage Priors/`, ingested 2026-06-28 from Piironen & Vehtari 2017)

---

### 21. Bayesian Networks: Foundational Methodology
**Status:** 🌱 new

**Why it's a gap:**
[[LLM-BN Decision Support Application]] and [[LLM Expert Elicitation for Bayesian Networks]] treat BN *application* and *structure elicitation* in detail, but no note explains the foundational BN machinery: the graph separation criterion (d-separation), the factorisation theorem (joint = product of conditionals), conditional probability table (CPT) parameterisation, and exact inference algorithms (variable elimination, belief propagation) vs. approximate inference (loopy BP, MCMC over BN). [[Directed Acyclic Graphs]] covers DAG causal reasoning (do-calculus, back-door criterion) from the econometric/causal inference angle — but BN inference and the distinction between causal BNs and purely probabilistic BNs is not covered. Without this foundation, readers of the LLM-BN application notes cannot understand what the PyAgrum library is doing, why d-separation determines conditional independence, or how CPTs relate to the joint likelihood.

**Adjacent notes:** [[LLM-BN Decision Support Application]], [[LLM Expert Elicitation for Bayesian Networks]], [[BN Construction Methods Comparison]], [[Directed Acyclic Graphs]], [[Entropy-Based BN Evaluation]], [[Bayesian Outcome Models]]

**Suggested sources / search terms:**
- Pearl (1988) — *Probabilistic Reasoning in Intelligent Systems: Networks of Plausible Inference*
- Koller & Friedman (2009) — *Probabilistic Graphical Models: Principles and Techniques* (MIT Press)
- Darwiche (2009) — *Modeling and Reasoning with Bayesian Networks* (Cambridge)
- Search: "Bayesian network d-separation", "CPT estimation Bayesian network", "variable elimination belief propagation BN", "PyAgrum tutorial", "probabilistic graphical model"

---

### 23. Marginal Structural Models (MSMs) and the Bayesian Bootstrap
**Status:** 🌱 new

**Why it's a gap:**
[[Time-Varying Treatments and G-computation]] explicitly presents MSMs as a "popular alternative" to the g-formula for longitudinal causal inference: instead of modeling the full conditional history, an MSM models the *marginal* potential outcome distribution directly. The IPW-based frequentist MSM (Robins et al. 2000) is contrasted with the Bayesian bootstrap version (Saarela et al. 2016). The *g-null paradox* (Robins & Wasserman 2015) — that unsaturated MSMs can rule out the zero-effect null *a priori* — is introduced without further elaboration. No note covers: what an MSM actually specifies, why IPW is the right estimation strategy, how the Bayesian bootstrap achieves valid posterior inference without a full likelihood, or how to diagnose extreme weights. This gap sits at the intersection of [[Time-Varying Treatments and G-computation]] and [[Bayesian Inverse Probability Weighting]], and is distinct from gap #18 (DTRs), which is about *optimizing* treatment sequences.

**Adjacent notes:** [[Time-Varying Treatments and G-computation]], [[Bayesian Inverse Probability Weighting]], [[Frequentist Causal Estimation]], [[Potential Outcomes Framework]], [[Bayesian Outcome Models]]

**Suggested sources / search terms:**
- Robins, Hernán & Brumback (2000) — "Marginal structural models and causal inference in epidemiology" (*Epidemiology*)
- Saarela et al. (2016) — "A Bayesian view of doubly robust causal inference" (*Biometrika*)
- Robins & Wasserman (1997/2015) — g-null paradox discussion
- Search: "marginal structural model MSM", "IPW longitudinal causal inference", "Bayesian bootstrap MSM", "g-null paradox", "extreme propensity weights"

---

### 24. Random Coefficients Logit and BLP Demand Estimation
**Status:** 🍂 covered

**Why it was a gap:**
[[Market Share Models]] explicitly lists "random coefficients logit (BLP)" as the key relaxation of the IIA property — alongside nested logit and probit — but neither a wikilink nor any note explained what the BLP model *is*. Berry, Levinsohn & Pakes (1995) specifies a logit demand model with consumer-level random coefficients on product attributes (relaxing IIA), estimated via GMM using product characteristics as instruments for price. The model bridges [[Market Share Models]] and [[Discrete Choice Models]] with [[Instrumental Variables]] (price endogeneity) and [[Method of Simulated Moments]] (simulated/integrated moments for the random coefficients). The synthesis — the RCL model, the Berry contraction mapping, GMM estimation with instruments, and the PyBLP best-practices — is now covered.

**Adjacent notes:** [[Market Share Models]], [[Discrete Choice Models]], [[Instrumental Variables]], [[Method of Simulated Moments]], [[Functional Forms in Marketing]], [[Parameter Estimation in Market Response]]

**Covered by:** [[BLP Demand Estimation - Overview]], [[Random Coefficients Logit Model]], [[The BLP Contraction Mapping]], [[GMM Estimation and Instruments for Price Endogeneity]], [[Numerical Integration and Optimization in PyBLP]], [[Supply Side and Markups]] (all in `Econometrics/Extensions/BLP Demand Estimation/`, ingested 2026-06-28 from Conlon & Gortmaker 2020)

---

### 22. Bass Diffusion Model and Innovation Adoption Curves
**Status:** 🌱 new

**Why it's a gap:**
[[Product Adoption and Diffusion Models]] covers ABM-based diffusion driven by social network topology and WOM. [[Opinion Leaders and Social Influence]] models opinion leaders as diffusion accelerators. [[Carryover Effects and Distributed Lags]] covers advertising carryover/persistence in MRM. But no note covers the Bass (1969) diffusion model — arguably the most influential model in marketing science — which decomposes new-product adoption into innovation effects (external influence, mass media, analogous to [[Word of Mouth Mechanisms#Broadcast]] channels) and imitation effects (internal WOM influence proportional to current adopter base). The Bass model produces the S-curve adoption pattern that both the ABM social dynamics notes and the MRM dynamic response notes reference implicitly. The connection between Bass-model imitation coefficient and ABM WOM amplification, between the Bass diffusion curve and the Koyck/ADL carryover models, and between Bass curve fitting and the more general state-space/BSTS framework, is uncharted. This gap is the missing theoretical bridge between the ABM and MRM sections.

**Adjacent notes:** [[Product Adoption and Diffusion Models]], [[Opinion Leaders and Social Influence]], [[Carryover Effects and Distributed Lags]], [[Shape of the Marketing Response Function]], [[Word of Mouth Mechanisms]], [[ABM in Marketing Strategy]], [[Market Response Models - Overview]]

**Suggested sources / search terms:**
- Bass (1969) — "A new product growth for model consumer durables" (*Management Science*)
- Mahajan, Muller & Bass (1990) — "New product diffusion models in marketing: A review and directions for research" (*Journal of Marketing*)
- Bemmaor & Lee (2002) — "The impact of heterogeneity and ill-conditioning on diffusion model parameter estimates" (*Marketing Science*)
- Search: "Bass diffusion model", "innovation imitation coefficients Bass", "S-curve new product adoption", "generalised Bass model", "Bass model estimation"

---

### 25. Structural Estimation of ABMs via SMM / Indirect Inference
**Status:** 🌱 new

**Why it's a gap:**
The vault has two complementary sections that are not yet connected: `Econometrics/Extensions/Simulation-Based Estimation` covers [[Method of Simulated Moments]], [[Indirect Inference]], [[Efficient Method of Moments]], and the [[Brock-Mirman Model - SMM Estimation Exercise]] worked example; and `Agent-Based Modeling/Calibration and Validation` covers [[Genetic Algorithm Calibration for ABM]], [[HM-ABC Calibration Framework]], [[Approximate Bayesian Computation for ABMs]], and [[Uncertainty Quantification for ABM Calibration]]. But no note bridges these: the econometric simulation-based estimation methods (SMM, II) are precisely suited for ABM calibration — matching observed moments to simulated ABM output — yet the ABM calibration notes use GA/HM+ABC and never reference SMM or II. [[Method of Simulated Moments]] lists `Q - Using SMM to Calibrate Agent Based Models` in its `used_by` field, suggesting this connection was recognised but never elaborated. A synthesis note would make both sections more useful together and document the growing literature on moment-based ABM calibration.

**Adjacent notes:** [[Method of Simulated Moments]], [[Indirect Inference]], [[Efficient Method of Moments]], [[ABM Calibration Overview]], [[Approximate Bayesian Computation for ABMs]], [[HM-ABC Calibration Framework]], [[Genetic Algorithm Calibration for ABM]], [[Brock-Mirman Model - SMM Estimation Exercise]]

**Suggested sources / search terms:**
- Grazzini & Richiardi (2015) — "Estimation of ergodic agent-based models by simulated minimum distance" (*Journal of Economic Dynamics and Control*)
- Fabretti (2013) — "On the problem of calibrating an agent-based model for financial markets" (*Journal of Economic Interaction and Coordination*)
- Search: "ABM calibration SMM", "agent-based model indirect inference", "simulated minimum distance ABM", "moment-based ABM calibration"

---

### 26. Quantile Treatment Effects and Distributional Impact Analysis
**Status:** 🌱 new

**Why it's a gap:**
[[Metalearners for CATE]], [[X-Learner]], [[T-Learner and Minimax Rate]], and [[S-Learner]] all estimate the conditional *average* treatment effect — but no note covers treatment effects on the *distribution* of outcomes. [[Quantile Regression]] covers the Koenker-Bassett estimator for conditional quantiles but not its causal interpretation. The vault's causal inference section repeatedly estimates ATE, ATT, and LATE — but when the policy question is "does treatment reduce the variance of outcomes?" or "are effects concentrated at the bottom of the distribution?", the existing toolkit is insufficient. Quantile treatment effects (QTE, Firpo 2007), the changes-in-changes model (Athey & Imbens 2006, a nonlinear DiD generalisation), and distributional difference-in-differences connect the Econometrics and Bayesian Causal Inference sections but are entirely absent. This gap is especially relevant for advertising effectiveness research (does treatment shift the whole sales distribution or just the mean?) and inequality analysis.

**Adjacent notes:** [[Quantile Regression]], [[Metalearners for CATE]], [[Potential Outcomes Framework]], [[Causal Estimands]], [[T-Learner and Minimax Rate]], [[Differences-in-Differences]], [[Group-Time Average Treatment Effects]], [[Aggregating Group-Time Effects]]

**Suggested sources / search terms:**
- Firpo (2007) — "Efficient semiparametric estimation of quantile treatment effects" (*Econometrica*)
- Athey & Imbens (2006) — "Identification and inference in nonlinear difference-in-differences models" (*Econometrica*) — changes-in-changes
- Chernozhukov & Hansen (2005) — "An IV model of quantile treatment effects" (*Econometrica*)
- Search: "quantile treatment effects", "distributional difference-in-differences", "changes-in-changes model", "distributional synthetic control", "QTE estimation"

---

### 27. Monads and Monadicity in Category Theory
**Status:** 🍂 covered

**Why it was a gap:**
[[Units and Counits]] explicitly states: "from an adjunction $F \dashv G$, the composite $T = GF: \mathcal{A} \to \mathcal{A}$ with multiplication $\mu = G\varepsilon F$ and unit $\eta$ forms a **monad** (not covered in Leinster but a direct extension)." [[Adjoint Functors]] and [[Adjunctions via Initial Objects]] complete the adjunction picture, but the adjunction-monad correspondence — the central result linking adjunctions, algebras, and Beck's monadicity theorem — was absent. The monad definition & laws, the adjunction→monad construction, algebras (Eilenberg-Moore and Kleisli categories), and Beck's monadicity theorem are now covered.

**Note on source:** Leinster's *Basic Category Theory* (the vault's existing CT source) does **not** in fact contain a monads chapter (Ch. 5 is Limits). This gap was filled instead from **Riehl, *Category Theory in Context*, Ch. 5 "Monads and their Algebras"** (freely available), the standard graduate treatment.

**Adjacent notes:** [[Units and Counits]], [[Adjoint Functors]], [[Adjunctions via Initial Objects]], [[Synthesis/Adjoints and Limits]], [[Adjoint Functor Theorems]], [[Cartesian Closed Categories]]

**Covered by:** [[Monads - Overview]], [[Monads and the Monad Laws]], [[Adjunctions Induce Monads]], [[Algebras for a Monad - Eilenberg-Moore and Kleisli]], [[Beck's Monadicity Theorem]] (all in `Category Theory/Monads/`, ingested 2026-06-28 from Riehl, *Category Theory in Context* Ch. 5)

---

### 28. Mediation Analysis and Natural Direct/Indirect Effects
**Status:** 🌱 new

**Why it's a gap:**
[[Bayesian Moderation Analysis]] explicitly contrasts moderation with mediation: "Mediation: $x$ affects $y$ (partly) *through* $m$. Requires causal DAG reasoning. See the PyMC mediation analysis example for contrast." Yet no note in the vault covers mediation. This is a significant omission given the vault's depth in causal inference: [[Spurious Association and Confounds]] covers fork/pipe/collider patterns (mediation is the *pipe* $x \to m \to y$), [[Potential Outcomes Framework]] defines the potential outcomes that mediation analysis targets, and [[Directed Acyclic Graphs]] formalises the front-door criterion. The classical Baron-Kenny "causal steps" approach and the difference-in-coefficients/product-of-coefficients estimators are absent, as is the modern potential-outcomes approach: Pearl's natural direct effect (NDE) and natural indirect effect (NIE), the identification requirement of no unmeasured mediator-outcome confounding, and the sensitivity analysis methods (VanderWeele 2015). The Bayesian approach (posterior over mediation pathways) connects this to [[Hierarchical Linear Models]] and [[Generalized Linear Models]].

**Adjacent notes:** [[Bayesian Moderation Analysis]], [[Spurious Association and Confounds]], [[Potential Outcomes Framework]], [[Directed Acyclic Graphs]], [[Nonparametric Causal Inference]], [[Causal Estimands]], [[Generalized Linear Models]]

**Suggested sources / search terms:**
- Baron & Kenny (1986) — "The moderator-mediator variable distinction in social psychological research" (*JPSP*)
- VanderWeele (2015) — *Explanation in Causal Inference: Methods for Mediation and Interaction*, Oxford
- Pearl (2001) — "Direct and indirect effects" (*UAI proceedings*)
- Imai, Keele & Tingley (2010) — "A general approach to causal mediation analysis" (*Psychological Methods*)
- Search: "mediation analysis causal inference", "natural direct indirect effect", "Baron Kenny mediation", "PyMC mediation", "sensitivity analysis mediation"

---

### 29. GARCH and Conditional Heteroscedasticity Models
**Status:** 🌱 new

**Why it's a gap:**
[[Factor Copula Application - S&P 100 and Systemic Risk]] fits **AR(1)-GJR-GARCH** marginal models with a leverage parameter $\gamma_i > 0$ for 97/100 S&P 100 constituents before applying the factor copula. This is the standard pre-filtering step in financial econometrics, yet GARCH models are entirely absent from the vault. [[Single Marketing Time Series]] covers ARIMA for marketing data; [[Carryover Effects and Distributed Lags]] covers ADL/Koyck models — neither addresses conditional heteroscedasticity. The ARCH/GARCH family (Engle 1982; Bollerslev 1986) models time-varying variance: $\sigma_t^2 = \omega + \alpha\varepsilon_{t-1}^2 + \beta\sigma_{t-1}^2$. Extensions include EGARCH (asymmetric), GJR-GARCH (leverage), GARCH-M (risk premium in mean), and multivariate variants (DCC, BEKK). The Bayesian approach connects to [[Efficient MCMC]] and [[Introduction to Bayesian Computation]]. Without this note, readers of the Factor Copula and Dependence Modeling notes cannot understand the marginal filtering step that converts raw returns into standardised residuals suitable for copula estimation.

**Adjacent notes:** [[Factor Copula Application - S&P 100 and Systemic Risk]], [[SMM Estimation of Factor Copulas]], [[Dependence Measures for Copulas]], [[Single Marketing Time Series]], [[Carryover Effects and Distributed Lags]], [[Bayesian Structural Time-Series Model]], [[Introduction to Bayesian Computation]]

**Suggested sources / search terms:**
- Engle (1982) — "Autoregressive conditional heteroscedasticity with estimates of the variance of UK inflation" (*Econometrica*) — ARCH
- Bollerslev (1986) — "Generalized autoregressive conditional heteroscedasticity" (*Journal of Econometrics*) — GARCH
- Glosten, Jagannathan & Runkle (1993) — "On the relation between the expected value and the volatility of the nominal excess return on stocks" (*JF*) — GJR-GARCH
- Engle (2002) — "Dynamic conditional correlation" (*JBES*) — DCC multivariate GARCH
- Search: "GARCH model volatility clustering", "GJR-GARCH leverage effect", "ARCH GARCH PyMC Stan", "DCC multivariate GARCH", "GARCH copula marginal filtering"

---

### 30. Partial Identification and Manski Bounds
**Status:** 🌱 new

**Why it's a gap:**
[[Sensitivity Analysis in Observational Studies]] quantifies robustness to unmeasured confounding — it asks "how much confounding would be needed to explain away the result?" A complementary and arguably more fundamental approach is *partial identification*: characterizing the sharp range of treatment effects that is **logically compatible with the observed data** without imposing any untestable assumptions. Manski (1990) derives the "natural bounds" for average treatment effects under binary treatment and bounded outcomes — no assumptions beyond data support. Balke & Pearl (1994) derive tight bounds under binary IV. Lee (2009) provides sample selection (trimming) bounds. Rambachan & Roth (2023) derive sensitivity analysis bounds for parallel trends violations in DiD. None of this is in the vault. The gap matters because sensitivity analysis and partial identification are complementary: sensitivity analysis says "here's how robust my estimate is"; partial identification says "here's the worst case without any assumptions." Both should inform applied causal inference alongside the point estimates in [[Frequentist Causal Estimation]], [[Sensitivity Analysis in Observational Studies]], and [[Differences-in-Differences]].

**Adjacent notes:** [[Sensitivity Analysis in Observational Studies]], [[Potential Outcomes Framework]], [[Instrumental Variables]], [[The Selection Problem]], [[Differences-in-Differences]], [[Frequentist Causal Estimation]]

**Suggested sources / search terms:**
- Manski (1990) — "Nonparametric bounds on treatment effects" (*AER Papers and Proceedings*)
- Balke & Pearl (1994) — "Nonparametric bounds on causal effects from partial compliance"
- Lee (2009) — "Training, wages, and sample selection: Estimating sharp bounds on treatment effects" (*Review of Economic Studies*)
- Rambachan & Roth (2023) — "A more credible approach to parallel trends" (*Review of Economic Studies*)
- Search: "partial identification treatment effects", "Manski bounds ATE", "Balke Pearl bounds IV", "Lee bounds sample selection", "sensitivity analysis parallel trends violations"

---

### 31. Extreme Value Theory (EVT) and Tail Risk
**Status:** 🌱 new

**Why it's a gap:**
[[Factor Copulas - Overview]] describes "analytical tail-dependence results via extreme value theory" as a key feature of the fat-tailed factor copula, and [[Tail Dependence in Factor Copulas]] derives these results in detail. [[Factor Copula Application - S&P 100 and Systemic Risk]] fits AR(1)-GJR-GARCH marginals before applying the factor copula — and EVT provides the distributional theory for the tail behavior of those standardised residuals. Yet EVT itself is never introduced in the vault. The foundational content missing: the three types of extreme value distributions (Gumbel, Fréchet, Weibull), the Generalized Extreme Value (GEV) family and Fisher-Tippett-Gnedenko theorem, the Pickands-Balkema-de Haan theorem (exceedances over a threshold converge to the Generalized Pareto Distribution), Peaks-Over-Threshold (POT) methods, and max-stable distributions (the copula-level analogue of the GEV for multivariate extremes). EVT also connects to [[Operational Risk Modeling with ABM]] (extreme loss modeling) and to the copula dependence measures in [[Dependence Measures for Copulas]] (upper/lower tail dependence coefficients have EVT interpretations). Without this note, readers of the Dependence Modeling cluster cannot understand why fat-tailed factor distributions produce non-zero tail dependence or how to model extreme risks in practice.

**Adjacent notes:** [[Factor Copulas - Overview]], [[Tail Dependence in Factor Copulas]], [[Dependence Measures for Copulas]], [[Factor Copula Application - S&P 100 and Systemic Risk]], [[Operational Risk Modeling with ABM]], [[SMM Estimation of Factor Copulas]]

**Suggested sources / search terms:**
- Coles (2001) — *An Introduction to Statistical Modeling of Extreme Values*, Springer — standard reference
- McNeil, Frey & Embrechts (2005) — *Quantitative Risk Management*, Ch. 7: Extreme Value Theory — finance context
- Pickands (1975) — "Statistical inference using extreme order statistics" (*Annals of Statistics*)
- Beirlant et al. (2004) — *Statistics of Extremes: Theory and Applications*, Wiley
- Search: "extreme value theory GPD", "Pickands-Balkema-de Haan theorem", "peaks over threshold method", "GEV distribution tail risk", "EVT copula tail dependence"

---

### 32. RD Bandwidth Selection and Local Polynomial Estimation
**Status:** 🌱 new

**Why it's a gap:**
[[Regression Discontinuity Designs]] covers parametric polynomial regression and a nonparametric "small neighborhood δ" approach — but the formal bias-variance tradeoff for bandwidth selection is entirely absent. In practice, the choice of bandwidth $h$ is the most consequential decision in any RD analysis: too wide and the polynomial approximation is biased; too narrow and the estimator has high variance. Imbens & Kalyanaraman (2012) derive the MSE-optimal bandwidth selector (cross-validation over a kernel regression), and Calonico, Cattaneo & Titiunus (2014) provide bias-corrected robust confidence intervals (implemented in `rdrobust` for R and Stata). Without this, readers cannot apply the RD designs described in the vault to real data in a defensible way.

**Adjacent notes:** [[Regression Discontinuity Designs]], [[Instrumental Variables]], [[Local Average Treatment Effects]], [[Model Checking]], [[Standard Errors and Clustering]]

**Suggested sources / search terms:**
- Imbens & Kalyanaraman (2012) — "Optimal bandwidth choice for the regression discontinuity estimator" (*Review of Economic Studies*)
- Calonico, Cattaneo & Titiunus (2014) — "Robust nonparametric confidence intervals for regression-discontinuity designs" (*Econometrica*)
- Cattaneo, Idrobo & Titiunus (2020) — *A Practical Introduction to Regression Discontinuity Designs*, Cambridge
- Search: "RD optimal bandwidth", "rdrobust Stata R", "local linear regression RD", "bias-corrected robust CI RD"

---

### 33. Variational Inference (ADVI, ELBO, Mean Field)
**Status:** 🍂 covered

**Covered by:** [[Variational Inference - Overview]], [[The ELBO and KL Divergence Minimization]], [[Mean-Field Family and Coordinate Ascent VI (CAVI)]], [[Stochastic and Black-Box Variational Inference]], [[Automatic Differentiation Variational Inference (ADVI)]], [[Reparameterization Trick and Variational Autoencoders]], [[Normalizing Flows for Variational Inference]], [[Diagnosing Variational Inference (PSIS k-hat and VSBC)]] (all in `Bayesian Statistics/Computation/Variational Inference/`, ingested 2026-09-18 from Blei 2017, Ranganath 2014, Kucukelbir 2017, Kingma & Welling 2013, Rezende & Mohamed 2015, Yao 2018)

**Why it's a gap:**
[[SBC Case Studies]] explicitly tests ADVI (Automatic Differentiation Variational Inference in Stan) on a simple linear regression and finds it "drastically underestimates the posterior for the slope β" — a sharp failure mode that makes ADVI's SBC rank histogram strongly non-uniform. The vault documents this failure but cannot explain it. The ELBO (Evidence Lower BOund) objective, mean-field factorization assumption (which forces posterior independence across parameters), the KL divergence $D_\text{KL}(q(\theta) \| p(\theta|y))$, black-box VI (BBVI), and ADVI's reparameterization trick are all absent. [[Approximation Methods]] (in `Bayesian Statistics/Computation/`) likely covers this partially, but the SBC case study makes the failure mode salient and motivates a dedicated treatment. This gap also connects to [[Hilbert Space Gaussian Processes]] (HSGPs use Laplace approximations / EP as alternatives to full VI), [[Efficient MCMC]] (VI as a cheaper but biased alternative), and [[Monsters and Mixtures]] (mean-field VI fails on mixture models due to the symmetry of mixture components).

**Adjacent notes:** [[SBC Case Studies]], [[Approximation Methods]], [[Efficient MCMC]], [[Introduction to Bayesian Computation]], [[Fitting and Validating Computation]], [[Hilbert Space Gaussian Processes]]

**Suggested sources / search terms:**
- Blei, Kucukelbir & McAuliffe (2017) — "Variational inference: A review for statisticians" (*JASA*)
- Kucukelbir et al. (2017) — "Automatic differentiation variational inference" (*JMLR*)
- Jordan et al. (1999) — "An introduction to variational methods for graphical models" (*Machine Learning*)
- Stan Development Team — *Stan User's Guide*, §Variational Inference with ADVI
- Search: "variational inference ELBO", "mean-field variational Bayes", "ADVI Stan failure", "black-box variational inference", "BBVI PyMC"

---

### 34. Curry-Howard Correspondence and Type Theory
**Status:** 🌱 new

**Why it's a gap:**
[[Cartesian Closed Categories]] explicitly describes CCCs as "the categorical models of the simply-typed lambda calculus" and includes a callout on the **propositions as types / proofs as programs** correspondence (Curry-Howard): objects = types, morphisms = proofs, products = conjunction, exponentials = implication, terminal object = truth. This connection is stated but never developed. The vault's Category Theory section covers the full adjunction-limit-representable chain through synthesis (Chapter 6 of Leinster), but the bridge to type theory and programming language semantics is entirely absent. Dependent type theory (Martin-Löf, Coq/Lean, the HoTT book), the connection to functional programming (Haskell's type class hierarchy mirrors the adjunction chain: Functor → Applicative → Monad), and the denotational semantics of programming languages (Scott domains, domain theory) are all natural next chapters. This gap is especially salient given gap #27 (Monads and Monadicity), where the Category Theory and CS/PL connections converge.

**Adjacent notes:** [[Cartesian Closed Categories]], [[Adjunctions/Adjoint Functors]], [[Adjunctions/Units and Counits]], [[Category Theory/Synthesis/Adjoints and Limits]], [[Basic Category Theory - Overview]]

**Suggested sources / search terms:**
- Wadler (2015) — "Propositions as types" (*Communications of the ACM*) — accessible survey
- Pierce (2002) — *Types and Programming Languages*, MIT Press — standard PL textbook
- Univalent Foundations Program (2013) — *Homotopy Type Theory* (HoTT Book) — CCC as model of dependent type theory
- Lambek & Scott (1986) — *Introduction to Higher-Order Categorical Logic* — original categorical logic reference
- Search: "Curry-Howard correspondence", "propositions as types proofs as programs", "CCC simply typed lambda calculus", "categorical semantics type theory", "Haskell category theory"

---

### 35. Regularization-Induced Confounding in High-Dimensional Bayesian Causal Inference
**Status:** 🌱 new

**Why it's a gap:**
[[Li et al 2022 - Overview]] explicitly identifies *regularization-induced confounding* as a "critical high-dimensional challenge unique to Bayesian causal inference": in high-dimensional outcome models, shrinkage priors (lasso, horseshoe) that regularize covariate coefficients toward zero can induce spurious apparent associations between treatment and outcome. When confounders are shrunk toward zero by a regularizing prior, the treatment coefficient must "absorb" the variation they would otherwise explain — producing a biased treatment effect estimate even when the causal model is correct and all confounders are observed. No note explains: (1) why this happens (the prior independence of treatment and outcome model parameters — Assumption 3.2 in Li et al. — acts as strongly informative in high dimensions); (2) the proposed remedies (BART avoids regularization-induced confounding by not imposing a parametric structure; separate specification of treatment and outcome models; design-stage overlap enforcement); or (3) when Bayesian regularization is safe vs. dangerous in causal settings (low-dimensional settings, or when the regularization strength is calibrated to the true sparsity level). This gap sits between [[Li et al 2022 - Overview]] and gap #20 (Horseshoe Priors) but is distinct — it concerns the *causal* implications of regularization, not the prior's statistical properties.

**Adjacent notes:** [[Li et al 2022 - Overview]], [[Bayesian Outcome Models]], [[General Structure of Bayesian CI]], [[Nonparametric Causal Inference]], [[Bayesian Linear Regression]], gap #20 (Horseshoe and Regularized Horseshoe Priors)

**Suggested sources / search terms:**
- Li, Ding & Mealli (2023) — "Bayesian causal inference: a critical review" (*Phil. Trans. R. Soc. A*) — §4 on high-dimensional outcome models
- Hahn, Murray & Carvalho (2020) — "Bayesian regression tree models for causal inference: Regularization, confounding, and heterogeneous treatment effects" (*Bayesian Analysis*) — BART-BCF as the solution
- Zigler & Cefalu (2017) — "Invited commentary: Targeted learning in real-world settings" (*American Journal of Epidemiology*)
- Search: "regularization-induced confounding Bayesian", "BART BCF causal inference", "Bayesian causal high-dimensional prior", "Hahn Murray Carvalho BCF"

---

### 36. Causal Survival Analysis and Estimand Controversy around the Hazard Ratio
**Status:** 🌱 new

**Why it's a gap:**
[[Survival Analysis]] introduces the Cox proportional hazards model and hazard ratio (HR) — but does not address the growing literature questioning the HR as a *causal* estimand. Hernán (2010, "The hazard of hazard ratios") shows the HR is *non-collapsible* and subject to built-in *survivor bias*: even under perfect randomization, conditioning on time-in-study (surviving long enough to be at risk) induces selection that changes the HR over time. The restriction mean survival time (RMST), risk difference at a fixed time, and counterfactual survival curves are proposed as causally interpretable alternatives. No note covers: the non-collapsibility issue; the structural nested failure time model (SNFTM) for estimating survivor-average causal effects; marginal structural Cox models (IPW-weighted Cox to target a marginal HR); censoring-weighted Kaplan-Meier curves; or the estimand framework applied to survival outcomes. This gap connects [[Survival Analysis]] to [[Estimands in Longitudinal Research]], [[Potential Outcomes Framework]], and [[Causal Estimands]] — and is especially salient for clinical trial analysis and time-to-event data in advertising/subscription contexts.

**Adjacent notes:** [[Survival Analysis]], [[Estimands in Longitudinal Research]], [[Potential Outcomes Framework]], [[Causal Estimands]], [[Time-Varying Treatments and G-computation]], gap #23 (Marginal Structural Models)

**Suggested sources / search terms:**
- Hernán (2010) — "The hazard of hazard ratios" (*Epidemiology*)
- Hernán & Robins (2020) — *Causal Inference: What If*, Ch. 17: Survival analysis causal inference
- Uno et al. (2014) — "Moving beyond the hazard ratio in quantifying the between-group difference in survival analysis" (*JCO*)
- ICH E9(R1) Addendum (2019) — Estimand Framework for clinical trials (includes survival setting)
- Search: "hazard ratio non-collapsible", "restricted mean survival time RMST causal", "marginal structural Cox model", "structural nested failure time model", "ICH E9 R1 estimand survival"

---

---

### 37. Bayesian Model Averaging (BMA) and Model Stacking
**Status:** 🌱 new

**Why it's a gap:**
[[Model Selection and Exploratory Analysis]] explicitly names Bayesian Model Averaging as an alternative to AIC/BIC model selection: "assign posterior probability to each model and average predictions." [[Overfitting and Information Criteria]] covers WAIC and information criteria that can be re-interpreted as model weights, and [[Model Comparison]] (BDA3 Ch. 7) likely covers Bayes factors as the weights. But no note explains the BMA machinery end-to-end: computing marginal likelihoods (or approximating them via BIC/harmonic mean), forming model weights $P(M_k \mid y) \propto P(y \mid M_k) P(M_k)$, averaging predictions $\hat{y} = \sum_k P(M_k \mid y) E[y^* \mid y, M_k]$, and the failure modes (BMA concentrates on a single model as $n \to \infty$; it is not the same as predictive stacking). Bayesian stacking (Yao et al. 2018) improves on BMA by optimizing linear prediction weights to maximize held-out log-score — treating model selection as a regularized ensemble problem. The vault's model comparison toolkit (AIC, BIC, WAIC, LOO-CV) is strong, but the synthesis step — combining rather than selecting models — is absent.

**Adjacent notes:** [[Model Selection and Exploratory Analysis]], [[Overfitting and Information Criteria]], [[Model Comparison]], [[Bayesian Workflow - Overview]], [[Hierarchical Models]], [[MMM Model Selection and Application]]

**Suggested sources / search terms:**
- Hoeting, Madigan, Raftery & Volinsky (1999) — "Bayesian model averaging: A tutorial" (*Statistical Science*)
- Yao, Vehtari, Simpson & Gelman (2018) — "Using stacking to average Bayesian predictive distributions" (*Bayesian Analysis*)
- Raftery, Madigan & Hoeting (1997) — "Bayesian model averaging for linear regression models" (*JASA*)
- Search: "Bayesian model averaging BMA", "model stacking Bayesian", "Yao stacking predictive", "LOO stacking vs BMA", "model weights WAIC"

---

### 39. Design of Computer Experiments (Latin Hypercube Sampling, Space-Filling Designs)
**Status:** 🌱 new

**Why it's a gap:**
[[History Matching for ABMs]] explicitly uses Latin Hypercube Sampling (LHS) for space-filling parameter exploration and contained a now-fixed broken wikilink to a nonexistent `[[Experimental Design for ABMs]]` note — signaling that this topic was intended to be covered but never was. [[Population Initialization and Parameter Sensitivity]] covers local (one-at-a-time) parameter sensitivity but not the global space-filling designs needed for efficient high-dimensional ABM calibration. [[Uncertainty Quantification for ABM Calibration]] and [[Approximate Bayesian Computation for ABMs]] both depend on dense, space-covering parameter samples without explaining how to generate them. The theory of computer experiments (Sacks et al. 1989; the DACE metamodeling framework) and the main space-filling design families — maximin LHS, orthogonal LHS, Sobol quasi-random sequences, Halton sequences, central composite designs — are entirely absent. This gap is the methodological foundation missing beneath the entire ABM calibration cluster and directly connects to gap #10 (Global Sensitivity Analysis), which uses Sobol sequences for the Saltelli-Tarantola method.

**Adjacent notes:** [[History Matching for ABMs]], [[Population Initialization and Parameter Sensitivity]], [[Uncertainty Quantification for ABM Calibration]], [[Approximate Bayesian Computation for ABMs]], [[HM-ABC Calibration Framework]], gap #10 (Global Sensitivity Analysis)

**Suggested sources / search terms:**
- McKay, Beckman & Conover (1979) — "A comparison of three methods for selecting values of input variables in the analysis of output from a computer code" (*Technometrics*) — original LHS paper
- Sacks, Welch, Mitchell & Wynn (1989) — "Design and analysis of computer experiments" (*Statistical Science*) — DACE metamodel framework
- Saltelli et al. (2008) — *Global Sensitivity Analysis: The Primer*, Ch. 1–2: quasi-random sampling and Sobol sequences
- Santner, Williams & Notz (2003) — *The Design and Analysis of Computer Experiments*, Springer
- Search: "Latin hypercube sampling design", "space-filling experimental design", "Sobol sequences quasi-random", "computer experiments DACE metamodel", "pyDOE Python LHS"

---

### 40. Double/Debiased Machine Learning (DML) and Neyman Orthogonality
**Status:** 🍂 covered

**Covered by:** [[Causal Machine Learning - Overview]], [[Regularization Bias and the Partially Linear Model]], [[Neyman Orthogonality]], [[Cross-Fitting and Sample Splitting]], [[DML Estimators for ATE and the Interactive Model]], [[R-Learner and Orthogonal CATE Estimation]], [[Ahrens et al 2025 - Introduction to Double Debiased Machine Learning - Overview]] (added 2026-12-04) (all in `Econometrics/Causal Machine Learning/`, ingested 2026-09-18 from Chernozhukov et al. 2018 and Nie & Wager 2021)

**Why it's a gap:**
[[Synthetic Control Extensions]] covers matrix completion and elastic-net SC — methods that apply ML regularization to panel counterfactual estimation. [[Metalearners for CATE]] (X-Learner, T-Learner, S-Learner) use cross-fitting to avoid regularization bias in treatment effect estimation. [[Frequentist Causal Estimation]] establishes the doubly-robust (DR) framework that DML extends. Yet no note covers the Chernozhukov et al. (2018) Double/Debiased Machine Learning framework, which unifies all three: (1) **Neyman orthogonality** — using a loss function whose gradient is insensitive (locally orthogonal) to nuisance function errors, so that $\sqrt{n}$-consistent estimation of structural parameters is possible even with slow ($n^{1/4}$-consistent) nuisance estimators; (2) **cross-fitting** (sample splitting) — avoids the "own-observation" bias of using the same data to estimate nuisance functions and target parameters; (3) **DR scores** as the canonical Neyman-orthogonal score for the ATE/ATT/CATE. DML directly addresses the regularization-induced confounding problem (gap #35) in a frequentist framework — BART-BCF is the Bayesian solution, DML is the frequentist solution. The `EconML` (Microsoft) and `DoubleML` (Python/R) libraries implement DML and are increasingly standard in applied causal ML work.

**Adjacent notes:** [[Frequentist Causal Estimation]], [[Metalearners for CATE]], [[Synthetic Control Extensions]], [[Nonparametric Causal Inference]], [[Propensity Score Matching - Overview]], gap #35 (Regularization-Induced Confounding)

**Suggested sources / search terms:**
- Chernozhukov, Chetverikov, Demirer, Duflo, Hansen, Newey & Robins (2018) — "Double/debiased machine learning for treatment and structural parameters" (*Econometrics Journal*)
- Chernozhukov, Newey & Robins (2018) — "Double/debiased machine learning using regularized Riesz representers" (*arXiv*)
- Bach, Chernozhukov, Kurz & Spindler (2022) — "DoubleML — An object-oriented implementation of double machine learning in Python" (*JMLR*)
- Syrgkanis et al. (2019) — "Machine learning estimation of heterogeneous treatment effects with instruments" (EconML)
- Search: "double machine learning DML Chernozhukov", "Neyman orthogonality causal inference", "cross-fitting debiased ML", "EconML DoubleML Python", "partially linear model DML"

---

### 41. Granovetter Threshold Models and Social Tipping Points
**Status:** 🌱 new

**Why it's a gap:**
[[Behavioral Primitives and Thresholds]] formalizes CUBES's three-threshold BP mechanism (lower inhibiting, upper inhibiting, triggering) as the core decision unit for each consumer agent. [[Network Topology Effects on Diffusion]] shows that clustered networks produce two-wave adoption patterns invisible to mean-field models. These two notes describe — without naming it — the precise mechanism of Granovetter's (1978) threshold model of collective behavior: individuals adopt when the fraction of others who have adopted exceeds their personal threshold, and the distribution of thresholds across the population determines whether small initial shocks cascade (tipping point) or stall. No note explains: Granovetter's original binary-threshold model and its fixedpoint analysis (the S-curve emerges from heterogeneous threshold distributions); Schelling's (1978) segregation model as a parallel instantiation; the connection between threshold heterogeneity, network topology, and the multi-wave patterns in [[Network Topology Effects on Diffusion]]; or the theoretical bridge to the Bass model (gap #22, innovation/imitation = external/internal influence = threshold below/above the adopter fraction). This gap is the missing theoretical glue between the CUBES behavioral layer and the network diffusion layer of the ABM section.

**Adjacent notes:** [[Behavioral Primitives and Thresholds]], [[Network Topology Effects on Diffusion]], [[Product Adoption and Diffusion Models]], [[Opinion Leaders and Social Influence]], [[Word of Mouth Mechanisms]], [[Heterogeneity in Agent Models]], [[Social Network Formation in Consumer Markets]], gap #22 (Bass Diffusion Model)

**Suggested sources / search terms:**
- Granovetter (1978) — "Threshold models of collective behavior" (*American Journal of Sociology*)
- Watts (2002) — "A simple model of global cascades on random networks" (*PNAS*)
- Dodds & Watts (2004) — "Universal behavior in a generalized model of contagion" (*Physical Review Letters*) — generalizes the threshold model to arbitrary contagion
- Schelling (1978) — *Micromotives and Macrobehavior*, Ch. 3–4: tipping and segregation
- Search: "Granovetter threshold model collective action", "social tipping point network", "cascade threshold model", "Watts Strogatz contagion threshold", "heterogeneous threshold adoption model"

---

### 38. Sparse Gaussian Process Approximations (Inducing Points, Nyström)
**Status:** 🌱 new

**Why it's a gap:**
[[Nonparametric Models Overview]] explicitly flags the O($n^3$) cost of Gaussian processes as the key computational barrier: "challenging for large datasets." [[Hilbert Space Gaussian Processes]] covers one approximation — HSGPs, which exploit the spectral structure of stationary kernels on regular 1D/2D grids. But the general family of *sparse* GP approximations for irregular, high-dimensional inputs is entirely absent. The two main families are: (1) **inducing point methods** — Nyström approximation (Williams & Seeger 2001; approximates the kernel matrix by $m \ll n$ inducing inputs), Fully Independent Training Conditional (FITC; Snelson & Ghahramani 2006), and Stochastic Variational GP (SVGP; Hensman et al. 2013), which optimizes inducing points via ELBO and enables minibatch training; (2) **kernel approximations** — random Fourier features (Rahimi & Recht 2007) and structured kernel interpolation (SKI; Wilson & Nickisch 2015). Without these, readers of the [[Spatial Models - BYM]] and [[Hilbert Space Gaussian Processes]] notes cannot scale GP models to non-temporal, high-dimensional problems (e.g., geo-spatial marketing data, image features, embedding spaces). This gap is especially salient given the vault's interest in the [[Approximation Methods]] / ADVI connection (gap #33) and the [[Factor Analysis and PPCA]] amortized inference workflow.

**Adjacent notes:** [[Nonparametric Models Overview]], [[Hilbert Space Gaussian Processes]], [[Spatial Models - BYM]], [[Approximation Methods]], [[Factor Analysis and PPCA]], [[Efficient MCMC]]

**Suggested sources / search terms:**
- Titsias (2009) — "Variational learning of inducing variables in sparse Gaussian processes" (*AISTATS*)
- Hensman, Fusi & Lawrence (2013) — "Gaussian processes for big data" (*UAI*) — stochastic variational GP
- Williams & Seeger (2001) — "Using the Nyström method to speed up kernel machines" (*NIPS*)
- Rahimi & Recht (2007) — "Random features for large-scale kernel machines" (*NIPS*)
- Search: "sparse Gaussian process inducing points", "SVGP GPflow PyTorch", "Nyström approximation GP", "random Fourier features kernel", "HSGP vs inducing points"

---

### 42. Weak Instruments and First-Stage Diagnostics
**Status:** 🌱 new

**Why it's a gap:**
[[Instrumental Variables and Principal Stratification]] derives the CACE/LATE estimand and shows it equals the probability limit of the 2SLS estimator — but never addresses the critical practical question: *when is the instrument strong enough?* A weak instrument (one with only modest predictive power for treatment take-up) causes 2SLS estimates to be severely biased toward OLS — the "worst-case" estimator under confounding. The Staiger & Stock (1997) rule of thumb (first-stage F > 10) and the more formal Stock & Yogo (2005) critical values for weak-instrument tests are absent. Recent developments include: Olea & Pflueger (2013) robust F-statistic for non-i.i.d. errors; Anderson-Rubin (AR) confidence sets and conditional likelihood ratio (CLR) tests, which are valid regardless of instrument strength; and many-weak-instruments asymptotics (Chao & Swanson 2005, Newey & Windmeijer 2009). The vault covers IV theory thoroughly ([[Frequentist Causal Estimation]], [[Instrumental Variables and Principal Stratification]]) but gives practitioners no tools to assess instrument validity before trusting the estimate.

**Adjacent notes:** [[Instrumental Variables and Principal Stratification]], [[Frequentist Causal Estimation]], [[Causal Estimands]], [[Local Average Treatment Effects]], [[Standard Errors and Clustering]]

**Suggested sources / search terms:**
- Staiger & Stock (1997) — "Instrumental variables regression with weak instruments" (*Econometrica*)
- Stock & Yogo (2005) — "Testing for weak instruments in linear IV regression" (Andrews & Stock, eds.)
- Olea & Pflueger (2013) — "A robust F-statistic for weak instruments" (*Journal of Econometrics*)
- Andrews & Stock & Sun (2019) — "Weak instruments in instrumental variables regression: Theory and practice" (*Annual Review of Economics*)
- Search: "weak instruments F-statistic 2SLS", "Stock Yogo critical values", "Anderson-Rubin confidence set IV", "many weak instruments asymptotics", "ivregress weakiv Stata"

---

### 43. Spectral Analysis and Frequency-Domain Methods for Time Series
**Status:** 🌱 new

**Why it's a gap:**
[[Hilbert Space Gaussian Processes]] explicitly states that "The orthonormal basis is analogous to the **spectral representation** of stationary processes" — linking the HSGP approximation to the spectral density of the kernel. [[Local Linear Trend and Seasonality]] and [[Bayesian Structural Time-Series Model]] decompose time series into trend + seasonal components, which correspond to specific frequency bands. [[Single Marketing Time Series]] covers ARIMA in the time domain. Yet no note introduces the frequency domain itself: the spectral density $f(\omega) = \sum_{h=-\infty}^{\infty} \gamma(h) e^{-i\omega h}$ as the Fourier transform of the autocovariance function, the Wiener-Khintchine theorem (the two representations are equivalent for stationary processes), the periodogram as the sample analogue of the spectral density, Welch's method and smoothed spectral estimates, and the Whittle likelihood (a frequency-domain approximate likelihood that enables computationally efficient estimation of time series models including long-memory / fractionally integrated processes). The spectral perspective connects ARIMA models (rational spectral densities), HSGP kernels (smooth spectral densities), and seasonal decomposition (peaks at seasonal frequencies) in a unified framework that is entirely missing from the vault.

**Adjacent notes:** [[Hilbert Space Gaussian Processes]], [[Local Linear Trend and Seasonality]], [[Bayesian Structural Time-Series Model]], [[Single Marketing Time Series]], [[Carryover Effects and Distributed Lags]], [[Nonparametric Models Overview]]

**Suggested sources / search terms:**
- Brockwell & Davis (2016) — *Introduction to Time Series and Forecasting*, 3rd Ed., Ch. 4: Spectral Analysis
- Shumway & Stoffer (2017) — *Time Series Analysis and Its Applications with R Examples*, 4th Ed., Ch. 4
- Chatfield (2004) — *The Analysis of Time Series: An Introduction*, 6th Ed.
- Whittle (1953) — "Estimation and information in stationary time series" (*Arkiv för Matematik*)
- Search: "spectral density time series R", "periodogram smoothing Welch", "Whittle likelihood long memory", "frequency domain analysis marketing", "spectral representation stationary process"

---

### 44. Entropy Balancing and Overlap Weighting
**Status:** 🌱 new

**Why it's a gap:**
[[Covariate Balance and Matching Diagnostics]] mentions "overlap weights" alongside IPW in its discussion of the effective sample size diagnostic: "For weighting estimators (IPW, overlap weights), the ESS measures how much the weights reduce information." [[Bayesian Inverse Probability Weighting]] and [[Frequentist Causal Estimation]] cover IPTW/IPW — but no note explains the newer weighting approaches that directly target covariate balance rather than estimating a propensity score first. **Entropy balancing** (Hainmueller 2012) finds weights via a constrained optimization that forces exact balance on user-specified moments (means, variances, interactions) without any model of the propensity score. **Overlap weights** (Li, Morgan & Zaslavsky 2018) use $w(X) = e(X)(1-e(X))$ as weights, down-weighting units with extreme propensity scores and focusing inference on the overlap population — the subgroup for whom treatment could plausibly be assigned either way. Both methods improve on IPTW: entropy balancing avoids propensity model misspecification; overlap weights avoid extreme weights and ESS loss. Neither is covered in the vault, leaving practitioners without the state-of-the-art balancing toolkit for when PSM or IPTW performs poorly.

**Adjacent notes:** [[Covariate Balance and Matching Diagnostics]], [[Propensity Score Matching - Overview]], [[Bayesian Inverse Probability Weighting]], [[Frequentist Causal Estimation]], [[Matching Algorithms and Caliper]], [[Conditional Independence Assumption]]

**Suggested sources / search terms:**
- Hainmueller (2012) — "Entropy balancing for causal effects: A multivariate reweighting method to produce balanced samples in observational studies" (*Political Analysis*)
- Li, Morgan & Zaslavsky (2018) — "Balancing covariates via propensity score weighting" (*JASA*)
- Zubizarreta (2015) — "Stable weights that balance covariates for estimation with incomplete outcome data" (*JASA*)
- Ben-Michael, Feller & Rothstein (2021) — "The augmented synthetic control method" (*JASA*) — stable balancing weights in SC context
- Search: "entropy balancing Hainmueller R", "overlap weights propensity score", "stable balancing weights", "ebal R package", "WeightIt R overlap weights"

---

### 45. Event Study Designs and Pre-Trend Testing
**Status:** 🍂 covered

**Covered by:** [[Event Study Designs and Dynamic Treatment Effects]], [[Pre-Trend Testing and Its Pitfalls]], [[Honest DiD - Sensitivity to Parallel Trends Violations]] (in `Econometrics/Identification Strategies/Synthetic Difference-in-Differences/`, ingested 2026-09-18 from Roth 2022, Rambachan & Roth 2023, Roth et al. 2023)

**Why it's a gap:**
[[Differences-in-Differences]] mentions "leads and lags to test for pre-trends" and "state-specific trends as robustness check" — but event study methodology as a self-contained research design is absent. The event study approach centers on estimating *dynamic treatment effects* $\tau_\ell$ for each period $\ell$ relative to the treatment event time, using relative-period indicator interactions: $Y_{it} = \alpha_i + \lambda_t + \sum_{\ell \neq -1} \tau_\ell D_{it}^\ell + \varepsilon_{it}$. The pre-treatment estimates $\tau_\ell$ for $\ell < 0$ serve as a visual parallel-trends test; post-treatment $\tau_\ell$ trace the dynamic causal effect profile. [[Identifying Assumptions for Staggered DiD]] mentions "event study estimates" without explaining how they are constructed. Under staggered adoption, the standard event study estimator suffers the same TWFE bias as the static DiD (Callaway & Sant'Anna 2021 provide cohort-specific event study estimates as a solution). Roth (2022) formalizes the pre-trend test as a power problem: standard pre-trend tests are under-powered for economically meaningful parallel-trends violations, motivating honest confidence intervals and sensitivity analysis approaches (Rambachan & Roth 2023, already referenced in gap #30). No note covers the full event study design: relative-time dummies, normalization convention ($\tau_{-1} = 0$), treatment of anticipation ($\tau_\ell = 0$ for $\ell < 0$ under no-anticipation), handling of "long lags" (binning remote periods), and the connection to distributed lag models in [[Carryover Effects and Distributed Lags]].

**Adjacent notes:** [[Differences-in-Differences]], [[Difference-in-Differences with Multiple Time Periods - Overview]], [[Group-Time Average Treatment Effects]], [[Aggregating Group-Time Effects]], [[Identifying Assumptions for Staggered DiD]], [[Carryover Effects and Distributed Lags]], gap #30 (Partial Identification / Rambachan-Roth sensitivity)

**Suggested sources / search terms:**
- Schmidheiny & Siegloch (2023) — "On event studies and distributed lags in two-way fixed effects models: Identification, equivalence, and generalization" (*Journal of Applied Econometrics*) — connects event studies to distributed lag models
- Roth (2022) — "Pre-test with caution: Event study estimates after testing for parallel trends" (*AER: Insights*)
- Callaway & Sant'Anna (2021) — dynamic treatment effect aggregation by event time (§3 of their DiD paper)
- Rambachan & Roth (2023) — "A more credible approach to parallel trends" (*Review of Economic Studies*) — honest CIs for pre-trend violations
- Search: "event study design econometrics", "dynamic treatment effects DiD", "relative time indicators", "Roth pre-trend test power", "stacked DiD event study"

---

### 46. Causal Forests and Generalized Random Forests (GRF)
**Status:** 🍂 covered

**Covered by:** [[Honest Trees and Causal Forests]], [[Generalized Random Forests - Local Moment Equations]], [[Asymptotic Normality and Inference for Forests]] (in `Econometrics/Causal Machine Learning/`, ingested 2026-09-18 from Wager & Athey 2018 and Athey, Tibshirani & Wager 2019)

**Why it's a gap:**
[[Metalearners for CATE]] (X-Learner, T-Learner, S-Learner from Künzel et al. 2019) use flexible base learners in a two-stage regression strategy for CATE estimation. But Wager & Athey (2018) Causal Forests — which embed causal inference directly into the tree-splitting criterion — are entirely absent. Causal forests split leaves to maximize *heterogeneity in treatment effects* (rather than heterogeneity in outcomes), using a doubly-robust score as the objective. The key innovation is *honesty*: each tree is fit on a subsample held out from the splitting step, creating a sample-splitting structure that yields valid asymptotic confidence intervals for individual-level CATEs — something metalearners based on cross-fitting alone do not guarantee without additional assumptions. Athey & Wager (2019) extend this to the Generalized Random Forest (GRF) framework, which estimates any moment condition locally via adaptive nearest-neighbour weighting, unifying CATE, instrumental forests, local linear forests, and quantile forests (connecting to gap #26: Quantile Treatment Effects). The `grf` R package is widely used in applied economics and medicine. This gap means the vault's CATE toolkit (metalearners + BART + DR-learner) is missing the most widely-cited method for CATEs with valid pointwise confidence intervals.

**Adjacent notes:** [[Metalearners for CATE]], [[X-Learner]], [[T-Learner and Minimax Rate]], [[S-Learner]], [[Nonparametric Causal Inference]], [[Frequentist Causal Estimation]], [[Potential Outcomes Framework]], gap #26 (Quantile Treatment Effects), gap #40 (Double/Debiased Machine Learning)

**Suggested sources / search terms:**
- Wager & Athey (2018) — "Estimation and inference of heterogeneous treatment effects using random forests" (*JASA*)
- Athey, Tibshirani & Wager (2019) — "Generalized random forests" (*Annals of Statistics*)
- Athey & Wager (2021) — "Policy learning with observational data" (*Econometrica*)
- Künzel, Sekhon, Bickel & Yu (2019) — "Metalearners for estimating heterogeneous treatment effects using machine learning" (*PNAS*)
- Search: "causal forest grf R", "Wager Athey causal forests", "honest causal inference forest", "generalized random forest GRF", "CATE confidence intervals honest"

---

### 47. Synthetic Difference-in-Differences (SDiD)
**Status:** 🍂 covered

**Covered by:** [[Synthetic Difference-in-Differences - Overview]], [[SDID Estimator - Unit and Time Weights]], [[SDID vs DiD vs Synthetic Control]], [[SDID Inference - Bootstrap, Jackknife and Placebo]], [[SDID for Geo Experiments and Marketing Panels]] (in `Econometrics/Identification Strategies/Synthetic Difference-in-Differences/`, ingested 2026-09-18 from Arkhangelsky et al. 2021)

**Why it's a gap:**
The vault covers [[Synthetic Control]] (Abadie et al., minimizes pre-treatment MSPE with non-negative unit weights), [[Differences-in-Differences]] (parallel trends with unit and time fixed effects), and [[Generalized Synthetic Control Method]] (GSC, interactive fixed effects). But Arkhangelsky et al. (2021) Synthetic DiD — which bridges SC and DiD by combining *unit weights* (like SC) with *time weights* (targeting pre-trend balance) — is entirely absent. SDiD simultaneously re-weights control units (to match the treated unit's pre-period trajectory) and down-weights early pre-period observations (to focus on recent pre-trends), producing an estimator that is valid under parallel trends *or* synthetic control assumptions — a double robustness property analogous to doubly-robust causal estimators. SDiD outperforms both SC and TWFE DiD in simulations, and the `sdid` Stata/R packages make it accessible. The connection between SDiD weights and entropy balancing (gap #44) and between SDiD placebo tests and permutation inference (gap #7) are also absent. This gap sits at the intersection of the vault's three quasi-experimental estimator clusters (SC, DiD, GSC) and resolves an architectural limitation all three share separately.

**Adjacent notes:** [[Synthetic Control]], [[Differences-in-Differences]], [[Generalized Synthetic Control Method]], [[Synthetic Control Bias Theory]], [[Difference-in-Differences with Multiple Time Periods - Overview]], [[Bayesian Difference in Differences]], gap #44 (Entropy Balancing), gap #7 (Permutation/Randomization Inference)

**Suggested sources / search terms:**
- Arkhangelsky, Athey, Hirshberg, Imbens & Wager (2021) — "Synthetic difference-in-differences" (*American Economic Review*)
- Friedman, Hastie & Tibshirani (2008) — elastic net as analogue of the time-weighting step (methodological connection)
- Clarke, Pailañir, Athey & Imbens (2023) — "Synthetic difference in differences estimation" (sdid Stata command)
- Ben-Michael, Feller & Rothstein (2021) — "The augmented synthetic control method" (*JASA*) — augmented SC with outcome model, parallel to SDiD
- Search: "synthetic difference-in-differences Arkhangelsky", "SDiD unit weights time weights", "sdid R Stata package", "augmented synthetic control", "doubly robust synthetic control"

---

---

### 48. Kan Extensions
**Status:** 🌱 new

**Why it's a gap:**
[[Limits in Presheaf Categories]] introduces the **Density Theorem**: every presheaf $X$ is canonically isomorphic to the colimit of representables indexed by its category of elements — i.e., $X \cong \mathrm{colim}_{(A,x) \in \mathcal{E}(X)} H_A$. This is precisely the *left Kan extension* of the identity functor along the Yoneda embedding, though the note does not name it as such. [[Adjoint Functor Theorems]] uses the density theorem in its proof ("every object is a canonical colimit of representables, enabling the solution set condition") but Kan extensions are never defined. Mac Lane described Kan extensions as "the most important concept in category theory." The right Kan extension $\text{Ran}_K F$ and left Kan extension $\text{Lan}_K F$ appear in: the proof of the GAFT (solution set condition via free cocompletion), the density theorem (left Kan extension along Yoneda as the universal property of presheaf categories), the semantics of type theory (globular sets, polynomial functors), and the theory of monads (gap #27: $T = GF$ is a Kan extension along the unit). This is the natural next chapter after the vault's synthesis material (Chapters 4–6 of Leinster's BCT), and connects to gap #27 (Monads) and gap #34 (Curry-Howard / type theory semantics).

**Adjacent notes:** [[Limits in Presheaf Categories]], [[Adjoint Functor Theorems]], [[Adjoint Functors]], [[Yoneda Lemma]], [[Yoneda Embedding and Consequences]], [[Units and Counits]]

**Suggested sources / search terms:**
- Leinster (2014) — *Basic Category Theory*, Ch. 4: Representables (as preparation; Kan extensions appear in the exercises)
- Mac Lane (1971) — *Categories for the Working Mathematician*, Ch. X: Kan Extensions — the canonical reference
- Riehl (2017) — *Category Theory in Context*, Ch. 6: Kan Extensions — more accessible treatment
- Search: "left Kan extension colimit representables", "right Kan extension limit", "Lan Ran adjoint functors", "density theorem Kan extension Yoneda", "pointwise Kan extensions"

---

### 49. Targeted Maximum Likelihood Estimation (TMLE)
**Status:** 🌱 new

**Why it's a gap:**
The vault covers the two inputs to doubly-robust estimation thoroughly: [[Nonparametric Causal Inference]] (BART-based outcome regression and propensity models), [[Bayesian Inverse Probability Weighting]] and [[Frequentist Causal Estimation]] (IPW/DR estimators). Gap #40 (DML) covers Neyman orthogonality as the frequentist framework for semiparametric efficiency. But **Targeted Maximum Likelihood Estimation** (van der Laan & Rubin 2006) — the canonical doubly-robust, semiparametrically efficient estimator in the nonparametric efficiency bound literature — is entirely absent. TMLE proceeds in three steps: (1) estimate the initial outcome regression $\hat{Q}$; (2) fit a "fluctuation" logistic model using the clever covariate $H = T/\hat{g} - (1-T)/(1-\hat{g})$ to update $\hat{Q}$ toward the efficient influence function; (3) plug the targeted $\hat{Q}^*$ into the substitution estimator. The result is doubly robust (consistent if either $\hat{Q}$ or $\hat{g}$ is consistent) and achieves the semiparametric efficiency bound when both are correctly specified. The `tlverse` R ecosystem (SuperLearner + tmle3) and `PyATE` / `causalml` implement it. TMLE bridges [[Nonparametric Causal Inference]] (BART as the first-stage learner), [[Frequentist Causal Estimation]] (the DR score TMLE targets), and gap #40 (DML as the competing frequentist approach). Unlike DML, TMLE is also available in a Bayesian variant (Bayesian TMLE, which targets the posterior efficient influence function) connecting it to [[Bayesian Inverse Probability Weighting]].

**Adjacent notes:** [[Nonparametric Causal Inference]], [[Frequentist Causal Estimation]], [[Bayesian Inverse Probability Weighting]], [[Bayesian Inverse Probability Weighting]], [[Metalearners for CATE]], gap #40 (Double/Debiased Machine Learning), gap #23 (Marginal Structural Models)

**Suggested sources / search terms:**
- van der Laan & Rubin (2006) — "Targeted maximum likelihood learning" (*Int J Biostatistics*) — original TMLE paper
- van der Laan & Rose (2011) — *Targeted Learning: Causal Inference for Observational and Experimental Data*, Springer
- Schuler & Rose (2017) — "Targeted maximum likelihood estimation for causal inference in observational studies" (*American Journal of Epidemiology*) — accessible tutorial
- Luque-Fernandez et al. (2018) — "Targeted maximum likelihood estimation for a binary treatment" (*Statistics in Medicine*)
- Search: "targeted maximum likelihood TMLE", "efficient influence function doubly robust", "tlverse SuperLearner", "tmle3 R package", "Bayesian TMLE"

---

### 50. General Bootstrap Methods
**Status:** 🌱 new

**Why it's a gap:**
[[Simultaneous Inference via Multiplier Bootstrap]] covers the wild/multiplier bootstrap specifically for uniform inference in staggered DiD. [[Synthetic Control]] uses Fisher's exact permutation test as its inference workaround for a single treated unit. But the general nonparametric bootstrap (Efron 1979) — resampling observations with replacement to approximate the sampling distribution of any statistic — is entirely absent from the vault. The block bootstrap for time series (Künsch 1989; Politis & Romano 1994) corrects for serial correlation when resampling panel or time-series data: essential for the marketing and econometric time-series models in the vault. The parametric bootstrap for posterior predictive checking (Gelman et al.) applies in the Bayesian workflow. The percentile, BCa (bias-corrected accelerated), and bootstrap-t confidence intervals are the standard frequentist inference tools that complement the asymptotic standard errors in [[Standard Errors and Clustering]] and the simulation-based Bayesian methods in [[MCMC Basics]]. Without this note, readers cannot apply bootstrap inference to the vast majority of estimators in the vault — only the specific cases where multiplier or permutation tests are described.

**Adjacent notes:** [[Standard Errors and Clustering]], [[Simultaneous Inference via Multiplier Bootstrap]], [[MCMC Basics]], [[Computational Troubleshooting]], [[Synthetic Control]], [[Simulation-Based Calibration - Overview]], [[Method of Simulated Moments]]

**Suggested sources / search terms:**
- Efron (1979) — "Bootstrap methods: Another look at the jackknife" (*Annals of Statistics*) — original bootstrap paper
- Efron & Tibshirani (1993) — *An Introduction to the Bootstrap*, CRC Press — standard reference
- Künsch (1989) — "The jackknife and the bootstrap for general stationary observations" (*Annals of Statistics*) — block bootstrap
- Davison & Hinkley (1997) — *Bootstrap Methods and Their Application*, Cambridge — comprehensive treatment
- Search: "nonparametric bootstrap confidence intervals", "block bootstrap time series", "BCa bootstrap interval", "parametric bootstrap posterior predictive", "bootstrap vs permutation test"

---

### 51. Causal Effect Identification Algorithms (ID Algorithm)
**Status:** 🌱 new

**Why it's a gap:**
[[Do-Calculus in Summary Causal DAGs]] proves that Pearl's do-calculus rules are sound and complete for summary causal DAGs, citing "Shpitser-Pearl completeness of do-calculus for DAGs" (Theorem 6.2 proof sketch). [[Directed Acyclic Graphs]] covers d-separation, the backdoor criterion, and the frontdoor criterion — but only these two specific identification strategies. The general question of *when* a causal effect is identifiable from observational data — and *how* to compute the identifying functional when it is — is answered by the **ID algorithm** (Shpitser & Pearl 2006; Huang & Valtorta 2006). The ID algorithm is a complete, sound procedure for nonparametric identification: given a DAG with observed and unobserved variables, it either outputs the c-component factorization of $P(Y \mid \text{do}(X))$ or returns FAIL if the effect is provably not identifiable. Hedging with "we control for these variables using the backdoor criterion" is a special case; when the backdoor fails (e.g., with an unobserved confounder and an instrument), the ID algorithm determines whether identification is still possible. This gap means the vault has the do-calculus rules but not the algorithm that applies them automatically — practitioners can check identifiability manually for simple graphs but are stranded for complex ones.

**Adjacent notes:** [[Do-Calculus in Summary Causal DAGs]], [[Directed Acyclic Graphs]], [[Frequentist Causal Estimation]], [[s-Separation in Summary DAGs]], [[CaGReS Algorithm]], [[Instrumental Variables]], [[Instrumental Variables and Principal Stratification]]

**Suggested sources / search terms:**
- Shpitser & Pearl (2006) — "Identification of joint interventional distributions in recursive semi-Markovian causal models" (*AAAI 2006*) — ID algorithm
- Huang & Valtorta (2006) — "Identifiability in causal Bayesian networks: A sound and complete algorithm" (*AAAI 2006*)
- Pearl (2009) — *Causality*, 2nd Ed., Ch. 3–4 (do-calculus and identification)
- Bareinboim & Pearl (2016) — "Causal inference and the data-fusion problem" (*PNAS*)
- Search: "ID algorithm causal identification", "Shpitser Pearl do-calculus complete", "c-component factorization", "nonparametric identification", "causaleffect R package"

---

### 52. Bounded Rationality and Behavioral Economics Foundations
**Status:** 🌱 new

**Why it's a gap:**
[[Agent Decision Rules and Bounded Rationality]] is built on the premise that ABM agents use heuristics and imperfect information rather than full optimization — but never explains *why* this is realistic or what the empirical and theoretical foundations are. Simon's bounded rationality (1955, 1957) — limited cognitive resources, satisficing rather than optimizing — is the philosophical foundation but is not explained. Kahneman & Tversky's prospect theory (1979) and the System 1/System 2 framework (*Thinking, Fast and Slow*, 2011) provide the empirical and theoretical underpinning: decision-makers use fast, heuristic System 1 thinking for most choices, with biases like loss aversion ($\lambda \approx 2$), status quo bias, and probability distortion (overweighting small probabilities). These biases are why the vault's logit purchase rule (Karakaya: threshold + stochastic noise) and threshold activation (CUBES: behavioral primitives) are better behavioral models than utility maximization. The connection to econometric discrete choice models is also absent: McFadden's random utility model (*Econometrica*, 1974) — the theoretical bridge between behavioral psychology and the logit model in [[Discrete Choice Models]] — assumes rational utility maximization with additive noise, in contrast to the true bounded rationality in ABM. Without this foundational note, the rationale for ABM decision rule architectures rests on assertion rather than theory.

**Adjacent notes:** [[Agent Decision Rules and Bounded Rationality]], [[ABM Methodology and Principles]], [[Heterogeneity in Agent Models]], [[Discrete Choice Models]], [[Consumer Utility Function Components]], [[Logit Purchase Decision Model]], [[Behavioral Primitives and Thresholds]]

**Suggested sources / search terms:**
- Simon (1955) — "A behavioral model of rational choice" (*Quarterly Journal of Economics*) — original bounded rationality
- Kahneman & Tversky (1979) — "Prospect theory: An analysis of decision under risk" (*Econometrica*)
- Kahneman (2011) — *Thinking, Fast and Slow* — System 1/System 2 framework
- McFadden (1974) — "Conditional logit analysis of qualitative choice behavior" — random utility model
- Search: "bounded rationality Simon", "prospect theory behavioral economics", "System 1 System 2 heuristics", "random utility model McFadden", "behavioral ABM agents"

---

### 53. Spatial Econometrics and Moran's I
**Status:** 🌱 new

**Why it's a gap:**
[[Spatial Models - BYM]] covers the Bayesian approach to areal spatial data (ICAR prior, BYM2, PyMC implementation) — the vault has a principled Bayesian treatment of spatial autocorrelation. But the frequentist spatial econometrics toolkit is entirely absent. [[Standard Errors and Clustering]] notes that geographically correlated errors are a form of clustering, yet offers no spatial-specific solution: the spatial lag model (SAR: $Y = \rho WY + X\beta + \varepsilon$, where $W$ is the row-normalised spatial weights matrix and $\rho$ captures global spatial dependence), the spatial error model (SEM: $Y = X\beta + u$, $u = \lambda Wu + \varepsilon$, where spatial autocorrelation is entirely in the residuals), and the spatial Durbin model (SDM: includes spatially lagged covariates $WX$ alongside $WY$) are the canonical frequentist tools. Moran's I is the standard diagnostic for residual spatial autocorrelation and provides the motivation for choosing SAR/SEM over OLS — analogous to the Moulton factor in the standard clustering case. [[Fixed-Effects Model]] and [[Conditional Independence Assumption]] have no spatial counterpart. Geographically weighted regression (GWR) allows spatially varying coefficients and is the spatial analogue of the heterogeneous-treatment-effect models in [[Metalearners for CATE]]. For practitioners working with marketing, public health, or policy data aggregated at geographic units (markets, counties, states), the absence of any spatial regression diagnostics or estimators is a practical gap.

**Adjacent notes:** [[Spatial Models - BYM]], [[Standard Errors and Clustering]], [[Fixed-Effects Model]], [[Conditional Independence Assumption]], [[Regression and the CEF]], [[Hierarchical Linear Models]], [[Metalearners for CATE]]

**Suggested sources / search terms:**
- Anselin (1988) — *Spatial Econometrics: Methods and Models*, Kluwer — the foundational textbook
- Cliff & Ord (1981) — *Spatial Processes: Models and Applications* — Moran's I and spatial autocorrelation statistics
- LeSage & Pace (2009) — *Introduction to Spatial Econometrics*, CRC Press — modern treatment including Bayesian spatial regression
- Fotheringham, Brunsdon & Charlton (2002) — *Geographically Weighted Regression* — GWR for spatially varying coefficients
- Search: "Moran's I spatial autocorrelation test", "SAR SEM spatial lag error model", "spdep R spatial regression", "PySAL spatial econometrics Python", "geographically weighted regression GWR"

---

### 54. Bayesian Sample Size Determination and Design Analysis
**Status:** 🌱 new

**Why it's a gap:**
[[Power Analysis and Sample Size]] explicitly notes: "In Bayesian analysis, the concept of 'power' is less central — instead, one can use **posterior predictive simulation** to assess whether the planned sample provides adequate precision for quantities of interest." But this one sentence is the entire coverage of Bayesian sample size analysis. The method it describes — simulating from the prior predictive distribution to check whether a planned $N$ will yield posteriors sufficiently concentrated for the research question — is never explained. Gelman & Carlin (2014) formalise **design analysis**: rather than asking "what is the power?", ask "what is the Type M (magnitude) and Type S (sign) error rate under the assumed true effect?" This reframes sample size planning around effect size plausibility, not just rejection rates. Schönbrodt & Wagenmakers (2018) develop **Bayes Factor Design Analysis** (BFDA) using the Sequential Bayes Factor stopping rule: the sample size is determined by the desired evidence level (BF > 10 or < 1/10), not a pre-set $\alpha$. The `bayesDP` and `RBesT` R packages implement Bayesian adaptive designs for clinical trials. All of these are absent, leaving readers who prefer Bayesian inference with no framework for study planning beyond the classical formula in the current note.

**Adjacent notes:** [[Power Analysis and Sample Size]], [[Fitting and Validating Computation]], [[Hierarchical Models]], [[Forking Paths and Bayesian Approaches]], [[Simulation-Based Calibration - Overview]], [[Type S and Type M Errors]], [[Multiple Comparisons - Bayesian Perspective]]

**Suggested sources / search terms:**
- Gelman & Carlin (2014) — "Beyond power calculations: Assessing Type S and Type M errors" (*Perspectives on Psychological Science*)
- Schönbrodt & Wagenmakers (2018) — "Bayes factor design analysis: Planning for compelling evidence" (*Psychonomic Bulletin & Review*)
- Kruschke & Liddell (2018) — "The Bayesian New Statistics: Hypothesis testing, estimation, meta-analysis, and power analysis from a Bayesian perspective" (*Psychonomic Bulletin & Review*)
- Spiegelhalter, Freedman & Parmar (1994) — "Bayesian approaches to randomized trials" (*JRSS-A*) — assurance (Bayesian power)
- Search: "Bayesian sample size determination", "design analysis Type S Type M error", "Bayes factor design analysis BFDA", "prior predictive sample size", "assurance Bayesian power clinical trial"

---

### 55. Fuzzy Regression Discontinuity and Regression Kink Design
**Status:** 🌱 new

**Why it's a gap:**
[[Regression Discontinuity Designs]] covers the sharp RD design: at the cutoff $c$, treatment status jumps discontinuously from 0 to 1, and the treatment effect is the ratio of the discontinuity in outcomes to the discontinuity in treatment (which is 1 in the sharp case, so the LATE = ITT). But two important extensions are entirely absent. **Fuzzy RD** (Hahn, Todd & van der Klaauw 2001): treatment probability (not status) jumps at the cutoff, so some units near $c$ do not comply. The fuzzy RD estimator is the Wald estimator at the cutoff: $\tau_{\text{LATE}} = \lim_{x \to c^+} E[Y|X=x] - \lim_{x \to c^-} E[Y|X=x]$ divided by $\lim_{x \to c^+} E[T|X=x] - \lim_{x \to c^-} E[T|X=x]$, interpreted as a LATE for compliers at the cutoff — directly connecting to [[Instrumental Variables and Principal Stratification]]. **Regression Kink Design** (Card, Lee, Pei & Weber 2015): instead of a jump in treatment *level*, there is a kink (slope change) in treatment *intensity* at $c$. The RKD estimator is the ratio of the kink in the outcome to the kink in treatment. The `rdrobust` package (gap #32) handles both. These designs are widely used in public economics (unemployment insurance kinks, means-tested programme cutoffs) and sit at the intersection of [[Regression Discontinuity Designs]] and [[Instrumental Variables]].

**Adjacent notes:** [[Regression Discontinuity Designs]], [[Instrumental Variables]], [[Instrumental Variables and Principal Stratification]], [[Local Average Treatment Effects]], [[Matching Algorithms and Caliper]] (common support trimming at RD cutoff), gap #32 (RD Bandwidth Selection)

**Suggested sources / search terms:**
- Hahn, Todd & van der Klaauw (2001) — "Identification and estimation of treatment effects with a regression-discontinuity design" (*Econometrica*) — fuzzy RD
- Card, Lee, Pei & Weber (2015) — "Inference on causal effects in a generalized regression kink design" (*Econometrica*) — RKD
- Imbens & Lemieux (2008) — "Regression discontinuity designs: A guide to practice" (*Journal of Econometrics*) — covers both sharp and fuzzy RD
- Cattaneo, Idrobo & Titiunus (2020) — *A Practical Introduction to Regression Discontinuity Designs*, Vols 1–2 — the practitioner's handbook
- Search: "fuzzy regression discontinuity design", "regression kink design Card Lee", "Wald estimator RD compliers LATE", "rdrobust fuzzy RD", "RKD kink in benefit schedule"

---

### 56. INLA and Latent Gaussian Models
**Status:** 🌱 new

**Why it's a gap:**
[[Fitting and Validating Computation]] explicitly lists **INLA** alongside variational inference and Laplace approximation as a fast approximate method: "Early in the workflow, approximate methods (variational inference, Laplace approximation, INLA, penalized ML) can help explore model space quickly." Yet INLA is never explained in the vault. INLA (Integrated Nested Laplace Approximation, Rue, Martino & Chopin 2009) is a deterministic Bayesian inference engine for the class of **latent Gaussian models** (LGMs): models where the latent field has a sparse Gaussian structure (GMRF), making the Laplace approximation to the posterior of hyperparameters highly accurate while the posterior of the latent field is well-approximated by a Gaussian. This class includes spatial models (the vault's [[Spatial Models - BYM]] is a canonical INLA use case), spatiotemporal models, ARIMA-type models, and generalised additive models. INLA is dramatically faster than MCMC for these models (seconds vs hours) but requires the LGM structure; it is unavailable for general models like factor copulas or ABMs. [[Approximation Methods]] (in `Bayesian Statistics/Computation/`) covers variational inference and Laplace approximation, but INLA's specific machinery — the GMRF prior, the nested Laplace approximation to the hyperparameter posterior, and the R-INLA / INLA R package — is entirely absent. Without this note, readers of [[Spatial Models - BYM]] cannot understand what `INLA()` calls are doing, or when to prefer INLA over Stan/PyMC.

**Adjacent notes:** [[Fitting and Validating Computation]], [[Spatial Models - BYM]], [[Approximation Methods]], [[Efficient MCMC]], [[Hierarchical Models]], [[Hilbert Space Gaussian Processes]], [[Local Linear Trend and Seasonality]], [[MCMC Basics]]

**Suggested sources / search terms:**
- Rue, Martino & Chopin (2009) — "Approximate Bayesian inference for latent Gaussian models by using integrated nested Laplace approximations" (*JRSS-B*) — the original INLA paper
- Lindgren, Rue & Lindström (2011) — "An explicit link between Gaussian fields and Gaussian Markov random fields" (*JRSS-B*) — SPDE approach enabling INLA for spatial fields
- Krainski et al. (2018) — *Advanced Spatial Modeling with Stochastic Partial Differential Equations Using R and INLA*
- Search: "INLA R package latent Gaussian model", "Rue Martino Chopin INLA", "GMRF INLA spatial", "approximate Bayesian inference INLA vs Stan", "R-INLA tutorial"

---

### 57. Heckman Selection Model and the Control Function Approach
**Status:** 🌱 new

**Why it's a gap:**
[[The Selection Problem]] establishes the fundamental challenge: $E[Y_0|D=1] \neq E[Y_0|D=0]$ when treated and control units are systematically different. The solutions covered in the vault — randomisation ([[The Experimental Ideal]]), instrumental variables ([[Instrumental Variables]]), matching ([[Propensity Score Matching - Overview]]), and Bayesian IPW ([[Bayesian Inverse Probability Weighting]]) — all address selection on observables or require an instrument. But a distinct class of methods addresses **selection on unobservables via a structural model of selection**: the Heckman (1979) two-step estimator (selectivity correction) and the more general **control function approach** (Heckman & Robb 1985; Wooldridge 2015). The Heckman model specifies a probit selection equation and uses the inverse Mills ratio as a generated regressor to control for selection into the treated sample — effectively modelling the selection error directly. [[Response Models for Marketing Management]] and [[Activity Bias in Advertising]] highlight why self-selection into treatment (active/passive users, endogenous advertising spend) invalidates simple conditioning; the vault documents the problem but not this structural remedy. The control function approach (projecting the endogenous regressor onto its instrument(s) to form a residual control) also connects [[Instrumental Variables]] to the treatment of endogenous regressors in nonlinear models where 2SLS is inconsistent. This gap bridges [[The Selection Problem]], [[Instrumental Variables]], and [[Propensity Score Matching - Overview]] but is currently absent.

**Adjacent notes:** [[The Selection Problem]], [[Instrumental Variables]], [[Activity Bias in Advertising]], [[Propensity Score Matching - Overview]], [[Conditional Independence Assumption]], [[Frequentist Causal Estimation]], [[Response Models for Marketing Management]], [[Regression and the CEF]], [[Observational vs Experimental Methods in Advertising]]

**Suggested sources / search terms:**
- Heckman (1979) — "Sample selection bias as a specification error" (*Econometrica*) — the two-step estimator
- Heckman & Robb (1985) — "Alternative methods for evaluating the impact of interventions" (Ch. in *Longitudinal Analysis of Labor Market Data*)
- Wooldridge (2015) — "Control function methods in applied econometrics" (*Journal of Human Resources*)
- Vella (1998) — "Estimating models with sample selection bias" (*Journal of Human Resources*) — review
- Search: "Heckman selection model two-step", "inverse Mills ratio selectivity bias", "control function approach endogeneity", "sample selection bias Heckman", "sampleSelection R package"

---

## AI-Era and Applied Gaps

> [!note] Added 2026-09-18
> The first 57 gaps were all found by following links *out of* existing notes, so they stay inside classical statistics and econometrics. A top-down audit on 2026-09-18 showed the vault had **no machine-learning / AI coverage at all** and lacked several applied-statistics use cases central to marketing measurement. Eleven clusters were ingested that day (see Log); the gaps below are what that run surfaced but did not cover.

### 58. Reinforcement Learning and Off-Policy Evaluation
**Status:** 🌱 new

**Why it's a gap:**
The vault has bandits ([[Multi-Armed Bandits and Thompson Sampling - Overview]], [[Contextual and Linear Bandits]]), dynamic treatment regimes ([[Q-learning]], [[Optimal Regime via Dynamic Programming]]) and now [[RLHF and Instruction Tuning]] — three places that use RL machinery with no note on RL itself (MDPs, policy gradients, PPO) or on off-policy evaluation (IPS, doubly-robust OPE), which is the bridge from logged marketing data to policy value and is structurally identical to [[DML Estimators for ATE and the Interactive Model]].

**Adjacent notes:** [[Contextual and Linear Bandits]], [[Q-learning]], [[RLHF and Instruction Tuning]], [[DML Estimators for ATE and the Interactive Model]], [[Decision Analysis]]

**Suggested sources / search terms:**
- Dudík, Langford & Li (2011) — "Doubly Robust Policy Evaluation and Learning" (arXiv 1103.4601)
- Levine, Kumar, Tucker & Fu (2020) — "Offline Reinforcement Learning: Tutorial, Review, and Perspectives" (arXiv 2005.01643)
- Schulman et al. (2017) — "Proximal Policy Optimization Algorithms" (arXiv 1707.06347)
- Athey & Wager (2021) — "Policy Learning with Observational Data" (arXiv 1702.02896)

---

### 59. Uplift Modeling and Policy Learning from CATEs
**Status:** 🌱 new

**Why it's a gap:**
[[Metalearners for CATE]], [[Honest Trees and Causal Forests]] and [[R-Learner and Orthogonal CATE Estimation]] estimate heterogeneous effects, but nothing covers how marketers *use and evaluate* them: uplift/Qini curves, AUUC, targeting policies under budget constraints, and policy-value inference.

**Adjacent notes:** [[Metalearners for CATE]], [[R-Learner and Orthogonal CATE Estimation]], [[Honest Trees and Causal Forests]], [[ROAS, mROAS, and Optimal Media Mix]], [[Customer Lifetime Value - Overview]]

**Suggested sources / search terms:**
- Gutierrez & Gérardy (2017) — "Causal Inference and Uplift Modelling: A Review of the Literature" (PMLR 67)
- Athey & Wager (2021) — "Policy Learning with Observational Data"
- Yadlowsky et al. (2021) — "Evaluating Treatment Prioritization Rules via Rank-Weighted Average Treatment Effects" (arXiv 2111.07966)
- Kennedy (2020) — "Towards optimal doubly robust estimation of heterogeneous causal effects" (DR-learner, arXiv 2004.14497) — requested by [[Q - The Common Structure of Doubly-Robust Estimators]]

---

### 60. Multi-Touch Attribution and Shapley-Value Methods
**Status:** 🌱 new

**Why it's a gap:**
The vault covers aggregate attribution (MMM) and experiments (geo, A/B) but not user-path attribution: last-touch vs data-driven attribution, Shapley values, Markov-chain removal effects, and why these are descriptive rather than causal ([[Activity Bias in Advertising]]). The same Shapley machinery underlies ML interpretability (gap #61).

**Adjacent notes:** [[Activity Bias in Advertising]], [[Observational vs Experimental Methods in Advertising]], [[Bayesian Media Mix Modeling - Overview]], [[Delayed Feedback Model for Conversion Prediction]]

**Suggested sources / search terms:**
- Dalessandro, Perlich, Stitelman & Provost (2012) — "Causally motivated attribution for online advertising"
- Shao & Li (2011) — "Data-driven multi-touch attribution models" (KDD)
- Singal et al. (2019) — "Shapley Meets Uniform: An Axiomatic Framework for Attribution in Online Advertising" (arXiv 1902.05927)

---

### 61. ML Interpretability (SHAP, Partial Dependence, Feature Attribution)
**Status:** 🌿 partially covered (2026-10-13). The critiques and causal reading are now in [[Explanations, Causality and Proxies/_Index|Explanations, Causality and Proxies]] (Kumar et al. 2020, Janzing et al. 2020, Dillon et al.) and [[Feature Importance and Stability/_Index|Feature Importance and Stability]] (Strobl, Hooker, Fisher, Meinshausen). Lundberg & Lee (2017) itself and Molnar's book are still not ingested.

**Why it's a gap:**
With ML models now in the vault (forests, DeepAR, transformers), there is no note on explaining them, nor on the key caveat that feature attributions are not causal effects ([[Table 2 Fallacy]], [[Logic of Regression Adjustment]]).

**Adjacent notes:** [[Table 2 Fallacy]], [[Logic of Regression Adjustment]], [[Generalized Random Forests - Local Moment Equations]], [[Variance-Based Sensitivity and Sobol Indices]]

**Suggested sources / search terms:**
- Lundberg & Lee (2017) — "A Unified Approach to Interpreting Model Predictions" (arXiv 1705.07874)
- Molnar — *Interpretable Machine Learning* (open book)
- Owen & Prieur (2017) — "On Shapley value for measuring importance of dependent inputs" (links SHAP to Sobol indices)

---

### 62. Bayesian Deep Learning and Neural-Network Uncertainty
**Status:** 🌱 new

**Why it's a gap:**
[[Reparameterization Trick and Variational Autoencoders]] and [[Conformal Prediction - Overview]] give two routes to uncertainty for neural models; the Bayesian route (BNN priors, MC-dropout, deep ensembles, Laplace approximations, the cold-posterior effect) is missing, as is LLM calibration.

**Adjacent notes:** [[Variational Inference - Overview]], [[Gaussian Process Regression]], [[Conformal Prediction - Overview]], [[Approximation Methods]]

**Suggested sources / search terms:**
- Wilson & Izmailov (2020) — "Bayesian Deep Learning and a Probabilistic Perspective of Generalization" (arXiv 2002.08791)
- Lakshminarayanan, Pritzel & Blundell (2017) — "Simple and Scalable Predictive Uncertainty Estimation using Deep Ensembles" (arXiv 1612.01474)
- Daxberger et al. (2021) — "Laplace Redux" (arXiv 2106.14806)

---

### 63. Prior-Fitted Networks and Transformers for Tabular / Time-Series Data
**Status:** 🌱 new

**Why it's a gap:**
[[In-Context Learning and Few-Shot Prompting]] reads ICL as amortized Bayesian inference and [[Time-Series Foundation Models (Chronos)]] covers one zero-shot forecaster, but TabPFN-style prior-fitted networks — transformers trained on draws from a prior to output posterior predictives — are the most direct AI-meets-Bayes idea and are not covered; nor are covariate-aware neural forecasters (TFT, N-BEATS, PatchTST, TimesFM, Moirai) that an MMM practitioner would actually need.

**Adjacent notes:** [[In-Context Learning and Few-Shot Prompting]], [[Time-Series Foundation Models (Chronos)]], [[Neural Posterior Estimation (NPE)]], [[DeepAR and Global Autoregressive Neural Forecasters]]

**Suggested sources / search terms:**
- Müller et al. (2022) — "Transformers Can Do Bayesian Inference" (arXiv 2112.10510)
- Xie et al. (2022) — "An Explanation of In-context Learning as Implicit Bayesian Inference" (arXiv 2111.02080) — requested by [[Q - In-Context Learning as Amortized Bayesian Inference]]
- Hollmann et al. (2023) — "TabPFN" (arXiv 2207.01848)
- Lim et al. (2021) — "Temporal Fusion Transformers" (arXiv 1912.09363)

---

### 64. Conformal Prediction Beyond Exchangeability (Time Series, Jackknife+, Risk Control)
**Status:** 🌱 new

**Why it's a gap:**
[[Split Conformal Prediction and the Coverage Guarantee]] needs exchangeability, which every forecasting and MMM application violates. Adaptive conformal inference, jackknife+/CV+ and conformal risk control are the missing pieces for using conformal intervals on [[Forecast Evaluation and Backtesting]]-style problems.

**Adjacent notes:** [[Conformal Prediction Under Covariate Shift]], [[Marginal vs Conditional Coverage]], [[Forecast Evaluation and Backtesting]], [[Counterfactual Impact Estimation]]

**Suggested sources / search terms:**
- Gibbs & Candès (2021) — "Adaptive Conformal Inference Under Distribution Shift" (arXiv 2106.00170)
- Barber, Candès, Ramdas & Tibshirani (2021) — "Predictive inference with the jackknife+" (arXiv 1905.02928); (2022) "Conformal prediction beyond exchangeability" (arXiv 2202.13415)
- Angelopoulos et al. (2022) — "Conformal Risk Control" (arXiv 2208.02814)

---

### 65. Post-Training and Test-Time Reasoning for LLMs (DPO, Self-Consistency, LLM-as-Judge)
**Status:** 🌱 new

**Why it's a gap:**
[[RLHF and Instruction Tuning]] and [[Chain-of-Thought Prompting]] stop at 2022. Direct preference optimisation, reward over-optimisation scaling, self-consistency / tree-of-thoughts, reasoning-model training, LLM-as-judge validity, and embedding / dense-retrieval models (BERT, DPR) behind [[Retrieval-Augmented Generation (RAG)]] are not covered.

**Adjacent notes:** [[RLHF and Instruction Tuning]], [[Reward Modeling from Human Preferences]], [[Chain-of-Thought Prompting]], [[Evaluating LLM Systems - Benchmarks, Hallucination and Human Preference]], [[Retrieval-Augmented Generation (RAG)]]

**Suggested sources / search terms:**
- Rafailov et al. (2023) — "Direct Preference Optimization" (arXiv 2305.18290)
- Wang et al. (2022) — "Self-Consistency Improves Chain of Thought Reasoning" (arXiv 2203.11171)
- Gao, Schulman & Hilton (2022) — "Scaling Laws for Reward Model Overoptimization" (arXiv 2210.10760)
- Zheng et al. (2023) — "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena" (arXiv 2306.05685)
- Devlin et al. (2018) — BERT (arXiv 1810.04805); Karpukhin et al. (2020) — DPR (arXiv 2004.04906)

---

### 66. LLMs for Market Research: Synthetic Conjoint, Prediction-Powered Inference, MRP
**Status:** 🌱 new

**Why it's a gap:**
[[Silicon Samples and Algorithmic Fidelity]] and [[Validity, Bias and Calibration of LLM-Simulated Populations]] establish the idea and the threats; the practical toolkit is missing — LLM-based conjoint / willingness-to-pay studies, prediction-powered inference for combining a small human sample with a large synthetic one, and a dedicated MRP note beyond [[Poststratification]]. Classical conjoint / hierarchical-Bayes choice models are also absent (see gap #16).

**Adjacent notes:** [[Silicon Samples and Algorithmic Fidelity]], [[Persona Mixture Calibration of LLM Agents]], [[Poststratification]], [[Discrete Choice Models]], [[Random Coefficients Logit Model]]

**Suggested sources / search terms:**
- Brand, Israeli & Ngwe (2023) — "Using LLMs for Market Research" (HBS working paper)
- Angelopoulos et al. (2023) — "Prediction-Powered Inference" (arXiv 2301.09633)
- Gui & Toubia (2023) — "The Challenge of Using LLMs to Simulate Human Behavior: A Causal Inference Perspective" (arXiv 2312.15524)

---

### 67. Advanced Online Experimentation: Long-Term Effects, e-Values, Network Interference
**Status:** 🌿 partially covered (2026-12-04). Long-term effects via surrogates are now in [[Research/Research Methodology/Experimental Design/Surrogates and Long-Term Effects/_Index|Surrogates and Long-Term Effects]] (Athey, Chetty, Imbens & Kang; Zhang et al. 2023 Netflix; Hung & Chen 2026), and interference-aware designs in [[Jia Kallus Yu 2023 - Clustered Switchback Designs - Overview]], [[Yang et al 2024 - Spatially Randomized Designs - Overview]] and [[Yu Ma Liu 2025 - Minimax Design with Spillover and Carryover - Overview]]. E-values, alpha-spending, adaptive-allocation inference and novelty decay are still missing.

**Why it's a gap:**
[[Online Experimentation - Overview]] covers the core stack. Still missing: surrogate indices and novelty decay for long-term effects, group-sequential alpha-spending and e-values / game-theoretic testing (the theory behind [[Confidence Sequences]]), inference after adaptive bandit allocation, exposure-mapping estimators for network interference, and the delta method for ratio metrics.

**Adjacent notes:** [[Confidence Sequences]], [[Always-Valid p-values and the mSPRT]], [[Interference and Marketplace Experiments]], [[Approximate Thompson Sampling and Practical Extensions]], [[Carryover Effects and Distributed Lags]]

**Suggested sources / search terms:**
- Athey, Chetty, Imbens & Kang (2019) — "The Surrogate Index" (NBER 26463)
- Ramdas, Grünwald, Vovk & Shafer (2023) — "Game-Theoretic Statistics and Safe Anytime-Valid Inference" (arXiv 2210.01948)
- Hadad et al. (2021) — "Confidence intervals for policy evaluation in adaptive experiments" (arXiv 1911.02768)
- Aronow & Samii (2017) — "Estimating average causal effects under general interference"

---

### 68. Modern Panel Causal Methods: Augmented SC, Matrix Completion, Imputation DiD
**Status:** 🌿 partially covered (2026-12-04). Modern DiD practice, staggered adoption and TWFE pitfalls are in [[Baker et al 2025 - DiD Designs Practitioners Guide - Overview]], a doubly robust DiD and synthetic control hybrid in [[Sun Xie Zhang 2025 - DiD Meets Synthetic Control - Overview]], and conformal inference for few treated units in [[Chernozhukov Wuthrich Zhu 2017 - Conformal Inference for Synthetic Controls - Overview]]. Augmented SC, matrix completion and imputation estimators are still missing.

**Why it's a gap:**
[[SDID vs DiD vs Synthetic Control]] places three estimators in one family; the neighbours are missing — augmented synthetic control, matrix-completion estimators, Sun–Abraham / Borusyak–Jaravel–Spiess imputation estimators, Goodman-Bacon decomposition, and Conley–Taber inference with few treated units (the usual geo-test situation).

**Adjacent notes:** [[SDID vs DiD vs Synthetic Control]], [[Synthetic Control Extensions]], [[Generalized Synthetic Control Method]], [[Group-Time Average Treatment Effects]], [[Event Study Designs and Dynamic Treatment Effects]]

**Suggested sources / search terms:**
- Ben-Michael, Feller & Rothstein (2021) — "The Augmented Synthetic Control Method" (arXiv 1811.04170)
- Athey et al. (2021) — "Matrix Completion Methods for Causal Panel Data Models" (arXiv 1710.10251)
- Borusyak, Jaravel & Spiess (2024) — "Revisiting Event Study Designs" (arXiv 2108.12419)
- Goodman-Bacon (2021) — "Difference-in-differences with variation in treatment timing"

---

### 69. Customer-Base Valuation and Extended Buy-Till-You-Die Models
**Status:** 🌱 new

**Why it's a gap:**
[[Customer Lifetime Value - Overview]] covers the core Fader–Hardie models. Missing: BG/BB for discrete-time settings, duration-dependence models (beta-discrete-Weibull), individual-level hierarchical-Bayes Pareto-NBD with time-varying covariates (Abe 2009), and customer-equity / firm-valuation applications. Dream gaps #16 (latent class segmentation) and #22 (Bass diffusion) remain the adjacent open marketing-science gaps.

**Adjacent notes:** [[Pareto-NBD Model]], [[BG-NBD Model]], [[Bayesian and Hierarchical Extensions of CLV Models]], [[Shifted-Beta-Geometric Model for Contractual Retention]]

**Suggested sources / search terms:**
- Fader, Hardie & Shang (2010) — "Customer-Base Analysis in a Discrete-Time Noncontractual Setting" (BG/BB)
- Abe (2009) — "Counting Your Customers One by One: A Hierarchical Bayes Extension to the Pareto/NBD Model"
- McCarthy & Fader (2018) — "Customer-Based Corporate Valuation for Publicly Traded Noncontractual Firms"

---

### 70. Frontier Neural SBI and VI: Misspecification, Expectation Propagation, Pathfinder
**Status:** 🌱 new

**Why it's a gap:**
[[Neural Simulation-Based Inference - Overview]] and [[Variational Inference - Overview]] leave open: robustness of neural SBI to simulator misspecification (the normal case for ABMs), SNPE-C/APT and contrastive NRE as primary sources, differentiable / gray-box ABMs, expectation propagation and Rényi-divergence VI, linear-response covariance corrections, importance-weighted autoencoders, and a primary-source note for Pathfinder.

**Adjacent notes:** [[Neural SBI for Agent-Based and Economic Models]], [[Benchmarking and Diagnosing SBI (SBC, Coverage, C2ST)]], [[Diagnosing Variational Inference (PSIS k-hat and VSBC)]], [[Variational Inference and Pathfinder]], [[ABM Validation Challenges]]

**Suggested sources / search terms:**
- Cannon et al. (2022) — "Investigating the Impact of Model Misspecification in Neural Simulation-based Inference" (arXiv 2209.01845)
- Greenberg, Nonnenmacher & Macke (2019) — "Automatic Posterior Transformation" (arXiv 1905.07488)
- Zhang, Carpenter, Gelman & Vehtari (2022) — "Pathfinder" (arXiv 2108.03782)
- Minka (2001) — "Expectation Propagation for approximate Bayesian inference"; Burda et al. (2015) — IWAE (arXiv 1509.00519)
- Poole et al. (2019) — "On Variational Bounds of Mutual Information" (arXiv 1905.06922; MINE / NWJ / InfoNCE critics and the log-K ceiling) — requested by [[Q - Variational Bounds Compared from the ELBO to EIG Estimators]]

---

### 71. MMM Calibration with Experiments (Practice and Theory)
**Status:** 🌿 partially covered (2026-12-04). [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]] selects MMMs against experimental RoAS benchmarks and [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]] estimates channel response parameters from geo-tests. Experiment-as-prior practice, power and commensurate priors, and lift-unit conversion are still missing.

**Why it's a gap:**
[[Q - Using Experiment Results as Priors in a Bayesian MMM]] had to mark most of its answer as synthesis: the vault has no source on how lift tests are actually used to calibrate MMMs — experiment-as-likelihood vs prior, power / commensurate priors for discounting, converting user-level lift into MMM units, time-varying coefficients, or hierarchical pooling of many lift tests.

**Adjacent notes:** [[Bayesian Estimation and Priors for MMM]], [[Conversion Lift Studies on Ad Platforms]], [[User-Level vs Geo-Level Experiments - When to Use Which]], [[Geo-Experiment Methodology - Overview]], [[Plausible GMM - Overview]]

**Suggested sources / search terms:**
- Google Meridian / Meta Robyn calibration documentation; Zhang et al. (2023) "Media Mix Model Calibration with Bayesian Priors" (Google)
- Ibrahim & Chen (2000) power priors; Hobbs et al. (2011) commensurate priors
- Johnson, Lewis & Nubbemeyer — 432-experiment Google Display Network meta-analysis; Gordon et al. (2022) proxy-metric models trained on RCTs

---

### 72. Likelihood Principle, Stopping Rules and Value of Information
**Status:** 🌱 new

**Why it's a gap:**
[[Q - Does Peeking Matter for a Bayesian]] found no note on the likelihood principle or stopping-rule ignorability ([[Data Collection Models]] omits sequential designs), and nothing on Bayesian optimal stopping or expected value of sample information — the decision-theoretic answer to "when do I stop the test?" and to robust budget allocation under response-curve uncertainty ([[Q - Budget Allocation Under Power Laws from Chinchilla to Media Mix]]).

**Adjacent notes:** [[The Peeking Problem and Optional Stopping]], [[Always-Valid p-values and the mSPRT]], [[Decision Analysis]], [[From Inference to Decision]], [[Expected Information Gain]]

**Suggested sources / search terms:**
- Berger & Wolpert (1988) *The Likelihood Principle*
- Rouder (2014) "Optional stopping: No problem for Bayesians"; de Heide & Grünwald (2021) "Why optional stopping can be a problem for Bayesians" (arXiv 1708.08278)
- Raiffa & Schlaifer — EVSI / preposterior analysis; Chick & Frazier on sequential sampling with economics of selection

---

### 73. Exchangeability, Dependent-Data Resampling and Randomization Inference under Interference
**Status:** 🌱 new

**Why it's a gap:**
[[Q - Exchangeability and What Replaces It When It Fails]] and [[Q - Partial Pooling Across Statistics and ML and When It Hurts]] both found that exchangeability itself (de Finetti, partial / conditional exchangeability) is never written down, and that the vault lacks block bootstrap / HAC material, restricted randomization tests for paired geo designs, and randomization inference under interference.

**Adjacent notes:** [[Randomization Inference - Overview]], [[Hierarchical Models]], [[Standard Errors and Clustering]], [[Switchback Experiment Design and Analysis]], [[SDID Inference - Bootstrap, Jackknife and Placebo]]

**Suggested sources / search terms:**
- Bernardo (1996) "The concept of exchangeability and its applications"
- Politis & Romano (1994) stationary bootstrap; Newey & West (1987) HAC
- Athey, Eckles & Imbens (2018) "Exact p-values for network interference" (arXiv 1506.02084); Basse, Feller & Toulis (2019)

---

### 74. Selective Inference, the Reusable Holdout and Multiverse Analysis
**Status:** 🌱 new

**Why it's a gap:**
[[Q - Sample Splitting and Pre-registration as Cures for Forking Paths]] separates three cures but the vault has no note on post-selection (selective) inference, the reusable holdout / adaptive data analysis, the power cost of sample splitting, or multiverse / specification-curve analysis.

**Adjacent notes:** [[Garden of Forking Paths]], [[Cross-Fitting and Sample Splitting]], [[Pre-Trend Testing and Its Pitfalls]], [[Comparing Models Visually]], [[Multiple Testing Corrections]]

**Suggested sources / search terms:**
- Taylor & Tibshirani (2015) "Statistical learning and selective inference" (PNAS)
- Dwork et al. (2015) "The reusable holdout" (Science)
- Steegen et al. (2016) multiverse analysis; Simonsohn, Simmons & Nelson (2020) specification curve

---

### 75. Good and Bad Controls, Design-Based Regression Adjustment and OVB-Based Sensitivity
**Status:** 🌱 new

**Why it's a gap:**
[[Q - Covariate Adjustment for Precision vs Identification]] and [[Q - A Unified View of Sensitivity to Assumption Violations]] found no catalogue of good vs bad controls, nothing on Lin / Freedman design-based regression adjustment, no Cinelli–Hazlett or Oster sensitivity tools, and that the CausalImpact notes never state that control series must be unaffected by the intervention.

**Adjacent notes:** [[Logic of Regression Adjustment]], [[CUPED and Regression-Adjusted Variance Reduction]], [[Omitted Variables Bias]], [[Counterfactual Impact Estimation]], [[Sensitivity Analysis in Observational Studies]]

**Suggested sources / search terms:**
- Cinelli, Forney & Pearl (2022) "A Crash Course in Good and Bad Controls"
- Lin (2013) "Agnostic notes on regression adjustments to experimental data" (arXiv 1208.2301)
- Cinelli & Hazlett (2020) "Making sense of sensitivity"; Oster (2019)

---

### 76. State-Space Marketing Models, Nonlinear Filtering and Calibration Methods
**Status:** 🌱 new

**Why it's a gap:**
[[Q - The Kalman Filter Across BSTS State-Space Models and ODE Solvers]] found no state-space model with a control input (a state-space MMM with adstock as state), no particle / nonlinear filtering outside the ODE notes, and no derivation of the Durbin–Koopman simulation smoother; [[Q - Four Meanings of Calibration]] found no recalibration methods (isotonic, temperature scaling), no Kennedy–O'Hagan calibration and no emulator-based history matching.

**Adjacent notes:** [[Linear-Gaussian State-Space Models]], [[Bayesian Structural Time-Series Model]], [[Carryover (Adstock) Functional Forms]], [[History Matching for ABMs]], [[Proper Scoring Rules (CRPS, Log Score, Pinball Loss)]]

**Suggested sources / search terms:**
- Durbin & Koopman (2012) *Time Series Analysis by State Space Methods*; Särkkä (2013) *Bayesian Filtering and Smoothing*
- Naik, Mantrala & Sawyer (1998) / Naik & Raman — Kalman-filter advertising models
- Kennedy & O'Hagan (2001) "Bayesian calibration of computer models"; Guo et al. (2017) "On Calibration of Modern Neural Networks" (arXiv 1706.04599)

---

### 77. CLV-Based Media Optimization: Surrogates and Marginal Customer Quality
**Status:** 🌿 partially covered (2026-12-04). The surrogate index is now in [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]]. Marginal customer quality and CLV models with marketing covariates are still missing.

**Why it's a gap:**
[[Q - Optimizing Media Spend on CLV with Delayed Feedback]] found no surrogate-index note, no model of marginal customer quality (are ad-acquired customers worth less?), no CLV model with time-varying marketing covariates, and no empirical evidence in the vault either way. Overlaps gap #69 (extended BTYD models) and #67 (surrogate indices).

**Adjacent notes:** [[Customer Lifetime Value - Overview]], [[ROAS, mROAS, and Optimal Media Mix]], [[Delayed Feedback Model for Conversion Prediction]], [[Bayesian and Hierarchical Extensions of CLV Models]]

**Suggested sources / search terms:**
- Athey, Chetty, Imbens & Kang (2019) "The Surrogate Index"
- Schweidel & Knox (2013) "Incorporating direct marketing activity into latent attrition models"
- Lewis (2006) "Customer acquisition promotions and customer asset value" (JMR)

---

### 78. Advanced User-Level Ad Experimentation
**Status:** 🌱 new

**Why it's a gap:**
Follow-ons from the [[User-Level Ad Experiments - Overview]] cluster: bid-level randomization and incrementality bidding, the "People and Cookies" correction, proxy-metric models that predict lift, and two sources that could not be downloaded (Johnson 2023 "Inferno"; Barajas & Bhamidipati 2021).

**Adjacent notes:** [[Predicted Ghost Ads and Ghost Bids Mechanics]], [[Identity Fragmentation and the Privacy-Era Limits of User-Level Tests]], [[Conversion Lift Studies on Ad Platforms]]

**Suggested sources / search terms:**
- Lewis & Wong (2018) "Incrementality Bidding & Attribution"; Waisman, Nair & Carrion (2019) (arXiv 1908.08600)
- Coey & Bailey (2016) "People and Cookies: Imperfect Treatment Assignment in Online Experiments" (WWW)
- Johnson (2023) "Inferno: A Guide to Field Experiments in Online Display Advertising" (JEMS)

---

### 79. Supplements, Appendices and Published Discussions of Ingested Validation Sources
**Status:** 🌱 new

**Why it's a gap:**
The 2026-10-13 full-capture run found material that lives outside the PDFs it ingested:
- Riley et al. (2020): supplements S1-S6, which hold the continuous-outcome derivations behind the 206 and 68 figures.
- Lewis & Rao (2015): Online Appendix, with the formal Super Bowl impossibility theorem and the targeting derivation.
- Blake et al. (2015): Econometrica online supplement (Tables A.II-A.V).
- Meinshausen & Bühlmann (2010): the JRSS-B read-paper discussion and the authors' reply (pp. 448-473).
- Strobl et al. (2007): Additional file 1 (R code).

The notes flag several results as unverifiable without these.

**Adjacent notes:** [[Riley 2020 - Shrinkage and Optimism Criteria for Overfitting]], [[Lewis Rao 2015 - Robustness, Scale, Targeting and Measurement Technology]], [[Blake 2015 - Non-Brand DMA Geo Experiment and DiD Estimates]], [[Stability Selection - Discussion, Limitations and Practice]]

**Suggested sources / search terms:**
- Riley et al. (2019), "Minimum sample size for developing a multivariable prediction model", Parts I (continuous) and II (binary and time-to-event), *Statistics in Medicine* 38
- Lewis & Rao (2015) QJE Online Appendix; Blake, Nosko & Tadelis (2015) *Econometrica* supplementary material
- Discussion of Meinshausen & Bühlmann (2010), *JRSS-B* 72(4): 448-473

---

### 80. Primary Sources on Spurious Regression and Cointegration
**Status:** 🌱 new

**Why it's a gap:**
[[Granger 2003 - Spurious Regression from Yule to Granger-Newbold]] describes Yule's card experiment, the Granger-Newbold rejection tables, Phillips' asymptotics and the Engle-Granger two-step method from the literature only. Exact tables and theorems cannot be checked without the originals.

**Adjacent notes:** [[Granger 2003 - Cointegration and the Error-Correction Representation]], [[Multivariate Persistence and Cointegration]], [[Single Marketing Time Series]]

**Suggested sources / search terms:**
- Yule (1926), "Why do we sometimes get nonsense-correlations between time-series?", *JRSS* 89(1)
- Granger & Newbold (1974), "Spurious regressions in econometrics", *Journal of Econometrics* 2
- Phillips (1986), "Understanding spurious regressions in econometrics", *Journal of Econometrics* 33
- Engle & Granger (1987), "Co-integration and error correction", *Econometrica* 55

---

### 81. Modern Variable-Importance Inference (Conditional, LOCO, Knockoffs)
**Status:** 🌱 new

**Why it's a gap:**
The importance cluster ends around 2021. It cites the following without ingesting them:
- conditional inference trees (Hothorn, Hornik & Zeileis 2006), whose test statistic Strobl et al. rely on;
- the updated conditional permutation scheme (Debeer & Strobl 2020, `permimp`);
- LOCO inference (Lei et al. 2018);
- Rudin's (2019) case against explaining black boxes.

Model-X knockoffs and Williamson et al.'s VIM inference, the main ways to test importance with error control, are also absent.

**Adjacent notes:** [[Conditional Permutation Importance (Strobl 2008 Algorithm)]], [[Hooker Mentch Zhou 2021 - Conditional and Relearning Importance Measures]], [[Stability Selection PFER Bound (Theorem 1) and Its Proof]], [[Model Class Reliance - Discussion, Limitations and Extensions]]

**Suggested sources / search terms:**
- Hothorn, Hornik & Zeileis (2006), "Unbiased recursive partitioning: a conditional inference framework", *JCGS* 15
- Debeer & Strobl (2020), "Conditional permutation importance revisited", *BMC Bioinformatics* 21
- Candès, Fan, Janson & Lv (2018), "Panning for gold: model-X knockoffs" (arXiv 1610.02351)
- Williamson, Gilbert, Simon & Carone (2021), "Nonparametric variable importance assessment using machine learning techniques", *Biometrics*
- Rudin (2019), "Stop explaining black box machine learning models for high stakes decisions", *Nature Machine Intelligence*

---

### 82. Critiques and Empirical Tests of "Most Findings Are False"
**Status:** 🌱 new

**Why it's a gap:**
[[Ioannidis 2005 - Remedies, Limitations and Later Critiques]] summarises the critiques of Ioannidis (2005) from general knowledge only. It does not cover the Goodman-Greenland exchange, Jager & Leek's estimate of the science-wise false discovery rate (and its discussants), or the large replication projects that measured replication rates directly.

**Adjacent notes:** [[Ioannidis 2005 - PPV of Research Findings and the 2x2 Framework]], [[The Replication Crisis and Multiple Levels of Variation]], [[Type S and Type M Errors]]

**Suggested sources / search terms:**
- Goodman & Greenland (2007), "Why most published research findings are false: problems in the analysis", *PLoS Medicine* (plus Ioannidis' reply)
- Jager & Leek (2014), "An estimate of the science-wise false discovery rate", *Biostatistics* 15 (with discussion)
- Open Science Collaboration (2015), "Estimating the reproducibility of psychological science", *Science* 349

---

### 83. Companion AI-Governance and Model-Risk Documents
**Status:** 🌱 new

**Why it's a gap:**
The governance notes rely on documents that sit beside the two ingested standards:
- the NIST AI RMF Playbook and Roadmap, which turn the outcomes into suggested actions;
- NIST SP 1270, on bias in AI;
- the OCC Comptroller's Handbook on model risk management (2021);
- the EU AI Act's conformity-assessment requirements.

None is ingested.

**Adjacent notes:** [[NIST AI RMF - MEASURE Function]], [[SR 11-7 - Validation Independence, Validation Gate and Periodic Review]], [[NIST AI RMF - Applying the Framework to Marketing Analytics Models]]

**Suggested sources / search terms:**
- NIST AI RMF Playbook (airc.nist.gov); NIST SP 1270, "Towards a Standard for Identifying and Managing Bias in Artificial Intelligence" (2022)
- OCC Comptroller's Handbook, "Model Risk Management" (2021)
- Regulation (EU) 2024/1689 (AI Act), Articles 9-15

---

### 84. Competitive Brand Bidding and Paid-Search Incrementality After Blake et al.
**Status:** 🌱 new

**Why it's a gap:**
[[Blake 2015 - Discussion, Limitations and Lessons for Marketing Measurement]] mentions later work on competitive brand bidding only from general knowledge. The post-2015 evidence on when branded search is incremental (competitor presence, ad position, and search-engine-run experiments) is not in the vault.

**Adjacent notes:** [[Blake 2015 - Brand Keyword Experiments and Paid-Organic Substitution]], [[AMSS Paid Search Module (Queries, Auction, Organic vs Paid)]], [[Conversion Lift Studies on Ad Platforms]]

**Suggested sources / search terms:**
- Simonov, Nosko & Rao (2018), "Competition and crowd-out for brand keywords in sponsored search", *Marketing Science* 37(2)
- Coviello, Gneezy & Goette (2017), "A large-scale field experiment to evaluate the effectiveness of paid search advertising" (CESifo WP)
- Golden & Horton (2021), "The effects of search advertising on competitors: an experiment before a merger", *Management Science*

---

### 85. Propensity-Score Generalizability (Cole & Stuart 2010; Stuart et al. 2011)
**Status:** 🌱 new

**Why it's a gap:**
Planned for the 2026-11-08 Causal Transportability cluster but not ingested: the only free copies are on PMC, which blocks automated downloads with a bot check. These are the original inverse-probability-of-sampling-weight and propensity-difference papers that later estimators build on.

**Adjacent notes:** [[Dahabreh 2020 - Outcome Model, Inverse Odds Weighting and Doubly Robust Estimators]], [[Degtiar 2023 - Assessing Dissimilarity Between Study and Target]]

**Suggested sources / search terms:**
- Cole & Stuart (2010), "Generalizing evidence from randomized clinical trials to target populations: the ACTG 320 trial", *Am J Epidemiol* 172(1) — download manually
- Stuart, Cole, Bradshaw & Leaf (2011), "The use of propensity scores to assess the generalizability of results from randomized trials", *JRSS-A* 174(2) — download manually

---

### 86. Publication-Bias Selection Models and the Original Egger Test
**Status:** 🌱 new

**Why it's a gap:**
The Meta-Analysis cluster covers the Egger regression through Sterne et al. (2011) and Andrews & Kasy (2019), but not Egger 1997 itself (behind a bot check) or the classical selection-model family.

**Adjacent notes:** [[Sterne 2011 - Tests for Asymmetry and the Egger Regression]], [[Andrews Kasy 2019 - Relation to Existing Approaches and Meta-Regressions]], [[Viechtbauer 2010 - Publication Bias, Trim-and-Fill and Cumulative Meta-Analysis]]

**Suggested sources / search terms:**
- Egger, Davey Smith, Schneider & Minder (1997), *BMJ* 315:629
- Duval & Tweedie (2000), trim-and-fill, *Biometrics*
- Hedges (1992) / Vevea & Hedges (1995) weight-function selection models; Copas & Shi (2000)
- Simonsohn, Nelson & Simmons (2014), "P-curve: a key to the file drawer"

---

### 87. Few-Study Heterogeneity Priors and Prediction Intervals
**Status:** 🌱 new

**Why it's a gap:**
Röver (2020) and IntHout (2014) both stress that $\tau$ is poorly estimated with few studies, the usual case when pooling a handful of geo tests; empirical heterogeneity priors and prediction-interval methods are not yet in the vault.

**Adjacent notes:** [[Roever 2020 - Priors for the Effect and Heterogeneity]], [[IntHout 2014 - Discussion, Limitations and Recommendations]]

**Suggested sources / search terms:**
- Turner et al. (2015) and Rhodes et al. (2015), empirical predictive distributions for $\tau^2$
- Riley, Higgins & Deeks (2011), "Interpretation of random effects meta-analyses", *BMJ*
- Friede, Röver, Wandel & Neuenschwander (2017), meta-analysis of few small studies

---

### 88. Transportability Algorithms and Covariate Selection for Generalization
**Status:** 🌱 new

**Why it's a gap:**
The vault has the transport theory (Pearl & Bareinboim 2014) and estimators (Dahabreh 2020) but not the complete transport algorithm, meta-transportability, or practical guidance on which covariates to measure in test markets.

**Adjacent notes:** [[Pearl 2014 - S-Admissibility and the Graphical Criterion]], [[Degtiar 2023 - Identifying Assumptions]]

**Suggested sources / search terms:**
- Bareinboim & Pearl (2012/2013), complete transportability and meta-transportability
- Hotz, Imbens & Mortimer (2005), predicting efficacy of future training programs
- Tipton (2014), generalizability index; Egami & Hartman (2021), covariate selection for external validity

---

### 89. How Much Do Experimental Effects Generalize? Cross-Program Evidence
**Status:** 🌱 new

**Why it's a gap:**
Allcott (2015) and Meager (2019) show site heterogeneity in one program; broader evidence across many programs, and distributional (quantile) pooling, would calibrate expectations for extrapolating marketing tests.

**Adjacent notes:** [[Allcott 2015 - Microdata Extrapolation and the Prediction Failure]], [[Meager 2019 - Heterogeneity, Pooling Results and Predictive Distributions]]

**Suggested sources / search terms:**
- Vivalt (2020), "How much can we generalize from impact evaluations?", *JEEA*
- Meager (2022), "Aggregating distributional treatment effects", *AER*

---

### 90. Benchmark Reliability: Replication, Variance and Contamination
**Status:** 🌱 new

**Why it's a gap:**
The Benchmark Development cluster documents construction and the Benchmark Lottery but not the empirical replication of benchmark gains, variance accounting, or test-set contamination in LLM evaluation.

**Adjacent notes:** [[Dehghani 2021 - Stateful Benchmarks and Adaptive Overfitting]], [[Liang 2022 - Related Work, Missing Pieces and Limitations]]

**Suggested sources / search terms:**
- Recht, Roelofs, Schmidt & Shankar (2019), "Do ImageNet classifiers generalize to ImageNet?"
- Bouthillier et al. (2021), "Accounting for variance in machine learning benchmarks"
- Wang et al. (2019) SuperGLUE; Srivastava et al. (2022) BIG-bench; Mitchell et al. (2019) Model Cards

---

### 91. Adaptive Data Analysis and the Reusable Holdout
**Status:** 🌱 new

**Why it's a gap:**
Differential privacy gives a formal fix for test-set reuse (adaptive overfitting), which bridges the Differential Privacy and Benchmark Development clusters and the vault's forking-paths notes.

**Adjacent notes:** [[Dehghani 2021 - Stateful Benchmarks and Adaptive Overfitting]], [[Dwork Roth 2014 - Sparse Vector Technique]], [[Garden of Forking Paths]]

**Suggested sources / search terms:**
- Dwork, Feldman, Hardt, Pitassi, Reingold & Roth (2015), "The reusable holdout", *Science* 349
- Blum & Hardt (2015), "The Ladder: a reliable leaderboard for machine learning competitions"

---

### 92. Modern DP Accounting: zCDP, Discrete Gaussian and Subsampling
**Status:** 🌱 new

**Why it's a gap:**
Abowd et al. (2022) rely on zCDP and the discrete Gaussian, and Abadi/Dong rely on subsampling amplification, without the primary papers in the vault; Dwork & Roth Ch. 4-13 were also out of scope.

**Adjacent notes:** [[Abowd 2022 - Why Differential Privacy, zCDP and Curator Models]], [[Dong Roth Su 2022 - Privacy Amplification by Subsampling]], [[Mironov 2017 - RDP Properties and Composition]]

**Suggested sources / search terms:**
- Bun & Steinke (2016), "Concentrated differential privacy: simplifications, extensions, and lower bounds"
- Canonne, Kamath & Steinke (2020), "The discrete Gaussian for differential privacy"
- Balle, Barthe & Gaboardi (2018), privacy amplification by subsampling; Kairouz, Oh & Viswanath (2015), optimal composition
- McSherry & Talwar (2007), the exponential mechanism; Dwork & Roth (2014) Ch. 4-13

---

### 93. Differential Privacy in Ad Measurement Deployments
**Status:** 🌱 new

**Why it's a gap:**
The DP cluster gives marketing angles by inference only; the vault lacks primary sources on DP in privacy-preserving attribution and conversion-reporting APIs, and in data clean rooms.

**Adjacent notes:** [[Abowd 2022 - Conclusion, Limitations and Marketing Relevance]], [[Identity Fragmentation and the Privacy-Era Limits of User-Level Tests]], [[Conversion Lift Studies on Ad Platforms]]

**Suggested sources / search terms:**
- Search: "Attribution Reporting API summary reports differential privacy noise"
- Search: "private ad modeling DP-SGD" (Denison et al., 2022, arXiv)
- Search: "differentially private conversion measurement aggregate reports"

## Weekly-Run Gaps (2026-09-28 to 2026-10-12)

> [!note] Renumbered on merge
> These gaps were added by weekly runs 25-27 on `main` as #58-#65, which collided with the AI-Era numbering on `website`. They were renumbered #94-#101 when the branches were merged on 2026-11-08.

### 94. Systemic Risk Measures (MES, CoVaR, SRISK)
**Status:** 🌱 new

**Why it's a gap:**
[[Factor Copula Application - S&P 100 and Systemic Risk]] defines and applies the **Marginal Expected Shortfall** (MES) formula inline — $MES_{it} = -E_{t-1}[r_{it} \mid r_{mt} < C]$ — and introduces the multi-stock variant $kES$. The Brownlees & Engle (2011) SRISK framework is cited as a benchmark. But no note in the vault explains the systemic risk measurement literature: what MES, CoVaR (Adrian & Brunnermeier 2011), and SRISK *are*, why they differ, how they are estimated (non-parametric historical simulation, GARCH-based forecasting, factor copula methods), and what regulatory context motivates them (Basel III, SIFI identification, stress testing). The factor copula notes are the *application*, but the measurement framework they serve is undocumented. This leaves the vault's highest-dimensional application (100 S&P stocks) floating without the conceptual anchor of *why systemic risk matters* and how these measures compare. The gap connects [[Factor Copula Application - S&P 100 and Systemic Risk]], gap #29 (GARCH), and gap #31 (EVT).

**Adjacent notes:** [[Factor Copula Application - S&P 100 and Systemic Risk]], [[Factor Copulas - Overview]], [[Tail Dependence in Factor Copulas]], [[SMM Estimation of Factor Copulas]], [[Dependence Measures for Copulas]]

**Suggested sources / search terms:**
- Brownlees & Engle (2017) — "SRISK: A Conditional Capital Shortfall Measure of Systemic Risk" (*Review of Financial Studies*)
- Adrian & Brunnermeier (2016) — "CoVaR" (*American Economic Review*)
- Acharya et al. (2017) — "Measuring Systemic Risk" (*Review of Financial Studies*)
- Engle, Jondeau & Rockinger (2015) — "Systemic Risk in Europe" (*Review of Finance*)
- Search: "MES marginal expected shortfall", "CoVaR systemic risk", "SRISK capital shortfall", "systemic risk measures comparison", "NYU Stern V-Lab systemic risk"

---

### 95. Multi-Touch Attribution (MTA) and Marketing Attribution Modeling
**Status:** 🌱 new

**Why it's a gap:**
[[Bayesian Media Mix Modeling - Overview]] operates at the aggregate (weekly/monthly) level — it estimates the total contribution of each media channel but cannot attribute individual conversions to specific touchpoints in a customer journey. [[Activity Bias in Advertising]] and [[Observational vs Experimental Methods in Advertising]] explain why passive attribution (last-click, first-click, linear rules) is biased. [[ROAS, mROAS, and Optimal Media Mix]] optimizes the marketing budget using posterior ROAS. But **multi-touch attribution (MTA)** — models that distribute conversion credit across the ordered sequence of ad impressions/clicks in an individual's journey — is entirely absent. MTA methods include: rule-based (uniform, time-decay, U-shaped), data-driven Shapley value approaches (cooperative game theory applied to channel combinations), Markov chain transition models (Anderl et al. 2016), and Bayesian survival-based approaches (Dalessandro et al. 2012). The key distinction from MMM: MTA is person-level and channel-sequence-aware, while MMM is population-level and time-aggregated; increasingly, practitioners use both and triangulate. The vault's marketing analytics stack (MMM + activity-bias awareness + ROAS optimization) is incomplete without at least one note on the individual-level attribution counterpart.

**Adjacent notes:** [[Bayesian Media Mix Modeling - Overview]], [[Activity Bias in Advertising]], [[Observational vs Experimental Methods in Advertising]], [[ROAS, mROAS, and Optimal Media Mix]], [[Advertising and Promotion Effects]]

**Suggested sources / search terms:**
- Dalessandro et al. (2012) — "Causally motivated attribution for online advertising" (*KDD*)
- Anderl et al. (2016) — "Mapping the customer journey: Lessons learned from graph-based online attribution modeling" (*Journal of Business Research*)
- Shapley (1953) — "A value for n-person games" — Shapley value foundation
- Li & Kannan (2014) — "Attributing conversions in a multichannel online marketing environment" (*Journal of Marketing Research*)
- Search: "multi-touch attribution marketing", "Shapley value marketing attribution", "Markov chain attribution model", "data-driven attribution Google", "MTA vs MMM marketing mix"

---

### 96. DR-Learner (Doubly-Robust Metalearner for CATE)
**Status:** 🌱 new

**Why it's a gap:**
The vault's heterogeneous-treatment-effect toolkit covers three metalearners from Künzel et al. (2019): [[S-Learner]], [[T-Learner and Minimax Rate]], and [[X-Learner]]. But Kennedy (2023) "Towards Optimal Doubly Robust Estimation of Heterogeneous Causal Effects" introduces the **DR-Learner** — a fourth metalearner using the augmented IPW (doubly-robust) score as a pseudo-outcome for estimating CATE. Step 1: estimate propensity $\hat{g}$ and outcome regression $\hat{Q}$ via cross-fitting. Step 2: construct the DR pseudo-outcome $\tilde{\tau}_i = \frac{T_i - \hat{g}(X_i)}{\hat{g}(X_i)(1-\hat{g}(X_i))}(Y_i - \hat{Q}(X_i, T_i)) + \hat{Q}(X_i, 1) - \hat{Q}(X_i, 0)$. Step 3: regress $\tilde{\tau}_i$ on $X_i$ with any supervised learner. The DR-Learner achieves oracle-efficient CATE estimation under weak conditions — only requiring that the product of the nuisance convergence rates is $o(n^{-1/2})$, not that either converges at $n^{-1/4}$ individually. The X-Learner (already in the vault) borrows the two-stage idea but does not use the DR score, so it lacks the efficiency guarantee. No note explains this fourth metalearner, its connection to gap #40 (Double/Debiased Machine Learning — which uses Neyman-orthogonal scores for ATE/ATT, not CATE), or its connection to gap #49 (TMLE — the semiparametric-efficiency-bound approach to the same problem).

**Adjacent notes:** [[Metalearners for CATE]], [[X-Learner]], [[T-Learner and Minimax Rate]], [[S-Learner]], [[Nonparametric Causal Inference]], [[Frequentist Causal Estimation]], [[Propensity Score in Bayesian CI]], gap #40 (Double/Debiased Machine Learning), gap #49 (TMLE)

**Suggested sources / search terms:**
- Kennedy (2023) — "Towards optimal doubly robust estimation of heterogeneous causal effects" (*arXiv:2004.14497*)
- Chernozhukov et al. (2018) — DML paper, Section on CATE via DR scores (*Econometrics Journal*)
- Nie & Wager (2021) — "Quasi-oracle estimation of heterogeneous treatment effects" (*Biometrika*) — R-Learner as related approach
- Search: "DR-learner doubly robust CATE", "Kennedy 2023 heterogeneous treatment effects", "doubly robust metalearner", "EconML DR learner", "oracle efficient CATE estimation"

---

### 97. Bayes Factors, Marginal Likelihood, and Bridge Sampling
**Status:** 🌱 new

**Why it's a gap:**
The vault's model comparison toolkit is built around predictive accuracy criteria: [[Overfitting and Information Criteria]] covers AIC/BIC/DIC/WAIC/LOO-CV, and [[Model Selection and Exploratory Analysis]] explicitly lists BIC as a proxy for Bayesian model comparison. But **Bayes factors** — the ratio of marginal likelihoods $\text{BF}_{10} = p(y | M_1)/p(y | M_0)$ — represent the full Bayesian framework for model comparison: they update the prior odds over models into posterior odds, naturally penalize complexity via the Occam's razor effect embedded in marginal likelihood, and are the Bayesian analogue of likelihood ratio tests for non-nested models. No note covers: why marginal likelihood is $\int p(y|\theta, M) p(\theta|M)\, d\theta$ (the prior-averaged likelihood), the prior-sensitivity criticism (Bayes factors are strongly sensitive to prior variance, unlike LOO/WAIC), the intractability of marginal likelihoods in most models, or the computational approaches — Laplace approximation (fast, accurate for posterior-like priors), thermodynamic integration (path sampling), and **bridge sampling** (the gold-standard estimator; Meng & Wong 1996, Gronau et al. 2017). [[Approximation Methods]] covers variational Bayes but not the marginal-likelihood estimation problem. [[Bayesian Workflow - Overview]] uses LOO and WAIC throughout without explaining why Bayes factors are avoided in the workflow. This gap means practitioners cannot understand when to use Bayes factors vs. LOO, how to implement bridge sampling in Stan/RStan, or why the BIC approximation to the log Bayes factor is valid only asymptotically.

**Adjacent notes:** [[Model Comparison]], [[Overfitting and Information Criteria]], [[Model Selection and Exploratory Analysis]], [[Approximation Methods]], [[Bayesian Workflow - Overview]], [[Single-Parameter Models]], [[Simulation-Based Calibration - Overview]]

**Suggested sources / search terms:**
- Jeffreys (1961) — *Theory of Probability* — original Bayes factor scale (decisive/strong/moderate evidence)
- Kass & Raftery (1995) — "Bayes factors" (*JASA 90:773*) — canonical reference for the Bayes factor framework and approximations
- Meng & Wong (1996) — "Simulating ratios of normalizing constants via a simple identity" (*Statistica Sinica*) — bridge sampling estimator
- Gronau et al. (2017) — "A tutorial on bridge sampling" (*Journal of Mathematical Psychology*) — practical implementation in Stan
- Search: "Bayes factor bridge sampling Stan", "marginal likelihood estimation", "BayesFactor R package", "thermodynamic integration MCMC", "Occam razor marginal likelihood"

---

### 98. Spatial Diffusion and Geographic Market Response
**Status:** 🌱 new

**Why it's a gap:**
The vault's market response coverage is strong on temporal dynamics (adstock, carryover, distributed lags) but entirely silent on **spatial dynamics** — how marketing effects and product adoption spread geographically across markets, regions, or retail locations. This gap surfaced from [[Shape of the Marketing Response Function]], which notes that convex (word-of-mouth-amplified) response can generate accelerating adoption processes but does not model how those processes propagate across space. The [[Product Adoption and Diffusion Models]] note covers the Bass model's temporal S-curve but lacks any spatial extension. No note covers: spatial autocorrelation in sales data (why adjacent stores/markets behave more similarly than distant ones), spatial lag and spatial error models (W-matrix, Moran's I for residuals), geographic market delineation, the spatial Bass model (Mahajan & Peterson 1985; Putsis et al. 1997), spatial econometric approaches to marketing response (e.g., SAR/SEM models fitted on regional scanner data), or media spillover across geographic borders (a key confound in market-level experiments). The [[Spatial Models - BYM]] note covers Bayesian spatial models for disease mapping but does not connect to market response at all. This gap means practitioners cannot model geographically granular media allocation, handle spatial correlation in residuals of market-level regression models, or account for diffusion spillovers in test-market experiments.

**Adjacent notes:** [[Shape of the Marketing Response Function]], [[Product Adoption and Diffusion Models]], [[Carryover Effects and Distributed Lags]], [[Advertising and Promotion Effects]], [[Spatial Models - BYM]], [[Network Topology Effects on Diffusion]], [[Bayesian Media Mix Modeling - Overview]]

**Suggested sources / search terms:**
- Putsis et al. (1997) — "Mixing behavior in cross-country diffusion" (*Marketing Science*) — spatial Bass model with country-level adoption spillovers
- Bronnenberg & Mahajan (2001) — "Unobserved retailer behavior in multimarket data" (*Marketing Science*) — spatial dependence in retail scanner data
- LeSage & Pace (2009) — *Introduction to Spatial Econometrics* — spatial lag/error model framework, W-matrix specification
- Anselin (1988) — *Spatial Econometrics: Methods and Models* — foundational reference for SAR and SEM models
- Search: "spatial Bass diffusion model", "spatial econometrics marketing response", "geographic market response models", "spatial autocorrelation scanner data", "media spillover geographic markets"

---

### 99. Projection Predictive Variable Selection
**Status:** 🌱 new

**Why it's a gap:**
[[Iterative Model Improvement]] explicitly cites Piironen & Vehtari (2017) for **projection predictive selection** as the recommended method for large Bayesian model spaces: "finds smaller submodels with comparable predictive performance to the full expanded model, avoiding the overfitting that comes from searching through many models independently." The method projects the full reference model's predictive distribution onto progressively smaller submodels, selecting the minimal subset that does not substantially degrade predictive performance (as measured by KL divergence to the reference). This is distinct from: (1) information criteria (WAIC/LOO — covered in [[Overfitting and Information Criteria]]) which score each model independently; (2) spike-and-slab priors ([[Spike-and-Slab Prior for Covariate Selection]]) and horseshoe priors (gap #20) which induce sparsity via the prior; (3) BMA (gap #37) which averages over models. Projection predictive selection uses the full model as the anchor and searches for the best sub-model — which avoids the multiple-testing inflation that arises when evaluating many submodels independently via LOO-CV. The `projpred` R package (Piironen, Paasiniemi & Vehtari) implements it for Stan/brms models. No note covers the mechanics: the projection step (finding the closest submodel in KL sense), the sequential forward search over predictors, the decision rule (when does the submodel's LOO-score approach the reference closely enough?), or the relationship between projpred and Lasso regularization (both target sparse models, but projpred anchors to the full Bayesian posterior).

**Adjacent notes:** [[Iterative Model Improvement]], [[Overfitting and Information Criteria]], [[Model Comparison]], [[Bayesian Linear Regression]], [[Bayesian Workflow - Overview]], gap #20 (Horseshoe and Regularized Horseshoe Priors), gap #37 (Bayesian Model Averaging and Stacking)

**Suggested sources / search terms:**
- Piironen & Vehtari (2017) — "Comparison of Bayesian predictive methods for model selection" (*Statistics and Computing*)
- Piironen, Paasiniemi & Vehtari (2020) — "Projective inference in high-dimensional problems: Prediction and feature selection" (*Electronic Journal of Statistics*)
- Vehtari & Ojanen (2012) — "A survey of Bayesian predictive methods for model assessment, selection and comparison" (*Statistics Surveys*)
- Search: "projpred R package", "projection predictive variable selection Stan", "Piironen Vehtari projective inference", "reference model feature selection Bayesian", "KL projection submodel"

---

### 100. Item Response Theory (IRT) and Bayesian Psychometric Models
**Status:** 🌱 new

**Why it's a gap:**
[[Confirmatory Factor Analysis and SEM]] covers latent variable models with *continuous* indicators and references the Levy & Mislevy *Bayesian Psychometric Modeling* textbook. But IRT — the dominant psychometric framework for *binary or polytomous indicators* (correct/incorrect test items, Likert survey items) — is entirely absent. In IRT, the probability of a correct response is modelled as a function of the respondent's latent ability $\theta$ and item parameters: the Rasch model (1-PL) uses only an item difficulty $b_i$; the 2PL model adds a discrimination parameter $a_i$; the 3PL model adds a guessing parameter $c_i$. The IRT likelihood $P(Y_{ij}=1|\theta_j, a_i, b_i) = c_i + (1-c_i)\text{logistic}(a_i(\theta_j - b_i))$ is a nonlinear mixed model structurally similar to the hierarchical GLMs in [[Generalized Linear Models]] but with item-specific discrimination. Bayesian IRT models are implemented in Stan (Bürkner's `brms` has IRT families) and JAGS — connecting to [[Hierarchical Models]], [[Efficient MCMC]], and [[HMC and Stan in Practice]]. The polytomous extensions (graded response model, nominal response model, partial credit model) handle ordered and unordered polytomous responses. Educational testing, organizational surveys, and marketing brand-attitude scales all use IRT; the vault's coverage of [[Confirmatory Factor Analysis and SEM]] serves psychometric research but cannot stand alone without its measurement-model partner.

**Adjacent notes:** [[Confirmatory Factor Analysis and SEM]], [[Factor Analysis and PPCA]], [[Hierarchical Models]], [[Generalized Linear Models]], [[Hierarchical Linear Models]], [[Monsters and Mixtures]], [[HMC and Stan in Practice]]

**Suggested sources / search terms:**
- Rasch (1960) — *Probabilistic Models for Some Intelligence and Attainment Tests* — the Rasch / 1-PL model
- Birnbaum (1968) — *Statistical Theories of Mental Test Scores* — the 2PL and 3PL models
- Fox (2010) — *Bayesian Item Response Modeling: Theory and Applications*, Springer
- Bürkner (2021) — "Bayesian item response modeling in R with brms and Stan" (*Journal of Statistical Software*)
- Search: "item response theory Bayesian Stan", "Rasch model brms", "2PL IRT PyMC", "Bayesian IRT graded response model", "IRT psychometrics latent trait"

---

### 101. Causal Transportability and External Validity
**Status:** 🍂 covered (2026-11-08) — see [[Research/Evidence Synthesis, Generalization and Privacy/Causal Transportability/_Index|Causal Transportability]]

**Why it's a gap:**
[[Data Collection Models]] covers ignorability — when the data collection mechanism can be treated as if the sample were representative — and [[The Experimental Ideal]] discusses internal vs. external validity qualitatively. But no note formalises the **transportability** question: given a causal effect $P(Y|\text{do}(X))$ estimated in a source population/study, under what conditions can we transport it to a target population with different covariate distributions? Bareinboim & Pearl (2014) develop the transport formula — an extension of do-calculus that identifies when causal effects estimated in one population are identifiable in another via observed selection differences (encoded by *selection diagrams*, DAGs augmented with selection nodes $S$). The **s-admissibility** criterion (also called $\sigma$-completeness) determines the conditions under which transport is valid. Generalising experimental findings beyond the study sample (external validity of RCTs, geographic generalization of marketing interventions, cross-population replication of A/B tests) is a core practical concern that the vault's causal inference cluster does not address. The gap is especially salient: [[Activity Bias in Advertising]] estimates a causal effect in an online panel, [[ROAS, mROAS, and Optimal Media Mix]] estimates ROAS from aggregate data, and [[Bayesian Media Mix Modeling - Overview]] applies to a single-market dataset — yet none discusses under what conditions these estimates generalise to other users, markets, or time periods.

**Adjacent notes:** [[Data Collection Models]], [[The Experimental Ideal]], [[Potential Outcomes Framework]], [[Causal Estimands]], [[Directed Acyclic Graphs]], [[Do-Calculus in Summary Causal DAGs]], [[Activity Bias in Advertising]], gap #51 (Causal Effect Identification Algorithms / ID Algorithm)

**Suggested sources / search terms:**
- Bareinboim & Pearl (2014) — "Transportability from multiple environments with limited experiments: Completeness results" (*NIPS 2014*)
- Pearl & Bareinboim (2014) — "External validity: From do-calculus to transportability across populations" (*Statistical Science*)
- Dahabreh et al. (2020) — "Extending inferences from a randomized trial to a target population" (*European Journal of Epidemiology*) — g-transport formula
- Tipton (2013) — "Improving generalizations from experiments using propensity score subclassification" (*Journal of Educational and Behavioral Statistics*)
- Search: "causal transportability Pearl Bareinboim", "selection diagram external validity", "generalizing randomized trial results", "g-transport formula", "target trial emulation transportability"

---

## PyMC Examples Gap-Fill Follow-ups (2026-11-08)

### 102. Mediation and Sensitivity: Primary Sources Not Yet Captured
**Status:** 🌱 new

**Why it's a gap:**
The Causal Sensitivity cluster substituted open papers for Imai-Keele-Tingley 2010 and McCandless-Gustafson-Levy 2007, and lacks the E-value and marginal sensitivity model.

**Adjacent notes:** [[Imai 2010 - Causal Mediation Analysis - Overview]], [[Franks 2019 - Flexible Sensitivity Analysis Without Observable Implications - Overview]]

**Suggested sources / search terms:**
- VanderWeele & Ding (2017), "Sensitivity analysis in observational research: introducing the E-value"
- Zhao, Small & Bhattacharya (2019), marginal sensitivity model (arXiv)
- Dorie et al. (2016), treatSens; Gustafson (2015), partially identified models

---

### 103. Hierarchical Dirichlet Processes and Neural Topic Models
**Status:** 🌱 new

**Why it's a gap:**
The nonparametrics cluster covers the DP, IBP and LDA, but HDP and neural/embedding topic models are concept notes only.

**Adjacent notes:** [[Teh 2010 - Dirichlet Process - Overview]], [[Blei 2003 - Latent Dirichlet Allocation - Overview]]

**Suggested sources / search terms:**
- Teh, Jordan, Beal & Blei (2006), "Hierarchical Dirichlet processes", JASA
- Srivastava & Sutton (2017) ProdLDA; Dieng, Ruiz & Blei (2020) embedded topic model (arXiv)
- Yin & Wang (2014) GSDMM; Yan et al. (2013) biterm topic model

---

### 104. Stochastic Volatility, Label Switching and Riemannian HMC
**Status:** 🌱 new

**Why it's a gap:**
Stochastic volatility and label switching are concept notes only in the Advanced MCMC cluster.

**Adjacent notes:** [[Marginalising Discrete Latents - Why NUTS Cannot Sample Discrete Parameters]], [[Bayesian HMMs - Label Switching, Non-Homogeneous Transitions and Dwell Times]]

**Suggested sources / search terms:**
- Kim, Shephard & Chib (1998) stochastic volatility
- Stephens (2000) and Jasra, Holmes & Stephens (2005) on label switching
- Girolami & Calderhead (2011) Riemann manifold HMC; Zhang et al. (2022) Pathfinder

---

### 105. EVSI Estimation and the Original Decision Curve Paper
**Status:** 🌱 new

**Why it's a gap:**
EVPI/EVSI are covered by concept notes; Vickers & Elkin 2006 and regression/moment-matching EVSI papers are not captured.

**Adjacent notes:** [[Heath 2015 - Review of Expected Value of Information Methods - Overview]], [[Vickers 2019 - Step-by-Step Guide to Decision Curve Analysis - Overview]]

**Suggested sources / search terms:**
- Vickers & Elkin (2006), decision curve analysis
- Strong, Oakley & Brennan (2014) EVPPI; Heath et al. (2018) EVSI moment matching (arXiv 1611.01373)
- Srinivas et al. (2010) GP-UCB

---

### 106. Primary Rating-System and Latent-Class Diagnostic Sources
**Status:** 🌱 new

**Why it's a gap:**
Hunter 2004, Glickman 1999, TrueSkill, Hui-Walter 1980 and Allenby-Rossi 1991 were replaced by substitutes or concept notes.

**Adjacent notes:** [[Caron 2012 - Bayesian Inference for Generalized Bradley-Terry Models - Overview]], [[Hui-Walter and Latent Class Models for Diagnostic Tests (Concept Note)]]

**Suggested sources / search terms:**
- Hunter (2004) MM algorithms for Bradley-Terry; Glickman (1999) Glicko; Herbrich et al. (2007) TrueSkill
- Hui & Walter (1980); Dendukuri & Joseph (2001)
- Allenby & Rossi (1991) market structure; Frank et al. (2017) Wordbank

---

### 107. Original N-Mixture and LCMCR Papers
**Status:** 🌱 new

**Why it's a gap:**
Royle 2004 and Manrique-Vallier 2016 could not be downloaded (bot checks); substitutes were used.

**Adjacent notes:** [[Barker 2018 - Reliability of N-Mixture Models - Overview]], [[Concept - Latent Class and Dirichlet Process Models for Multiple Systems Estimation]]

**Suggested sources / search terms:**
- Royle (2004) N-mixture models, Biometrics
- Manrique-Vallier (2016) DP latent-class MSE
- Link (2003) heterogeneous detection; Bird & King (2018) MSE review

---

### 108. Nowcasting and Election-Model Primary Sources
**Status:** 🌱 new

**Why it's a gap:**
Günther et al. 2021, Cori et al. 2013 and Mariano-Murasawa 2003 were substituted; the Economist model and Jackman poll pooling are absent.

**Adjacent notes:** [[McGough 2020 - Nowcasting by Bayesian Smoothing - Overview]], [[Linzer 2013 - Dynamic Bayesian Forecasting of Presidential Elections - Overview]]

**Suggested sources / search terms:**
- Cori et al. (2013) EpiEstim; Günther et al. (2021) Bavaria nowcast
- Jackman (2005) "Pooling the polls"; Heidemanns, Gelman & Morris (2020)
- Mariano & Murasawa (2003); Särkkä, *Bayesian Filtering and Smoothing* (open)

---

### 109. Gibbs Posteriors, Original GAMLSS and Flood-Frequency Standards
**Status:** 🌱 new

**Why it's a gap:**
The distributional cluster substituted Ji 2024 for Yang-Wang-He 2016 and the JSS GAMLSS paper for Rigby-Stasinopoulos 2005; usual intake and log-Pearson III are concept notes.

**Adjacent notes:** [[Ji 2024 - Gibbs Posterior and Learning-Rate Calibration]], [[Stasinopoulos 2007 - GAMLSS Model Framework]]

**Suggested sources / search terms:**
- Bissiri, Holmes & Walker (2016) general Bayesian updating; Syring & Martin (2019)
- Rigby & Stasinopoulos (2005); Cole & Green (1992) LMS
- Tooze et al. (2006) NCI usual intake; England et al. (2019) Bulletin 17C

---

### 110. SPDE, ETAS and Phylogenetic Comparative Methods
**Status:** 🌱 new

**Why it's a gap:**
LGCP originals, the SPDE approach, Ogata's ETAS and phylogenetic regression are concept notes or substitutes.

**Adjacent notes:** [[Simpson 2016 - Going Off Grid - Overview]], [[Reinhart 2018 - Self-Exciting Spatio-Temporal Point Processes - Overview]]

**Suggested sources / search terms:**
- Lindgren, Rue & Lindström (2011) SPDE
- Ogata (1988) ETAS; Møller et al. (1998) LGCP; Diggle et al. (2013)
- Geiger & Heckerman (1994) BGe; Airoldi et al. (2008) MMSB; Harmon, *Phylogenetic Comparative Methods* (open book)

---

### 111. Universal Differential Equations and Mechanistic Biology Sources
**Status:** 🌱 new

**Why it's a gap:**
UDEs, jump-diffusions, surplus-production models and telegraph/Luria-Delbrück likelihoods are concept notes only.

**Adjacent notes:** [[Universal Differential Equations and Scientific ML (Concept Note)]], [[Jump-Diffusion and Stochastic Differential Equation Models (Concept Note)]]

**Suggested sources / search terms:**
- Rackauckas et al. (2020) universal differential equations (arXiv 2001.04385)
- Merton (1976) jump-diffusion; Millar & Meyer (2000) fisheries state-space
- Peccoud & Ycart (1995) telegraph model; Gelman, Bois & Jiang (1996) population PK

---

### 112. Diffusion-Model Theory, Bchron and Life-Table Sources
**Status:** 🌱 new

**Why it's a gap:**
Drift diffusion is covered via HDDM only; Bchron, life-table primary sources and the fast threshold test are missing.

**Adjacent notes:** [[Wiecki 2013 - HDDM Hierarchical Drift-Diffusion Model - Overview]], [[Concept Note - Abridged Life Tables Years of Life Lost and the Counterfactual Path]]

**Suggested sources / search terms:**
- Ratcliff & McKoon (2008) diffusion decision model
- Haslett & Parnell (2008) Bchron; Brouhns et al. (2002) Poisson Lee-Carter; Arriaga (1984)
- Pierson et al. (2017) fast threshold test; Wulfsohn & Tsiatis (1997) joint models

---

## Covered Gaps

| Gap | Covered By | Date Covered |
|-----|-----------|--------------|
| Synthetic Control Methods (#2) | [[Synthetic Control]] | 2026-04-10 |
| Causal DAGs (#4) | [[Directed Acyclic Graphs]] | 2026-04-10 |
| Heterogeneous Treatment Effects / CATE (#5) | [[Metalearners for CATE]], [[X-Learner]], [[T-Learner and Minimax Rate]], [[S-Learner]] | 2026-04-12 |
| Simulation-Based Calibration (#6) | [[Simulation-Based Calibration - Overview]], [[The SBC Algorithm]], [[Interpreting SBC Histograms]], [[SBC Case Studies]] + 2 more | 2026-06-22 |
| Bayesian Marketing Mix Modeling (#14) | [[Bayesian Media Mix Modeling - Overview]], [[Carryover (Adstock) Functional Forms]], [[Shape (Saturation) Effects]], [[ROAS, mROAS, and Optimal Media Mix]] + 2 more | 2026-06-22 |
| Staggered DiD / Callaway-Sant'Anna (#19) | [[Difference-in-Differences with Multiple Time Periods - Overview]], [[Group-Time Average Treatment Effects]], [[Doubly-Robust Estimands for ATT(g,t)]] + 3 more | 2026-06-22 |
| Propensity Score Methods / Matching (#1) | [[Propensity Score Matching - Overview]], [[Propensity Score and the Balancing Property]], [[Covariate Balance Diagnostics]], [[Common Support and Overlap]] + 1 more | 2026-06-28 |
| Permutation & Randomization Inference (#7) | [[Randomization Inference - Overview]], [[Fisher Randomization Test and the Sharp Null]], [[Studentized Randomization Tests]], [[Sharp vs Weak Null Hypotheses]] + 1 more | 2026-06-28 |
| Empirical Bayes & Shrinkage Estimation (#12) | [[Empirical Bayes - Overview]], [[James-Stein Estimator]], [[Stein's Paradox and Risk Dominance]], [[Robbins Formula and Poisson Empirical Bayes]] + 1 more | 2026-06-28 |
| Horseshoe / Regularized Horseshoe Priors (#20) | [[Horseshoe and Regularized Horseshoe Priors]], [[Global-Local Shrinkage Priors]], [[The Horseshoe Prior]], [[Regularized Horseshoe (Finnish Horseshoe)]] + 1 more | 2026-06-28 |
| Random Coefficients Logit / BLP Demand (#24) | [[BLP Demand Estimation - Overview]], [[Random Coefficients Logit Model]], [[The BLP Contraction Mapping]], [[GMM Estimation and Instruments for Price Endogeneity]] + 2 more | 2026-06-28 |
| Pre-registration & Open Science (#3) | [[Pre-registration and Open Science - Overview]], [[Prediction vs Postdiction]], [[Pre-registration vs Registered Reports]], [[Pre-analysis Plans and the Open Science Ecosystem]] + 1 more | 2026-06-28 |
| Factor & Vine Copulas (#8) | [[Vine Copulas - Overview]], [[Pair-Copula Constructions]], [[C-vines, D-vines, and Regular Vines]], [[Estimation and Structure Selection for Vines]] + factor-copula cluster | 2026-06-28 |
| Causal Structure Learning / PC & GES (#9) | [[Causal Discovery - Overview]], [[PC Algorithm and Constraint-Based Discovery]], [[GES and Score-Based Discovery]], [[Functional Causal Models (LiNGAM, ANM)]] + 1 more | 2026-06-28 |
| Global Sensitivity Analysis (#10) | [[Global Sensitivity Analysis - Overview]], [[Variance-Based Sensitivity and Sobol Indices]], [[Morris Elementary Effects Screening]], [[Sampling and Estimation for Sobol Indices]] + 1 more | 2026-06-28 |
| State-Space Models & Kalman Filter (#13) | [[State-Space Models and the Kalman Filter - Overview]], [[The Kalman Filter]], [[The RTS Smoother]], [[Linear-Gaussian State-Space Models]] + 1 more | 2026-06-28 |
| Monads and Monadicity (#27) | [[Monads - Overview]], [[Monads and the Monad Laws]], [[Adjunctions Induce Monads]], [[Beck's Monadicity Theorem]] + 1 more | 2026-06-28 |
| Dynamic Treatment Regimes (#18) | [[Q- and A-learning - Overview]], [[Dynamic Treatment Regimes Framework]] + 3 more | 2026-09-18 |
| Variational Inference (#33) | [[Variational Inference - Overview]], [[The ELBO and KL Divergence Minimization]] + 6 more | 2026-09-18 |
| Double/Debiased ML & Neyman Orthogonality (#40) | [[Causal Machine Learning - Overview]], [[Regularization Bias and the Partially Linear Model]] + 4 more | 2026-09-18 |
| Event Study Designs & Pre-Trend Testing (#45) | [[Event Study Designs and Dynamic Treatment Effects]], [[Pre-Trend Testing and Its Pitfalls]] + 1 more | 2026-09-18 |
| Causal Forests & GRF (#46) | [[Honest Trees and Causal Forests]], [[Generalized Random Forests - Local Moment Equations]] + 1 more | 2026-09-18 |
| Synthetic Difference-in-Differences (#47) | [[Synthetic Difference-in-Differences - Overview]], [[SDID Estimator - Unit and Time Weights]] + 4 more | 2026-09-18 |
| Causal Transportability and External Validity (#101) | [[Research/Evidence Synthesis, Generalization and Privacy/Causal Transportability/_Index|Causal Transportability]] — Pearl & Bareinboim 2014, Bareinboim & Pearl 2016, Degtiar & Rose 2023, Dahabreh 2020, Allcott 2015 | 2026-11-08 |

---

## Log

| Date | Action |
|------|--------|
| 2026-11-08 | **PyMC worked-examples gap-fill.** Audited the vault against all 117 examples at https://redam94.github.io/pymc-challenges/examples.html, then ingested 54 primary sources plus concept notes into the new topic [[Research/Applied Bayesian Model Families/_Index|Applied Bayesian Model Families]] (361 content notes + 74 indexes, 11 clusters, 11 parallel agents). Backlinks added to 58 existing notes. Added gaps #102-#112 (primary sources that were substituted or covered only by concept notes). |
| 2026-11-08 | **Top-down ingest: meta-analysis, benchmark development, causal transportability, differential privacy.** Researched and full-captured 24 primary sources into the new topic [[Research/Evidence Synthesis, Generalization and Privacy/_Index|Evidence Synthesis, Generalization and Privacy]] (190 content notes + 28 indexes, 4 clusters, 8 parallel agents). Added See Also / `used_by` backlinks to 35 existing notes. Not ingested: Cole & Stuart 2010 and Stuart et al. 2011 (PMC bot check); Egger 1997 replaced by Sterne et al. 2011. Added gaps #85-#93. |
| 2026-10-13 | Full-capture ingest of 21 sources on model validation, feature importance and advertising measurement into the new [[Research/Model Validation and Interpretability/_Index|Model Validation and Interpretability]] topic and [[Research/Market Response Models/User-Level Ad Experiments/Paid Search Field Experiment (Blake et al 2015)/_Index|Blake et al 2015]], plus coverage audits of Jin 2017, Gordon 2019, Lewis & Rao 2015 and Gelman & Loken 2013 (229 notes). Gap #61 marked 🌿 partially covered. Follow-on gaps #79-#84 added (missing supplements and discussions, spurious-regression primary sources, modern importance inference, Ioannidis critiques, companion governance documents, competitive brand bidding). |
| 2026-10-12 | Run 27: reviewed 9 notes (Functional Forms in Marketing, Observational vs Experimental Methods in Advertising, Confirmatory Factor Analysis and SEM, Market Response Models - Overview, Iterative Model Improvement, Overfitting and Information Criteria, Data Collection Models, Tail Dependence in Factor Copulas, Organizational Simulation). No existing gaps newly covered this run. Frontmatter fixes: changed `date_created` → `date_ingested` in Functional Forms in Marketing and Market Response Models - Overview; added `folder: "Market Response Models/Static Response Models"` to Functional Forms in Marketing; added `folder: "Bayesian Statistics/Advanced Models"` and `date_updated: 2026-04-09` to Confirmatory Factor Analysis and SEM; added `date_updated: 2026-04-08` to Iterative Model Improvement and Observational vs Experimental Methods in Advertising; removed `[[raw/BayesWorkflow.pdf]]` from `depends_on` in Iterative Model Improvement (raw PDFs should not be in depends_on); added missing H1 title heading to Iterative Model Improvement; updated `date_updated: 2026-10-12` in Overfitting and Information Criteria. Cross-links added: Functional Forms in Marketing → new See Also section with `[[Bayesian Media Mix Modeling - Overview]]`, `[[Carryover (Adstock) Functional Forms]]`, `[[Discrete Choice Models]]`, `[[Logit Purchase Decision Model]]`, `[[Market Response Models - Overview]]`; Observational vs Experimental Methods in Advertising → `[[Propensity Score Matching - Overview]]` + `[[Sensitivity Analysis in Observational Studies]]` (new See Also entries); Confirmatory Factor Analysis and SEM → new See Also section with `[[Factor Analysis and PPCA]]`, `[[Hierarchical Models]]`, `[[Spurious Association and Confounds]]`, `[[Nonparametric Models Overview]]`, `[[Social Network Models]]`, `[[Moderation Analysis]]`, `[[Bayesian Workflow - Overview]]`, `[[Model Checking]]`; Market Response Models - Overview → `[[Bayesian Media Mix Modeling - Overview]]` (Related Methods section). Added (renumbered on merge, #58-#65 → #94-#101) gap #63 (Projection Predictive Variable Selection / projpred), #64 (Item Response Theory and Bayesian Psychometric Models), #65 (Causal Transportability and External Validity). |
| 2026-10-05 | Run 26: reviewed 10 notes (Shape of the Marketing Response Function, Missing Data - Statistical Rethinking, DAGs and Causal Identification, Mostly Harmless Econometrics - Overview, Imitation and Conditioning Processes, Practical Issues in Simulation Estimation, BN Construction Methods Comparison, Bayesian Inverse Probability Weighting, Behavioral Primitives and Thresholds, Copula Estimation). No existing gaps newly covered this run. Frontmatter fixes: added `source/ingested` tag and changed `date_created` → `date_ingested` in Shape of the Marketing Response Function; added `folder: "Market Response Models/Dynamic Response Models"` to Shape of the Marketing Response Function; added `folder` and `source` fields to Missing Data - Statistical Rethinking. Cross-links added: Missing Data - Statistical Rethinking → `[[DAGs and Causal Identification]]` (Connections section); DAGs and Causal Identification → `[[Spurious Association and Confounds]]` + `[[Missing Data - Statistical Rethinking]]` (See Also); Imitation and Conditioning Processes → `[[Behavioral Primitives and Thresholds]]` + `[[Product Adoption and Diffusion Models]]` + `[[Network Topology Effects on Diffusion]]` (See Also); Practical Issues in Simulation Estimation → `[[ABM Calibration Overview]]` (See Also); BN Construction Methods Comparison → `[[DAG Structure Learning Problem]]` + `[[NOTEARS - Overview]]` (See Also); Bayesian Inverse Probability Weighting → `[[Propensity Score Matching - Overview]]` (See Also); Behavioral Primitives and Thresholds — added `[[Imitation and Conditioning Processes]]` to `depends_on`; Mostly Harmless Econometrics - Overview → `[[Difference-in-Differences with Multiple Time Periods - Overview]]` (See Also). Added (renumbered on merge, #58-#65 → #94-#101) gap #62 (Spatial Diffusion and Geographic Market Response). Gaps #17 (LKJ Distribution), #21 (BN Foundations), #22 (Bass Diffusion), #25 (ABM+SMM), #28 (Mediation Analysis), #29 (GARCH), #41 (Granovetter Threshold Models), #52 (Bounded Rationality) reinforced by this run's notes. |
| 2026-09-28 | Run 25: reviewed 10 notes (Difference-in-Differences with Multiple Time Periods - Overview, Ben Said et al 2002 - Overview, S-Learner, Discrete Choice Models, Factor Copula Construction, Advertising and Promotion Effects, Synthetic Control, Table 2 Fallacy, Nonparametric Models Overview, Model Selection and Exploratory Analysis). No existing gaps newly covered this run. Formatting fixes: corrected broken wikilink `[[Difference in differences]]` → `[[Differences-in-Differences]]` in both `depends_on` frontmatter and body text of Difference-in-Differences with Multiple Time Periods - Overview; fixed relative-path wikilink `[[../_Index\|Econometrics]]` → `[[Econometrics/_Index\|Econometrics]]` in Factor Copula Construction. Frontmatter fixes: added `[[Overfitting and Information Criteria]]` to `depends_on` in Model Selection and Exploratory Analysis; changed `used_by: []` → `used_by: ["[[MMM Model Selection and Application]]"]` in Model Selection and Exploratory Analysis. Cross-links added: Difference-in-Differences with Multiple Time Periods - Overview → `[[Potential Outcomes Framework]]` + `[[Frequentist Causal Estimation]]` (new See Also entries for foundational notation and doubly-robust estimation context); Ben Said et al 2002 - Overview → `[[Karakaya et al 2011 - Overview]]` + `[[Network Topology Effects on Diffusion]]` + `[[Product Adoption and Diffusion Models]]` (parallel consumer ABM and diffusion context); S-Learner → `[[Potential Outcomes Framework]]` + `[[Counterfactual Inference]]` + `[[Propensity Score in Bayesian CI]]` (foundational notation, BART S-learner context, propensity overlap failure mode); Discrete Choice Models → `[[Consumer Utility Function Components]]` + `[[Logit Purchase Decision Model]]` (cross-domain bridge to ABM logit-based purchase rules); Advertising and Promotion Effects → `[[Carryover (Adstock) Functional Forms]]` (carryover decay λ directly referenced in duration-interval calculations); Synthetic Control → `[[Difference-in-Differences with Multiple Time Periods - Overview]]` (staggered DiD as complementary panel alternative); Table 2 Fallacy → `[[Spurious Association and Confounds]]` + `[[Fixed-Effects Model]]` + `[[Within-Between Persons Causal Inference]]` (DAG-based confound taxonomy, FE regression as a common site of the fallacy, within/between decomposition context); Nonparametric Models Overview → `[[Approximation Methods]]` (variational Bayes for intractable GP/DP posteriors); Model Selection and Exploratory Analysis → `[[Simulation-Based Calibration - Overview]]` (SBC as complementary prior–likelihood self-consistency check before model comparison on data). Added (renumbered on merge, #58-#65 → #94-#101) gaps #60 (DR-Learner / Doubly-Robust Metalearner for CATE) and #61 (Bayes Factors, Marginal Likelihood, and Bridge Sampling). Gaps #37 (Bayesian Model Averaging), #46 (Causal Forests / GRF), #49 (TMLE), #40 (DML) reinforced by this run's notes. |
| 2026-09-18 | **Run 25 (consolidation Q&A + user-level testing).** Wrote 20 cross-cluster consolidation Q&A notes (Questions-and-Answers now 29) and ingested the `Market Response Models/User-Level Ad Experiments` cluster (9 notes; 8 sources; Johnson 2023 "Inferno" and Barajas & Bhamidipati 2021 could not be downloaded). The Q&As' own Gaps sections were mined for this index: **added gaps #71–#78** and added requested sources to #59, #63, #70. One Q&A caught a formula error in [[Optimal Marketing Decisions and Forecasting]] (now fixed). |
| 2026-09-18 | **Graph cleanup and de-duplication.** Duplicate titles resolved: horseshoe stub merged into [[Horseshoe and Regularized Horseshoe Priors]] (Shrinkage Priors cluster); loose PSM synthesis note retitled [[Propensity Score Matching - Balancing Theorem and Failure Modes]] and moved with [[Matching Algorithms and Caliper]] and [[Covariate Balance and Matching Diagnostics]] into the `Propensity Score Matching/` sub-folder. Same-source duplicates merged: `Theoretical Physics/` folded into `Physics/` ([[Quantum Field Theory - Overview]], [[Gauge Theory - Overview]] merged; 5 notes moved); [[Bayesian Inverse Probability Weighting]] absorbed "Bayesian Propensity Score Weighting". 52 colliding aliases removed (titles and aliases are now unique vault-wide). 25 missing links added from shared-neighbour analysis. Graph after cleanup: 732 nodes, 10,834 edges, 1 component, 0 orphans. `vault-graph/build_graph.py` now skips `node_modules/`, `content/`, `public/`, `quartz/`, `scripts/` and `raw/`. |
| 2026-09-18 | **Run 24 (top-down audit + gap-filling ingest).** Audit finding: all 57 prior gaps were generated bottom-up from existing notes, so the vault had zero machine-learning / AI coverage and lacked online-experimentation, customer-lifetime-value and modern-forecasting material. Researched and ingested **49 primary papers → 85 notes in 11 new clusters**: new topic `Machine Learning and AI/` (Transformers and LLM Foundations 7, LLM Reasoning Retrieval and Agents 8, Conformal Prediction 7, Probabilistic Forecasting 7); `Agent-Based Modeling/LLM-Powered Agents` 8; `Bayesian Statistics/Computation/Neural Simulation-Based Inference` 8 and `/Variational Inference` 8; `Econometrics/Causal Machine Learning` 9; `Econometrics/Identification Strategies/Synthetic Difference-in-Differences` 8; `Research Methodology/Experimental Design/Online Experimentation` 8; `Market Response Models/Customer Lifetime Value` 7. **Gaps #33, #40, #45, #46, #47 marked 🍂 covered; #18 status corrected to covered** (DTR cluster already existed). Added 98 See Also backlinks + 115 `used_by` entries to 89 existing notes. Added new section "AI-Era and Applied Gaps" with gaps #58–#70. Also resolved 5 leftover git merge-conflict blocks in this file. |
| 2026-04-09 | Initial Dream index created. Three gaps identified from review of 9 Research notes. |
| 2026-04-09 | Run 2: reviewed 9 notes (Decision Analysis, Observational vs Experimental, Missing Data Models, GLMs, LATE, Forking Paths, Spurious Association, Modeling as Software Development, Power Analysis). Added gaps 4 (Causal DAGs) and 5 (Heterogeneous Treatment Effects / CATE). All prior gaps remain 🌱 new. |
| 2026-04-10 | Run 3: reviewed 9 notes (Synthetic Control, Fitting and Validating Computation, Iterative Model Improvement, Power Analysis, Golem of Prague, Model Comparison, Garden of Forking Data, Multiple Comparisons Bayesian, Spatial BYM). Gaps #2 and #4 marked 🍂 covered (notes now exist). Gap #1 updated to 🌿 still relevant (Bayesian IPW note exists but frequentist propensity score matching not yet covered). Added gaps #6 (Simulation-Based Calibration) and #7 (Permutation/Randomization Inference). |
| 2026-04-12 | Run 4: reviewed 9 notes (ABM Validation Challenges, Heterogeneity in Agent Models, Golem of Prague, Canonical Causal DAGs, Dependence Measures for Copulas, SMM Python Implementation, Evaluating Fitted Models, Summary Causal DAGs, Transfer Function Model). Gap #5 marked 🍂 covered (Treatment Effect Estimation subfolder exists with Metalearners for CATE, X-Learner, T-Learner, S-Learner). Gap #1 updated: Frequentist Causal Estimation note now covers IPW/DR estimators, but PSM matching diagnostics still absent. Added gaps #8 (Factor/Vine Copulas), #9 (Causal Structure Learning from Data), #10 (Global Sensitivity Analysis). |
| 2026-04-13 | Run 5: reviewed 9 notes (Computational Troubleshooting, Single Marketing Time Series, Garden of Forking Data, Organizational Simulation, Counterfactual Inference, Bayesian Structural Time-Series Model, Partial Pooling as Multiple Comparisons Correction, CUBES Simulator Architecture, LLM Expert Elicitation for Bayesian Networks). No existing gaps covered this run. Fixed frontmatter in all 9 notes (added date_updated, folder, source, aliases as needed). Fixed broken wikilink [[Bayesian Non-parametric Causal Inference]] → [[Nonparametric Causal Inference]] in Counterfactual Inference. Added cross-links: BSTS ↔ Counterfactual Inference ↔ Single Marketing Time Series cluster; CUBES ↔ Imitation/Conditioning ↔ Network Topology ↔ Social Network Formation; LLM Elicitation ↔ Directed Acyclic Graphs ↔ Canonical Causal DAGs ↔ Code Prompts; Computational Troubleshooting ↔ HMC and Stan in Practice ↔ Monsters and Mixtures. Added gaps #11 (ABM Software Platforms), #12 (Empirical Bayes Methods), #13 (State-Space Models and Kalman Filter). |
| 2026-05-18 | Run 6: reviewed 10 notes (Brock-Mirman SMM Exercise, Within-Between Persons Distinction Overview, Single-Parameter Models, Type S and Type M Errors, Heterogeneity in Agent Models, Observational vs Experimental Methods in Advertising, Functional Forms in Marketing, Advertising and Promotion Effects, Dependence Measures for Copulas, Bayesian Workflow Overview). No existing gaps covered this run. No frontmatter issues found. Added cross-links across all 10 notes: Brock-Mirman ↔ Efficient Method of Moments; Within-Between Persons ↔ Differences-in-Differences ↔ Omitted Variables Bias; Single-Parameter Models ↔ Posterior Sampling ↔ Model Checking ↔ BDA3 Overview ↔ Golem of Prague; Type S/M Errors ↔ Activity Bias in Advertising ↔ Observational vs Experimental Methods (exaggeration ratio ≈220×); Heterogeneity in Agent Models ↔ Emergent Phenomena in ABM ↔ ABM Calibration Overview; Functional Forms ↔ Discrete Choice Models (logistic section); Advertising and Promotion Effects ↔ Observational vs Experimental Methods ↔ The Experimental Ideal; Dependence Measures ↔ Factor Analysis and PPCA; Bayesian Workflow ↔ ABM Calibration Overview. Added gaps #14 (Bayesian MMM), #15 (Panel Data Econometrics), #16 (Latent Class Models / Market Segmentation). |
| 2026-05-25 | Run 7: reviewed 9 notes (Copula Estimation, Time-Varying Treatments and G-computation, Introduction to Bayesian Computation, Missing Data Models, Functors and Limits, Universal Properties Introduction, Dependence Measures for Copulas, Instrumental Variables, Quantum Entanglement). No existing gaps newly covered this run. Fixed broken wikilink `[[LKJ distribution]]` → plain text in Copula Estimation; fixed misleading alias `[[Nonparametric Models Overview\|multivariate Bayesian models]]` → `[[Nonparametric Models Overview]]`; removed raw file from `depends_on` in Introduction to Bayesian Computation. Added cross-links: Introduction to Bayesian Computation ↔ Approximation Methods; Time-Varying Treatments ↔ Estimands in Longitudinal Research ↔ Cross-Lagged and Dynamic Panel Models ↔ Instrumental Variables and Principal Stratification; Instrumental Variables ↔ Differences-in-Differences ↔ Instrumental Variables and Principal Stratification; Quantum Entanglement ↔ Schrödinger Equation and Time Evolution ↔ Uncertainty Principle. Added gaps #17 (LKJ Distribution and Correlation Priors), #18 (Dynamic Treatment Regimes and Optimal Policy). |
| 2026-06-01 | Run 8: reviewed 9 notes (Behavioral Attitudes in CUBES, Products and Equalizers, SMM Copula Simulation and Application, Dependence Measures for Copulas, Bayesian Inverse Probability Weighting, Causal Model - Cause Precondition Effect, Bayesian Linear Regression, GA Fitness Evaluation and the RAM, Synthetic Control). No existing gaps newly covered this run. Fixed frontmatter: added `folder` to Products and Equalizers; corrected `doc_type: concept` → `doc_type: textbook` in Bayesian Linear Regression. Fixed Connections section in Causal Model - Cause Precondition Effect to wikilink DAG reference. Added cross-links: Behavioral Attitudes ↔ Word of Mouth Mechanisms ↔ Opinion Leaders ↔ Product Adoption Diffusion Models ↔ Network Topology Effects; Products and Equalizers ↔ Functors and Limits; SMM Copula Simulation ↔ Method of Simulated Moments ↔ Brock-Mirman SMM; Dependence Measures ↔ Quantile Regression; Bayesian IPW ↔ Frequentist Causal Estimation ↔ Bayesian Propensity Score Weighting ↔ Propensity Score in Bayesian CI; Causal Model - CPE ↔ Directed Acyclic Graphs ↔ LLM Expert Elicitation ↔ BN Construction Methods Comparison; Bayesian Linear Regression ↔ Linear Models in StatRethink ↔ Moderation Analysis ↔ Missing Data Models; GA Fitness RAM ↔ ABC for ABMs ↔ UQ for ABM Calibration ↔ ABM Calibration Case Studies; Synthetic Control ↔ Requirements/Bias/Extensions/Inference sub-notes ↔ GSC ↔ Abadie 2021. Added gaps #19 (Staggered/Heterogeneous DiD), #20 (Horseshoe and Regularized Horseshoe Priors). |
| 2026-06-08 | Run 9: reviewed 10 notes (Opinion Leaders and Social Influence, LLM-BN Decision Support Application, Discrete Choice Models, Practical Issues in Simulation Estimation, Instrumental Variables, Bayesian Linear Regression, Copula Estimation, ABM in Marketing Strategy, Brodersen 2015 - Overview, ABM Validation Challenges). No existing gaps newly covered this run. No frontmatter errors found. Cross-links added: Opinion Leaders ↔ Carryover Effects and Distributed Lags ↔ Advertising and Promotion Effects (WOM→MRM bridge); LLM-BN ↔ Directed Acyclic Graphs ↔ Model Checking; Discrete Choice Models ↔ Market Share Models (logit bridge Econometrics↔MRM); Instrumental Variables ↔ Bayesian Propensity Score Weighting ↔ Parameter Estimation in Market Response (2SLS for price endogeneity); Bayesian Linear Regression — added wikilink for Horseshoe prior + See Also entry [[Horseshoe and Regularized Horseshoe Priors]]; Copula Estimation ↔ Discrete Choice Models (LKJ) ↔ Market Share Models; ABM in Marketing Strategy ↔ Market Response Models - Overview ↔ Advertising and Promotion Effects ↔ Marketing Generalizations Overview; Brodersen 2015 ↔ Synthetic Control ↔ Advertising and Promotion Effects; ABM Validation Challenges ↔ Model Checking ↔ Garden of Forking Paths. Added gaps #21 (Bayesian Networks Fundamentals), #22 (Bass Diffusion Model). Gaps #6 (SBC), #19 (Staggered DiD), #20 (Horseshoe priors) reinforced by this run's notes. |
| 2026-06-29 | Run 12: reviewed 9 notes (Hilbert Space Gaussian Processes, LLM Expert Elicitation for Bayesian Networks, Moderation Analysis, Natural Transformations, Factor Copula Application S&P 100, Generalized Synthetic Control Method, Local Average Treatment Effects, Design of Dynamic Response Models, Schrödinger Equation and Time Evolution). No existing gaps covered this run. Frontmatter fixes: added `date_updated: 2026-06-29` to all 9 notes; added `folder` to LLM Expert Elicitation, Moderation Analysis, Natural Transformations, Design of Dynamic Response Models; added `source` wikilink to Moderation Analysis. Fixed broken wikilink `[[Bayesian Non-parametric Causal Inference]]` → `[[Nonparametric Causal Inference]]` in Moderation Analysis. Cross-links added: LLM Expert Elicitation ↔ NOTEARS Overview + DAG Structure Learning Problem (expert elicitation vs. algorithmic discovery bridge); LATE — added [[Potential Outcomes Framework]] and [[Metalearners for CATE]] to See Also; Schrödinger Equation — added [[Quantum Entanglement]] to See Also; Moderation Analysis — added See Also section (Spurious Association, Bayesian Linear Regression, GLMs, Nonparametric Causal Inference, Hierarchical Models); Natural Transformations — added [[Limits and Colimits/General Limits]] to See Also (cones as natural transformations); Design of Dynamic Response Models — added See Also section with cross-vault links (Bayesian Structural Time-Series, HSGP, Instrumental Variables, Method of Simulated Moments). Added gaps #28 (Mediation Analysis / Natural Direct/Indirect Effects) and #29 (GARCH and Conditional Heteroscedasticity). Gaps #21 (BN Foundations), #27 (Monads), #8 (Factor/Vine Copulas) reinforced by this run's notes. |
| 2026-06-22 | Run 11: reviewed 9 notes (Practical Issues in Simulation Estimation, QFT Overview, Units and Counits, Multi-Factor and Block Dependence Structures, Price and Distribution Effects, Method of Simulated Moments, Markets Data and Sales Drivers, Spurious Association and Confounds, Regression and the CEF). Gaps #6 (SBC), #14 (Bayesian MMM), #19 (Staggered DiD) marked 🍂 covered — all now have dedicated note clusters. Gaps #8 (Factor Copulas) and #9 (Causal Structure Learning) updated to 🌿 still relevant: factor copulas now well-covered, vine copulas absent; NOTEARS covered, PC/GES absent. Frontmatter fixes: added `date_updated: 2026-06-22` to all 9 notes; added `folder` to Units and Counits, Price and Distribution Effects, Markets Data and Sales Drivers; added `date_ingested` to Price and Distribution Effects and Markets Data. Cross-links added: Practical Issues ↔ Brock-Mirman SMM ↔ SMM Estimation of Factor Copulas; QFT Overview ↔ Wave Function and Hilbert Space ↔ Uncertainty Principle ↔ Quantum Entanglement (within Physics folder) + cross-links to Theoretical Physics parallel notes (Standard Model and Gauge Groups, QFT Overview flat); Units and Counits ↔ Cartesian Closed Categories; Multi-Factor ↔ Dependence Measures for Copulas ↔ Factor Analysis and PPCA ↔ Copula Estimation; Price and Distribution ↔ Discrete Choice Models ↔ Parameter Estimation in Market Response; Method of MSM ↔ Brock-Mirman SMM ↔ SMM Estimation of Factor Copulas; Markets Data ↔ Bayesian Media Mix Modeling Overview; Spurious Association ↔ Regression and the CEF (bidirectional). Added gaps #25 (ABM Calibration via SMM/II), #26 (Quantile Treatment Effects), #27 (Monads and Monadicity). |
| 2026-06-15 | Run 10: reviewed 10 notes (s-Separation in Summary DAGs, Uncertainty Principle, BN Construction Methods Comparison, Local Linear Trend and Seasonality, Hilbert Space Gaussian Processes, Spurious Association and Confounds, Modeling as Software Development, Market Share Models, Functors and Limits, Time-Varying Treatments and G-computation). No existing gaps newly covered this run. Frontmatter fixes: added `date_updated: 2026-06-15` to all 10 notes; added `folder` to HSGP, Market Share Models, Functors and Limits; added `source:` field (wikilink) to HSGP; fixed `source_location` in Spurious Association and Confounds (Ch.9 → Ch.5); added missing H1 title header to Modeling as Software Development. Cross-links added: s-Separation ↔ Directed Acyclic Graphs; BN Construction Methods ↔ Directed Acyclic Graphs ↔ LLM Expert Elicitation (completing the BN trilogy); Local Linear Trend ↔ Single Marketing Time Series (state-space↔ARIMA bridge); HSGP — added full See Also section linking to Local Linear Trend and Seasonality ↔ Bayesian Structural Time-Series Model; Spurious Association ↔ Directed Acyclic Graphs (fork/pipe/collider → DAG formalization); Modeling as Software Development ↔ Garden of Forking Paths (version control as forking path defense); Market Share Models ↔ Discrete Choice Models (MNL/logit bridge MRM↔Econometrics) ↔ Monsters and Mixtures (heterogeneous MCI→latent segments); Functors and Limits ↔ Products and Equalizers; Time-Varying Treatments ↔ Bayesian Propensity Score Weighting (IPW-MSM connection). Added gaps #23 (Marginal Structural Models / Bayesian Bootstrap), #24 (Random Coefficients Logit / BLP Demand Estimation). Gaps #13 (State-Space/Kalman), #18 (DTRs), #21 (BN Foundations) reinforced by this run's notes. |
| 2026-06-28 | Run 12 (gap-filling ingest): researched, downloaded, and ingested 5 papers covering open gaps across the user-prioritised Causal / Bayesian / Econometrics-marketing themes. **Gaps #1, #7, #12, #20, #24 marked 🍂 covered.** New note clusters (26 notes + 5 leaf indexes): #20 Horseshoe → `Bayesian Statistics/Regression Models/Shrinkage Priors/` (Piironen & Vehtari 2017); #12 Empirical Bayes → `Bayesian Statistics/Inference Fundamentals/Empirical Bayes/` (Efron, *Large-Scale Inference* Ch. 1); #1 Propensity Score Matching → `Econometrics/Identification Strategies/Propensity Score Matching/` (Stuart 2010); #7 Randomization Inference → `Econometrics/Foundations/Randomization Inference/` (Wu & Ding 2021); #24 BLP Demand → `Econometrics/Extensions/BLP Demand Estimation/` (Conlon & Gortmaker 2020, PyBLP). Updated parent indexes (Regression Models, Inference Fundamentals, Identification Strategies, Foundations, Extensions) with sub-topic routing entries. NOTE: gap #22 (Bass Diffusion) was targeted but no legal open-access PDF could be obtained (Management Science / Journal of Marketing paywalled, author site offline) — left open for a future run. Ran vault-repair afterward to verify links and frontmatter. |
| 2026-06-28 | Run 13 (gap-filling ingest): researched, downloaded, and ingested 6 papers spanning new themes (Category Theory, Research Methodology, Causal Discovery, Time Series, ABM/UQ, Dependence Modeling). **Gaps #3, #8, #9, #10, #13, #27 marked 🍂 covered** (#8 and #9 were 🌿 still relevant — vine copulas and PC/GES were the remaining holes, now filled). New note clusters (30 notes + 6 leaf indexes): #27 Monads → `Category Theory/Monads/` (Riehl, *Category Theory in Context* Ch. 5 — note: Leinster's book has no monads chapter, so Riehl was used instead); #3 Pre-registration → `Research Methodology/Pre-registration and Open Science/` (Nosek et al. 2018); #9 Causal discovery PC/GES → `Causal Discovery/Constraint and Score-Based Discovery/` (Glymour, Zhang & Spirtes 2019); #13 State-space/Kalman → `Bayesian Statistics/Causal Inference/Time Series Causal Inference/State-Space and Kalman Filter/` (Särkkä 2013); #10 Global sensitivity → `Agent-Based Modeling/Calibration and Validation/Sensitivity Analysis/` (GSA Methods Review 2024); #8 Vine copulas → `Econometrics/Dependence Modeling/Vine Copulas/` (Aas 2016). Updated 6 parent indexes with sub-topic routing. Fixed non-standard `[[../...]]` relative wikilinks in the new clusters to vault-root-relative paths. Ran vault-repair afterward (no broken links; added reciprocal backlinks from anchor notes). Remaining open gaps: #11, #15, #16, #17, #18, #21, #22, #23, #25, #26. |
| 2026-06-28 | Gap #1 (Propensity Score Matching) marked 🍂 covered. Searched arXiv, NBER, PMC, and academic homepages for Rosenbaum & Rubin (1983), Imbens (2004), Stuart (2010) — all freely available but blocked by session network policy. Created synthesis survey `raw/PSM-Rosenbaum-Rubin-Stuart-Survey.md` from training knowledge of the papers. Created 3 notes in `Econometrics/Identification Strategies/`: [[Propensity Score Matching - Overview]] (balancing theorem, strong ignorability, ATT vs ATE, PSM vs IPW, matching workflow, why matching fails for activity bias), [[Matching Algorithms and Caliper]] (NN greedy, caliper $\delta=0.2\sigma_{\text{logit}}$, optimal/full matching, subclassification, Mahalanobis, MatchIt R code), [[Covariate Balance and Matching Diagnostics]] (SMD, love plot, overlap plot, variance ratio, KS, Rubin 2001 criteria, cobalt R code). Updated Identification Strategies _Index.md (16→19 notes) and Econometrics _Index.md (48→51 notes). |
| 2026-08-31 | Run 21: reviewed 10 notes (Bayesian Workflow - Overview, Standard Errors and Clustering, Hilbert Space Gaussian Processes, Within-Between Persons Distinction - Overview, LLM Expert Elicitation for Bayesian Networks, Agent Decision Rules and Bounded Rationality, Synthetic Control, The SBC Algorithm, Adjunctions via Initial Objects, Do-Calculus in Summary Causal DAGs). No existing gaps newly covered this run. Frontmatter fix: added `folder: "Category Theory/Adjunctions"` to Adjunctions via Initial Objects. Cross-links added: Agent Decision Rules → [[Heterogeneity in Agent Models]] + [[Emergent Phenomena in ABM]] + [[Discrete Choice Models]] (cross-domain ABM↔econometrics bridge via logit rule); The SBC Algorithm → [[Model Checking]] + [[Approximate Bayesian Computation for ABMs]] (simulation-based validation analogue across domains); Within-Between Persons Distinction - Overview → [[Time-Varying Treatments and G-computation]] (Claim 2 on time-varying confounders leads directly to g-computation); Bayesian Workflow - Overview → [[Simulation-Based Calibration - Overview]] (SBC as the concrete tool for step 4); Do-Calculus in Summary Causal DAGs → [[General Structure of Bayesian CI]] + [[Propensity Score in Bayesian CI]] + [[Frequentist Causal Estimation]] (identification results feed estimation methods). Added gaps #50 (General Bootstrap Methods), #51 (Causal Effect Identification Algorithms / ID Algorithm), #52 (Bounded Rationality and Behavioral Economics Foundations). Gaps #9 (Causal Structure Learning: PC/GES), #21 (BN Foundations), #43 (Spectral Analysis) reinforced by this run's notes. |
| 2026-09-21 | Run 24: reviewed 10 notes (The Selection Problem, Design of Static Response Models, Copula Estimation, Synthetic Control, Frequentist Causal Estimation, Code Prompts for Causal Structure, Yoneda Lemma, Factor Copula Application - S&P 100 and Systemic Risk, Approximation Methods, Optimal Marketing Decisions and Forecasting). No existing gaps newly covered this run. Formatting fixes: corrected broken wikilink `[[Bayesian moderation analysis]]` → `[[Moderation Analysis]]` in Design of Static Response Models. Cross-links added: Approximation Methods — expanded See Also with `[[HMC and Stan in Practice]]`, `[[Introduction to Bayesian Computation]]`, `[[Bayesian Workflow - Overview]]`, `[[Hilbert Space Gaussian Processes]]`; Optimal Marketing Decisions and Forecasting — added new `## See Also` section linking `[[ROAS, mROAS, and Optimal Media Mix]]`, `[[Bayesian Estimation and Priors for MMM]]`, `[[MMM Model Selection and Application]]`, `[[Activity Bias in Advertising]]`, `[[Bayesian Workflow - Overview]]`; Factor Copula Application — added `[[Bayesian Copula Estimation]]` and `[[Dependence Measures for Copulas]]` to See Also; Copula Estimation — added `[[Factor Copulas - Overview]]` and `[[Factor Copula Application - S&P 100 and Systemic Risk]]` to See Also (cross-linking bivariate Bayesian copula to high-dimensional factor copula cluster); Code Prompts for Causal Structure — added `[[DAG Structure Learning Problem]]` and `[[NOTEARS - Overview]]` to See Also (data-driven vs. LLM-based causal structure elicitation); Yoneda Lemma — added `[[Adjoint Functors]]` and `[[Units and Counits]]` to See Also (Yoneda bijection ↔ adjunction unit correspondence). Added gaps #58 (Systemic Risk Measures: MES, CoVaR, SRISK) and #59 (Multi-Touch Attribution). Gaps #29 (GARCH), #31 (EVT), #17 (LKJ Distribution), #56 (INLA) reinforced by this run's notes. |
| 2026-09-14 | Run 23: reviewed 9 notes (Canonical Quantization of Fields, Yoneda Lemma, Differences-in-Differences, Single-Parameter Models, Factor Copula Construction, NOTEARS - Overview, Response Models for Marketing Management, MCMC Inference for CausalImpact, Fitting and Validating Computation). No existing gaps newly covered this run. Frontmatter fixes: added `folder: "Category Theory/Representables"` to Yoneda Lemma; added `source/ingested` and `topic/copulas` tags to Factor Copula Construction (quoted title); added `date_ingested`, `folder`, `source/ingested` tag to Response Models for Marketing Management; renamed `## Cross-Links` → `## See Also` in Response Models for Marketing Management. H1 heading added to Fitting and Validating Computation (body was missing the `# Title` line). Cross-links added: Yoneda Lemma — fixed "In Adjunctions" to wikilink `[[Adjoint Functors\|Adjunctions]]` with explanation of how the unit $\eta_A$ arises from the Yoneda bijection; MCMC Inference for CausalImpact — added `[[Brodersen 2015 - Overview]]`, `[[CausalImpact Empirical Application]]`, `[[Fitting and Validating Computation]]`, `[[MCMC Basics]]` to See Also; Factor Copula Construction — added `[[Factor Copula Application - S&P 100 and Systemic Risk]]`, `[[SMM Copula Asymptotic Theory]]`, `[[Copula Estimation]]` to See Also; Fitting and Validating Computation — added `[[Simulation-Based Calibration - Overview]]` and `[[Interpreting SBC Histograms]]` to See Also. Added gaps #56 (INLA and Latent Gaussian Models) and #57 (Heckman Selection Model and Control Function Approach). Gaps #13 (State-Space/Kalman), #9 (Causal Structure Learning: PC/GES), #20 (Horseshoe Priors) reinforced by this run's notes. |
| 2026-09-07 | Run 22: reviewed 10 notes (ABM Validation Challenges, Standard Errors and Clustering, Code Prompts for Causal Structure, Causal Model - Cause Precondition Effect, Wave Function and Hilbert Space, Matching Algorithms and Caliper, Power Analysis and Sample Size, Spatial Models - BYM, Brock-Mirman Model - SMM Estimation Exercise, Adjunctions via Initial Objects). No existing gaps newly covered this run. Factual/LaTeX fix: corrected `$\mathcal{H} = L^2(\mathbb{C})$` → `$\mathcal{H} = L^2(\mathbb{R})$` in Wave Function and Hilbert Space (wavefunctions are square-integrable complex-valued functions on ℝ, not ℂ). Frontmatter fix: changed `depends_on: []` → `depends_on: ["[[Directed Acyclic Graphs]]"]` in Causal Model - Cause Precondition Effect. Cross-links added: ABM Validation Challenges → [[Approximate Bayesian Computation for ABMs]] (ABC calibration inherits the plausibility-standard logic; simulation output distributions compared to observed data); Standard Errors and Clustering → [[Bayesian Difference in Differences]] (Bayesian posterior inference propagates group-level uncertainty that cluster-robust SEs address frequentistically); Code Prompts for Causal Structure → [[NLP Causal Extraction Methods]] (code prompts as alternative to NLP pipeline) + [[BN Construction Methods Comparison]] (situates code-prompt elicitation in BN construction taxonomy); Causal Model - Cause Precondition Effect → [[Code Prompts for Causal Structure]] (both encode explicit cause-effect structure; GUI workshop vs. LLM prompt engineering); Wave Function and Hilbert Space → [[Quantum Mechanics - Mathematical Formalism]] + [[Quantum Mechanics - Overview]] + [[Quantum Field Theory - Overview]] (cross-linking Physics/Foundations to Theoretical Physics subfolder); Matching Algorithms and Caliper → [[Conditional Independence Assumption]] (identifying assumption matching satisfies; CIA plausibility motivates caliper/common-support choices) + [[Sensitivity Analysis in Observational Studies]] (Rosenbaum bounds as post-match robustness) + [[Nonparametric Causal Inference]] (BART-BCF as nonparametric alternative); Power Analysis and Sample Size → [[Multiple Comparisons - Bayesian Perspective]] (Bayesian approach to FDR; sample-size question of how many tests to run); Spatial Models - BYM → [[Model Checking]] (posterior predictive checks for BYM; overdispersion and spatial residual patterns via replicated data); Brock-Mirman SMM Exercise → [[ABM Calibration Overview]] (SMM framework applies directly to ABM calibration) + [[Approximate Bayesian Computation for ABMs]] (ABC as Bayesian counterpart to SMM for simulation calibration); Adjunctions via Initial Objects → [[Synthesis/Adjoints and Limits]] (limits as right adjoints to diagonal; terminal-cone characterisation derived here) + [[Representables/Yoneda Lemma]] (representable analogue of initial-object/comma-category perspective). Added gaps #53 (Spatial Econometrics and Moran's I), #54 (Bayesian Sample Size Determination and Design Analysis), #55 (Fuzzy Regression Discontinuity and Regression Kink Design). |
| 2026-08-24 | Run 20: reviewed 10 notes (ABM Methodology and Principles, Xu 2016 - Overview, s-Separation in Summary DAGs, Tail Dependence in Factor Copulas, Research Questions in Econometrics, Multiple Testing Corrections, HMC and Stan in Practice, Bayesian Propensity Score Weighting, Limits in Presheaf Categories, Indirect Inference). No existing gaps newly covered this run. Frontmatter fixes: added `date_updated: 2026-08-24` to all 10 notes; added `folder: "Category Theory/Synthesis"` to Limits in Presheaf Categories; fixed `depends_on` in Limits in Presheaf Categories (path-prefixed wikilinks → bare note names); fixed `used_by` in Limits in Presheaf Categories (same); removed `[[raw/StatRethink-Bayes.pdf]]` from `depends_on` in HMC and Stan in Practice (raw PDFs should not be in depends_on); removed dead `[[Q - Handling Multiple Comparisons...]]` and `[[Q - Common Pitfalls...]]` wikilinks from `used_by` in Multiple Testing Corrections. Cross-links added: HMC and Stan in Practice → [[SBC Case Studies]] + [[Simulation-Based Calibration - Overview]] (NUTS passes where ADVI fails); Tail Dependence in Factor Copulas → [[Dependence Measures for Copulas]] + [[SMM Estimation of Factor Copulas]] (SMM uses quantile-dep. as targets) + fixed broken `[[../_Index\|Econometrics]]` → `[[Econometrics/_Index\|Econometrics]]`; Bayesian Propensity Score Weighting → [[Propensity Score Matching - Overview]] + [[Covariate Balance and Matching Diagnostics]] + [[General Structure of Bayesian CI]]; Limits in Presheaf Categories — updated See Also (bare note links + added [[Yoneda Lemma]] + [[Adjoint Functor Theorems]]); ABM Methodology and Principles → [[ABM Calibration Overview]] + [[ABM in Marketing Strategy]]; Indirect Inference → [[ABM Calibration Overview]] + [[HM-ABC Calibration Framework]] (gap #25 bridge); Research Questions in Econometrics → [[Propensity Score Matching - Overview]] + [[Difference-in-Differences with Multiple Time Periods - Overview]]; Xu 2016 → [[Difference-in-Differences with Multiple Time Periods - Overview]] (staggered DiD as IFE-level companion); s-Separation in Summary DAGs → [[NOTEARS - Overview]] (structure learning outputs → summarization pipeline). Added gaps #48 (Kan Extensions) and #49 (TMLE). |
| 2026-08-17 | Run 19: reviewed 10 notes (Differences-in-Differences, Advertising and Promotion Effects, Propensity Score Matching - Overview, Mostly Harmless Econometrics - Overview, Synthetic Control Bias Theory, Frequentist Causal Estimation, Quantum Mechanics - Overview, Omitted Variables Bias, Model Selection and Exploratory Analysis, Behavioral Primitives and Thresholds). No existing gaps newly covered this run. Frontmatter fixes: added `folder: "Econometrics/Identification Strategies"` to Mostly Harmless Econometrics - Overview; changed `date_created` → `date_ingested` in Advertising and Promotion Effects and Model Selection and Exploratory Analysis; added `folder: "Market Response Models/Empirical Findings and Applications"` to Advertising and Promotion Effects. Fixed broken wikilink `[[Conditional Expectation Function\|CEF]]` → `[[Regression and the CEF\|CEF]]` in Mostly Harmless Econometrics - Overview. Cross-links added: Differences-in-Differences → [[Difference-in-Differences with Multiple Time Periods - Overview]] (new See Also entry for staggered DiD); Propensity Score Matching → [[Sensitivity Analysis in Observational Studies]] (Rosenbaum bounds as post-match robustness check); Frequentist Causal Estimation → [[Propensity Score Matching - Overview]] (matching as the paired-unit alternative to weighting); Behavioral Primitives → [[Population Initialization and Parameter Sensitivity]] + [[Uncertainty Quantification for ABM Calibration]] (BP thresholds as calibration targets); Omitted Variables Bias → [[Directed Acyclic Graphs]] + [[DAGs and Causal Identification]] + [[Table 2 Fallacy]] + [[Spurious Association and Confounds]] (DAG identification connects OVB to the formal causal framework); Quantum Mechanics - Overview → structured Physics subfolder counterparts ([[Physics/Foundations/Wave Function and Hilbert Space]], [[Physics/Foundations/Schrödinger Equation and Time Evolution]], [[Physics/Foundations/Uncertainty Principle]], [[Physics/Foundations/Quantum Entanglement]]); Mostly Harmless Econometrics - Overview → [[Regression Discontinuity Designs]] + [[Synthetic Control]] (completing the MHE identification strategy set); Advertising and Promotion Effects → [[Bayesian Media Mix Modeling - Overview]] + [[Shape (Saturation) Effects]] + [[ROAS, mROAS, and Optimal Media Mix]] (bridging empirical generalizations → Bayesian MMM workflow). Added gaps #45 (Event Study Designs and Pre-Trend Testing), #46 (Causal Forests and Generalized Random Forests / GRF), #47 (Synthetic Difference-in-Differences / SDiD). Gaps #7 (Permutation Inference), #40 (DML), #44 (Entropy Balancing) reinforced by this run's notes. |
| 2026-08-10 | Run 18: reviewed 9 notes (Network Topology Effects on Diffusion, Instrumental Variables and Principal Stratification, Colimits, Quantum Field Theory - Overview, Yamashita 2020 - Overview, Covariate Balance and Matching Diagnostics, Factor Copula Application S&P 100, Hilbert Space Gaussian Processes, Word of Mouth Mechanisms). No existing gaps newly covered this run. Frontmatter fixes: added `date_updated: 2026-08-10` to 7 notes missing it (IV and Principal Stratification, Colimits, QFT Overview, Yamashita 2020, Covariate Balance, Factor Copula Application, Word of Mouth Mechanisms); added `folder: "Category Theory/Limits and Colimits"` to Colimits. Fixed broken relative-path wikilink `[[../_Index\|Econometrics]]` → `[[Econometrics/_Index\|Econometrics]]` in Factor Copula Application. Cross-links added: IV and Principal Stratification — inlined wikilink on "2SLS estimator" → `[[Frequentist Causal Estimation]]`, added `[[Frequentist Causal Estimation]]` and `[[Metalearners for CATE]]` to See Also; Covariate Balance — added `[[Sensitivity Analysis in Observational Studies]]` to See Also (complement: matching diagnostics check design, sensitivity analysis checks robustness post-match); Word of Mouth Mechanisms — added `[[Network Topology Effects on Diffusion]]` to See Also (WOM drives the two-wave adoption patterns; closing the bidirectional link). Added gaps #42 (Weak Instruments and First-Stage Diagnostics), #43 (Spectral Analysis and Frequency-Domain Methods for Time Series), #44 (Entropy Balancing and Overlap Weighting). |
| 2026-08-03 | Run 17: reviewed 10 notes (Parameter Estimation in Market Response, Synthetic Control Extensions, Behavioral Primitives and Thresholds, History Matching for ABMs, Within-Between Persons Causal Inference, Frequentist Causal Estimation, Directed Acyclic Graphs, Network Topology Effects on Diffusion, Synthetic Control Bias Theory, Data Collection Models). No existing gaps newly covered this run. Frontmatter fixes: added `date_updated: 2026-08-03` to all 10 notes; fixed source path in History Matching for ABMs (`Research/Agent-Based Modeling/raw/…` → `Agent-Based Modeling/raw/…`); removed nonexistent `[[Q - Uncovering Causal Estimates from Non-Experimental Data]]` from `used_by` in Frequentist Causal Estimation; fixed broken wikilink `[[Experimental Design for ABMs]]` → `[[Population Initialization and Parameter Sensitivity]]` in History Matching for ABMs; fixed broken See Also link `[[Bayesian Propensity Scores and IPW]]` → `[[Bayesian Inverse Probability Weighting]]` + `[[Bayesian Inverse Probability Weighting]]` in Frequentist Causal Estimation. Cross-links added: Parameter Estimation in Market Response → [[Bayesian Estimation and Priors for MMM]] (HB shrinkage ↔ MMM hierarchical priors); Frequentist Causal Estimation → [[Metalearners for CATE]] (DR estimator ↔ DR-learner); Within-Between Persons Causal Inference → [[Standard Errors and Clustering]] + [[Cross-Lagged and Dynamic Panel Models]] (new See Also entries); Network Topology Effects on Diffusion → [[Opinion Leaders and Social Influence]] + [[Word of Mouth Mechanisms]] (new See Also entries); Data Collection Models → [[Frequentist Causal Estimation]] + [[Propensity Score Matching - Overview]] (new See Also entries). Added gaps #39 (Design of Computer Experiments / LHS), #40 (Double/Debiased Machine Learning / DML), #41 (Granovetter Threshold Models / Social Tipping Points). Gaps #10 (Global Sensitivity Analysis), #22 (Bass Diffusion Model), #35 (Regularization-Induced Confounding) reinforced by this run's notes. |
| 2026-07-27 | Run 16: reviewed 9 notes (Model Selection and Exploratory Analysis, Overfitting and Information Criteria, Factor Analysis and PPCA, Asymptotics and Frequentist Connections, Estimands in Longitudinal Research, Modeling as Software Development, Nonparametric Models Overview, Carryover (Adstock) Functional Forms, SMM Copula Asymptotic Theory). No existing gaps newly covered this run. Frontmatter fixes: added `folder` to Model Selection and Exploratory Analysis and Factor Analysis and PPCA; added `date_updated: 2026-07-27` to all 9 notes; added `aliases` to Factor Analysis and PPCA; fixed broken source path `[[Research/Research Methodology/raw/rohrer-murayama-2023.pdf]]` → `[[Research Methodology/raw/rohrer-murayama-2023.pdf]]` in Estimands in Longitudinal Research; removed `[[raw/BayesWorkflow.pdf]]` from `depends_on` in Modeling as Software Development (raw PDFs should not be in depends_on). Cross-links added: Model Selection and Exploratory Analysis → [[Bayesian Workflow - Overview]] + [[Forking Paths and Bayesian Approaches]] + [[MMM Model Selection and Application]] + [[Researcher Degrees of Freedom]] (new See Also section); Overfitting and Information Criteria → [[Model Selection and Exploratory Analysis]]; Factor Analysis and PPCA → [[Confirmatory Factor Analysis and SEM]] + [[Monsters and Mixtures]] + [[Hierarchical Linear Models]] + [[Dependence Measures for Copulas]]; Estimands in Longitudinal Research → [[Table 2 Fallacy]] + [[Survival Analysis]]; Modeling as Software Development → [[Simulation-Based Calibration - Overview]]; Nonparametric Models Overview → [[Factor Analysis and PPCA]] + [[Hilbert Space Gaussian Processes]] + [[Spatial Models - BYM]] + [[Monsters and Mixtures]] + [[Nonparametric Causal Inference]]; Carryover (Adstock) Functional Forms → [[Design of Dynamic Response Models]]; SMM Copula Asymptotic Theory → [[Factor Copulas - Overview]] + [[Indirect Inference]]. Added gaps #37 (Bayesian Model Averaging and Stacking) and #38 (Sparse GP Approximations / Inducing Points). Gaps #29 (GARCH), #33 (Variational Inference), #16 (Latent Class Models) reinforced by this run's notes. |
| 2026-07-20 | Run 15: reviewed 10 notes (Survival Analysis, Nonparametric Causal Inference, Consumer Utility Function Components, Identifying Assumptions for Staggered DiD, Moderation Analysis, Interpreting SBC Histograms, SBC Case Studies, Li et al 2022 - Overview, Bayesian Inverse Probability Weighting, Instrumental Variables). No existing gaps newly covered this run. Frontmatter fixes: added `folder` and `source` fields to Nonparametric Causal Inference. Fixed broken wikilinks: `[[Difference in differences\|DiD]]` → `[[Differences-in-Differences\|DiD]]` in Nonparametric Causal Inference (table row); `[[Bayesian Propensity Scores and IPW]]` → `[[Bayesian Inverse Probability Weighting]]` + `[[Bayesian Inverse Probability Weighting]]` in Li et al 2022 - Overview; same link fixed in Dream/_Index.md gap #1 text. Fixed structure of Moderation Analysis: removed duplicate Connections/See Also sections (links appeared in both; consolidated into single See Also). Cross-links added: Nonparametric Causal Inference → [[Bayesian Inverse Probability Weighting]] + [[Propensity Score Matching - Overview]] + [[General Structure of Bayesian CI]]; Moderation Analysis → [[Metalearners for CATE]] (See Also); SBC Case Studies → [[Approximation Methods]] + [[Spatial Models - BYM]] + [[Bayesian Workflow - Overview]] (See Also); Bayesian Inverse Probability Weighting — updated `used_by` to include Li et al 2022 + General Structure of Bayesian CI; added both to See Also; Interpreting SBC Histograms → [[Bayesian Workflow - Overview]] (See Also); Survival Analysis → [[Time-Varying Treatments and G-computation]] + [[Estimands in Longitudinal Research]] + [[Hierarchical Models]] (frailty) (See Also); Identifying Assumptions for Staggered DiD → [[Bayesian Difference in Differences]] + [[Conditional Independence Assumption]] + [[Regression Discontinuity Designs]] (See Also); Consumer Utility Function Components → [[Carryover Effects and Distributed Lags]] + [[Shape of the Marketing Response Function]] + [[ABM in Marketing Strategy]] (See Also). Added gaps #35 (Regularization-Induced Confounding in High-Dimensional Bayesian CI) and #36 (Causal Survival Analysis and Estimand Controversy around the Hazard Ratio). |
| 2026-07-13 | Run 14: reviewed 9 notes (SBC Case Studies, Cartesian Closed Categories, Abadie 2021 Overview, Standard Errors and Clustering, Rank Statistics and Uniformity, Regression Discontinuity Designs, SMM Estimation of Factor Copulas, Functor Categories, Yoneda Embedding and Consequences). No existing gaps newly covered this run. Frontmatter fixes: added `date_updated: 2026-07-13` to all 9 notes; added `folder` to Cartesian Closed Categories, Functor Categories, Yoneda Embedding and Consequences (all Category Theory notes were missing this field). Cross-links added: SBC Case Studies → [[HMC and Stan in Practice]] + [[Computational Troubleshooting]] (centered/non-centered funnel geometry); Rank Statistics and Uniformity → [[SBC Case Studies]] (empirical demonstration of the uniformity theorem); Cartesian Closed Categories → [[Adjunctions/Units and Counits]] (evaluation map as counit) + [[Synthesis/Adjoints and Limits]]; Functor Categories → [[Adjunctions/Adjoint Functors]] (adjunctions between functor categories); Yoneda Embedding → [[Synthesis/Cartesian Closed Categories]] + [[Adjunctions/Adjoint Functors]] + [[Synthesis/Adjoint Functor Theorems]] (representability and GAFT); Abadie 2021 → [[Generalized Synthetic Control Method]] + [[Difference-in-Differences with Multiple Time Periods - Overview]]; Standard Errors and Clustering → [[Simultaneous Inference via Multiplier Bootstrap]] + [[Identifying Assumptions for Staggered DiD]]; Regression Discontinuity Designs → [[Standard Errors and Clustering]] (cluster at assignment unit) + [[Sensitivity Analysis in Observational Studies]]; SMM Estimation of Factor Copulas → [[Tail Dependence in Factor Copulas]] (why quantile dependence at 0.05/0.10/0.90/0.95 is chosen). Added gaps #32 (RD Bandwidth Selection / Local Polynomial Estimation), #33 (Variational Inference / ADVI / ELBO), #34 (Curry-Howard Correspondence and Type Theory). Gaps #27 (Monads), #29 (GARCH), #31 (EVT) reinforced by this run's notes. |
| 2026-07-06 | Run 13: reviewed 10 notes (Factor Copula Construction, Adjoint Functor Theorems, Asymptotics and Frequentist Connections, Synthetic Control Bias Theory, HM-ABC Calibration Framework, Instrumental Variables, Factor Copulas - Overview, Time-Varying Treatments and G-computation, Sensitivity Analysis in Observational Studies, Code Prompt Aspects Analysis). No existing gaps newly covered this run. Frontmatter fixes: added `date_updated: 2026-07-06` to 9 notes; added `folder: "Category Theory/Synthesis"` to Adjoint Functor Theorems; fixed source path in HM-ABC Calibration Framework (`Research/Agent-Based Modeling/raw/…` → `Agent-Based Modeling/raw/…`); removed `[[raw/BDA3.pdf]]` from `depends_on` in Asymptotics and Frequentist Connections (raw PDFs should not appear as depends_on). Cross-links added: Adjoint Functor Theorems → [[Units and Counits]] (adjunction-monad correspondence; the unit $\eta_A$ from GAFT is the monad unit); Asymptotics and Frequentist Connections → [[Partial Pooling as Multiple Comparisons Correction]] (James-Stein result links Bayesian shrinkage to frequentist asymptotics); HM-ABC Calibration Framework → [[Method of Simulated Moments]] (moment-based ABM calibration bridge; gap #25 connection); Instrumental Variables → [[Synthetic Control]] (primary alternative for panel settings without valid instruments); Factor Copulas - Overview → [[Dependence Measures for Copulas]] (rank statistics used as SMM targets); Sensitivity Analysis in Observational Studies → [[Propensity Score Matching - Overview]] + [[Nonparametric Causal Inference]] (sensitivity analysis reported alongside PSM/BART estimates); Synthetic Control Bias Theory → [[Generalized Synthetic Control Method]] (GSC estimates the latent factors explicitly where SC matches on them implicitly); Code Prompt Aspects Analysis → [[LLM Causal Reasoning Tasks]] (taxonomy of tasks that the intervention study evaluates). Added gaps #30 (Partial Identification / Manski Bounds) and #31 (Extreme Value Theory / Tail Risk). Gaps #7 (Permutation Inference), #8 (Factor/Vine Copulas), #12 (Empirical Bayes), #25 (ABM+SMM), #27 (Monads) reinforced by this run's notes. |
