---
title: Applied Bayesian Model Families - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/causal-sensitivity
generated: true
date_updated: 2026-12-04
---

# Applied Bayesian Model Families - Learning Path

> [!summary]
> A reading order for the 369 notes of [[Research/Applied Bayesian Model Families/_Index|Applied Bayesian Model Families]], in 8 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Hierarchical Models]] (Bayesian Statistics) — needed by 16 notes
- [[Decision Analysis]] (Bayesian Statistics) — needed by 9 notes
- [[HMC and Stan in Practice]] (Bayesian Statistics) — needed by 7 notes
- [[Linear-Gaussian State-Space Models]] (Bayesian Statistics) — needed by 7 notes
- [[Efficient MCMC]] (Bayesian Statistics) — needed by 6 notes
- [[Gaussian Process Regression]] (Probabilistic Numerics) — needed by 6 notes
- [[Potential Outcomes Framework]] (Bayesian Statistics) — needed by 5 notes
- [[Monsters and Mixtures]] (Bayesian Statistics) — needed by 4 notes
- [[Nonparametric Models Overview]] (Bayesian Statistics) — needed by 4 notes
- [[Sensitivity Analysis in Observational Studies]] (Bayesian Statistics) — needed by 3 notes
- [[The Kalman Filter]] (Bayesian Statistics) — needed by 3 notes
- [[Discrete Choice Models]] (Econometrics) — needed by 2 notes
- [[Generalized Linear Models]] (Bayesian Statistics) — needed by 2 notes
- [[Hilbert Space Gaussian Processes]] (Bayesian Statistics) — needed by 2 notes
- [[Marginal Likelihood via the Kalman Filter]] (Bayesian Statistics) — needed by 2 notes
- [[MCMC Basics]] (Bayesian Statistics) — needed by 2 notes
- [[Model Building with Latent Variables - Animal Movement]] (Bayesian Statistics) — needed by 2 notes
- [[Normalizing Flows for Variational Inference]] (Bayesian Statistics) — needed by 2 notes
- [[Omitted Variables Bias]] (Econometrics) — needed by 2 notes
- [[Poststratification]] (Bayesian Statistics) — needed by 2 notes
- [[Prior Predictive Checking]] (Bayesian Statistics) — needed by 2 notes
- [[Proper Scoring Rules (CRPS, Log Score, Pinball Loss)]] (Machine Learning and AI) — needed by 2 notes
- [[Variational Inference - Overview]] (Bayesian Statistics) — needed by 2 notes
- [[Acquisition Functions]] (Probabilistic Numerics) — needed by 1 note
- [[Bayesian Optimisation]] (Probabilistic Numerics) — needed by 1 note
- [[Chaos and Phase-Insensitive Statistics]] (Bayesian Statistics) — needed by 1 note
- [[Confirmatory Factor Analysis and SEM]] (Bayesian Statistics) — needed by 1 note
- [[Empirical Bayes Interpretation of Shrinkage]] (Bayesian Statistics) — needed by 1 note
- [[Expected Information Gain]] (Bayesian Experimental Design) — needed by 1 note
- [[From Inference to Decision]] (Bayesian Statistics) — needed by 1 note
- [[James-Stein Estimator]] (Bayesian Statistics) — needed by 1 note
- [[Mean-Field Family and Coordinate Ascent VI (CAVI)]] (Bayesian Statistics) — needed by 1 note
- [[Multi-Armed Bandits and Thompson Sampling - Overview]] (Bayesian Experimental Design) — needed by 1 note
- [[Nonparametric Causal Inference]] (Bayesian Statistics) — needed by 1 note
- [[ODE Filters and Smoothers]] (Probabilistic Numerics) — needed by 1 note
- [[Posterior Predictive Checking]] (Bayesian Statistics) — needed by 1 note
- [[Quantile Regression]] (Econometrics) — needed by 1 note
- [[Random Coefficients Logit Model]] (Econometrics) — needed by 1 note
- [[Reparameterization Trick and Variational Autoencoders]] (Bayesian Statistics) — needed by 1 note
- [[State-Space Models and the Kalman Filter - Overview]] (Bayesian Statistics) — needed by 1 note
- [[Synthetic Likelihood Construction]] (Bayesian Statistics) — needed by 1 note

## Stage 1

### Advanced MCMC and Latent Discrete Models / Betancourt Girolami 2015 - HMC for Hierarchical Models

- [[Betancourt 2015 - Hierarchical Geometry and the Funnel]] — A hierarchical model groups local parameters $\theta_i$ under shared global parameters $\phi$.
- [[Betancourt 2015 - HMC for Hierarchical Models - Overview]] — Betancourt & Girolami (2015, arXiv:1312.0906), *Hamiltonian Monte Carlo for Hierarchical Models*, explain why hierarchical posteriors have funnel geometry whose curvature varies with position, why random-walk Metropolis and Gibbs degrade into random walks on them, and how Euclidean HMC (with non-centred parameterisations and carefully relaxed adaptation) or Riemannian HMC with the SoftAbs metric restores efficient exploration.

### Advanced MCMC and Latent Discrete Models / Hoffman Radul Sountsov 2021 - ChEES-HMC

- [[Hoffman 2021 - ChEES-HMC - Overview]] — Hoffman, Radul & Sountsov (2021), *An Adaptive MCMC Scheme for Setting Trajectory Lengths in Hamiltonian Monte Carlo* (AISTATS, PMLR 130), propose **ChEES-HMC**: plain (non-NUTS) HMC whose maximum trajectory length $T$ is tuned by gradient ascent on the *Change in the Estimator of the Expected Square*, with the same $T$ and a jittered length shared by all chains.
- [[Hoffman 2021 - HMC Background and the GPU Problem for NUTS]] — Reviews HMC (momentum augmentation, leapfrog, Metropolis correction), why step size can be tuned independently of the number of steps, why expected squared jumped distance motivates NUTS, and why NUTS is slow on SIMD hardware.

### Advanced MCMC and Latent Discrete Models / Hoffman Sountsov 2022 - MEADS

- [[Hoffman 2022 - GHMC and Neal Persistent Slice Sampling]] — GHMC partially refreshes the momentum every iteration, $m\leftarrow\sqrt{1-\alpha}\,m+\sqrt{\alpha}\,\xi$, takes one leapfrog step and negates momentum on rejection.

### Advanced MCMC and Latent Discrete Models / Rabiner 1989 - Hidden Markov Models Tutorial

- [[Rabiner 1989 - HMM Tutorial - Overview]] — Rabiner (1989), *A Tutorial on Hidden Markov Models and Selected Applications in Speech Recognition* (Proc.
- [[Rabiner 1989 - Markov Chains, HMM Definition and the Three Problems]] — A first-order Markov chain has transition matrix $A=\{a_{ij}\}$; an HMM adds a hidden state with emission distribution $B$, so the observation is a probabilistic function of the state.

### Applied Latent Models for Public Questions / Bronk Ramsey 2009 - Bayesian Analysis of Radiocarbon Dates

- [[Bronk Ramsey 2009 - Calibration Likelihood and the Calibration Curve]] — A 14C measurement $r_i\pm s_i$ is the likelihood for the sample's true 14C ratio $\rho_i$; the calibration curve $r(t)\pm s(t)$ acts as a prior linking $\rho_i$ to calendar date $t_i$.

### Applied Latent Models for Public Questions / Concept Notes - Life Tables and Replication Forecasting

- [[Concept Note - Forecasting Replication from Published Effects]] — Concept note, no raw source.

### Applied Latent Models for Public Questions / Girosi King 2007 - Understanding the Lee-Carter Mortality Forecasting Method

- [[Girosi King 2007 - Lee-Carter Model Estimation and Forecasting]] — Lee-Carter models log mortality $m_{at}=\alpha_a+\beta_a\gamma_t+\epsilon_{at}$.

### Applied Latent Models for Public Questions / Rizopoulos 2016 - JMbayes Joint Models for Longitudinal and Time-to-Event Data

- [[Rizopoulos 2016 - Joint Model Specification and Posterior]] — Observed data are $(T_i,\delta_i,\mathbf y_i)$.

### Applied Latent Models for Public Questions / Simoiu 2017 - Infra-Marginality and the Threshold Test

- [[Simoiu 2017 - Benchmark and Outcome Tests and the Infra-Marginality Problem]] — The benchmark test compares rates at which groups are treated (searched); the outcome test (Becker) compares success rates (hit rates) of those treated.

### Applied Latent Models for Public Questions / Wiecki 2013 - HDDM Hierarchical Drift-Diffusion Model

- [[Wiecki 2013 - Drift-Diffusion Model and Wiener First-Passage Likelihood]] — The DDM says a decision is noisy accumulation of relative evidence with drift $v$ between two absorbing boundaries separated by $a$, starting at relative bias $z$, plus a non-decision time $t$.

### Bayesian Nonparametrics and Topic Models / Blei 2003 - Latent Dirichlet Allocation

- [[Blei 2003 - Latent Dirichlet Allocation - Overview]] — LDA is a three-level hierarchical Bayesian model in which each document is a random mixture $\theta\sim\text{Dir}(\alpha)$ over $k$ topics and each word is drawn from the topic-word multinomial $\beta_{z}$.

### Bayesian Nonparametrics and Topic Models / Teh 2010 - Dirichlet Process

- [[Teh 2010 - Dirichlet Process - Overview]] — Teh's Encyclopedia of Machine Learning entry defines the Dirichlet process (DP) as a distribution over distributions with Dirichlet-distributed finite-dimensional marginals, then derives its conjugate posterior, the Blackwell-MacQueen urn, the Chinese restaurant process (CRP), the stick-breaking construction and the DP mixture.

### Causal Sensitivity and Mediation / Cinelli Hazlett 2020 - Making Sense of Sensitivity

- [[Cinelli Hazlett 2020 - Making Sense of Sensitivity - Overview]] — Cinelli & Hazlett (JRSS-B 2020) extend the classical omitted-variable-bias (OVB) formula into a sensitivity toolkit for OLS that needs no model of the confounder or of treatment assignment.

### Causal Sensitivity and Mediation / Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion

- [[Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion - Overview]] — Dimitriou, Fong, Tarp, Diaz-Ordaz & Lehmann (arXiv 2026) put a two-task Gaussian process prior (**Causal-ICM**) on the trial's causal response surface $\mu_{\mathrm e}$ and the observational outcome regression $\mu_{\mathrm o}$; their prior correlation $\rho\in[0,1]$ is the sensitivity parameter, and every value of $\rho$ returns a closed-form posterior for the ATE instead of a bound.

### Causal Sensitivity and Mediation / Franks DAmour Feller 2019 - Flexible Sensitivity Analysis

- [[Franks 2019 - Flexible Sensitivity Analysis Without Observable Implications - Overview]] — Franks, D'Amour & Feller (JASA 2020) build a Bayesian-friendly sensitivity analysis for unmeasured confounding from **Tukey's factorization**: the missing potential-outcome distribution is the observed one *tilted* by an unidentified selection function $f(T|Y(t),X)$.

### Causal Sensitivity and Mediation / Imai Keele Yamamoto 2010 - Causal Mediation Analysis

- [[Imai 2010 - Causal Mediation Analysis - Overview]] — Imai, Keele & Yamamoto (Statistical Science 2010) prove that under a **sequential ignorability** assumption the average causal mediation effect (ACME) and average natural direct effects are nonparametrically identified, show that the Baron-Kenny product of coefficients $\beta_2\gamma$ is a causal ACME under that assumption plus no treatment-mediator interaction, give nonparametric estimators, and propose a sensitivity analysis indexed by the correlation $\rho$ between the mediator-model and outcome-model errors.
- [[Imai 2010 - Potential Outcomes Mediation Effects and Sequential Ignorability]] — The causal mediation effect for unit $i$ is $\delta_i(t)=Y_i(t,M_i(1))-Y_i(t,M_i(0))$: hold treatment at $t$, shift the mediator from its control to its treated value.

### Causal Sensitivity and Mediation / Rosenman 2020 - Combining Observational and Experimental Datasets

- [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]] — Rosenman, Basse, Owen & Baiocchi (arXiv 2020) combine a small randomised study (unbiased, high-variance estimates $\hat\tau_r$ of $K$ stratum effects) with a large observational study ($\hat\tau_o$, low-variance but with unknown stratum-level bias $\xi$ from unmeasured confounding).

### Counting the Unobserved / MacKenzie et al 2002 - Site Occupancy with Imperfect Detection

- [[MacKenzie 2002 - Occupancy Model and Likelihood]] — Sites are closed during $T$ visits; a site is occupied with probability $\psi$ and, if occupied, the species is detected on visit $t$ with probability $p_t$ (never falsely detected).

### Counting the Unobserved / Silverman 2020 - Multiple Systems Analysis for Modern Slavery

- [[Silverman 2020 - Multiple Systems Analysis for Modern Slavery - Overview]] — Silverman (JRSS-A 2020; arXiv 1902.06078 "Model fitting in Multiple Systems Analysis for the quantification of Modern Slavery: Classical and Bayesian approaches") reviews how multiple systems estimation (MSE) of the "dark figure" depends on how list interactions are modelled.

### Decisions and Value of Information / Concept Notes - Value of Information and Adaptive Decisions

- [[Value of Information Concept Note - Adaptive Sampling and Acting on a Noisy Belief]] — Concept note, no raw source.

### Decisions and Value of Information / Heath 2015 - Review of Expected Value of Information Methods

- [[Heath 2015 - Review of Expected Value of Information Methods - Overview]] — Heath, Manolopoulou and Baio (2015, arXiv:1507.02513) review how to compute the **Expected Value of Partial Perfect Information (EVPPI)** from a probabilistic sensitivity analysis (PSA) sample.

### Decisions and Value of Information / Hullman 2015 - Hypothetical Outcome Plots

- [[Hullman 2015 - Hypothetical Outcome Plots - Overview]] — Hullman, Resnick and Adar (PLoS ONE 2015, CC BY) introduce **Hypothetical Outcome Plots (HOPs)**, animations that show one draw per frame from a distribution, and test them against error bars and violin plots on 288 Mechanical Turk participants.

### Decisions and Value of Information / Kay 2016 - When-ish is My Bus

- [[Kay 2016 - When-ish is My Bus - Overview]] — Kay, Kola, Hullman and Munson (CHI 2016) design and test uncertainty displays for real-time bus predictions on a phone.

### Decisions and Value of Information / Krause 2008 - Near-Optimal Sensor Placements in Gaussian Processes

- [[Krause 2008 - GP Model and Posterior Variance]] — The field is modelled as a GP with mean $M(\cdot)$ and kernel $K(\cdot,\cdot)$; conditioning on sensors at $A$ gives a Gaussian whose mean and variance are Eqs. (1)-(2).
- [[Krause 2008 - Near-Optimal Sensor Placements in Gaussian Processes - Overview]] — Krause, Singh and Guestrin (JMLR 9, 2008) choose $k$ sensor locations in a Gaussian-process (GP) field by maximising the **mutual information** $I(X_A;X_{V\setminus A})$ between the sensed and unsensed locations.

### Decisions and Value of Information / Vickers 2019 - Step-by-Step Guide to Decision Curve Analysis

- [[Vickers 2019 - Step-by-Step Guide to Decision Curve Analysis - Overview]] — Vickers, Van Calster and Steyerberg (2019, *Diagnostic and Prognostic Research* 3:18, open access CC BY 4.0) explain decision curve analysis (DCA), introduced by Vickers and Elkin (2006), by relabelling its axes: y is **benefit** and x is **preference**.

### Distributional and Constrained Outcomes / Greenacre 2023 - Aitchison Compositional Data Analysis 40 Years On

- [[Greenacre 2023 - Aitchison CoDA 40 Years On - Overview]] — Greenacre, Grunsky, Bacon-Shone, Erb and Quinn (2023) review Aitchison's logratio approach to compositional data (data on the simplex, sum-to-one) 40 years after his 1982 read paper.
- [[Greenacre 2023 - Simplex, Closure and Core CoDA Properties]] — A composition is a non-negative vector divided by its total; it lives on the simplex $S^d$ with $d=D-1$ and only *relative* information is meaningful.

### Distributional and Constrained Outcomes / Ji 2024 - Valid Standard Errors for Bayesian Quantile Regression

- [[Ji 2024 - Valid Standard Errors for Bayesian Quantile Regression - Overview]] — Bayesian quantile regression almost always uses the asymmetric Laplace (AL) distribution as a *working* likelihood because its maximiser equals the Koenker-Bassett estimator.

### Distributional and Constrained Outcomes / Pewsey 2021 - Recent Advances in Directional Statistics

- [[Pewsey 2021 - Directional Statistics - Overview]] — Pewsey and García-Portugués (2021, TEST) review developments in directional statistics since Mardia and Jupp (1999): data on circles (angles, times of day), spheres, tori and cylinders.

### Distributional and Constrained Outcomes / Philip 2020 - Protocol for Probabilistic Extreme Event Attribution

- [[Philip 2020 - Extreme Event Attribution Protocol - Overview]] — Philip et al. (2020) document the eight-step World Weather Attribution (WWA) protocol: analysis trigger, event definition, observed probability and trend, model evaluation, multi-method multi-model attribution, hazard synthesis, vulnerability/exposure, communication.

### Distributional and Constrained Outcomes / Stasinopoulos 2007 - GAMLSS in R

- [[Stasinopoulos 2007 - GAMLSS in R - Overview]] — Stasinopoulos and Rigby (2007) define **GAMLSS** (generalized additive models for location, scale and shape): regression where *every* parameter of a flexible response distribution (mean $\mu$, scale $\sigma$, skewness $\nu$, kurtosis $\tau$) gets its own additive predictor.
- [[Stasinopoulos 2007 - GAMLSS Model Framework]] — A GAMLSS assumes independent observations $y_i \sim f(y_i\mid\mu_i,\sigma_i,\nu_i,\tau_i)$ and gives each distribution parameter its own monotone link and an additive predictor of linear terms plus smooth or random-effect terms.

### Mechanistic and Scientific Models / Chen 2018 - Neural ODEs

- [[Chen 2018 - Neural ODEs - Overview]] — Chen, Rubanova, Bettencourt & Duvenaud (NeurIPS 2018) replace a stack of discrete layers $h_{t+1}=h_t+f(h_t,\theta_t)$ with an ODE $dh/dt=f(h,t,\theta)$ whose right-hand side is a neural net and whose output is a black-box ODE solver.

### Mechanistic and Scientific Models / Chipman 2010 - BART

- [[Chipman 2010 - BART - Overview]] — Chipman, George & McCulloch (2010, *Annals of Applied Statistics* 4(1):266-298) define BART: a sum of $m$ regression trees, each held to be a *weak learner* by a regularization prior, fitted by a Gibbs-style "Bayesian backfitting" MCMC.

### Mechanistic and Scientific Models / Concept Notes

- [[Chaos, Rough Likelihoods and Data Assimilation (Concept Note)]] — Concept note, no raw source (the vault already holds Wood 2010 and its synthetic-likelihood notes; this note links them to the PyMC examples E46 and E47).
- [[Dose-Response with Weather Covariates in Long-Term Field Trials (Concept Note)]] — Concept note, no raw source; dataset facts are from memory and the example description, verify before reuse.

### Mechanistic and Scientific Models / Izmailov 2021 - Bayesian Neural Network Posteriors

- [[Izmailov 2021 - Bayesian Neural Network Posteriors - Overview]] — Izmailov, Vikram, Hoffman & Wilson (ICML 2021) run **full-batch HMC** on modern networks (ResNet-20-FRN on CIFAR, CNN-LSTM on IMDB) across hundreds of TPUs to get near-exact BNN posteriors, then use them as ground truth.

### Mechanistic and Scientific Models / Margossian 2022 - Bayesian Pharmacometrics Stan Torsten

- [[Margossian 2022 - Bayesian Pharmacometrics - Overview]] — Margossian, Zhang & Gillespie (CPT: Pharmacometrics & Systems Pharmacology, 2022; arXiv 2109.10184, "Part I") is a worked tutorial on a full Bayesian workflow for pharmacokinetic/pharmacodynamic (PK/PD) models: a two-compartment oral-dose model, a hierarchical **population** model with allometric scaling, and a nonlinear Friberg-Karlsson PK/PD ODE system, in Stan with the Torsten extension.

### Nowcasting, Small Areas and Polls / Banbura et al 2013 - Now-casting and the Real-Time Data Flow

- [[Banbura 2013 - Mixed Frequency State Space and Mariano-Murasawa Aggregation]] — Specify the model at the highest frequency; low-frequency series are the same latent high-frequency series observed periodically (stocks) or as a weighted sum (flows).
- [[Banbura et al 2013 - Now-casting and the Real-Time Data Flow - Overview]] — Bańbura, Giannone, Modugno & Reichlin (2013, ECB Working Paper 1564; Handbook of Economic Forecasting vol. 2) review now-casting: estimating the present value of a slowly published, low-frequency target (such as GDP) from a ragged, mixed-frequency stream of releases.

### Nowcasting, Small Areas and Polls / Gostic 2020 - Practical Considerations for Measuring Rt

- [[Gostic 2020 - Instantaneous vs Case Reproductive Number and the Three Estimators]] — $R_t$ has two definitions.
- [[Gostic 2020 - Practical Considerations for Measuring Rt - Overview]] — Gostic et al. (2020, *PLoS Comput Biol* 16(12): e1008409) is a methods Perspective on estimating the effective reproductive number $R_t$ from surveillance data.

### Nowcasting, Small Areas and Polls / Linzer 2013 - Dynamic Bayesian Forecasting of Presidential Elections

- [[Linzer 2013 - Dynamic Bayesian Forecasting of Presidential Elections - Overview]] — Linzer (2013, *JASA* 108(501): 124-134) unifies structural (fundamentals) election forecasts with state-level trial-heat polls in one dynamic Bayesian model.
- [[Linzer 2013 - Reverse Random-Walk Model and Priors]] — Poll counts are binomial in a state-day vote share $\pi_{ij}$ whose logit is a slow state trend $\beta_{ij}$ plus a fast national campaign effect $\delta_j$.

### Nowcasting, Small Areas and Polls / McGough 2020 - Nowcasting by Bayesian Smoothing

- [[McGough 2020 - Nowcasting by Bayesian Smoothing - Overview]] — McGough, Johansson, Lipsitch & Menzies (2020, *PLoS Comput Biol* 16(4): e1007735) propose **NobBS**, a Bayesian log-linear chain-ladder nowcast whose weekly "true signal" follows a first-order (geometric) random walk and whose delay distribution has a Dirichlet prior.
- [[McGough 2020 - Reporting Triangle and Chain-Ladder Setup]] — Reported counts form a $T\times D$ reporting triangle $n_{t,d}$: cases with onset in week $t$ reported after delay $d$.

### Nowcasting, Small Areas and Polls / Molina Marhuenda 2015 - sae Small Area Estimation

- [[Molina 2015 - Fay-Herriot Area-Level Model and EBLUP]] — The Fay-Herriot model has a sampling model (direct estimate = truth + noise with known variance $\psi_d$) and a linking model (truth = regression + area effect with variance $A$).
- [[Molina Marhuenda 2015 - sae Small Area Estimation - Overview]] — Molina & Marhuenda (2015, *The R Journal* 7(1): 81-98) describe the `sae` package and, with it, the standard frequentist toolkit for small area estimation (SAE): the Fay-Herriot (FH) area-level model, its spatial and spatio-temporal extensions, the Battese-Harter-Fuller (BHF) unit-level model, and empirical-best estimators for nonlinear targets such as poverty rates.

### Point Processes, Spatial Fields and Networks / Friedman 2000 - Being Bayesian about Network Structure

- [[Friedman 2000 - Bayesian Structure Learning Framework]] — The posterior over structures factorises into per-family scores when the prior satisfies structure modularity, global parameter independence and parameter modularity (Theorem 2.1).

### Point Processes, Spatial Fields and Networks / Hoff 2002 - Latent Space Approaches to Social Network Analysis

- [[Hoff 2002 - Distance and Projection Models]] — Given latent positions $z_i\in\mathbb R^k$, ties are conditionally independent with log-odds $\alpha+\beta^\top x_{ij}-|z_i-z_j|$ (distance model).

### Point Processes, Spatial Fields and Networks / Li 2019 - Graphical Horseshoe Estimator

- [[Li 2019 - Graphical Horseshoe Model and Gibbs Sampler]] — $y_k\sim N(0,\Omega^{-1})$; $\omega_{ii}\propto1$; for $i<j$: $\omega_{ij}\sim N(0,\lambda_{ij}^2\tau^2)$, $\lambda_{ij},\tau\sim C^+(0,1)$, restricted to the positive-definite cone.

### Point Processes, Spatial Fields and Networks / Reinhart 2018 - Self-Exciting Spatio-Temporal Point Processes

- [[Reinhart 2018 - Hawkes Processes and Conditional Intensity]] — A self-exciting process has conditional intensity equal to a background rate plus a sum of triggering kernels centred at past events.

### Point Processes, Spatial Fields and Networks / Riebler 2016 - BYM2 Intuitive Spatial Model

- [[Riebler 2016 - Classical Disease Mapping Models Besag BYM Leroux Dean]] — Disease mapping uses $y_i\mid\theta_i\sim\text{Poisson}(E_i\theta_i)$ with $\log\theta_i=\mu+z_i^\top\beta+b_i$.

### Point Processes, Spatial Fields and Networks / Simpson 2016 - Going Off Grid LGCP Inference

- [[Simpson 2016 - LGCP Likelihood and the Lattice Approximation]] — An inhomogeneous Poisson process has likelihood $\exp\{|\Omega|-\int\lambda\}\prod\lambda(s_i)$; an LGCP puts $\log\lambda=Z$, a Gaussian random field.

### Point Processes, Spatial Fields and Networks / Structure Learning and Phylogenetics Concept Notes

- [[Phylogenetic Regression - Brownian Motion, OU and Pagel Lambda]] — Concept note (no raw source).

### Rankings, Raters and Latent Traits / Burkner 2021 - Bayesian IRT with brms and Stan

- [[Bürkner 2021 - Bayesian IRT with brms Overview]] — Bürkner shows that a wide range of item response theory (IRT) models are multilevel (distributional, optionally non-linear) regressions: 1PL/Rasch, 2PL, 3PL, graded response, partial credit, count, response-time and drift-diffusion models, with covariates, differential item functioning (DIF), hierarchical priors and LOO/Bayes-factor comparison, all fitted by Stan HMC through the brms formula interface.

### Rankings, Raters and Latent Traits / Caron 2012 - Bayesian Inference for Generalized Bradley-Terry Models

- [[Caron 2012 - Bayesian Inference for Generalized Bradley-Terry Models - Overview]] — Caron & Doucet show that Hunter's (2004) MM algorithms for Bradley-Terry (BT), home advantage, ties, team comparisons and Plackett-Luce (PL) are all EM algorithms for a *latent exponential-race* augmentation, and that the same augmentation gives conjugate **Gamma Gibbs samplers** with no Metropolis tuning.

### Rankings, Raters and Latent Traits / Elrod and Keane 1995 - Factor-Analytic Probit Market Structure

- [[Elrod and Keane 1995 - Factor-Analytic Probit Market Structure - Overview]] — Elrod & Keane propose a multinomial probit with a factor-analytic covariance (common factors for market structure plus equal unique variance) estimated from household panel data by simulated moments.

### Rankings, Raters and Latent Traits / Paun 2018 - Comparing Bayesian Models of Annotation

- [[Paun 2018 - Comparing Bayesian Models of Annotation - Overview]] — Paun et al. compare six Bayesian annotation models (pooled MULTINOM, unpooled Dawid-Skene and MACE, partially pooled HIERD&S, ITEMDIFF, LOGRNDEFF) against majority vote on four crowdsourced datasets, along four axes: agreement with gold labels, predictive density, annotator characterization and item difficulty.

## Stage 2

### Advanced MCMC and Latent Discrete Models / Betancourt Girolami 2015 - HMC for Hierarchical Models

- [[Betancourt 2015 - Gibbs, Random-Walk Metropolis and Reparameterisation]] — Random-walk Metropolis and Gibbs explore by transitions tuned to conditional variances, which are much smaller than marginal variances when the target is highly correlated, so they devolve into random walks on hierarchical models (Fig. 3: after 2500 iterations neither chain has explored the marginal of $v$).

### Advanced MCMC and Latent Discrete Models / Hoffman Radul Sountsov 2021 - ChEES-HMC

- [[Hoffman 2021 - Gaussian Autocorrelation Analysis and Trajectory Jitter]] — For HMC on a Gaussian with exact dynamics, first-order autocorrelation is $\cos(t/\sigma_d)$, which cannot be small in all directions for any fixed $t$.

### Advanced MCMC and Latent Discrete Models / Hoffman Sountsov 2022 - MEADS

- [[Hoffman 2022 - Ensemble-Chain Adaptation and Parallelism]] — Letting an MCMC kernel's parameters depend on the current state of the same chain is generally invalid, but letting chain $k$ use parameters computed from the *other* chains preserves the product stationary distribution.
- [[Hoffman 2022 - MEADS - Overview]] — Hoffman & Sountsov (2022), *Tuning-Free Generalized Hamiltonian Monte Carlo* (AISTATS, PMLR 151), propose **MEADS** (Maximum-Eigenvalue Adaptation of Damping and Step-size): an ensemble-chain adaptation (ECA) scheme that sets every tunable parameter of generalised HMC (step size, damping, slice drift, diagonal preconditioner) each iteration from cross-chain statistics, without perturbing the stationary distribution and therefore without any "freeze after warmup".

### Advanced MCMC and Latent Discrete Models / Rabiner 1989 - Hidden Markov Models Tutorial

- [[Rabiner 1989 - Problem 1 - Forward and Backward Algorithms]] — The likelihood $P(O\mid\lambda)=\sum_{\text{all }Q}P(O\mid Q,\lambda)P(Q\mid\lambda)$ needs about $2TN^T$ operations by direct enumeration.

### Applied Latent Models for Public Questions / Bronk Ramsey 2009 - Bayesian Analysis of Radiocarbon Dates

- [[Bronk Ramsey 2009 - Order Constraints and the Uniform Phase Prior]] — Stratigraphic order enters as a Heaviside-type prior $p_H=1$ if the dates are ordered and 0 otherwise.

### Applied Latent Models for Public Questions / Concept Notes - Life Tables and Replication Forecasting

- [[Concept Note - Abridged Life Tables Years of Life Lost and the Counterfactual Path]] — Concept note, no raw source.

### Applied Latent Models for Public Questions / Girosi King 2007 - Understanding the Lee-Carter Mortality Forecasting Method

- [[Girosi King 2007 - Information Loss with One Principal Component]] — Lee-Carter keeps one principal component of the centred log-mortality age profiles.
- [[Girosi King 2007 - Lee-Carter as a Random Walk with Drift]] — The two-stage Lee-Carter model is a multivariate random walk with drift $m_t=m_{t-1}+\psi+\eta_t$ whose error covariance is the restricted $\Sigma_{LC}=\sigma_{rw}^2\psi\psi'/\|\psi\|^2+2\sigma^2I$.

### Applied Latent Models for Public Questions / Rizopoulos 2016 - JMbayes Joint Models for Longitudinal and Time-to-Event Data

- [[Rizopoulos 2016 - Implementation MCMC and Baseline Hazard]] — `jointModelBayes()` takes a separately fitted `lme()` or `glmmPQL()` mixed model plus a `coxph()` object, and samples by random-walk Metropolis (slice sampling for the error precision, Wishart draw for the random-effects precision) with adaptive proposals taken from the separate fits.

### Applied Latent Models for Public Questions / Simoiu 2017 - Infra-Marginality and the Threshold Test

- [[Simoiu 2017 - Threshold Test Generative Model]] — Each stop of a race-$r$ driver by department $d$ draws a signal $p\sim\text{Beta}(\phi_{rd},\lambda_{rd})$, a search occurs iff $p\ge t_{rd}$, and a hit occurs with probability $p$.

### Applied Latent Models for Public Questions / Wiecki 2013 - HDDM Hierarchical Drift-Diffusion Model

- [[Wiecki 2013 - Hierarchical Bayesian Estimation Regression and Model Checking in HDDM]] — HDDM places group-level priors on subject DDM parameters, shrinking sparse subjects toward the group, and samples the joint posterior by MCMC.

### Bayesian Nonparametrics and Topic Models / Arora 2012 - Practical Provable Topic Modeling

- [[Arora 2012 - Practical Provable Topic Modeling - Overview]] — Arora, Ge, Halpern, Mimno, Moitra, Sontag, Wu and Zhu give a topic-model learner that is both provable and practical.

### Bayesian Nonparametrics and Topic Models / Blei 2003 - Latent Dirichlet Allocation

- [[Blei 2003 - LDA Generative Model and Exchangeability]] — Terminology: words (vocabulary items $1..V$ as unit-basis vectors), documents (sequences of $N$ words), corpora ($M$ documents).

### Bayesian Nonparametrics and Topic Models / De Blasi 2015 - Gibbs-Type Priors

- [[De Blasi 2015 - Gibbs-Type Priors - Overview]] — De Blasi, Favaro, Lijoi, Mena and Prunster review Gibbs-type priors: discrete nonparametric priors whose probability of a new value depends on the sample size $n$ and the number of distinct values $k$ but not on the frequencies.

### Bayesian Nonparametrics and Topic Models / Griffiths 2011 - The Indian Buffet Process

- [[Griffiths 2011 - The Indian Buffet Process - Overview]] — Griffiths and Ghahramani derive the Indian buffet process (IBP), a distribution over equivalence classes of sparse binary matrices with $N$ rows and unboundedly many columns, as the $K\to\infty$ limit of a beta-Bernoulli feature model.

### Bayesian Nonparametrics and Topic Models / Teh 2010 - Dirichlet Process

- [[Teh 2010 - DP Definition and Posterior Conjugacy]] — A DP is a random probability measure $G$ whose masses on any finite partition are Dirichlet.
- [[Teh 2010 - Extensions and Reference Map]] — The DP generalises along several axes: a discount parameter (Pitman-Yor), other representations (Polya trees, normalised random measures, Poisson-Kingman, species sampling, stick-breaking priors), dependence across covariates (dependent DP) and groups (hierarchical DP).

### Causal Sensitivity and Mediation / Cinelli Hazlett 2020 - Making Sense of Sensitivity

- [[Cinelli Hazlett 2020 - Traditional OVB and Sensitivity Contours]] — The classical OVB identity says that omitting a confounder $Z$ biases the treatment coefficient by $\hat\gamma\hat\delta$: the confounder's "impact" on the outcome times its "imbalance" across treatment.

### Causal Sensitivity and Mediation / Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion

- [[Dimitriou 2026 - Setup Assumptions and Confounding Bias]] — Two studies, an RCT $\mathcal D_{\mathrm e}$ and an observational study $\mathcal D_{\mathrm o}$, share covariates $X$; a latent $U$ confounds only the observational study.

### Causal Sensitivity and Mediation / Franks DAmour Feller 2019 - Flexible Sensitivity Analysis

- [[Franks 2019 - Identified Sensitivity Parameters and Latent Confounder Pitfalls]] — In a latent-confounder sensitivity model the observed-data distribution depends on the sensitivity parameters, so the data partly *identify* them (Example 1: a binary latent class produces a two-component normal mixture).

### Causal Sensitivity and Mediation / Imai Keele Yamamoto 2010 - Causal Mediation Analysis

- [[Imai 2010 - Identification Compared with Pearl Robins and Principal Strata]] — Assumption 1 gives the same ACME expression as Pearl's (2001) conditions, is easier to interpret, and needs no no-interaction assumption, but cannot condition on observed post-treatment confounders.
- [[Imai 2010 - LSEM Baron-Kenny Interaction and Estimation]] — Under sequential ignorability, Baron & Kenny's product-of-coefficients $\hat\beta_2\hat\gamma$ is a valid ACME estimator, but implicitly assumes $\bar\delta(1)=\bar\delta(0)$ (Assumption 2).

### Causal Sensitivity and Mediation / Rosenman 2020 - Combining Observational and Experimental Datasets

- [[Rosenman 2020 - Setup Assumptions and Bias Structure]] — The paper's setting: an observational study $O$ and an RCT $R$ share a common average effect $\tau_k$ in each of $K$ strata (Assumption 2).

### Counting the Unobserved / MacKenzie et al 2002 - Site Occupancy with Imperfect Detection

- [[MacKenzie 2002 - Simulation Study and Maryland Anuran Results]] — A 243-scenario simulation shows $\hat\psi$ is reasonably unbiased when detection per visit is at least 0.3 and there are at least five visits, but unreliable at low $p$ and $T=2$.
- [[MacKenzie 2002 - Site Occupancy with Imperfect Detection - Overview]] — MacKenzie, Nichols, Lachman, Droege, Royle and Langtimm (2002, *Ecology* 83(8): 2248-2255) show how to estimate the proportion of sites occupied by a species when it can be present yet go undetected.

### Counting the Unobserved / Silverman 2020 - Multiple Systems Analysis for Modern Slavery

- [[Silverman 2020 - Data Sets for Multiple Systems Estimation]] — Four real multi-list data sets drive the whole comparison: UK 2013 potential trafficking victims (6 lists, 2744 cases), Netherlands 2010-2015 (6 lists, 8234 cases), Greater New Orleans 2016 (8 lists, 185 cases) and Kosovo 1999 killings (4 lists, 4400 cases).

### Decisions and Value of Information / Heath 2015 - Review of Expected Value of Information Methods

- [[Heath 2015 - Net Benefit, EVPI and EVPPI Definitions]] — Defines the monetary net benefit of each decision option, the "known-distribution" net benefit $NB_t(\theta)$ that varies with the uncertain parameters, and the EVPPI as the expected gain from learning a parameter subset $\phi$ exactly (Eq. 1).

### Decisions and Value of Information / Hullman 2015 - Hypothetical Outcome Plots

- [[Hullman 2015 - HOP Method and Related Work]] — A HOP animates a finite set of independent draws from a distribution, one per frame.

### Decisions and Value of Information / Kay 2016 - When-ish is My Bus

- [[Kay 2016 - Transit User Survey and Design Requirements]] — From literature and a survey of 172 OneBusAway users the authors derive five design elements: keep a point estimate, add a probabilistic arrival estimate, add arrival status probability, expose or model data freshness, and keep uncertainty *intrinsic* to the encoding so users can apply their own risk tolerance.

### Decisions and Value of Information / Krause 2008 - Near-Optimal Sensor Placements in Gaussian Processes

- [[Krause 2008 - Entropy versus Mutual Information Criteria]] — Minimising the conditional entropy of unsensed locations is equivalent to maximising the entropy $H(X_A)$ of the sensors (D-optimal design); it is NP-hard and pushes sensors to the border because it is indirect.

### Decisions and Value of Information / Vickers 2019 - Step-by-Step Guide to Decision Curve Analysis

- [[Vickers 2019 - Net Benefit and Threshold Probability]] — Net benefit converts false positives into true-positive units at the exchange rate given by the odds of the threshold probability $p_t$.

### Distributional and Constrained Outcomes / Greenacre 2023 - Aitchison Compositional Data Analysis 40 Years On

- [[Greenacre 2023 - Logratios ALR CLR ILR and Log-Contrasts]] — Pairwise logratios (LR), additive logratios (ALR, fixed reference part) and centred logratios (CLR, divide by geometric mean) all have dimension $d=D-1$ and are linear in $\log x$.

### Distributional and Constrained Outcomes / Ji 2024 - Valid Standard Errors for Bayesian Quantile Regression

- [[Ji 2024 - Asymmetric Laplace Working Likelihood]] — Linear quantile regression models $Q_\tau(y\mid x)=x'\beta(\tau)$ and estimates $\beta(\tau)$ by minimising the check loss.

### Distributional and Constrained Outcomes / Pewsey 2021 - Recent Advances in Directional Statistics

- [[Pewsey 2021 - Circular Distributions and Constructions]] — A circular pdf is non-negative, $2\pi$-periodic and integrates to 1 over any length-$2\pi$ interval.

### Distributional and Constrained Outcomes / Philip 2020 - Protocol for Probabilistic Extreme Event Attribution

- [[Philip 2020 - Probability Framing, Event Definition and Return Periods]] — Probabilistic attribution compares $p_1$, the probability of an event "as strong as or stronger than" the observed one in the current climate, with $p_0$ in a counterfactual climate without anthropogenic emissions: $PR=p_1/p_0$.

### Distributional and Constrained Outcomes / Stasinopoulos 2007 - GAMLSS in R

- [[Stasinopoulos 2007 - Distributions and Additive Terms]] — The `gamlss.family` catalogue spans 1-4 parameter continuous and discrete distributions with default links; ten additive-term functions (cubic splines, P-splines, loess, fractional polynomials, random effects, ...) build the smooth predictors.

### Distributional and Constrained Outcomes / Tsagris 2018 - Dirichlet Regression with Zeros

- [[Tsagris 2018 - Dirichlet Regression with Zeros - Overview]] — Tsagris and Stewart modify the Dirichlet regression log-likelihood so compositions containing exact zeros can be modelled *without imputing them*: each zero pattern is a "population" whose non-zero components follow a Dirichlet with the same coefficients and precision.

### Mechanistic and Scientific Models / Chen 2018 - Neural ODEs

- [[Chen 2018 - Adjoint Sensitivity Method]] — To differentiate a scalar loss of an ODE solution, define the adjoint $a(t)=\partial L/\partial z(t)$.

### Mechanistic and Scientific Models / Chipman 2010 - BART

- [[Chipman 2010 - Sum-of-Trees Model and Regularization Prior]] — BART models $E(Y\mid x)$ as a sum of $m$ small trees and places an independent prior on each tree's *structure* and *leaf values* that forces every tree to be a weak learner.

### Mechanistic and Scientific Models / Concept Notes

- [[Universal Differential Equations and Scientific ML (Concept Note)]] — Concept note, no raw source (the 55-page Rackauckas et al. 2020 paper was not ingested).

### Mechanistic and Scientific Models / Izmailov 2021 - Bayesian Neural Network Posteriors

- [[Izmailov 2021 - Full-Batch HMC for Neural Networks]] — The paper's sampler is plain HMC on the full-data log-posterior, parallelized over 512 TPUv3 devices, with no data augmentation, smooth (Swish) activations and filter-response normalization so that the likelihood is a legitimate function of the weights.

### Mechanistic and Scientific Models / Margossian 2022 - Bayesian Pharmacometrics Stan Torsten

- [[Margossian 2022 - Compartment Models and Event Schedules]] — A compartment model is a linear (or nonlinear) ODE for drug amounts moving between body compartments.

### Nowcasting, Small Areas and Polls / Banbura et al 2013 - Now-casting and the Real-Time Data Flow

- [[Banbura 2013 - Factor Models, Estimation and the Ragged Edge]] — A dynamic factor model with a VAR factor process is the workhorse joint model: few factors carry the co-movement of many series, idiosyncratic errors absorb the rest.

### Nowcasting, Small Areas and Polls / Gostic 2020 - Practical Considerations for Measuring Rt

- [[Gostic 2020 - Generation Interval and the Renewal Equation]] — The renewal equation links incidence, the generation interval and $R_t$; it underlies all three estimators.
- [[Gostic 2020 - Rt Estimation Pipeline and Right-Truncation Bias]] — Observations at time $t$ reflect infections at $t-d$, so $R_t$ needs (1) inferring the infection series from delayed observations and (2) adjusting for right truncation of recent data.

### Nowcasting, Small Areas and Polls / Linzer 2013 - Dynamic Bayesian Forecasting of Presidential Elections

- [[Linzer 2013 - Forecast Computation and Electoral College Simulation]] — State win probabilities are posterior proportions of draws with $\pi_{iJ}>0.5$.

### Nowcasting, Small Areas and Polls / McGough 2020 - Nowcasting by Bayesian Smoothing

- [[McGough 2020 - NobBS Model and Priors]] — NobBS models each reporting-triangle cell as Poisson or negative-binomial with mean $\lambda_{t,d}=e^{\alpha_t}\beta_d$, a geometric random walk on $\alpha_t$ and a Dirichlet prior on the delay vector $\beta$.

### Nowcasting, Small Areas and Polls / Molina Marhuenda 2015 - sae Small Area Estimation

- [[Molina 2015 - Bayesian Fay-Herriot, Surprise Maps and Variance Functions (Concept Note)]] — Concept note, no raw source: it extends the frequentist FH model of Molina & Marhuenda (2015) to the full-Bayes version used in the PyMC example E112 (county child poverty), adding uncertainty in $A$, a logit link, estimated variances, and "surprise" maps.
- [[Molina 2015 - Spatial and Spatio-Temporal Fay-Herriot Models]] — When neighbouring areas have correlated unexplained effects, the FH area effects can follow a SAR(1) process; with several periods, time effects nested within areas follow an AR(1).
- [[Molina 2015 - Unit-Level BHF Model and EB for Nonlinear Parameters]] — With microdata and known area covariate means, the nested-error (BHF) model gives EBLUPs of area means that need only $\bar X_d$ and $N_d$.

### Point Processes, Spatial Fields and Networks / Friedman 2000 - Being Bayesian about Network Structure

- [[Friedman 2000 - Being Bayesian about Network Structure - Overview]] — Friedman and Koller (UAI 2000; the journal version is *Machine Learning* 2003) compute the Bayesian posterior probability of structural features of a Bayesian network (edges, Markov blankets) by (i) a closed-form sum over *all* DAGs with at most $k$ parents consistent with a fixed node ordering, and (ii) MCMC over orderings rather than over structures.
- [[Friedman 2000 - Closed Form for a Known Ordering]] — Given a total ordering $\prec$, the parent sets of different nodes can be chosen independently, so $\sum_{G\in\mathcal G_k,\,G\text{ consistent with}\prec}P(G)P(D\mid G)=\prod_i\sum_{U\in\mathcal U_{i,\prec}}p(X_i,U)\,\text{score}(X_i,U\mid D)$ at cost about $n^{k+1}$.

### Point Processes, Spatial Fields and Networks / Hoff 2002 - Latent Space Approaches to Social Network Analysis

- [[Hoff 2002 - Latent Space Models Overview]] — Hoff, Raftery and Handcock (JASA 2002) model a network $Y$ by giving each actor a latent position $z_i$ in a low-dimensional Euclidean "social space" and letting tie probability depend on distance, conditionally independent given positions: $\text{logit}\,P(y_{ij}=1)=\alpha+\beta^\top x_{ij}-|z_i-z_j|$.
- [[Hoff 2002 - Likelihood Estimation and Procrustes MCMC]] — The log-likelihood $\sum_{i\ne j}\{\eta_{ij}y_{ij}-\log(1+e^{\eta_{ij}})\}$ is concave in $\eta$ but not in $(\alpha,Z)$, so MLE needs a good start (MDS on path-length distances).

### Point Processes, Spatial Fields and Networks / Li 2019 - Graphical Horseshoe Estimator

- [[Li 2019 - Graphical Horseshoe Estimator - Overview]] — Li, Craig and Bhadra (2019) place horseshoe priors on the off-diagonal entries of a Gaussian precision matrix $\Omega$ (diagonal flat, $\Omega$ positive definite) and give a full block Gibbs sampler.
- [[Li 2019 - Kullback-Leibler Risk Bound and Bias Theory]] — Thm 3.2: for sparse $\Omega_0$ the GHS Cesaro-average KL risk bound has a log factor of order $\log\{\log(\cdot)\ /(\ldots)\}$ on each zero entry (prior mass $\sim\log(n^{1/2}p)/(n^{1/2}p)$) rather than $1/(n^{1/2}p)$, so its bound is smaller than for any prior bounded near the true value (lasso, SCAD).

### Point Processes, Spatial Fields and Networks / Network Outcome Models Concept Notes

- [[Network Outcome Models - Stochastic Block Models and Network Checks]] — Concept note (no raw source).

### Point Processes, Spatial Fields and Networks / Reinhart 2018 - Self-Exciting Spatio-Temporal Point Processes

- [[Reinhart 2018 - Likelihood, EM and Bayesian Estimation]] — The likelihood of a point process is $\prod_i\lambda(t_i)\exp(-\int_0^T\lambda)$: a sum of log-intensities minus the *compensator*.
- [[Reinhart 2018 - Self-Exciting Spatio-Temporal Point Processes - Overview]] — Reinhart (2018, *Statistical Science*) reviews self-exciting spatio-temporal point processes (Hawkes processes and ETAS-type models): event rates that depend on the history of earlier events, so that events *trigger* further events.

### Point Processes, Spatial Fields and Networks / Riebler 2016 - BYM2 Intuitive Spatial Model

- [[Riebler 2016 - BYM2 Intuitive Spatial Model - Overview]] — Riebler, Sorbye, Simpson and Rue (2016, *Statistical Methods in Medical Research*; arXiv:1601.01180) explain and test the **BYM2** parameterisation of the Besag-York-Mollie disease-mapping model: $b=\tau_b^{-1/2}(\sqrt{1-\phi}\,v+\sqrt\phi\,u^\star)$ with a **scaled** structured component $u^\star$.
- [[Riebler 2016 - Scaling and the BYM2 Construction]] — The marginal variances of an intrinsic GMRF depend on the graph, so a fixed prior on $\tau_b$ gives different smoothing on different maps.

### Point Processes, Spatial Fields and Networks / Simpson 2016 - Going Off Grid LGCP Inference

- [[Simpson 2016 - Going Off Grid - Overview]] — Simpson, Illian, Lindgren, Sorbye and Rue (Biometrika 2016) show how to fit log-Gaussian Cox processes (LGCPs) without binning points to a fine lattice: represent the latent field with a finite basis $Z(s)=\sum_iz_i\phi_i(s)$ (SPDE/Matern on a triangulation), approximate only the intensity integral by a quadrature rule, and obtain an exact-in-the-points Poisson-form likelihood.
- [[Simpson 2016 - Off-Grid Poisson-Form Likelihood]] — With a finite basis $Z(s)=\sum_{j}z_j\phi_j(s)$, the LGCP log-likelihood becomes $C-\tilde\alpha^\top\exp(A_1z)+\mathbf 1^\top A_2z$: the sum over points is *exact* and only the integral needs a $p$-node quadrature.

### Point Processes, Spatial Fields and Networks / Structure Learning and Phylogenetics Concept Notes

- [[Bayesian Gaussian Graphical Models - G-Wishart and Neighbourhood Selection]] — Concept note (no raw source).

### Rankings, Raters and Latent Traits / Burkner 2021 - Bayesian IRT with brms and Stan

- [[Bürkner 2021 - Response Families and Distributional IRT]] — IRT models are specified by a response distribution $D$ (the "family") whose parameters are predicted from person and item parameters.

### Rankings, Raters and Latent Traits / Caron 2012 - Bayesian Inference for Generalized Bradley-Terry Models

- [[Caron 2012 - Bradley-Terry Likelihood and Latent Exponential Augmentation]] — The Bradley-Terry model $P(i\succ j)=\lambda_i/(\lambda_i+\lambda_j)$ has a Gamma-augmented complete likelihood.

### Rankings, Raters and Latent Traits / Elrod and Keane 1995 - Factor-Analytic Probit Market Structure

- [[Elrod and Keane 1995 - Models for Internal Market Structure Analysis]] — Market structure is the explanation of brand preferences in terms of brand attributes and consumer preferences for them.

### Rankings, Raters and Latent Traits / Paun 2018 - Comparing Bayesian Models of Annotation

- [[Paun 2018 - Pooled and Unpooled Models Multinomial Dawid-Skene MACE]] — The simplest annotation model (MULTINOM) assumes all annotators share one response distribution per true class.

## Stage 3

### Advanced MCMC and Latent Discrete Models / Betancourt Girolami 2015 - HMC for Hierarchical Models

- [[Betancourt 2015 - Euclidean HMC Weaknesses - Step Size and Density Variation]] — Euclidean HMC (Gaussian momentum, constant metric) removes random-walk behaviour but has two weaknesses that hierarchical models accentuate: (1) the integrator's step size introduces a characteristic length scale that must satisfy $\epsilon\sqrt{\lambda_i}<2$ for the curvature, and adaptation toward 0.651 acceptance can bias inference; (2) because $H$ is conserved, potential-energy variation within one trajectory is limited to the kinetic-energy variation, only about $d/2$.

### Advanced MCMC and Latent Discrete Models / Concept Notes - Discrete Latents and Inference Frontier

- [[Marginalising Discrete Latents - Why NUTS Cannot Sample Discrete Parameters]] — Hamiltonian samplers (HMC, NUTS, ChEES, MEADS) move along gradients of the log density in continuous space, so a discrete parameter (changepoint index, mixture assignment, hidden state) cannot be a sampled coordinate.

### Advanced MCMC and Latent Discrete Models / Hoffman Radul Sountsov 2021 - ChEES-HMC

- [[Hoffman 2021 - ChEES Criterion and Algorithm 1]] — The ChEES criterion is $\tfrac14\mathbb E[(\|\theta'-\mathbb E\theta\|^2-\|\theta-\mathbb E\theta\|^2)^2]$: an ESJD of the centred, squared norm.

### Advanced MCMC and Latent Discrete Models / Hoffman Sountsov 2022 - MEADS

- [[Hoffman 2022 - MEADS Heuristics - Step Size, Damping, Drift and Eigenvalue Estimation]] — MEADS sets, from the neighbouring fold: per-dimension scales $\hat\sigma_d$; step size $\epsilon=\min\{1,0.5/\sqrt{\lambda_{\max}(-\bar H)}\}$ with $-\bar H$ estimated by the gradient outer product; damping $\gamma=\max\{1/(t\epsilon),1/\sqrt{\lambda_{\max}(\hat\Sigma)}\}$ and $\alpha=1-e^{-2\epsilon\gamma}$; and slice drift $\delta=\alpha/2$.

### Advanced MCMC and Latent Discrete Models / Rabiner 1989 - Hidden Markov Models Tutorial

- [[Rabiner 1989 - Problem 2 - State Posteriors and the Viterbi Algorithm]] — Two decoders answer Problem 2.

### Applied Latent Models for Public Questions / Bronk Ramsey 2009 - Bayesian Analysis of Radiocarbon Dates

- [[Bronk Ramsey 2009 - Other Group Priors Multiphase Models and Cross-Referencing]] — The uniform phase generalises to any within-phase density defined by two characteristic boundaries (ramped, exponential, normal), and multiphase models multiply group priors: overlapping phases are independent, contiguous phases share a boundary, and sequential phases with a hiatus add the constraint $t_b<t_c$.

### Applied Latent Models for Public Questions / Girosi King 2007 - Understanding the Lee-Carter Mortality Forecasting Method

- [[Girosi King 2007 - Universal Increasing Nonsmoothness of Age Profiles]] — Lee-Carter and RWD forecasts are linear in time, so age-group lines fan out: any quadratic nonsmoothness $\tilde\mu_t'W\tilde\mu_t=\gamma_t^2\beta'W\beta\propto\gamma_t^2$ attains a minimum when $\gamma_t=0$ and then grows without bound, forecasting forward or backward.

### Applied Latent Models for Public Questions / Rizopoulos 2016 - JMbayes Joint Models for Longitudinal and Time-to-Event Data

- [[Rizopoulos 2016 - PBC Basic Joint Model and Extended Longitudinal Outcomes]] — Data: Mayo Clinic primary biliary cirrhosis (1974-84); the text says 312 patients randomized to D-penicillamine and 154 to placebo (as printed), while the model output lists 312 subjects, 1,945 serum-bilirubin measurements (6.2 per patient on average) and 169 composite events (54.2%).

### Applied Latent Models for Public Questions / Simoiu 2017 - Infra-Marginality and the Threshold Test

- [[Simoiu 2017 - North Carolina Traffic Stops and the Three Tests]] — On 4.5 million stops by the 100 largest non-state-patrol North Carolina departments, benchmark and outcome tests partly disagree (57 departments show both pointing to bias against black drivers; 42 are conflicting).

### Applied Latent Models for Public Questions / Wiecki 2013 - HDDM Hierarchical Drift-Diffusion Model

- [[Wiecki 2013 - Parameter Recovery Simulations and Detection Power]] — Three simulation experiments compare hierarchical Bayes (HB), non-hierarchical Bayes (nHB), maximum likelihood (ML) with the Navarro-Fuss likelihood, and the $\chi^2$-quantile method.

### Bayesian Nonparametrics and Topic Models / Arora 2012 - Practical Provable Topic Modeling

- [[Arora 2012 - Separability and Anchor Words]] — Topic models (LDA, correlated topic models, Pachinko allocation) are admixtures: a document draws $W_d\sim\tau$, then topic $z_i\sim W_d$ and word $w_i\sim A_{z_i}$.

### Bayesian Nonparametrics and Topic Models / Blei 2003 - Latent Dirichlet Allocation

- [[Blei 2003 - Related Models and the Topic Simplex]] — Unigram models use one point on the word simplex; mixture of unigrams selects one of $k$ points per document; pLSI gives each training document its own mixture but is not a generative model of new documents and has $kV+kM$ parameters; LDA uses a smooth Dirichlet distribution over the topic simplex with $k+kV$ parameters.
- [[Blei 2003 - Variational Inference and Parameter Estimation]] — The posterior $p(\theta,\mathbf z\mid\mathbf w,\alpha,\beta)$ is intractable (coupling of $\theta$ and $\beta$).

### Bayesian Nonparametrics and Topic Models / Teh 2010 - Dirichlet Process

- [[Teh 2010 - Blackwell-MacQueen Urn and Chinese Restaurant Process]] — Integrating out $G$ gives a Polya-urn predictive rule for $\theta_{n+1}$ and, on the induced partition of $[n]$, the Chinese restaurant process.
- [[Teh 2010 - Stick-Breaking Construction]] — Sethuraman's construction writes $G=\sum_{k\ge1}\pi_k\delta_{\theta_k^*}$ with $\pi_k=\beta_k\prod_{l<k}(1-\beta_l)$, $\beta_k\sim\text{Beta}(1,\alpha)$, $\theta_k^*\sim H$.

### Causal Sensitivity and Mediation / Cinelli Hazlett 2020 - Making Sense of Sensitivity

- [[Cinelli Hazlett 2020 - Partial R2 Parameterization and Bias Formulas]] — Re-expressing the OVB in terms of $R^2_{Y\sim Z|D,X}$ and $R^2_{D\sim Z|X}$ gives exact, scale-free formulas for the adjusted estimate and its standard error that need only $\text{se}(\hat\tau_{res})$ and $df$ from the regression table.

### Causal Sensitivity and Mediation / Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion

- [[Dimitriou 2026 - Causal-ICM Prior and Joint Posterior]] — Causal-ICM writes the trial surface as $\mu_{\mathrm e}=u_1$ and the observational regression as $\mu_{\mathrm o}=\rho u_1+\sqrt{1-\rho^2}\,u_2$ with $u_1,u_2$ i.i.d.

### Causal Sensitivity and Mediation / Franks DAmour Feller 2019 - Flexible Sensitivity Analysis

- [[Franks 2019 - Tukey Factorization and Marginal Contrast Estimands]] — Tukey's factorization writes the joint law of $(T,Y(t))$ as an identified observed part times an unidentified **selection function** ratio.

### Causal Sensitivity and Mediation / Imai Keele Yamamoto 2010 - Causal Mediation Analysis

- [[Imai 2010 - Sensitivity Analysis with Error Correlation Rho]] — Randomising $T$ guarantees Eq. (4) but not Eq. (5), so unmeasured pre-treatment variables can confound $M$ and $Y$.

### Causal Sensitivity and Mediation / Rosenman 2020 - Combining Observational and Experimental Datasets

- [[Rosenman 2020 - Unbiased Risk Estimate and Common Shrinkage]] — Generalising Stein's unbiased risk estimate to heteroscedastic, weighted loss gives the risk of any estimator $\kappa=Z+\Sigma g$ in closed form.

### Counting the Unobserved / Barker 2018 - Reliability of N-Mixture Models

- [[Barker 2018 - Reliability of N-Mixture Models - Overview]] — Barker, Schofield, Link and Sauer (2018, *Biometrics* 74(1): 369-377) argue that N-mixture models, which estimate abundance $N$ and detection $p$ from repeated unmarked counts, rest on an identifiability that comes from the binomial and constant-$p$ assumptions, not from the data.

### Counting the Unobserved / MacKenzie et al 2002 - Site Occupancy with Imperfect Detection

- [[MacKenzie 2002 - Extensions, Design Guidance and PyMC Sketch]] — The discussion gives red flags for untrustworthy $\hat\psi$, minimum-effort guidance for visit numbers, and four extensions (robust design, colonisation/extinction, species co-occurrence, heterogeneity).

### Counting the Unobserved / Silverman 2020 - Multiple Systems Analysis for Modern Slavery

- [[Silverman 2020 - Poisson Log-Linear Model for Multiple Lists]] — Cormack's (1989) log-linear model treats the count $N_A$ of cases on exactly the lists in $A$ as independent Poisson($\lambda_A$) with $\log\lambda_A$ = intercept + list main effects + pairwise interactions.

### Decisions and Value of Information / Concept Notes - Value of Information and Adaptive Decisions

- [[Value of Information Concept Note - EVPI, EVPPI and EVSI]] — Concept note, no raw source.

### Decisions and Value of Information / Heath 2015 - Review of Expected Value of Information Methods

- [[Heath 2015 - Nested Monte Carlo and Restrictive EVPPI Approximations]] — Before 2013 the EVPPI could be computed by (i) a two-step nested Monte Carlo, (ii) numerical integration, or two fast methods that need restrictions: (iii) the unit loss integral (normal $\phi$) and (iv) a linear-in-nuisance approximation.
- [[Heath 2015 - Regression-Based EVPPI (GAM and Gaussian Process)]] — Oakley and Strong et al. rewrite the inner conditional expectation of Eq. (1) as a regression: $NB_t(\theta^s)=g_t(\phi^s)+\varepsilon^s$.

### Decisions and Value of Information / Hullman 2015 - Hypothetical Outcome Plots

- [[Hullman 2015 - Study Design and Distribution Tables]] — 288 US Mechanical Turk workers (96 per condition: HOPs, violin, error bar) each completed four univariate trials (three questions each), four bivariate trials (Pr(B > A)) and one trivariate trial (Pr(B > A and B > C)).

### Decisions and Value of Information / Kay 2016 - When-ish is My Bus

- [[Kay 2016 - Quantile Dotplot Construction]] — A quantile dotplot draws one dot per evenly spaced quantile of the predictive distribution (not random draws), stacked as a Wilkinson dotplot.

### Decisions and Value of Information / Krause 2008 - Near-Optimal Sensor Placements in Gaussian Processes

- [[Krause 2008 - Greedy Algorithm and the 1-1 over e Guarantee]] — The greedy rule adds the location maximising $\delta_y=\sigma^2_{y\mid A}/\sigma^2_{y\mid\bar A}$ (Eq. 6, Algorithm 1).

### Decisions and Value of Information / Vickers 2019 - Step-by-Step Guide to Decision Curve Analysis

- [[Vickers 2019 - Five-Step Interpretation and Prostate Biopsy Example]] — The paper reads one decision curve in five steps: benefit is good; preference varies; the unit of preference is threshold probability; benefit is really net benefit; net benefit can be expressed as interventions avoided.

### Distributional and Constrained Outcomes / Greenacre 2023 - Aitchison Compositional Data Analysis 40 Years On

- [[Greenacre 2023 - Tellus Application, Variable Selection and Correspondence Analysis]] — On the Tellus soil geochemistry data (6,799 samples, 52 elements) the simplest logratio choice — an ALR with a stable reference part (Al, Procrustes correlation 0.990) — reproduces the full logratio geometry; correspondence analysis of Box-Cox power-transformed data gives a zero-tolerant alternative with optimal power 0.5.

### Distributional and Constrained Outcomes / Ji 2024 - Valid Standard Errors for Bayesian Quantile Regression

- [[Ji 2024 - Infinitesimal Jackknife Standard Errors]] — The Bayesian infinitesimal jackknife approximates the resampling (bootstrap) variance of a posterior mean using a first-order expansion in data-point weights.
- [[Ji 2024 - Yang-Wang-He Sandwich Adjustment]] — With a flat prior and fixed $\sigma$, the AL posterior of $\beta(\tau)$ is asymptotically normal centred at the Koenker-Bassett estimate with covariance $\sigma D_1^{-1}/n$ - proportional to the arbitrary $\sigma$.

### Distributional and Constrained Outcomes / Pewsey 2021 - Recent Advances in Directional Statistics

- [[Pewsey 2021 - Circular Regression and Serial Dependence]] — Regression taxonomy: circular-circular, circular-linear (angular response), linear-circular (harmonic/trigonometric-polynomial predictors) and spherical responses.
- [[Pewsey 2021 - Directional Statistics - Spherical, Toroidal and Other Topics]] — Beyond the circle: tori (pairs of angles), cylinders (angle + linear), spheres (von Mises-Fisher, Fisher-Bingham, Kent), and the associated machinery for density estimation, dimension reduction, classification, spatial processes and software.
- [[Pewsey 2021 - Inference, Uniformity Tests and Smeariness]] — Inference for directional models is mostly likelihood-based; ML estimators of full exponential-family models are moment estimators.

### Distributional and Constrained Outcomes / Philip 2020 - Protocol for Probabilistic Extreme Event Attribution

- [[Philip 2020 - Extreme Value Distributions for Attribution]] — The protocol fits one of five statistical models to the observed severity variable: Gaussian (moderate extremes), GPD (peaks over threshold), GEV (block maxima), Gumbel (GEV with $\xi=0$), or gamma (precipitation).

### Distributional and Constrained Outcomes / Stasinopoulos 2007 - GAMLSS in R

- [[Stasinopoulos 2007 - Fitting Algorithms and Model Selection]] — Two penalized-likelihood algorithms maximise $\ell_p$ for fixed smoothing hyperparameters: **CG** (Cole-Green; uses cross derivatives) and **RS** (Rigby-Stasinopoulos; ignores cross derivatives, simpler, ideal when parameters are information-orthogonal).

### Distributional and Constrained Outcomes / Tsagris 2018 - Dirichlet Regression with Zeros

- [[Tsagris 2018 - Dirichlet Regression with Zeros - Dirichlet Regression]] — Dirichlet regression in mean-precision form: $\mathbf Y\sim\text{Dir}(\phi,\mathbf a^*)$ with $\sum a_i^*=1$ and the multinomial-logit link tying $\mathbf a^*$ to covariates.

### Mechanistic and Scientific Models / Chen 2018 - Neural ODEs

- [[Chen 2018 - Continuous Normalizing Flows]] — In continuous time the change-of-variables formula needs only a **trace**, not a determinant: $\partial\log p(z(t))/\partial t=-\operatorname{tr}(\partial f/\partial z)$.
- [[Chen 2018 - Latent ODE Time-Series Model]] — Each time series is a latent ODE trajectory: a per-series initial state $z_{t_0}$ drawn from a prior, a *shared* neural-network vector field $f$, and observation noise at arbitrary times.
- [[Chen 2018 - ODE-Nets for Supervised Learning]] — A residual network is an Euler discretization of an ODE; replacing six residual blocks by one ODE solve gives an ODE-Net that matches ResNet accuracy on MNIST (0.42% vs 0.41% error) with 0.22M vs 0.60M parameters and constant memory in depth.

### Mechanistic and Scientific Models / Chipman 2010 - BART

- [[Chipman 2010 - Backfitting MCMC and Posterior Inference]] — BART is sampled with a Gibbs sampler over $(T_j,M_j)$, $j=1..m$, and $\sigma$.

### Mechanistic and Scientific Models / Izmailov 2021 - Bayesian Neural Network Posteriors

- [[Izmailov 2021 - Mixing Diagnostics and Posterior Geometry]] — Applying $\hat R$ to *both* weights and test-set predictions shows HMC mixes well in **function space** (about 91% of CIFAR-10 and 98% of IMDB predictive probabilities have $\hat R<1.1$) while some weight-space directions do not mix.
- [[Izmailov 2021 - Priors, Prior Predictive and Cold Posteriors]] — Two claims.

### Mechanistic and Scientific Models / Margossian 2022 - Bayesian Pharmacometrics Stan Torsten

- [[Margossian 2022 - Population Two-Compartment Model]] — Patient-level PK parameters $\vartheta_j$ are drawn from a lognormal population distribution $\text{logN}(\log\vartheta_{pop},\Omega)$, with clearances and volumes scaled allometrically by body weight.
- [[Margossian 2022 - Stan Workflow and MCMC Diagnostics]] — A Stan program is a recipe for $\log p(D,\theta)$; automatic differentiation supplies its gradient to HMC.

### Nowcasting, Small Areas and Polls / Banbura et al 2013 - Now-casting and the Real-Time Data Flow

- [[Banbura 2013 - News Decomposition and Real-Time Vintages]] — A nowcast revises only because of news: the part of a release that differs from the model's expectation.

### Nowcasting, Small Areas and Polls / Gostic 2020 - Practical Considerations for Measuring Rt

- [[Gostic 2020 - Observation Process, Smoothing Windows and Recommendations]] — Constant under-ascertainment leaves $R_t$ point estimates unbiased but intervals too narrow; changing ascertainment biases them.

### Nowcasting, Small Areas and Polls / Linzer 2013 - Dynamic Bayesian Forecasting of Presidential Elections

- [[Linzer 2013 - 2008 Application and Results]] — The model was re-run nine times through the 2008 campaign (16, 14, ..., 2 weeks out, and Election Day) on 1731 state polls, with two different fundamentals priors.
- [[Linzer 2013 - Extensions - House Effects, Correlated Errors and Election-Night Updating (Concept Note)]] — Concept note, no raw source.

### Nowcasting, Small Areas and Polls / McGough 2020 - Nowcasting by Bayesian Smoothing

- [[McGough 2020 - Evaluation Design and Results]] — NobBS and the HH reverse-time hazard model were run weekly on dengue (989 weeks) and ILI (170 weeks) with moving windows of 104 and 27 weeks.
- [[Nowcasting Concepts - Delay Hazard Models and the Renewal Equation]] — Concept note, no raw source.

### Point Processes, Spatial Fields and Networks / Friedman 2000 - Being Bayesian about Network Structure

- [[Friedman 2000 - MCMC over Orderings and Computational Tricks]] — Put a uniform prior over the $n!$ orderings and run Metropolis over orderings with the closed-form $P(D\mid\prec)$ as target.

### Point Processes, Spatial Fields and Networks / Hoff 2002 - Latent Space Approaches to Social Network Analysis

- [[Hoff 2002 - Monks Florentine Families and Classroom Examples]] — Three standard network datasets: Sampson's 18 monks (distance model in $\mathbb R^2$ has log-lik -66.02 with 34 parameters vs -82.12 for the Wang-Wong SBM with 37), Padgett-Ansell Florentine marriages (15 families after dropping an isolate), and Hansell's classroom friendship (27 students; projection model with a same-sex covariate fits best, log-lik -224.58).

### Point Processes, Spatial Fields and Networks / Li 2019 - Graphical Horseshoe Estimator

- [[Li 2019 - Simulation Study and Gene Expression Application]] — GHS has the smallest Stein loss in 11 of 12 and the smallest Frobenius error in 10 of 12 simulation settings, with a very low false-positive rate (about 0.0001-0.0013) but lower true-positive rate when $n=50$.

### Point Processes, Spatial Fields and Networks / Reinhart 2018 - Self-Exciting Spatio-Temporal Point Processes

- [[Reinhart 2018 - ETAS Earthquake Models and Omori Law]] — The Epidemic-Type Aftershock Sequence (ETAS) model is a Hawkes process whose triggering function is the modified Omori law scaled by magnitude: $\lambda(t)=\mu+\sum_{t_i<t}K_0e^{\alpha(M_i-M_0)}/(t-t_i+c)^p$.
- [[Reinhart 2018 - Stochastic Declustering]] — Stochastic declustering separates background from triggered events using the estimated parent probabilities $\Pr(u_i=j)$.

### Point Processes, Spatial Fields and Networks / Riebler 2016 - BYM2 Intuitive Spatial Model

- [[Riebler 2016 - Penalised Complexity Priors for BYM2]] — PC priors place an exponential prior on the Kullback-Leibler "distance" from a flexible model to a base model.

### Point Processes, Spatial Fields and Networks / Simpson 2016 - Going Off Grid LGCP Inference

- [[Simpson 2016 - Examples BCI Sampling Effort and Ocean]] — Three INLA/R-INLA case studies: (1) 4,294 *Protium tenuifolium* trees on Barro Colorado Island with a soil-phosphorus covariate (SPDE vs lattice, both about 25 s); (2) simulated LGCP with an unsampled hole handled by $\lambda(s)=S(s)e^{Z(s)}$ and a coarsened mesh (37 s to 24 s); (3) 913-point LGCP on the world's oceans with Neumann boundaries.
- [[Simpson 2016 - Matern SPDE and GMRF Representation]] — Matern Gaussian fields with $\nu+d/2$ integer are stationary solutions of $\tau(\kappa^2-\Delta)^{\alpha/2}Z=W$.

### Point Processes, Spatial Fields and Networks / Structure Learning and Phylogenetics Concept Notes

- [[Bayesian Causal Discovery - BGe Score, Interventions and Sachs Data]] — Concept note (no raw source).

### Rankings, Raters and Latent Traits / Burkner 2021 - Bayesian IRT with brms and Stan

- [[Bürkner 2021 - IRT Model Classes 1PL 2PL and Extensions]] — The Rasch (1PL), 2PL and 3PL models are the same logistic model with progressively more item-level parameters: easiness only; plus discrimination $\alpha_i$; plus guessing $\gamma_i$.

### Rankings, Raters and Latent Traits / Caron 2012 - Bayesian Inference for Generalized Bradley-Terry Models

- [[Caron 2012 - Home Advantage, Ties and Team Comparisons]] — Three standard Bradley-Terry extensions - a home-field multiplier $\theta$, the Rao-Kupper tie model, and team (group) comparisons - each get an EM update and a Gibbs sampler from the same exponential-race augmentation.
- [[Caron 2012 - Plackett-Luce Model for Full Rankings]] — The Plackett-Luce (PL) model generalises Bradley-Terry to ranked lists: pick the winner among all items with probability proportional to skill, remove it, repeat.

### Rankings, Raters and Latent Traits / Concept Notes

- [[Hui-Walter and Latent Class Models for Diagnostic Tests (Concept Note)]] — When no test is a gold standard, latent class analysis estimates prevalence and each test's sensitivity and specificity from the joint pattern of results.

### Rankings, Raters and Latent Traits / Elrod and Keane 1995 - Factor-Analytic Probit Market Structure

- [[Elrod and Keane 1995 - Factor-Analytic Probit Model Specification]] — Brand utilities for household $i$ at occasion $t$ are $\tilde u_{it}=\alpha+\tilde\mu_i+\tilde\epsilon_{it}$ with $\tilde\mu_i\sim N(0,\Sigma)$, $\Sigma=LL'+\kappa I$.

### Rankings, Raters and Latent Traits / Paun 2018 - Comparing Bayesian Models of Annotation

- [[Paun 2018 - Partially Pooled Models Hierarchical D&S ItemDiff LogRndEff]] — Hierarchical priors let the data decide how much annotators (or items) are alike.

### Rankings, Raters and Latent Traits / Weng and Lin 2011 - Bayesian Approximation for Online Ranking

- [[Weng and Lin 2011 - Bayesian Online Ranking Overview]] — Weng & Lin derive closed-form, one-pass Bayesian skill updates (a Gaussian belief per player) for multi-team, multi-player games under Bradley-Terry, Thurstone-Mosteller and Plackett-Luce likelihoods, using Woodroofe's Stein-type identity.

## Stage 4

### Advanced MCMC and Latent Discrete Models / Betancourt Girolami 2015 - HMC for Hierarchical Models

- [[Betancourt 2015 - Riemannian HMC and the SoftAbs Metric]] — Riemannian HMC lets the momentum covariance depend on position, $\pi(p\mid q)=\mathcal N(0,\Sigma(q))$, adding a $\tfrac12\log|\Sigma(q)|$ term that acts as an energy reservoir, so potential-energy variation is no longer capped at $d/2$.

### Advanced MCMC and Latent Discrete Models / Concept Notes - Discrete Latents and Inference Frontier

- [[Bayesian HMMs - Label Switching, Non-Homogeneous Transitions and Dwell Times]] — A Bayesian HMM places priors on the transition rows and emission parameters, marginalises the hidden path with the forward algorithm, samples the continuous parameters with NUTS, and decodes states per posterior draw with forward-backward and Viterbi.

### Advanced MCMC and Latent Discrete Models / Hoffman Radul Sountsov 2021 - ChEES-HMC

- [[Hoffman 2021 - Experiments - ESS per Gradient and GPU Throughput]] — Seven targets (two synthetic, two prior-sampled models, three real-data models) compared on ESS per gradient evaluation across grid-searched HMC, NUTS, EHMC, ESJD-HMC and ChEES-HMC, plus a throughput study.

### Advanced MCMC and Latent Discrete Models / Hoffman Sountsov 2022 - MEADS

- [[Hoffman 2022 - Appendix - Hogwild Counterexample and Hessian Identity Proof]] — Two appendices with full arguments: (D) a two-bit XOR kernel that is exactly valid when applied one state at a time but collapses to the absorbing state $(0,0)$ when applied to both states simultaneously, showing why "hogwild" ECA is invalid; (E) a proof that $\mathbb E_p[-\nabla^2\log p]=\mathbb E_p[(\nabla\log p)^\top\nabla\log p]$ under boundary-vanishing conditions.
- [[Hoffman 2022 - MEADS - Experiments and Ablations]] — On eight Inference Gym targets, MEADS reaches low bias in fewer gradient evaluations than NUTS on 7 of 8 and than ChEES-HMC on about half (it is 5 to 10% off best on several).

### Advanced MCMC and Latent Discrete Models / Rabiner 1989 - Hidden Markov Models Tutorial

- [[Rabiner 1989 - Problem 3 - Baum-Welch Reestimation]] — Baum-Welch iteratively reestimates $\lambda=(A,B,\pi)$ from expected counts: $\bar a_{ij}=\sum_t\xi_t(i,j)/\sum_t\gamma_t(i)$, $\bar b_j(k)=\sum_{t:O_t=v_k}\gamma_t(j)/\sum_t\gamma_t(j)$, $\bar\pi_i=\gamma_1(i)$.

### Applied Latent Models for Public Questions / Bronk Ramsey 2009 - Bayesian Analysis of Radiocarbon Dates

- [[Bronk Ramsey 2009 - Deposition Models and Sequences]] — When samples come from a depositional record, depth carries information.
- [[Bronk Ramsey 2009 - MCMC Outputs Diagnostics and Agreement Indices]] — Posteriors are explored by Metropolis-Hastings MCMC (about $10^5$-$10^6$ iterations), summarised as marginal densities and HPD ranges, and interrogated with derived quantities (first, last, span, order, interval).

### Applied Latent Models for Public Questions / Girosi King 2007 - Understanding the Lee-Carter Mortality Forecasting Method

- [[Girosi King 2007 - Second-Stage Reestimation and Wilmoth Estimators]] — Lee and Carter's second stage re-solves $\gamma_t$ so that predicted total deaths equal observed deaths; this has 0, 1 or 2 solutions when the $\hat\beta_a$ differ in sign.

### Applied Latent Models for Public Questions / Rizopoulos 2016 - JMbayes Joint Models for Longitudinal and Time-to-Event Data

- [[Rizopoulos 2016 - Association Structures and Transformation Functions]] — The function $f[H_i(t),\mathbf b_i,\boldsymbol\alpha]$ decides which feature of the longitudinal profile drives risk: current value, slope, area under the curve, weighted history, or the random effects themselves.

### Applied Latent Models for Public Questions / Simoiu 2017 - Infra-Marginality and the Threshold Test

- [[Simoiu 2017 - Model Checks Robustness and Placebo Tests]] — Posterior predictive checks recover search rates almost perfectly (RMSE 0.1%) and hit rates well (RMSE 2.9%).

### Applied Latent Models for Public Questions / Wiecki 2013 - HDDM Hierarchical Drift-Diffusion Model

- [[Wiecki 2013 - HDDM Hierarchical Drift-Diffusion Model - Overview]] — Wiecki, Sofer and Frank (2013) present **HDDM**, a Python toolbox that fits the drift-diffusion model (DDM) of two-choice response times by hierarchical Bayesian MCMC (PyMC 2, Cython-compiled Wiener first-passage likelihood).

### Bayesian Nonparametrics and Topic Models / Arora 2012 - Practical Provable Topic Modeling

- [[Arora 2012 - FastAnchorWords Algorithm and Guarantees]] — FastAnchorWords greedily picks the point farthest from the span of those already chosen (after a random projection to $4\log V/\epsilon^2$ dimensions), then runs a clean-up pass.
- [[Arora 2012 - Recover Algorithms RecoverKL and RecoverL2]] — With anchors $S$ known, every row of the row-normalised co-occurrence matrix $\bar Q$ lies in the convex hull of the anchor rows, and the mixing weights equal $p(z_1\mid w_1=i)$.

### Bayesian Nonparametrics and Topic Models / Blei 2003 - Latent Dirichlet Allocation

- [[Blei 2003 - Smoothed LDA, Examples and Experiments]] — Smoothed LDA places an exchangeable $\text{Dir}(\eta)$ prior on each row of $\beta$ and adds the update $\lambda_{ij}=\eta+\sum_d\sum_n\phi^*_{dni}w_{dn}^j$.

### Bayesian Nonparametrics and Topic Models / Concept Notes - Segmentation, Label Switching and Newer Topic Models

- [[Concept - Neural and Embedding Topic Models]] — Concept note (no raw source).
- [[Concept - Short-Text Topic Models GSDMM and BTM]] — Concept note (no raw source).

### Bayesian Nonparametrics and Topic Models / De Blasi 2015 - Gibbs-Type Priors

- [[De Blasi 2015 - EPPF and Predictive Structure]] — An exchangeable sequence has a de Finetti measure $Q$ on random probability measures $\tilde p$.

### Bayesian Nonparametrics and Topic Models / Griffiths 2011 - The Indian Buffet Process

- [[Griffiths 2011 - Infinite Mixtures and the CRP Review]] — The CRP can be derived as the $K\to\infty$ limit of a symmetric Dirichlet-multinomial prior on class assignments, after collapsing assignments into partitions (equivalence classes).

### Bayesian Nonparametrics and Topic Models / Teh 2010 - Dirichlet Process

- [[Teh 2010 - DP Mixture Models and Applications]] — The DP mixture $x_i\mid\theta_i\sim F(\theta_i)$, $\theta_i\mid G\sim G$, $G\sim\text{DP}(\alpha,H)$ is an infinite mixture model: the number of used components is inferred, grows like $\alpha\log n$, and the DP also serves for model validation (a nonparametric relaxation around a parametric base) and density estimation (kernel-smoothed DP draws).

### Causal Sensitivity and Mediation / Cinelli Hazlett 2020 - Making Sense of Sensitivity

- [[Cinelli Hazlett 2020 - Bounding Confounder Strength with Observed Covariates]] — To judge plausibility, an analyst often argues a confounder is "no more than $k$ times as strong as" an important observed covariate $X_j$.
- [[Cinelli Hazlett 2020 - Multiple and Nonlinear Confounders]] — A *set* of omitted confounders $Z$ (possibly non-linear, interacted, or standing in for functional-form misspecification of $X$) induces the same bias as the single composite $Z^*=Z\hat\gamma$.
- [[Cinelli Hazlett 2020 - Robustness Value and Extreme Scenarios]] — The **robustness value** $RV_q$ is the single partial-$R^2$ a confounder must have with *both* treatment and outcome to cut the estimate by $100q\%$; $RV_{q,\alpha}$ adds the requirement that significance be lost.

### Causal Sensitivity and Mediation / Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion

- [[Dimitriou 2026 - Fusion Posterior Shift and Variance Bounds]] — With trial data, the Causal-ICM posterior of the causal surface is the trial-only posterior plus a mean shift $C(x_*;\rho)=\rho\,q\Sigma_{\mathrm{eo}}^{-1}r_{\mathrm o}$ and minus a variance reduction $R(x_*;\rho)=\rho^2q\Sigma_{\mathrm{eo}}^{-1}q^\top\ge0$ (Corollary 3.3).
- [[Dimitriou 2026 - Observational-Only Posterior and the OSM]] — With only observational data, the likelihood depends on $\mu_{\mathrm o}$ alone, so the causal surface is learned only through the prior link: $\mu_{\mathrm e}(x_*)\mid\mathcal D_{\mathrm o}\sim\mathcal N(\rho\,m_{\mathrm o}(x_*),\,(1-\rho^2)k(x_*,x_*)+\rho^2V_{\mathrm o}(x_*))$ (Corollary 3.2).

### Causal Sensitivity and Mediation / Franks DAmour Feller 2019 - Flexible Sensitivity Analysis

- [[Franks 2019 - Logistic Selection with Exponential Family Mixtures]] — If the log-odds of treatment are linear in a sufficient statistic $s(Y(t))$ of the potential outcome and the observed outcome is an exponential family (or a mixture of them), then the missing-outcome distribution is available in closed form: the natural parameter shifts by $\gamma_t$ and mixture weights are re-weighted.

### Causal Sensitivity and Mediation / Imai Keele Yamamoto 2010 - Causal Mediation Analysis

- [[Imai 2010 - Bayesian Mediation Sketch for Halo Effects]] — The paper's limitations (no post-treatment confounders, single mediator, no measurement error, mediation relying on scientific theory) and its identification result translate directly into a Bayesian recipe: fit a joint mediator-outcome model, then compute $\delta(t)$ and $\zeta(t)$ by pushing each posterior draw through the counterfactual mediator.
- [[Imai 2010 - Media Framing Application and Simulation]] — The empirical application re-analyses Nelson, Clawson & Oxley's (1997) randomised media-framing experiment ($n=136$): the public order frame lowers tolerance of a Ku Klux Klan rally by $-0.54$ (SE 0.34), of which about $-0.51$ operates through the importance attached to public order.

### Causal Sensitivity and Mediation / Rosenman 2020 - Combining Observational and Experimental Datasets

- [[Rosenman 2020 - Hierarchical Bias Model Sketch for Few Holdouts]] — The paper's per-stratum bias $\xi_k$ and its estimated shrinkage have a direct Bayesian reading: put a hierarchical prior on the bias, $\xi_c\sim N(X_c\gamma,\tau_\xi^2)$, observe the bias only where a holdout exists, and use the posterior of $(\gamma,\tau_\xi)$ to correct the propensity estimate in campaigns **without** a holdout.
- [[Rosenman 2020 - Variance-Weighted Shrinkage and Practical Estimation]] — Letting the shrinkage factor scale with each stratum's RCT variance gives $\kappa_2=\hat\tau_r-\lambda_2^{URE}\Sigma_r(\hat\tau_r-\hat\tau_o)$: noisy RCT strata lean on the observational data, precise ones do not.

### Causal Sensitivity and Mediation / Unidentified Parameters and Question Contracts (concept)

- [[Unidentified Parameters - Partial Identification and Bayesian Updating]] — When the likelihood depends on the parameters only through an identified function $\phi=g(\theta)$, Bayesian updating changes the distribution of $\phi$ and leaves the conditional prior of the rest, $p(\theta\mid\phi)$, untouched.

### Counting the Unobserved / Barker 2018 - Reliability of N-Mixture Models

- [[Barker 2018 - N-Mixture Model and the Capture-Recapture View]] — The N-mixture model is a closed-population capture-recapture model whose recapture information has been thrown away.

### Counting the Unobserved / Silverman 2020 - Multiple Systems Analysis for Modern Slavery

- [[Silverman 2020 - Existence, Identifiability and Empty Overlaps]] — When two lists share no cases, the interaction $\beta_{12}$ has a likelihood maximised at $-\infty$ (an extended MLE) and, with an improper uniform prior, a posterior that is an atom at $-\infty$.
- [[Silverman 2020 - Frequentist Model Selection Results]] — Stepwise AIC (the UK 2014 method) and best-BIC selection over many interaction sets can give very different totals.
- [[Silverman 2020 - Madigan-York and Dirichlet Process Benchmarks]] — Two existing Bayesian methods for human-rights MSE are tested: Madigan-York model averaging over decomposable graphical models (`dga`) and Manrique-Vallier's Dirichlet-process latent-class sampler (`LCMCR`).

### Decisions and Value of Information / Concept Notes - Value of Information and Adaptive Decisions

- [[Value of Information Concept Note - Kriging with Known Measurement Error and EVSI for Monitor Siting]] — Concept note, no raw source.
- [[Value of Information Concept Note - Pricing a Model with EVPI]] — Concept note, no raw source.
- [[Value of Information Concept Note - Showing Uncertainty and Choosing a Display]] — Concept note, no raw source beyond the two ingested papers.

### Decisions and Value of Information / Heath 2015 - Review of Expected Value of Information Methods

- [[Heath 2015 - Single-Parameter EVPPI Strong-Oakley and Sadatsafavi]] — Two methods that estimate EVPPI for a scalar $\phi$ from PSA draws alone by sorting on $\phi$ and exploiting local constancy of the best decision.

### Decisions and Value of Information / Hullman 2015 - Hypothetical Outcome Plots

- [[Hullman 2015 - Results and Mean Absolute Error]] — Table 4 gives mean absolute error (MAE) by task and display.

### Decisions and Value of Information / Kay 2016 - When-ish is My Bus

- [[Kay 2016 - Experiment Beta Regression and Results]] — Online experiment (320 bus-timeline plus 221 route-timeline participants after dropping 9): each person estimated bus-arrival probabilities from density, stripeplot-50, dotplot-20 and dotplot-100.

### Decisions and Value of Information / Krause 2008 - Near-Optimal Sensor Placements in Gaussian Processes

- [[Krause 2008 - Costs, Online Bounds and Exact Optimisation]] — Three extensions of the greedy guarantee: non-uniform sensor costs under a budget (a benefit-cost greedy with enumeration of triples, still $(1-1/e)$ up to a cost-dependent error), a data-dependent **online bound** on how far any placement can be from optimal (Proposition 8), and a mixed integer program with constraint generation that can compute the exact optimum on small problems.
- [[Krause 2008 - Lazy Evaluation and Local Kernels]] — Plain greedy costs $O(kn^4)$.
- [[Krause 2008 - Related Work and Why Other Criteria Lack Guarantees]] — Surveys geometric and model-based placement, then proves what other criteria cannot do: the disk model is a special submodular case; entropy is submodular but arbitrarily non-monotone (Remark 12); information gain $I(A;U)$ is not submodular (Remark 13); Bayesian A-, D-, E-optimality fail the Nemhauser conditions (Remark 14).
- [[Krause 2008 - Robust Placements]] — Expected mutual information over node failures ($MI_R$) and over a prior on kernel parameters ($MI_M$) are still submodular because submodular functions are closed under expectation.

### Decisions and Value of Information / Vickers 2019 - Step-by-Step Guide to Decision Curve Analysis

- [[Vickers 2019 - Ten Questions and Limits of Decision Curves]] — Answers to ten frequent DCA questions: the threshold must come first; treatment effect is implicit in the threshold; any net-benefit gain is worth having in decision theory but test harm and trade-off matter; confidence intervals are not central; AUC and net benefit can disagree because net benefit needs calibration; and a decision curve is a research tool, not a bedside device.

### Distributional and Constrained Outcomes / Concept Notes - Usual Intake and Flood Frequency

- [[Concept Notes - Log-Pearson III Flood Frequency and Historic Floods]] — **Concept note, no raw source.**

### Distributional and Constrained Outcomes / Greenacre 2023 - Aitchison Compositional Data Analysis 40 Years On

- [[Greenacre 2023 - Wide Data, Zeros and Quasi-Coherence]] — For wide genomics data (hundreds to thousands of parts, many zeros) the paper argues that exact coherence and isometry are unnecessary: measures of incoherence and anisometry show common transformations are "near enough".

### Distributional and Constrained Outcomes / Ji 2024 - Valid Standard Errors for Bayesian Quantile Regression

- [[Ji 2024 - Simulation Results and Applications]] — Simulations (independent and clustered data) and two applications (Engel food expenditure; Project STAR) show: model-based AL posterior SDs can be wrong by up to 300% depending on $\sigma$; the Yang adjustment is >50% too large for some $\sigma$ at extreme $\tau$; IJ SEs track the frequentist sampling SD; and for extreme quantiles with large $\sigma$ the posterior mean is biased because the posterior is skewed (mean > median > mode).

### Distributional and Constrained Outcomes / Pewsey 2021 - Recent Advances in Directional Statistics

- [[Pewsey 2021 - Circular Models in PyMC]] — Practical Bayesian circular modelling: the von Mises likelihood with a harmonic mean, the projected normal via two latent Gaussians, and the pitfalls that E81 documents — wrapped priors on the mean direction create multimodal posteriors, and tan-half links break step-size adaptation.

### Distributional and Constrained Outcomes / Philip 2020 - Protocol for Probabilistic Extreme Event Attribution

- [[Philip 2020 - Trend Models and Natural Variability]] — Non-stationarity is introduced by making distribution parameters functions of a covariate: the 4-year smoothed global mean surface temperature anomaly $T'$.

### Distributional and Constrained Outcomes / Stasinopoulos 2007 - GAMLSS in R

- [[Stasinopoulos 2007 - Centile Curves, LMS and Residual Diagnostics]] — Growth charts are conditional quantile curves $y_\alpha(x)$ of a response given age.
- [[Stasinopoulos 2007 - Lice, CD4 and Claims Examples]] — Three demonstrations: (1) four count distributions on head-lice data (Sichel wins; Poisson is off by ~25,000 AIC points); (2) CD4 count vs age, where jointly smoothing mean and variance beats polynomials; (3) negative-binomial insurance claims, where term selection finds smooth effects in $\mu$ and covariates in $\sigma$.

### Distributional and Constrained Outcomes / Tsagris 2018 - Dirichlet Regression with Zeros

- [[Tsagris 2018 - Dirichlet Regression with Zeros - Zero Adjusted Dirichlet Regression]] — ZADR treats each pattern of non-zero components as a sub-population with probability $\theta_b$ (MLE $n_b/n$).

### Mechanistic and Scientific Models / Chen 2018 - Neural ODEs

- [[Chen 2018 - Scope, Limitations and Statistical Use]] — The authors list four practical caveats (minibatching, uniqueness, tolerance choice, backward reconstruction error) and position the work among reversible nets, learned differential equations, GP-ODE links and ODE-sensitivity code in Stan and dolfin.

### Mechanistic and Scientific Models / Chipman 2010 - BART

- [[Chipman 2010 - Predictive Bake-Off and Friedman Simulations]] — Two evidence blocks.
- [[Chipman 2010 - Probit BART for Classification]] — For binary $Y$, BART models $P(Y=1\mid x)=\Phi[G(x)]$ with $G(x)=\sum_j g(x;T_j,M_j)$, so $\sigma=1$ is fixed.

### Mechanistic and Scientific Models / Concept Notes

- [[Population PK Dosing Decisions from the Posterior (Concept Note)]] — Concept note, no raw source (Gelman, Bois & Jiang 1996 was not retrievable as an open copy).

### Mechanistic and Scientific Models / Izmailov 2021 - Bayesian Neural Network Posteriors

- [[Izmailov 2021 - Predictive Performance and Domain Shift]] — With near-exact HMC, BNNs match or beat SGD, SGLD, mean-field VI and a 50-model deep ensemble in accuracy and log-likelihood on UCI regression, CIFAR-10/100 and IMDB; OOD detection is competitive for near-OOD (CIFAR-100, AUC 0.857) but weaker for far-OOD (SVHN).

### Mechanistic and Scientific Models / Margossian 2022 - Bayesian Pharmacometrics Stan Torsten

- [[Margossian 2022 - Nonlinear PKPD and ODE Solvers]] — The Friberg-Karlsson semi-mechanistic model couples a PK model to a five-state nonlinear ODE (proliferating cells, three transit compartments, circulating neutrophils) with a feedback term $(\text{Circ}_0/y_{circ})^\gamma$ and a drug effect $E_{drug}=\min(\alpha\hat c,1)$.
- [[Margossian 2022 - Posterior Predictive Checks and LOO]] — After inference is trusted, simulate replicated data from the fitted model (draw $\tilde\theta\sim p(\theta\mid y)$, then $\tilde y\sim p(y\mid\tilde\theta)$) and compare it to observations; compare models by Pareto-smoothed importance sampling leave-one-out (PSIS-LOO).

### Nowcasting, Small Areas and Polls / Banbura et al 2013 - Now-casting and the Real-Time Data Flow

- [[Banbura 2013 - Partial Models and the Empirical GDP Application]] — Bridge equations aggregate monthly predictors to the target frequency (filling the ragged edge with auxiliary AR/VAR forecasts); MIDAS regressions use predictors at native frequency with parsimonious lag polynomials.
- [[Banbura 2013 - Sensor Fusion in State-Space Form (Concept Note)]] — Concept note, no raw source.

### Nowcasting, Small Areas and Polls / McGough 2020 - Nowcasting by Bayesian Smoothing

- [[McGough 2020 - Delay Dynamics, Moving Windows and Limitations]] — Nowcast quality depends on (i) how much is reported at delay 0 and (ii) whether the delay distribution drifts.

### Point Processes, Spatial Fields and Networks / Friedman 2000 - Being Bayesian about Network Structure

- [[Friedman 2000 - Experiments Mixing and Feature Recovery]] — (1) Exact posteriors by summing over orderings vs equivalence classes (PDAGs) correlate well on 5-variable UCI subsets, so the induced prior does not dominate.

### Point Processes, Spatial Fields and Networks / Hoff 2002 - Latent Space Approaches to Social Network Analysis

- [[Hoff 2002 - Discussion Extensions and Stochastic Blockmodel Contrast]] — The authors list four advantages (visual representation of relationships, uncertainty quantification, flexibility via GLMs and time-varying positions, easy handling of missing ties), propose dyad-dependence extensions, suggest clustered priors on $Z$, and contrast the approach with MDS and blockmodels.

### Point Processes, Spatial Fields and Networks / Reinhart 2018 - Self-Exciting Spatio-Temporal Point Processes

- [[Reinhart 2018 - Crime, Epidemic and Network Applications]] — The ETAS template transfers to crime (near-repeat victimisation), infectious disease (transmission as excitation) and events on networks (email replies, contagion of violence).
- [[Reinhart 2018 - Simulation, Inference and Diagnostics]] — Self-exciting processes can be simulated by Ogata's two-stage thinning (Alg.

### Point Processes, Spatial Fields and Networks / Riebler 2016 - BYM2 Intuitive Spatial Model

- [[Riebler 2016 - Simulation Study and Sardinia IDDM Application]] — On the 366-district Sardinia graph, 200 datasets x 9 scenarios show BYM2 with PC priors shrinks to both base models (constant risk; iid noise) and learns spatial structure when present, with model-choice criteria (RMSE, DIC, log score) no worse than iid, Besag, Leroux, Dean.

### Point Processes, Spatial Fields and Networks / Simpson 2016 - Going Off Grid LGCP Inference

- [[Simpson 2016 - Convergence Theory]] — Two approximations are analysed: the quadrature in the likelihood (Thm 1: Hellinger error $O(p^{-k})$) and the finite-element field (Thm 2: posterior-expectation error almost $O(h^{1})$).

### Point Processes, Spatial Fields and Networks / Spatial Fields Concept Notes

- [[Spatial Fields - Gaussian Random Fields, Kriging and Field-Level Inference]] — Concept note (no raw source).

### Rankings, Raters and Latent Traits / Burkner 2021 - Bayesian IRT with brms and Stan

- [[Bürkner 2021 - Covariates and Differential Item Functioning]] — Person and item covariates enter the IRT linear predictor as $\eta_{pi}=\theta_p+\xi_i+\sum_jb_jx_{jpi}$.
- [[Bürkner 2021 - Priors Hierarchical Pooling and Identification]] — Priors in Bayesian IRT: non-hierarchical (fixed-hyperparameter) vs hierarchical (partial pooling) item priors; persons nearly always hierarchical; LKJ priors for correlated item parameters; half-normal or half-Cauchy for standard deviations.

### Rankings, Raters and Latent Traits / Caron 2012 - Bayesian Inference for Generalized Bradley-Terry Models

- [[Caron 2012 - Experiments NASCAR and Chess]] — Three experiments: a synthetic PL study showing the Gibbs sampler mixes better than a tailored Metropolis-Hastings (M-H) sampler on small samples; NASCAR 2002, where Bayesian PL handles drivers who always finished last and predicts future races; and 65,053 chess games where a Bayesian BT-with-ties predictive beats MAP.
- [[Caron 2012 - Identifiability, Hyperparameters and Further Extensions]] — BT/PL likelihoods are invariant to rescaling $\lambda$, so only $\pi_i=\lambda_i/\sum_k\lambda_k$ is identified; with a $\mathcal G(a,b)$ prior $\pi\sim\text{Dirichlet}(a,\dots,a)$.

### Rankings, Raters and Latent Traits / Concept Notes

- [[Elo, Glicko and TrueSkill - Dynamic Skill Ratings (Concept Note)]] — Elo, Glicko and TrueSkill are approximate Bayesian filters for a latent-skill state-space model: skills drift as a random walk and each game is a noisy logistic or probit observation.
- [[Market Structure Analysis - IIA, Nested Logit and Choice Maps (Concept Note)]] — Market structure analysis asks who competes with whom.

### Rankings, Raters and Latent Traits / Elrod and Keane 1995 - Factor-Analytic Probit Market Structure

- [[Elrod and Keane 1995 - Simulated Moments and Panel Estimation]] — Probit choice probabilities need $(J-1)$-dimensional integrals.

### Rankings, Raters and Latent Traits / Paun 2018 - Comparing Bayesian Models of Annotation

- [[Paun 2018 - Evaluation Protocol and Results Tables]] — Four datasets (WSD, RTE, TEMP from Snow et al. 2008; Phrase Detectives PD), four evaluation tasks.

### Rankings, Raters and Latent Traits / Weng and Lin 2011 - Bayesian Approximation for Online Ranking

- [[Weng and Lin 2011 - Ranking Models and the W-Stein Approximation]] — Section 2 reviews how ranked data are modelled (Thurstone-Mosteller, Bradley-Terry, Plackett-Luce, Elo) and states Woodroofe's extension of Stein's lemma, which makes posterior mean and variance for Gaussian-prior skills computable from derivatives of the outcome likelihood.

## Stage 5

### Advanced MCMC and Latent Discrete Models / Betancourt Girolami 2015 - HMC for Hierarchical Models

- [[Betancourt 2015 - One-Way Normal Experiments and Stan Models]] — The benchmark is a one-way normal model with 800 latent $\theta_i$ and constant noise $\sigma=10$ (true $\mu=8$, $\tau=3$).

### Advanced MCMC and Latent Discrete Models / Concept Notes - Discrete Latents and Inference Frontier

- [[Stochastic Volatility and the Inference Frontier]] — Stochastic volatility (SV) has one latent log-volatility per time step plus a few global parameters: a funnel-prone, high-dimensional state-space model that appears as a stress target in both the ChEES and MEADS papers.

### Advanced MCMC and Latent Discrete Models / Hoffman Radul Sountsov 2021 - ChEES-HMC

- [[Hoffman 2021 - Jitter Ablations, Discussion and Many-Chain Practice]] — Uniform jitter between 0 and $T$ is always close to optimal; less jitter is often worse and "disastrous" on the Gaussian.

### Advanced MCMC and Latent Discrete Models / Rabiner 1989 - Hidden Markov Models Tutorial

- [[Rabiner 1989 - HMM Types, Continuous Densities and State Duration]] — Beyond ergodic HMMs, the paper covers left-right (Bakis) models with $a_{ij}=0$ for $j<i$, continuous mixture emissions with closed-form reestimation, autoregressive HMMs, null transitions, parameter tying, and explicit state-duration densities.
- [[Rabiner 1989 - Implementation Issues - Scaling, Multiple Sequences and Initialisation]] — Forward variables underflow exponentially with $T$, so scale $\alpha_t$ by $c_t=1/\sum_i\alpha_t(i)$; the scale factors cancel exactly in the reestimation formulas and $\log P(O\mid\lambda)=-\sum_t\log c_t$.

### Applied Latent Models for Public Questions / Bronk Ramsey 2009 - Bayesian Analysis of Radiocarbon Dates

- [[Bronk Ramsey 2009 - Bayesian Analysis of Radiocarbon Dates - Overview]] — Bronk Ramsey (2009) shows that radiocarbon calibration is a single-event Bayesian update (likelihood from the calibration curve) and that multi-date chronologies are built by adding *prior* structure on event dates: order constraints, "uniform phase" group priors chosen so the prior on the phase span is neutral, and deposition models, all explored by Metropolis-Hastings MCMC in OxCal 4.

### Applied Latent Models for Public Questions / Girosi King 2007 - Understanding the Lee-Carter Mortality Forecasting Method

- [[Girosi King 2007 - Understanding the Lee-Carter Method - Overview]] — Girosi and King (2007) show that the Lee-Carter log-bilinear mortality model $m_{at}=\alpha_a+\beta_a\gamma_t+\epsilon_{at}$ with a random-walk-with-drift index is a special case of a multivariate random walk with drift (RWD) whose error covariance is tied to the drift.

### Applied Latent Models for Public Questions / Rizopoulos 2016 - JMbayes Joint Models for Longitudinal and Time-to-Event Data

- [[Rizopoulos 2016 - Dynamic Predictions and Bayesian Model Averaging]] — For a new patient with biomarker history $Y_j(t)$ and survival to $t$, the model gives the conditional survival probability $\pi_j(u\mid t)=P(T_j^*\ge u\mid T_j^*>t,Y_j(t),\mathcal D_n)$ and expected future biomarker $\omega_j(u\mid t)$, updated as new measurements arrive.

### Applied Latent Models for Public Questions / Simoiu 2017 - Infra-Marginality and the Threshold Test

- [[Simoiu 2017 - Limitations Extensions and Identification Ridge]] — The paper's own limits: within-department variation in policy, deployment patterns that lower the marginal cost of searching, unobserved suspected offence severity, and the fact that statistical analysis alone cannot establish intent.

### Bayesian Nonparametrics and Topic Models / Arora 2012 - Practical Provable Topic Modeling

- [[Arora 2012 - Experiments and Evaluation Metrics]] — Compared methods: Recover (original), RecoverKL, RecoverL2 and a fast Gibbs sampler (MALLET).

### Bayesian Nonparametrics and Topic Models / Blei 2003 - Latent Dirichlet Allocation

- [[Blei 2003 - LDA Beyond Text Baskets and Sessions]] — Replace words by items: shopping baskets, web sessions, headline tests or colour bins.

### Bayesian Nonparametrics and Topic Models / De Blasi 2015 - Gibbs-Type Priors

- [[De Blasi 2015 - Gibbs-Type Priors Definition and Classification]] — Classify species sampling models by what the probability of a new value depends on: only $n$ (DP), $n$ and $k$ (Gibbs-type), or $n,k$ and frequencies (everything else).

### Bayesian Nonparametrics and Topic Models / Griffiths 2011 - The Indian Buffet Process

- [[Griffiths 2011 - Latent Feature Models and the Finite Beta-Bernoulli Prior]] — A latent feature model represents each object by $F=Z\odot V$, a binary pattern $Z$ times feature values $V$.

### Causal Sensitivity and Mediation / Cinelli Hazlett 2020 - Making Sense of Sensitivity

- [[Cinelli Hazlett 2020 - Darfur Application and Reporting]] — Applied to Hazlett's (2019) Darfur study, the toolkit shows that being directly harmed raises pro-peace attitudes by 0.097 and that a confounder would need to explain 13.9% of the residual variance of *both* treatment and outcome (7.6% for losing significance) to explain it away.
- [[Cinelli Hazlett 2020 - Informal Benchmarking Pitfalls and Related Methods]] — Informal benchmarking, meaning "plot the observed covariate's own partial $R^2$s as the confounder's strength", fails even when the analyst knows $Z$ is exactly like $X$ and $Z\perp X$: the observed $X$ statistics are themselves distorted by omitting $Z$ (collider bias through $D$) and by the $R^2$-vs-Cohen's-$f^2$ scale change.
- [[Cinelli Hazlett 2020 - Planted Confounders and Bayesian Sketch]] — The OVB formula is an exact algebraic identity, so it can be verified by **planting** a synthetic confounder of known partial $R^2$ values and comparing the formula's predicted adjusted estimate with the regression that includes it.

### Causal Sensitivity and Mediation / Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion

- [[Dimitriou 2026 - Bias Identification and Tipping Points]] — With a trial and Assumptions A1-A7, the OSM's average discrepancy $\Delta_{\mathrm{OSM}}(a)$, unidentified in a single observational study, equals $-\int d(x,a)\,dP(x\mid S=\mathrm o)$ and is identified; under Causal-ICM the bias $d(x_*,a)$ has the Gaussian posterior $\mathcal N(m_{\mathrm o\mid\mathcal D}-m_{\mathrm e\mid\mathcal D},\,V_{\mathrm o\mid\mathcal D}+V_{\mathrm e\mid\mathcal D}-2C_{\mathrm{eo}\mid\mathcal D})$ (Proposition 3.6).

### Causal Sensitivity and Mediation / Franks DAmour Feller 2019 - Flexible Sensitivity Analysis

- [[Franks 2019 - Calibrating Sensitivity Parameters]] — The sign of $(\gamma_0,\gamma_1)$ says how potential outcomes are over- or under-represented among treated and control units; same-sign parameters bias the two arms in opposite directions so the ATE moves fast, opposite signs bias both arms the same way so it moves slowly.

### Causal Sensitivity and Mediation / Rosenman 2020 - Combining Observational and Experimental Datasets

- [[Rosenman 2020 - Sensitivity Analysis and Implied Gamma]] — The shrinkage estimator implicitly asserts how biased the observational estimate is.
- [[Rosenman 2020 - Simulation Results]] — In a simulation with $n_o=10{,}000$ observational and $n_r=1{,}000$ RCT units, $K=6$ or $20$ strata, and strong unmeasured confounding, every shrinkage estimator beats the RCT-only estimate.

### Causal Sensitivity and Mediation / Unidentified Parameters and Question Contracts (concept)

- [[Unidentified Parameters - Keeping the Answer on the Question]] — When part of a model cannot be identified, keep the *answer* tied to a stated question: write the estimand and decision first, check which parts of the model the data can inform (prior swaps and posterior contraction), do not let predictive criteria such as LOO adjudicate between causal decompositions that predict equally well, test recovery on fake data, add the experiment that identifies the missing piece, and prefer decisions that survive across the plausible models.

### Counting the Unobserved / Aleshin-Guendel 2020 - Identifiability of Latent Class MSE Models

- [[Aleshin-Guendel 2020 - Identifiability of Latent Class MSE Models - Overview]] — Aleshin-Guendel (2020, arXiv:2008.09865) proves that a family of $J$-class latent class models for multiple-systems estimation with $K$ lists is identifiable if and only if $2J\le K$.

### Counting the Unobserved / Barker 2018 - Reliability of N-Mixture Models

- [[Barker 2018 - Poisson Alternative and Model Discrimination]] — If counts are Poisson given $N$ (sampling with replacement) only the product $\lambda=Np$ is estimable.

### Counting the Unobserved / Concept Notes - Counting the Unobserved (no raw source)

- [[Concept - Closed-Population Capture-Recapture and Otis Models]] — Closed-population capture-recapture estimates an unknown population size $N$ from the overlap of $K$ samples.
- [[Concept - Marginalising Latent Discrete Counts for HMC]] — Hamiltonian Monte Carlo cannot sample integer latents directly.

### Counting the Unobserved / Silverman 2020 - Multiple Systems Analysis for Modern Slavery

- [[Silverman 2020 - Bayesian-Threshold Method]] — Put flat priors on the intercept and main effects and $N(0,1/\lambda)$ priors on pairwise interactions, run MCMC (`MCMCpoisson`, MCMCpack), drop interactions whose |posterior mean| / posterior SD falls below a threshold $\tau$, and refit.

### Decisions and Value of Information / Concept Notes - Value of Information and Adaptive Decisions

- [[Value of Information Concept Note - When an Exact Gaussian Process Earns Its Price]] — Concept note, no raw source.

### Decisions and Value of Information / Heath 2015 - Review of Expected Value of Information Methods

- [[Heath 2015 - Influenza Vaccine Case Study and Table 1]] — A 28-parameter Bayesian cost-effectiveness model of an influenza vaccine, with single-parameter EVPPI computed five ways at willingness to pay $k=20000$.

### Decisions and Value of Information / Hullman 2015 - Hypothetical Outcome Plots

- [[Hullman 2015 - Discussion and Limitations]] — Tasks were "about as favorable as possible" for static plots (independent normals), yet HOPs matched them for one variable and won for two or three.

### Decisions and Value of Information / Kay 2016 - When-ish is My Bus

- [[Kay 2016 - Discussion and Design Implications]] — Discrete outcomes work best in small numbers: with about 20 dots, vertical stacks rarely exceed 5, so people subitize instead of counting.

### Decisions and Value of Information / Krause 2008 - Near-Optimal Sensor Placements in Gaussian Processes

- [[Krause 2008 - Experiments and Empirical Findings]] — Two real datasets (Intel Berkeley temperature, Pacific Northwest precipitation) support five findings: nonstationary GPs beat stationary ones; GP-based placements beat the disk model; MI beats entropy and A-, D-, E-optimal design on prediction error; greedy MI is near-optimal and beats random plus exchange heuristics; lazy evaluation and truncated kernels give large speedups at little cost.

### Distributional and Constrained Outcomes / Concept Notes - Usual Intake and Flood Frequency

- [[Concept Notes - Usual Intake from Repeated Short-Term Measurements]] — **Concept note, no raw source.**

### Distributional and Constrained Outcomes / Greenacre 2023 - Aitchison Compositional Data Analysis 40 Years On

- [[Greenacre 2023 - Compositional Outcome Models in PyMC]] — Three Bayesian likelihoods cover compositional outcomes: logistic-normal (Gaussian on ALR/ILR coordinates, flexible covariance), Dirichlet (mean-precision, only negative correlations) and Dirichlet-multinomial (counts with extra-multinomial variation).

### Distributional and Constrained Outcomes / Ji 2024 - Valid Standard Errors for Bayesian Quantile Regression

- [[Ji 2024 - Gibbs Posterior and Learning-Rate Calibration]] — Concept note, no raw source for the theory.

### Distributional and Constrained Outcomes / Philip 2020 - Protocol for Probabilistic Extreme Event Attribution

- [[Philip 2020 - Bayesian GEV Attribution in PyMC]] — The protocol's frequentist recipe (penalised ML + bootstrap) translates to a Bayesian non-stationary GEV with a weakly informative shape prior replacing the $|\xi|\le0.4$ penalty.
- [[Philip 2020 - Model Evaluation, Multi-Model Attribution and Hazard Synthesis]] — Step 4 asks whether climate models can represent the extreme (general properties, statistical description of extremes with overlapping CIs on $\sigma$ or $\sigma/\mu$ and $\xi$, physical causes).

### Distributional and Constrained Outcomes / Stasinopoulos 2007 - GAMLSS in R

- [[Stasinopoulos 2007 - Bayesian P-Splines and Distributional Regression in PyMC]] — GAMLSS's penalized likelihood $\ell_p$ is the log-posterior of a model with Gaussian random-walk priors on spline coefficients.

### Distributional and Constrained Outcomes / Tsagris 2018 - Dirichlet Regression with Zeros

- [[Tsagris 2018 - Dirichlet Regression with Zeros - Examples and Simulation Results]] — Four real data sets and a 6 x 3 x 5 x 1000 simulation compare simple ZADR, ZADR, Aitchison regression (zeros imputed with `robCompositions`) and the Kent model.

### Mechanistic and Scientific Models / Chipman 2010 - BART

- [[Chipman 2010 - Drug Discovery Classification and Execution Time]] — BART probit is applied to a rare-event screening task (542 actives among 29,374 compounds, $p=266$): the top-20 predicted compounds have an 80% hit rate against a 1.85% base rate, AUC is competitive with the best learners, and shrinking $m$ picks out three dominant predictors.

### Mechanistic and Scientific Models / Concept Notes

- [[Likelihoods Built on Differential Equations (Concept Note)]] — Concept note, no raw source.

### Mechanistic and Scientific Models / Izmailov 2021 - Bayesian Neural Network Posteriors

- [[Izmailov 2021 - Cheaper Approximations versus HMC]] — Using HMC's predictive distribution as ground truth, deep ensembles (50 models) and SG-MCMC variants give good accuracy and calibration but distinct predictive distributions; mean-field VI is the worst approximation; and deep ensembles, usually called non-Bayesian, are a *higher-fidelity* approximation to the BMA than standard SGLD or VI.

### Rankings, Raters and Latent Traits / Burkner 2021 - Bayesian IRT with brms and Stan

- [[Bürkner 2021 - brms Specification Stan Code and Post-Processing]] — An IRT model in brms is the triple family + formula + prior.

### Rankings, Raters and Latent Traits / Concept Notes

- [[Item Response Theory Norms and You Are Here Placement (Concept Note)]] — To place one respondent ("you are here") in an age norm: fit an IRT model (e.g. 2PL) to many checklists, score the respondent's latent ability by its posterior (EAP or full posterior via quadrature), and convert to a percentile against an age-specific distribution of abilities (normal or skew-normal, location varying smoothly with age).

### Rankings, Raters and Latent Traits / Elrod and Keane 1995 - Factor-Analytic Probit Market Structure

- [[Elrod and Keane 1995 - Empirical Assessment on Detergent Panel Data]] — Eight detergent brands, 100 households, two six-month periods (607 and 592 units).

### Rankings, Raters and Latent Traits / Paun 2018 - Comparing Bayesian Models of Annotation

- [[Paun 2018 - Implementation Priors Label Switching and Guidelines]] — Practical guidance: fit the models in Stan with weak priors, run four chains with $\hat R<1.1$, use non-centered parameterizations for hierarchical versions, and resolve label switching by relabelling chains with a small gold sample.

### Rankings, Raters and Latent Traits / Weng and Lin 2011 - Bayesian Approximation for Online Ranking

- [[Weng and Lin 2011 - Update Rules Derivation and Error Correction]] — The core derivation: posterior mean/variance via Corollary 2, approximated at $z=0$ to give $\mu\leftarrow\mu+\Omega$ and $\sigma^2\leftarrow\sigma^2\max(1-\Delta,\kappa)$; an exact two-team Thurstone-Mosteller check shows the approximation omits prior variance, fixed by $\beta_i^2=\beta^2+\sigma_i^2$; multi-team outcomes factor into pairs; team skill is the sum of member skills and updates are shared in proportion to $\sigma_{ij}^2$.

## Stage 6

### Advanced MCMC and Latent Discrete Models / Rabiner 1989 - Hidden Markov Models Tutorial

- [[Rabiner 1989 - Speech Recognition Applications and Results]] — Illustrates HMM theory on isolated-word recognition (word model per vocabulary item scored by Viterbi), connected-digit recognition by level building, and large-vocabulary sub-word HMMs.

### Applied Latent Models for Public Questions / Rizopoulos 2016 - JMbayes Joint Models for Longitudinal and Time-to-Event Data

- [[Rizopoulos 2016 - Predictive Accuracy and Cross-Validation]] — Discrimination is the time-dependent AUC $\text{AUC}(t,\Delta t)$ and its weighted average, the dynamic concordance index $C^{\Delta t}_{dyn}$; calibration/accuracy is the expected (integrated) prediction error with a censoring correction.

### Applied Latent Models for Public Questions / Simoiu 2017 - Infra-Marginality and the Threshold Test

- [[Simoiu 2017 - Infra-Marginality and the Threshold Test - Overview]] — Simoiu, Corbett-Davies and Goel (2017) show that the outcome (hit-rate) test and the benchmark (search-rate) test for discrimination can point the wrong way when groups have different risk distributions (infra-marginality).

### Bayesian Nonparametrics and Topic Models / Concept Notes - Segmentation, Label Switching and Newer Topic Models

- [[Concept - Label Switching and Label-Invariant Summaries]] — Concept note (no raw source).
- [[Concept - Topic Model Evaluation and Stability]] — Concept note (no raw source, except the coherence and uniqueness metrics taken from Arora et al.).

### Bayesian Nonparametrics and Topic Models / De Blasi 2015 - Gibbs-Type Priors

- [[De Blasi 2015 - Species Sampling and Unseen Species Prediction]] — Given a sample with $k$ distinct species, Gibbs-type priors give the exact law of the number $K_m^{(n)}$ of new species in $m$ further draws, estimators of rare-species variety and of discovery probabilities.
- [[De Blasi 2015 - Subclasses Pitman-Yor NGG and Finite-Species Priors]] — Sub-classes: PY (weights $V_{n,k}=\prod_{i<k}(\theta+i\sigma)/(\theta+1)_{n-1}$), the $\sigma$-stable process ($\theta=0$), PY with $\sigma<0$ (finite $m$ species with symmetric Dirichlet weights, the basic building block for $\sigma<0$), Gnedin's model, and NGG (with the normalised inverse Gaussian at $\sigma=1/2$).

### Bayesian Nonparametrics and Topic Models / Griffiths 2011 - The Indian Buffet Process

- [[Griffiths 2011 - Equivalence Classes and the Infinite Limit]] — Binary matrices are identified up to column permutation via the left-ordered form $\text{lof}(Z)$.

### Causal Sensitivity and Mediation / Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion

- [[Dimitriou 2026 - Simulation and PIONEER 6 Application]] — In a simulation with a known unmeasured confounder ($n_{\mathrm o}=5000$, $n_{\mathrm e}=50$, true ATE $0.2$), the OSM tipping point is $\delta^*\approx0.48$, observational-only Causal-ICM tips at $\rho^*\approx0.96$, and data-fusion Causal-ICM at $\rho^*\approx0.86$; the fusion band contains the true ATE only for $\rho\le0.95$.

### Causal Sensitivity and Mediation / Franks DAmour Feller 2019 - Flexible Sensitivity Analysis

- [[Franks 2019 - NHANES and Job Training Applications]] — Two applications show the framework with flexible models.

### Counting the Unobserved / Aleshin-Guendel 2020 - Identifiability of Latent Class MSE Models

- [[Aleshin-Guendel 2020 - Mth Model and Identifiability Definition]] — $K$ sources sample a closed population of unknown size $N$; each individual has latent sampling probabilities $\lambda_i\sim Q$ and is included by source $k$ with probability $\lambda_{ik}$ independently given $\lambda_i$.

### Counting the Unobserved / Barker 2018 - Reliability of N-Mixture Models

- [[Barker 2018 - Relative Abundance, Alder Flycatcher Example and Discussion]] — If the goal is relative abundance after controlling for detection covariates, Poisson regression (log link, optionally with site random effects) extracts what N-mixtures reliably deliver.

### Counting the Unobserved / Silverman 2020 - Multiple Systems Analysis for Modern Slavery

- [[Silverman 2020 - Bayesian-Threshold Results and Conclusions]] — Across priors (uniform, variance 10, 1, 0.1) and thresholds (0, 2, 5) the method gives stable answers once any thresholding is applied: UK about 12.2-12.3k (thousands of victims; 80% interval about 11.5-13.5k), Netherlands 47-73k depending on setting, New Orleans about 1.1k (main effects), Kosovo about 14.0-14.4k. Without thresholding, intervals widen sharply.

### Decisions and Value of Information / Heath 2015 - Review of Expected Value of Information Methods

- [[Heath 2015 - Discussion Limitations and Practical Guidance]] — The authors conclude that the four new methods agree with the nested-MC benchmark with similar standard errors and runtimes, so choice should rest on simplicity.

### Decisions and Value of Information / Hullman 2015 - Hypothetical Outcome Plots

- [[Hullman 2015 - Precision of Inference from HOPs]] — Upper bound on HOP precision, assuming perfect processing: the mean of $n$ frames has standard error $\sigma/\sqrt n$, and the share of frames above a threshold has standard error $\sqrt{p(1-p)/n}$.

### Distributional and Constrained Outcomes / Philip 2020 - Protocol for Probabilistic Extreme Event Attribution

- [[Philip 2020 - Vulnerability, Exposure and Communication]] — The meteorological synthesis only concerns the *hazard*.

### Distributional and Constrained Outcomes / Tsagris 2018 - Dirichlet Regression with Zeros

- [[Tsagris 2018 - Dirichlet Regression with Zeros - Discussion and Alternatives]] — The authors' answer to "should zeros be treated as rounded and imputed, or naturally?"

### Mechanistic and Scientific Models / Chipman 2010 - BART

- [[Chipman 2010 - Extensions, Discussion and Practical Use]] — BART is modular: add linear terms, random effects or a second parametric component, or go multivariate (SUR-style), by adding one MCMC step per component.

### Mechanistic and Scientific Models / Concept Notes

- [[Jump-Diffusion and Stochastic Differential Equation Models (Concept Note)]] — Concept note, no raw source.
- [[Luria-Delbruck and Telegraph Models as Compound Count Likelihoods (Concept Note)]] — Concept note, no raw source; citations from memory, verify before formal use.
- [[Surplus-Production State-Space Models for Fisheries (Concept Note)]] — Concept note, no raw source; citations from memory and should be verified before formal use.

### Rankings, Raters and Latent Traits / Burkner 2021 - Bayesian IRT with brms and Stan

- [[Bürkner 2021 - Worked Examples Binary Models VerbAgg]] — On the VerbAgg data (316 persons x 24 items, 7,584 responses, lme4), the 1PL shows large person (SD 1.39) and item (SD 1.20) variation; the 2PL gains nothing ($r=1$ between person estimates, $\Delta\text{LOOIC}=5.97$, SE 4.78); item covariates show people "want" more verbally aggressive acts than they "do"; a gender-by-mode DIF check finds uniform DIF ($b=-0.94$).

### Rankings, Raters and Latent Traits / Weng and Lin 2011 - Bayesian Approximation for Online Ranking

- [[Weng and Lin 2011 - Bradley-Terry Update Algorithms]] — Closed-form online rules for the Bradley-Terry model with variance: each player's mean moves by $\sum_q(\sigma_i^2/c_{iq})(s-\hat p_{iq})$ and its variance shrinks by $\sum_q\gamma_q\sigma_i^2 \hat p_{iq}\hat p_{qi}/c_{iq}^2$.

## Stage 7

### Applied Latent Models for Public Questions / Rizopoulos 2016 - JMbayes Joint Models for Longitudinal and Time-to-Event Data

- [[Rizopoulos 2016 - JMbayes Joint Models Overview]] — Rizopoulos (2016) presents the R package JMbayes, which fits Bayesian joint models: a generalised linear mixed model for a longitudinal biomarker linked, through the subject's random effects (via current value, slope, cumulative area, weighted history, or the random effects themselves), to a relative-risk hazard for an event time with a penalised B-spline baseline.

### Bayesian Nonparametrics and Topic Models / Concept Notes - Segmentation, Label Switching and Newer Topic Models

- [[Concept - DP Mixtures for Image Segmentation]] — Concept note (no raw source).

### Bayesian Nonparametrics and Topic Models / De Blasi 2015 - Gibbs-Type Priors

- [[De Blasi 2015 - Consistency, Dependent Processes and Conclusions]] — Under iid sampling from a true $P_0$, Gibbs-type posteriors converge weakly to $\alpha P^*+(1-\alpha)P_0$ where $\alpha=\lim V_{n+1,\kappa_n+1}/V_{n,\kappa_n}$.
- [[De Blasi 2015 - Mixture Models and the Prior on the Number of Clusters]] — In a hierarchical mixture the EPPF is the prior on partitions, hence on $K_n$.

### Bayesian Nonparametrics and Topic Models / Griffiths 2011 - The Indian Buffet Process

- [[Griffiths 2011 - The Indian Buffet Process and Its Properties]] — The IBP is the sequential process: customer 1 takes $\text{Poisson}(\alpha)$ dishes; customer $i$ takes each previously sampled dish $k$ with probability $m_k/i$ and then $\text{Poisson}(\alpha/i)$ new dishes.

### Causal Sensitivity and Mediation / Dimitriou 2026 - Nonparametric Sensitivity in Data Fusion

- [[Dimitriou 2026 - Discussion Limitations and Marketing Use]] — The authors list six limitations: one scalar $\rho$ shared across covariates and arms; reliance on A6, so the "bias" also absorbs genuine between-study differences; a $\rho$ whose outcome-scale meaning depends on the kernel variance; plug-in hyperparameters; Gaussian continuous outcomes only; and sensitivity placed on outcome regressions rather than treatment assignment.

### Causal Sensitivity and Mediation / Franks DAmour Feller 2019 - Flexible Sensitivity Analysis

- [[Franks 2019 - Discussion Limits and Bayesian Sketch]] — The framework's strengths are clean separation of identified and unidentified parts, one fit of the observed model, and calibration to selection on observables.

### Counting the Unobserved / Aleshin-Guendel 2020 - Identifiability of Latent Class MSE Models

- [[Aleshin-Guendel 2020 - Mixed-Moments Theorem]] — Cell probabilities of any $M_{th}$ model depend on the mixing distribution only through its mixed moments (Lemma 1), and equality of conditional cell probabilities is equivalent to the moment vectors being proportional (Theorem 1).

### Counting the Unobserved / Concept Notes - Counting the Unobserved (no raw source)

- [[Concept - Latent Class and Dirichlet Process Models for Multiple Systems Estimation]] — LCMCR (Manrique-Vallier 2016) models the $2^K$ list-inclusion table as a mixture of product-Bernoulli latent classes with a truncated Dirichlet-process (stick-breaking) weight prior, and treats the unseen individuals by data augmentation.

### Rankings, Raters and Latent Traits / Burkner 2021 - Bayesian IRT with brms and Stan

- [[Bürkner 2021 - Worked Examples Ordinal and Response-Time Models]] — Treating VerbAgg responses as three-category ordinal (graded response model) increases precision for high-ability persons; free per-item thresholds are not supported by LOO ($\Delta\text{LOOIC}=-4.7$, SE 14.1); a partial credit model with category-specific effects shows trait anger matters more for perhaps vs yes than for no vs perhaps.

### Rankings, Raters and Latent Traits / Weng and Lin 2011 - Bayesian Approximation for Online Ranking

- [[Weng and Lin 2011 - Glicko Derivation and Comparison with Elo]] — The paper re-derives Glicko (Glickman 1999) in five steps (integrate out opponents under their priors, logistic-to-normal approximation, CLT, Taylor expansion) and reports a single-game version.
- [[Weng and Lin 2011 - Thurstone-Mosteller and Plackett-Luce Update Rules]] — The same framework applied to a Gaussian (Thurstone-Mosteller, TM) performance model with a draw margin reproduces TrueSkill's two-team update exactly, and a Plackett-Luce (PL) variant with tie handling gives a closed-form multi-team rule.

## Stage 8

### Bayesian Nonparametrics and Topic Models / Griffiths 2011 - The Indian Buffet Process

- [[Griffiths 2011 - Applications of the IBP]] — Section 6 reviews nine uses of the IBP prior: choice behaviour, protein complexes, dyadic data, similarity judgments, link prediction, ICA/sparse factor analysis, hidden-cause structure learning, structured Markov transition matrices, and faster inference algorithms.
- [[Griffiths 2011 - Gibbs Sampling and the Linear-Gaussian Model]] — Gibbs sampling under the IBP uses $P(z_{ik}=1\mid z_{-i,k})=m_{-i,k}/N$ for used features plus $\text{Poisson}(\alpha/N)$ new features.
- [[Griffiths 2011 - Two-Parameter IBP, Stick-Breaking and Beta Process]] — The one-parameter IBP couples sparsity and dimensionality through $\alpha$.

### Counting the Unobserved / Aleshin-Guendel 2020 - Identifiability of Latent Class MSE Models

- [[Aleshin-Guendel 2020 - Latent Class Identifiability Theorem and LCMCR]] — Theorem 2: with distinct class profiles, $\mathcal Q_J$ is identifiable if and only if $2J\le K$.

### Counting the Unobserved / Concept Notes - Counting the Unobserved (no raw source)

- [[Concept - Unseen Species and Latent Class Links]] — Estimating the number of unseen species (PyMC E30) is the same "count the zero cell" problem as capture-recapture, with species as individuals and sample frequencies as capture counts.

### Rankings, Raters and Latent Traits / Weng and Lin 2011 - Bayesian Approximation for Online Ranking

- [[Weng and Lin 2011 - Halo 2 Experiments and Results]] — On the Halo 2 beta data (Bungie/Microsoft Research) used by TrueSkill, BT-full and PL match TrueSkill's pairwise prediction error (e.g. 30.59% vs 30.82% free-for-all) while TM-full is worse; damping variance reduction ($\gamma_q=1/k$) rescues TM-full.

## Cycles

Each line is a loop of prerequisites, read as "depends on" from left to right. The last link of each loop was ignored when ordering.

- [[Silverman 2020 - Poisson Log-Linear Model for Multiple Lists]] → [[Silverman 2020 - Data Sets for Multiple Systems Estimation]] → [[Silverman 2020 - Multiple Systems Analysis for Modern Slavery - Overview]] → [[Silverman 2020 - Poisson Log-Linear Model for Multiple Lists]]
- [[MacKenzie 2002 - Site Occupancy with Imperfect Detection - Overview]] → [[MacKenzie 2002 - Occupancy Model and Likelihood]] → [[MacKenzie 2002 - Site Occupancy with Imperfect Detection - Overview]]
- [[Gostic 2020 - Generation Interval and the Renewal Equation]] → [[Gostic 2020 - Instantaneous vs Case Reproductive Number and the Three Estimators]] → [[Gostic 2020 - Generation Interval and the Renewal Equation]]
