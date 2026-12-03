---
title: Model Validation and Interpretability - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/model-validation
generated: true
date_updated: 2026-12-03
---

# Model Validation and Interpretability - Learning Path

> [!summary]
> A reading order for the 186 notes of [[Research/Model Validation and Interpretability/_Index|Model Validation and Interpretability]], in 8 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Designing Simulated-Data Experiments]] (Bayesian Statistics) — needed by 10 notes
- [[Model Selection and Overfitting]] (Bayesian Statistics) — needed by 9 notes
- [[Researcher Degrees of Freedom]] (Research Methodology) — needed by 9 notes
- [[Cross Validation Checking]] (Bayesian Statistics) — needed by 8 notes
- [[Multiple Testing Corrections]] (Research Methodology) — needed by 8 notes
- [[Potential Outcomes Framework]] (Bayesian Statistics) — needed by 8 notes
- [[Permutation Tests and Exact Inference]] (Econometrics) — needed by 7 notes
- [[Single Marketing Time Series]] (Market Response Models) — needed by 7 notes
- [[Conditional Independence Assumption]] (Econometrics) — needed by 5 notes
- [[DAGs and Causal Identification]] (Econometrics) — needed by 5 notes
- [[Forecast Evaluation and Backtesting]] (Machine Learning and AI) — needed by 4 notes
- [[Garden of Forking Paths]] (Research Methodology) — needed by 4 notes
- [[Power Analysis and Sample Size]] (Research Methodology) — needed by 4 notes
- [[Bayesian Media Mix Modeling - Overview]] (Market Response Models) — needed by 3 notes
- [[Honest Trees and Causal Forests]] (Econometrics) — needed by 3 notes
- [[Regularization Bias and the Partially Linear Model]] (Econometrics) — needed by 3 notes
- [[Shape (Saturation) Effects]] (Market Response Models) — needed by 3 notes
- [[The Experimental Ideal]] (Econometrics) — needed by 3 notes
- [[Causal Estimands]] (Bayesian Statistics) — needed by 2 notes
- [[Common Support and Overlap]] (Econometrics) — needed by 2 notes
- [[Directed Acyclic Graphs]] (Econometrics) — needed by 2 notes
- [[Effective Sample Size and Monte Carlo Standard Error]] (Bayesian Statistics) — needed by 2 notes
- [[Empirical Bayes Interpretation of Shrinkage]] (Bayesian Statistics) — needed by 2 notes
- [[Model Testing and Specification]] (Market Response Models) — needed by 2 notes
- [[Multivariate Persistence and Cointegration]] (Market Response Models) — needed by 2 notes
- [[Omitted Variables Bias]] (Econometrics) — needed by 2 notes
- [[ROAS, mROAS, and Optimal Media Mix]] (Market Response Models) — needed by 2 notes
- [[Variance-Based Sensitivity and Sobol Indices]] (Agent-Based Modeling) — needed by 2 notes
- [[Carryover (Adstock) Functional Forms]] (Market Response Models) — needed by 1 note
- [[Copula Estimation]] (Bayesian Statistics) — needed by 1 note
- [[Cross-Fitting and Sample Splitting]] (Econometrics) — needed by 1 note
- [[Do-Calculus in Summary Causal DAGs]] (Bayesian Statistics) — needed by 1 note
- [[Empirical Causal Ordering]] (Market Response Models) — needed by 1 note
- [[Gaussian Distributions and Algebra]] (Probabilistic Numerics) — needed by 1 note
- [[Gaussian Process Regression]] (Probabilistic Numerics) — needed by 1 note
- [[Hierarchical Models]] (Bayesian Statistics) — needed by 1 note
- [[Logic of Regression Adjustment]] (Research Methodology) — needed by 1 note
- [[Neyman Orthogonality]] (Econometrics) — needed by 1 note
- [[Propensity Score Matching - Overview]] (Econometrics) — needed by 1 note
- [[Regression and the CEF]] (Econometrics) — needed by 1 note
- [[Spurious Association and Confounds]] (Bayesian Statistics) — needed by 1 note
- [[Survival Analysis]] (Research Methodology) — needed by 1 note
- [[The Peeking Problem and Optional Stopping]] (Research Methodology) — needed by 1 note
- [[The Unfavorable Economics of Ad Experiments - Power and Signal-to-Noise]] (Market Response Models) — needed by 1 note

## Stage 1

### Model Validation and Interpretability

- [[Model Validation and Interpretability - Overview]] — This note brings together 25 sources on one practical question: **what has to be shown before a predictive-analytics product (a model that scores, ranks or attributes the drivers of a business outcome) is allowed to inform decisions?**

### Explanations, Causality and Proxies / Dillon et al - SHAP and Causal Insights

- [[Dillon et al - Prediction Tasks vs Causal Tasks]] — The notebook's framing device.
- [[Dillon et al - Subscriber Retention Data-Generating Process]] — The whole notebook rests on a hand-written structural causal model of subscription renewal.

### Explanations, Causality and Proxies / Kumar et al 2020 - Problems with Shapley-Value Explanations

- [[Shapley Values and SHAP Value Functions]] — The **Shapley value** of a cooperative game $(N,v)$ averages a player's marginal contribution $v(S\cup i)-v(S)$ over all orderings of the players; it is the *unique* allocation of $v(\text{all})$ satisfying **symmetry, dummy and additivity**.

### Explanations, Causality and Proxies / Manheim Garrabrant 2018 - Variants of Goodhart's Law

- [[Manheim Garrabrant - Goodhart Setup with Regulator, Goal and Proxy]] — This is the formal frame behind the whole taxonomy.

### Feature Importance and Stability / Meinshausen Buhlmann 2010 - Stability Selection

- [[Meinshausen Buhlmann 2010 - Stability Selection - Overview]] — Meinshausen & Bühlmann wrap any sparse selector (Lasso, graphical Lasso, OMP, boosting, clustering) in a subsampling loop.
- [[Stability Selection Setup - Structure Estimation with Lasso and Graphical Lasso]] — Structure estimation means recovering the support $S=\{k:\beta_k\ne0\}$ of a sparse parameter: non-zero regression coefficients, non-zero precision-matrix entries (graph edges), or cluster structure.

### Feature Importance and Stability / Strobl et al 2007 - Bias in RF Variable Importance

- [[Strobl 2007 - RF Importance Measures and the cforest Alternative]] — The paper's setup: random forests are used both to **predict** and to **select variables** in "small $n$ large $p$" problems, and three importance measures come with Breiman's forest — **selection frequency**, **Gini importance**, **permutation (accuracy) importance**.
- [[Strobl et al 2007 - Bias in RF Variable Importance - Overview]] — **Question.**

### Model Risk Governance / SR 11-7 - Model Risk Management Guidance

- [[SR 11-7 - Model Risk Management Guidance - Overview]] — SR 11-7 (April 4, 2011) is the joint Federal Reserve / OCC supervisory guidance that became the de facto standard for governing quantitative models.

### Overfitting and False Discovery / Breiman 2001 - Statistical Modeling The Two Cultures

- [[Breiman 2001 - Statistical Modeling The Two Cultures - Overview]] — **Question.**

### Overfitting and False Discovery / Ioannidis 2005 - Why Most Published Findings Are False

- [[Ioannidis 2005 - PPV of Research Findings and the 2x2 Framework]] — Ioannidis treats a significance test as a diagnostic test applied to the pool of relationships probed in a field.
- [[Ioannidis 2005 - Why Most Published Findings Are False - Overview]] — **Question.**

### Overfitting and False Discovery / Riley et al 2020 - Sample Size for Prediction Models

- [[Riley et al 2020 - Sample Size for Prediction Models - Overview]] — **Question.**

### Overfitting and False Discovery / Simmons Nelson Simonsohn 2011 - False-Positive Psychology

- [[Simmons Nelson Simonsohn 2011 - False-Positive Psychology - Overview]] — **Question.**

### Simulation-Based Method Validation / Chan Perry 2017 - Challenges in Media Mix Modeling

- [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]] — Chan & Perry (Google, 2017) is a short, candid catalogue of why regression media mix models (MMMs) often fail to deliver **causal** ROAS, and what might help.
- [[Chan Perry 2017 - Why Experiments and Matching Fall Short for MMM Questions]] — Sections 1-2 of Chan & Perry (2017) set up the paper's argument.

### Simulation-Based Method Validation / Morris White Crowther 2019 - Simulation Studies (ADEMP)

- [[Morris White Crowther 2019 - Simulation Studies (ADEMP) - Overview]] — Morris, White & Crowther (2019) treat a simulation study as **an empirical experiment** and give it a planning and reporting template, **ADEMP**: **A**ims, **D**ata-generating mechanisms, **E**stimands (or other targets), **M**ethods, **P**erformance measures.

### Simulation-Based Method Validation / Zhang Vaver 2017 - Aggregate Marketing System Simulator

- [[AMSS Motivation - Virtual Experiments for Marketing Measurement]] — Randomized experiments are the most reliable way to measure ad effects, but they are often unavailable (national TV), expensive, slow, low-powered for small effects, and only snapshots.

### Time Series Validation / Bergmeir Hyndman Koo 2018 - CV for Time Series

- [[Bergmeir 2018 - Lag-Embedded K-Fold CV vs h-Block CV]] — Section 2 of [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview|Bergmeir, Hyndman & Koo]] contrasts two ways of cross-validating a forecaster.
- [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview]] — **Question:** can ordinary, *unmodified* K-fold cross-validation be used to evaluate time-series forecasters, or must one always fall back on a single out-of-sample (OOS) block at the end of the series?

### Time Series Validation / Granger 2003 - Spurious Regression and Cointegration

- [[Granger 2003 - Econometrics, Integrated Series and the String-of-Pearls Picture]] — The opening of Granger's Nobel Lecture (pp. 360-361) sets up the whole argument without a single equation: econometrics exists because economic data are "not standard"; macro and financial **time series** are *smooth* — each value depends on the last — and this smoothness violates the **stationarity** assumed by standard statistics.
- [[Granger 2003 - Spurious Regression and Cointegration - Overview]] — **Source:** Clive Granger's Nobel Lecture (8 December 2003), a non-technical account of why economic time series need special methods.

## Stage 2

### Explanations, Causality and Proxies / Kumar et al 2020 - Problems with Shapley-Value Explanations

- [[Kumar et al - Additivity Axiom Limits for Non-Additive Models]] — §3.2 of Kumar et al. (2020) identifies a problem common to *both* value functions, rooted in the axioms.
- [[Kumar et al - Conditional vs Interventional Shapley Catch-22]] — §3.1 of Kumar et al. (2020): choosing a value function for Shapley feature attribution is "a catch-22".
- [[Kumar et al 2020 - Problems with Shapley-Value Explanations - Overview]] — Kumar, Venkatasubramanian, Scheidegger & Friedler (ICML 2020) argue that Shapley-value attributions (SHAP, KernelSHAP, TreeSHAP, Shapley sampling values, QII, FAE) "fail to serve their desired purpose in general" as feature-importance measures.

### Explanations, Causality and Proxies / Manheim Garrabrant 2018 - Variants of Goodhart's Law

- [[Manheim Garrabrant - Causal Goodhart via Shared Cause, Intermediary and Metric Manipulation]] — **Causal Goodhart**: the regulator *intervenes* to raise the metric, and the intervention itself changes the causal pathway, so the proxy stops tracking the goal.
- [[Manheim Garrabrant - Regressional Goodhart and Tails Coming Apart]] — **Regressional Goodhart**: when you select on a proxy $M=G+\text{noise}$, you select for the noise as well as for the goal.
- [[Manheim Garrabrant 2018 - Variants of Goodhart's Law - Overview]] — Manheim & Garrabrant (arXiv:1803.04585, v4 2019) take "Goodhart's Law" (a measure stops tracking its goal once you optimize it) and split it into **four mechanisms**, each with sub-cases and a toy model.

### Feature Importance and Stability / Fisher Rudin Dominici 2019 - Model Class Reliance

- [[Fisher Rudin Dominici 2019 - Model Class Reliance - Overview]] — Fisher, Rudin & Dominici (JMLR 2019) observe that when many models fit the data almost equally well (the **Rashomon effect**), the importance of a variable to *one* fitted model says little about the problem.
- [[Rashomon Sets and Model Class Reliance - Definitions]] — The **$\epsilon$-Rashomon set** $\mathcal R(\epsilon)$ is every model in a prespecified class $\mathcal F$ whose expected loss is at most $\epsilon$ above a reference model $f_{\text{ref}}$.

### Feature Importance and Stability / Hooker Mentch Zhou 2021 - Permute-and-Predict Extrapolation

- [[Hooker Mentch Zhou 2021 - Permute-and-Predict Extrapolation - Overview]] — Hooker, Mentch & Zhou argue that **permute-and-predict (PaP)** diagnostics — Breiman's permutation variable importance, partial dependence plots (PDPs) and individual conditional expectation (ICE) plots — are misleading when features are **dependent**, because permuting one column of a correlated pair creates query points in regions **with no training data**, so the diagnostic mostly measures how the fitted model **extrapolates**.
- [[Permute-and-Predict Extrapolation in Variable Importance]] — **Permute-and-predict (PaP)** diagnostics query a *fixed, already-trained* model at modified inputs: permutation variable importance ($\mathrm{VI}^\pi_j$), partial dependence ($\mathrm{PD}_j$) and ICE curves.

### Feature Importance and Stability / Meinshausen Buhlmann 2010 - Stability Selection

- [[Stability Paths and the Stable-Variable Set]] — For any selector $\hat S^\lambda$, the **selection probability** $\hat\Pi^\lambda_k$ is the probability, over random half-samples drawn without replacement (and any internal randomisation), that variable $k$ is selected.
- [[Stability Selection (Meinshausen Buhlmann 2010) - Bibliography and Cited Works]] — The arXiv v2 reference list has **48 entries** (pp. 27-30).

### Feature Importance and Stability / Strobl et al 2007 - Bias in RF Variable Importance

- [[Strobl 2007 - Null and Power Case Simulation Design]] — One continuous and four categorical predictors with **2, 4, 10 and 20** equiprobable levels, a binary response, **$n=120$**, **1000 replications**.
- [[Strobl 2007 - Split-Selection Bias in CART Trees]] — **Source 1 of the importance bias.**

### Feature Importance and Stability / Strobl et al 2008 - Conditional Variable Importance

- [[Strobl 2008 - Marginal vs Conditional Importance and Spurious Correlation]] — The Background section (§1) sets up the paper's central distinction.
- [[Strobl et al 2008 - Conditional Variable Importance - Overview]] — Strobl, Boulesteix, Kneib, Augustin & Zeileis (2008) ask why random-forest **permutation importance overstates correlated predictors**, and propose a fix.

### Model Risk Governance / NIST AI RMF 1.0

- [[NIST AI RMF 1.0 - Overview]] — The NIST **AI Risk Management Framework** (AI RMF 1.0, NIST AI 100-1, January 2023) is a voluntary, sector-agnostic, outcome-based framework for managing risks from AI systems.

### Model Risk Governance / SR 11-7 - Model Risk Management Guidance

- [[SR 11-7 - Model Definition, Model Risk and Effective Challenge]] — §III of SR 11-7 sets the vocabulary of the whole guidance.

### Overfitting and False Discovery / Breiman 2001 - Statistical Modeling The Two Cultures

- [[Breiman 2001 - Data Modeling vs Algorithmic Modeling Cultures]] — Breiman frames all of statistics as a black box: inputs $\mathbf x$ go in, responses $\mathbf y$ come out, and "nature" sits inside.

### Overfitting and False Discovery / Ioannidis 2005 - Why Most Published Findings Are False

- [[Ioannidis 2005 - Bias Parameter u and Reverse Bias]] — Bias is modelled as a fraction $u$ of analyses that "would not have been research findings" but get reported as findings anyway because of design, data, analysis or presentation choices.
- [[Ioannidis 2005 - Multiple Independent Teams and PPV Erosion]] — When $n$ independent teams of equal power test the same question and attention goes to the event that *at least one* claims significance, the relevant positive rates become $1-\beta^n$ (true) and $1-(1-\alpha)^n$ (null).
- [[Ioannidis 2005 - Reference List and Citation Map]] — This note transcribes all 37 references of Ioannidis (2005), p. 0701.

### Overfitting and False Discovery / Riley et al 2020 - Sample Size for Prediction Models

- [[Riley 2020 - Anticipating the Cox-Snell R2 and Its Maximum]] — The shrinkage and optimism criteria need one hard-to-know input: the anticipated **Cox-Snell $R^2_{cs}$** of the new model, which measures signal:noise.
- [[Riley 2020 - Beyond the 10 Events-per-Variable Rule]] — The widely used **10 events per variable (10 EPV)** rule is a blanket heuristic from 1990s simulations that studied coefficient bias, not prediction accuracy.
- [[Riley 2020 - References, Supplements and Back Matter]] — This note holds the parts of Riley et al. (2020) that carry no formulas but are needed to trace claims.

### Overfitting and False Discovery / Simmons Nelson Simonsohn 2011 - False-Positive Psychology

- [[Simmons 2011 - Ambiguity, Motivated Reasoning and the Cost of False Positives]] — The opening of Simmons, Nelson & Simonsohn (2011, pp. 1359-1360) sets up the problem the rest of the paper quantifies.

### Simulation-Based Method Validation / Chan Perry 2017 - Challenges in Media Mix Modeling

- [[Chan Perry 2017 - MMM Data Sources and the Additive Regression Specification]] — Section 3 of Chan & Perry (2017) fixes the object the rest of the paper criticizes.

### Simulation-Based Method Validation / Morris White Crowther 2019 - Simulation Studies (ADEMP)

- [[Morris et al 2019 - Full Reference List and Further Reading]] — All 76 references of Morris, White & Crowther (2019), transcribed from the arXiv v3 PDF (pp.27-30).
- [[Morris et al 2019 - Motivation and Review of Simulation Practice]] — Why Morris, White & Crowther wrote the tutorial, and the evidence behind it.

### Simulation-Based Method Validation / Zhang Vaver 2017 - Aggregate Marketing System Simulator

- [[Zhang Vaver 2017 - Aggregate Marketing System Simulator - Overview]] — **AMSS** (Zhang & Vaver, Google, 2017) is a **data-generating mechanism for aggregate marketing time series**: weekly spend, media volume, search queries, clicks, sales and revenue.

### Time Series Validation / Bergmeir Hyndman Koo 2018 - CV for Time Series

- [[Bergmeir 2018 - Theorem 1 Validity of K-Fold CV for Autoregressive Models]] — Theorem 1 of [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview|Bergmeir, Hyndman & Koo]] says that for a **stationary, ergodic, correctly specified nonlinear AR($p$)** model with a **consistent** leave-one-out estimator and **martingale-difference errors**, the leave-one-out CV estimate of mean squared prediction error, computed by deleting whole rows of the lag-embedded matrix, converges in probability to the true prediction error on an independent copy of the process.

### Time Series Validation / Granger 2003 - Spurious Regression and Cointegration

- [[Granger 2003 - Cointegration and the Error-Correction Representation]] — Two integrated ($I(1)$) series are **cointegrated** when some linear combination of them is stationary.
- [[Granger 2003 - Spurious Regression from Yule to Granger-Newbold]] — Regressing one **integrated** (random-walk-like) series on another *independent* integrated series routinely produces a large $R^2$, "significant" $t$-statistics and a Durbin-Watson statistic near zero, although the true relationship is nil.

## Stage 3

### Explanations, Causality and Proxies / Dillon et al - SHAP and Causal Insights

- [[Dillon et al - SHAP Plots vs True Causal Effects]] — The empirical core of the notebook.

### Explanations, Causality and Proxies / Janzing et al 2020 - Feature Relevance as a Causal Problem

- [[Janzing 2020 - Baseline Attribution Axioms and Integrated Gradients]] — Sections 1-2 of Janzing, Minorics & Blöbaum (2020) set up the attribution problem — how much each input $x_j$ is "responsible" for an output $f(x)$ — and recall the axiomatic results for the **single-baseline** case: five properties (Completeness, Sensitivity, Implementation Invariance, Linearity, Symmetry-Preserving), Theorem 1 (any method satisfying the first four is a convex combination of path methods, and integrated gradients is the only symmetry-preserving path method), and the Shapley value of a set function, eq. (2).
- [[Janzing et al 2020 - Feature Relevance as a Causal Problem - Overview]] — Janzing, Minorics & Blöbaum (AISTATS 2020) ask which distribution should be used for the "dropped" features when Shapley values attribute $f(x)-\mathbb E f(X)$.

### Explanations, Causality and Proxies / Kumar et al 2020 - Problems with Shapley-Value Explanations

- [[Kumar et al - Shapley Values as Contrastive and Actionable Explanations]] — §4.1-4.2 of Kumar et al. (2020) start the "human-centric" critique, using Selbst & Barocas's three motivations for explanation (dignity/autonomy, enabling action, normative evaluation).

### Explanations, Causality and Proxies / Manheim Garrabrant 2018 - Variants of Goodhart's Law

- [[Manheim Garrabrant - Extremal Goodhart, Model Insufficiency and Regime Change]] — **Extremal Goodhart**: optimizing the proxy drives the system into extreme states that differ from the ordinary states in which the proxy-goal relationship was learned.

### Feature Importance and Stability / Fisher Rudin Dominici 2019 - Model Class Reliance

- [[Model Class Reliance - Bibliographic Details and Reference List]] — This note records the paper's front matter (authors, affiliations, contribution order, keywords, versions), its acknowledgments and funding, its code location, and its full reference list (pp. 76-81).
- [[Model Reliance - Permutation Importance as a U-Statistic]] — **Model reliance** $MR(f)=e_{\text{switch}}(f)/e_{\text{orig}}(f)$ is the factor by which a *fixed* model's expected loss grows when $X_1$ is replaced by an independent draw.

### Feature Importance and Stability / Hooker Mentch Zhou 2021 - Permute-and-Predict Extrapolation

- [[Hooker Mentch Zhou 2021 - Linear Simulation Design and Theorem 1]] — The benchmark is a 10-feature **linear** truth with coefficients $(1,1,1,1,1,0,0.5,0.8,1.2,1.5)$, $U[0,1]$ marginals, and $x_1,x_2$ joined by a **Gaussian copula** with correlation $\rho$.
- [[Hooker Mentch Zhou 2021 - References and Acknowledgments]] — This note covers the back matter of Hooker, Mentch & Zhou (2021): author affiliations, funding acknowledgments, and the **46-entry reference list** (pp. 18-21).

### Feature Importance and Stability / Meinshausen Buhlmann 2010 - Stability Selection

- [[Randomised Lasso and the Irrepresentable Condition]] — The Lasso recovers the true support only if the **irrepresentable condition** holds: no noise variable may be too well explained by the signed relevant variables, $\max_{k\in N}|\operatorname{sign}(\beta_S)^\top(X_S^\top X_S)^{-1}X_S^\top X_k|<1$.
- [[Stability Selection PFER Bound (Theorem 1) and Its Proof]] — Theorem 1 bounds the expected number of falsely selected variables, the **per-family error rate (PFER)** $E(V)$, by $q_\Lambda^2/((2\pi_{thr}-1)p)$.

### Feature Importance and Stability / Strobl et al 2007 - Bias in RF Variable Importance

- [[Strobl 2007 - Bootstrap-Induced Association]] — **Source 2 of the importance bias.**
- [[Strobl 2007 - Null and Power Case Results]] — Over 1000 runs with $n=120$: with `randomForest` **all three** importance measures depend on the number of categories, and **Gini importance is the most strongly biased** — it prefers the 20-level and the continuous *noise* variables and "completely fails" to find the informative binary $X_2$.

### Feature Importance and Stability / Strobl et al 2008 - Conditional Variable Importance

- [[Strobl 2008 - Correlated Predictor Selection in Tree Ensembles]] — This note covers the first mechanism behind inflated importance for correlated predictors.
- [[Strobl 2008 - Permutation Importance Null Hypotheses]] — This note covers the second mechanism.

### Model Risk Governance / NIST AI RMF 1.0

- [[NIST AI RMF - AI Lifecycle, AI Actors and TEVV]] — §2 of the AI RMF names its **audience**: the *AI actors* who design, develop, deploy, evaluate and use AI systems across a lifecycle adapted from the OECD.
- [[NIST AI RMF - Framing AI Risk and Measurement Challenges]] — §1 of the AI RMF defines **risk** as a composite of an event's probability and the size of its consequences, which may be positive or negative.

### Model Risk Governance / SR 11-7 - Model Risk Management Guidance

- [[SR 11-7 - Model Development, Implementation and Use]] — Pillar 1 of SR 11-7 (§IV).

### Overfitting and False Discovery / Breiman 2001 - Statistical Modeling The Two Cultures

- [[Breiman 2001 - Consulting Projects and Perceptions on Statistical Analysis]] — §3-4 give the paper's motivation through Breiman's consulting career.
- [[Breiman 2001 - Critique of Data Models - Goodness of Fit, Multiplicity and Predictive Accuracy]] — §5-6 are the case against relying on data models alone.
- [[Breiman 2001 - Final Remarks and Glossary of Algorithmic Terms]] — §12 restates the position: statistics aims to predict and to learn about the data mechanism, "Nowhere is it written on a stone tablet what kind of model should be used," and Breiman is "not against data models per se" — but the field has a vested interest in them.

### Overfitting and False Discovery / Ioannidis 2005 - Why Most Published Findings Are False

- [[Ioannidis 2005 - Box 1 Genome-Wide Association Worked Example]] — Box 1 runs the three PPV formulas on a whole-genome association study: 100,000 polymorphisms, about 10 truly associated with schizophrenia (odds ratio about 1.3), 60% power at $\alpha=0.05$.
- [[Ioannidis 2005 - Six Corollaries and the Proteus Phenomenon]] — From the PPV formulas, Ioannidis derives six qualitative corollaries.

### Overfitting and False Discovery / Riley et al 2020 - Sample Size for Prediction Models

- [[Riley 2020 - Precision Criteria for Overall Risk, MAPE and Residual SD]] — Steps 1 and 2 of Riley et al.'s procedure are **precision** criteria.
- [[Riley 2020 - Shrinkage and Optimism Criteria for Overfitting]] — Steps 3-4 are the **overfitting** criteria and usually bind.

### Overfitting and False Discovery / Simmons Nelson Simonsohn 2011 - False-Positive Psychology

- [[Simmons 2011 - Chronological Rejuvenation Demonstration Studies]] — To show that flexibility can "prove" something false, the authors ran two real experiments with University of Pennsylvania undergraduates.
- [[Simmons 2011 - Table 1 Simulations of Four Researcher Degrees of Freedom]] — Monte Carlo simulation (15,000 samples per scenario, null true, normal data, two cells of n = 20) of four common forks: **(A)** two correlated DVs plus their average, **(B)** adding 10 per cell if the first test fails, **(C)** optionally controlling for a binary covariate or its interaction, and **(D)** reporting any pair or the trend among three conditions.

### Simulation-Based Method Validation / Chan Perry 2017 - Challenges in Media Mix Modeling

- [[Chan Perry 2017 - MMM Data Limitations (156 Rows, Correlated Channels, Narrow Spend Range)]] — Section 4.1 of Chan & Perry (2017) lists three data limitations that undermine Eq. (3) even before causality enters.
- [[Chan Perry 2017 - Selection Bias in MMM (Ad Targeting, Seasonality, Funnels, Endogenous Controls)]] — Chan & Perry call selection bias "perhaps ... the largest hurdle to MMMs providing valid estimates of advertising effectiveness" (§4.2, p.8).

### Simulation-Based Method Validation / Morris White Crowther 2019 - Simulation Studies (ADEMP)

- [[Morris et al 2019 - ADEMP Planning of Aims, DGMs, Estimands and Methods]] — **ADEMP** — **A**ims, **D**ata-generating mechanisms, **E**stimands (or other targets), **M**ethods, **P**erformance measures — is the planning and reporting skeleton of Morris, White & Crowther (2019, §3).

### Simulation-Based Method Validation / Zhang Vaver 2017 - Aggregate Marketing System Simulator

- [[AMSS Hidden-State Consumer Segmentation and Migration Formalism]] — AMSS represents a consumer population as counts in **198 hidden "mindset" segments**: 6 category segments (market, satiation, activity) times 33 brand segments (favorability/loyalty, availability).

### Time Series Validation / Bergmeir Hyndman Koo 2018 - CV for Time Series

- [[Bergmeir 2018 - Monte Carlo Design and MAPAE-MPAE Metrics]] — Section 4 of [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview|Bergmeir, Hyndman & Koo]] tests whether an evaluation procedure's error estimate $\widehat{\mathrm{PE}}$, computed on the first 70% of a series (the **in-set**), matches the error PE that the refitted model actually makes on the last 30% (the **out-set**).
- [[Bergmeir 2018 - Proof of Theorem 1 and Lemma 1]] — Appendix A of [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview|Bergmeir, Hyndman & Koo]] proves that leave-one-out CV over rows of the embedded matrix is consistent.
- [[Out-of-Sample Validation for Time-Series Models]] — How to tell whether a model of time-ordered data (a forecaster, a KPI-driver regression, a media-mix model) predicts anything, without fooling yourself.

### Time Series Validation / Granger 2003 - Spurious Regression and Cointegration

- [[Granger 2003 - Forecasting, Decision Science and Aggregation]] — The second half of Granger's lecture is a methodological discussion rather than new results.
- [[Granger 2003 - Granger Causality and Its Link to Cointegration]] — Granger restates his causality concept in two components — **the cause precedes the effect**, and **the cause carries unique information about the effect not contained in any other variable** (p. 365) — and stresses that the forecasting test most users apply is only a *consequence* of this definition.
- [[Granger 2003 - Spurious Regression Monte Carlo in Python]] — A single reproducible NumPy/SciPy script (seeded) that demonstrates every quantitative claim around Granger's p. 363 account of spurious regression: (1) independent random walks regressed in **levels** reject a true null 67-90% of the time at nominal 5%, with $|t|$ growing like $\sqrt{T}$, $R^2 \approx 0.24$ that never shrinks and DW $\to 0$, while **differencing** restores 4-6% size; (2) a Granger-Newbold design with 1-5 random-walk regressors at $T=50$ pushes the joint $F$-test rejection rate from 67% to 98%; (3) Yule's three shapes of the correlation distribution for $I(0)$, $I(1)$, $I(2)$ series; (4) the Engle-Granger residual test separates a spurious pair (4% rejection) from a cointegrated pair (100%); (5) the two-step ECM recovers adjustment speed $-0.5$ and short-run effect $2.0$.

## Stage 4

### Explanations, Causality and Proxies / Dillon et al - SHAP and Causal Insights

- [[Dillon et al - Observed Confounding and Double ML for Ad Spend]] — Ad spend has **zero** causal effect on renewal, yet XGBoost ranks it a top-3 driver.
- [[Dillon et al - SHAP and Causal Insights - Overview]] — A SHAP-documentation case study by Eleanor Dillon, Jacob LaRiviere, Scott Lundberg, Jonathan Roth and Vasilis Syrgkanis (Microsoft).
- [[Dillon et al - When SHAP Recovers Causal Effects]] — The success case.

### Explanations, Causality and Proxies / Janzing et al 2020 - Feature Relevance as a Causal Problem

- [[Janzing 2020 - Conditional vs Marginal Dropping of Features]] — To attribute $f(x)-\mathbb E f(X)$ with Shapley values, the features left out of a coalition must be "dropped" by averaging over some distribution.

### Explanations, Causality and Proxies / Kumar et al 2020 - Problems with Shapley-Value Explanations

- [[Kumar et al - Shapley Values in Normative Model Evaluation]] — §4.3 and §5 of Kumar et al. (2020).

### Explanations, Causality and Proxies / Manheim Garrabrant 2018 - Variants of Goodhart's Law

- [[Manheim Garrabrant - Non-Causal Goodhart Effects in Causal Systems]] — The paper separates *causal* Goodhart (the regulator intervenes) from cases where the regulator merely **misunderstands the causal structure but only selects**.

### Feature Importance and Stability / Fisher Rudin Dominici 2019 - Model Class Reliance

- [[Model Class Reliance - Binary Search Computation]] — Empirical MCR means minimizing and maximizing a *ratio* $\hat e_{\text{switch}}/\hat e_{\text{orig}}$ over $\{f:\hat e_{\text{orig}}(f)\le\epsilon_{\text{abs}}\}$.
- [[Model Class Reliance - Outer and Inner Finite-Sample Bounds]] — Under three loss-boundedness assumptions, the paper gives two-sided guarantees that empirical MCR estimates population MCR.
- [[Model Reliance, Causal Effects and Conditional Model Reliance]] — MR studies how a model's *loss* changes under an intervention on the *data*.

### Feature Importance and Stability / Hooker Mentch Zhou 2021 - Permute-and-Predict Extrapolation

- [[Hooker Mentch Zhou 2021 - Conditional and Relearning Importance Measures]] — Four importance measures avoid evaluating the original model off the data.
- [[Hooker Mentch Zhou 2021 - Extrapolation Mechanism in Forests and Neural Nets]] — §4 explains **why** flexible learners inflate permutation importance of correlated features.

### Feature Importance and Stability / Meinshausen Buhlmann 2010 - Stability Selection

- [[Randomised Lasso Consistency under Stability Selection (Theorem 2)]] — Assume only a **sparse-eigenvalue** condition on the design (Assumption 1), not the irrepresentable condition.
- [[Stability Selection for Gaussian Graphical Models and Computational Cost]] — Applied to the graphical Lasso on 160 genes (12720 possible edges) with pointwise control at $E(V)\le30$, stability selection gives an edge set that "varies remarkably little" across a range of $\lambda$.

### Feature Importance and Stability / Strobl et al 2007 - Bias in RF Variable Importance

- [[Strobl 2007 - C-to-U RNA Editing Application]] — Re-analysis of Cummings & Myers' *Arabidopsis thaliana* RNA-editing data: **876** sites, binary response (edited / not edited), **43** predictors — 40 flanking nucleotides (positions −20…20, 4 categories each), codon position (4 categories), and two continuous folding-energy variables.

### Feature Importance and Stability / Strobl et al 2008 - Conditional Variable Importance

- [[Conditional Permutation Importance (Strobl 2008 Algorithm)]] — The conditional permutation importance permutes $X_j$ only **within cells of a grid** built from each tree's own cutpoints on the conditioning variables $Z$.
- [[Strobl 2008 - Digitized Figure Data for Selection Rates and Importance]] — The markdown text of the paper has only image links and captions for its four figures.

### Model Risk Governance / NIST AI RMF 1.0

- [[NIST AI RMF - Core Structure and the GOVERN Function]] — Part 2 of the AI RMF, the **Core**, organizes AI risk management into four functions: **GOVERN**, **MAP**, **MEASURE** and **MANAGE**.
- [[NIST AI RMF - Trustworthy AI Characteristics, Tradeoffs and Validity]] — §3 of the AI RMF lists seven **characteristics of trustworthy AI**: valid and reliable; safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced; and fair, with harmful bias managed.

### Model Risk Governance / SR 11-7 - Model Risk Management Guidance

- [[SR 11-7 - Validation Independence, Validation Gate and Periodic Review]] — The opening of SR 11-7 §V defines **model validation** ("processes and activities intended to verify that models are performing as expected, in line with their design objectives and business uses"), extends it to every model component and to vendor models, and scales its rigor with materiality.

### Overfitting and False Discovery / Breiman 2001 - Statistical Modeling The Two Cultures

- [[Breiman 2001 - Bellman, Blessing of Dimensionality and Support Vector Machines]] — §10 reverses the traditional advice to escape Bellman's "curse of dimensionality" by deleting variables or compressing them into a few features.
- [[Breiman 2001 - Rashomon Effect and the Multiplicity of Good Models]] — Breiman's **Rashomon Effect**: within a class of functions there is often "a multitude of different descriptions [equations $f(\mathbf x)$] ... giving about the same minimum error rate."

### Overfitting and False Discovery / Ioannidis 2005 - Why Most Published Findings Are False

- [[Ioannidis 2005 - Table 4 PPV by Study Design]] — Table 4 plugs representative values of power, pre-study odds and bias into the bias formula ($\alpha=0.05$, single study) for nine design archetypes.

### Overfitting and False Discovery / Riley et al 2020 - Sample Size for Prediction Models

- [[Riley 2020 - Four-Step Procedure, pmsampsize and Worked Examples]] — **Box 1** turns the four steps into checklists: **B1-B4** for binary outcomes (overall-risk precision, MAPE, shrinkage 0.9, optimism 0.05), **T1-T3** for time-to-event outcomes (no MAPE criterion), and **C1-C4** for continuous outcomes (intercept, residual variance, shrinkage, optimism).

### Overfitting and False Discovery / Simmons Nelson Simonsohn 2011 - False-Positive Psychology

- [[Simmons 2011 - Optional Stopping Simulations (Figures 1-2)]] — About 70% of surveyed behavioural scientists admitted to deciding when to stop data collection based on interim tests (John, Loewenstein & Prelec 2011), and many believe this has only a trivial effect.

### Simulation-Based Method Validation / Chan Perry 2017 - Challenges in Media Mix Modeling

- [[Chan Perry 2017 - Five Plausible MMMs (Model Selection and Model Uncertainty)]] — Section 4.3 of Chan & Perry (2017) argues that choosing an MMM specification by $R^2$ or predictive error does not screen out models with wrong ROAS, because ad spend is a weak signal: seasonality, price and distribution alone predict sales well, and "there are dozens of such choices underlying any single MMM".
- [[Chan Perry 2017 - Opportunities (Better Data, Bayesian, Category, Geo, Controls, Graphs)]] — Section 5 of Chan & Perry (2017) answers §4 with opportunities in three areas: **better data**, **better models**, and **model evaluation through simulation**.

### Simulation-Based Method Validation / Morris White Crowther 2019 - Simulation Studies (ADEMP)

- [[Morris et al 2019 - Coding Simulations with Seeds, RNG States and Streams]] — The execution guidance of Morris, White & Crowther (2019, §4).
- [[Morris et al 2019 - Performance Measures and Monte Carlo Standard Errors]] — The technical core of Morris, White & Crowther (2019).

### Simulation-Based Method Validation / Zhang Vaver 2017 - Aggregate Marketing System Simulator

- [[AMSS Natural Migration, Satiation and Lagged-Effect Mechanics]] — The non-media events in AMSS are: a **market-size** event that steers the in-market share to a target $\rho_t$ (seasonality times trend) with minimal migration; a **de-satiation** event at rate $\lambda$; and four **natural-migration** events that pull activity, favorability, loyalty and availability back to an equilibrium.
- [[AMSS Traditional Media Module (Reach, Frequency, Hill Effect)]] — The traditional media module simulates a channel such as TV, radio or print in five steps (§2.3.1; App.

### Time Series Validation / Bergmeir Hyndman Koo 2018 - CV for Time Series

- [[Bergmeir 2018 - Monte Carlo Results for AR and MLP Forecasters]] — Tables 1-2 of [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview|Bergmeir, Hyndman & Koo]] report how far each evaluation procedure's error estimate lands from the true future error.
- [[Bergmeir 2018 - Sunspot Example with Ljung-Box Residual Filter]] — Section 6 of [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview|Bergmeir, Hyndman & Koo]] turns Theorem 1 into a workflow on the yearly sunspot series (289 values):

## Stage 5

### Explanations, Causality and Proxies / Dillon et al - SHAP and Causal Insights

- [[Dillon et al - Non-Confounding Redundancy and the Control-or-Drop Rule]] — The second scenario that causal methods can handle.
- [[Dillon et al - Unobserved Confounding and Quasi-Experimental Remedies]] — The hardest case.

### Explanations, Causality and Proxies / Janzing et al 2020 - Feature Relevance as a Causal Problem

- [[Janzing 2020 - Inputs as Causes - Interventional Equals Marginal Expectation]] — The paper's positive argument.
- [[Janzing 2020 - Irrelevant-Feature Example and Failure of Sensitivity]] — Example 1 takes $f(x_1,x_2)=x_1$ with two perfectly correlated binary inputs.
- [[Janzing 2020 - KernelSHAP vs SHAPR Experiments]] — §4 compares **marginal** Shapley values (python SHAP `KernelExplainer`) with **conditional** ones (R package SHAPR, Aas et al. 2019) on **linear** models.
- [[Janzing 2020 - Symmetry Axiom Objection and Reply]] — Sundararajan & Najmi (2019, Ex.

### Explanations, Causality and Proxies / Manheim Garrabrant 2018 - Variants of Goodhart's Law

- [[Manheim Garrabrant - Adversarial Goodhart, Campbell's Law and Cobra Effects]] — **Adversarial Goodhart** covers the cases where a second **agent** with different goals produces the collapse, using any of the earlier mechanisms.

### Feature Importance and Stability / Fisher Rudin Dominici 2019 - Model Class Reliance

- [[Model Class Reliance - Appendix B Proofs of the Finite-Sample Bounds]] — Full derivations behind the statistical results in [[Model Class Reliance - Outer and Inner Finite-Sample Bounds]].
- [[Model Class Reliance - Appendix C Proofs of the Binary Search Lemmas]] — Appendix C proves the computational results of §6: the bound lemmas (Lemma 9 for the lower search, Lemma 13 for the upper search), the monotonicity lemmas that justify bisection (Lemma 10, Lemma 14), and Proposition 11 (nonnegative weights suffice).
- [[Model Class Reliance - Toy Example and Bootstrap Coverage Simulations]] — **§9.1** uses a 2-D classification toy problem (one class inside, one on a ring) with degree-3 polynomial classifiers and hinge loss to contrast **AR** (refit without $X_1$), **MR** ($\widehat{MR}(f_{\text{ref}})=3.47$) and **MCR** (the range of MR over 15+ near-optimal classifiers).
- [[Model Class Reliance for Linear and RKHS Model Classes]] — Under squared-error loss, linear and additive models allow a closed form.
- [[Rashomon-Set Confidence Intervals and Profile Likelihood]] — Section 5 generalizes the MCR argument from model reliance to **any model characteristic** $\phi:\mathcal F\to\mathbb R$, such as a coefficient norm or a prediction at a covariate profile.

### Feature Importance and Stability / Hooker Mentch Zhou 2021 - Permute-and-Predict Extrapolation

- [[Hooker Mentch Zhou 2021 - Partial Dependence Alternatives and Conclusions]] — Fixing **effect plots** is harder than fixing importance scores.
- [[Hooker Mentch Zhou 2021 - Relearning Hypothesis Tests and Bike-Share Application]] — **§5.1:** refitting fixes importance **rankings**, but it is not enough for **hypothesis tests** of importance if the muted features are replaced by unconditional **permutations**.

### Feature Importance and Stability / Meinshausen Buhlmann 2010 - Stability Selection

- [[Randomised Orthogonal Matching Pursuit (ROMP) for Stability Selection]] — Orthogonal matching pursuit (OMP), i.e. greedy forward selection with re-projection, recovers the support only under Tropp's **exact recovery condition** $\max_{k\in N}\|(X_S^\top X_S)^{-1}X_S^\top X_k\|_1<1$.

### Feature Importance and Stability / Strobl et al 2007 - Bias in RF Variable Importance

- [[Strobl 2007 - Conclusions, Scope and Practical Guidance]] — Random-forest importance from Breiman's method is **unreliable whenever predictors differ in scale of measurement or number of categories**, because of split-selection bias in CART trees and bootstrap-induced association.

### Feature Importance and Stability / Strobl et al 2008 - Conditional Variable Importance

- [[Strobl 2008 - Peptide-Binding Application]] — The method is applied to peptide-binding data previously analysed by Segal et al.: $n = 310$ amino-acid sequences, a binary binding outcome, and **104 continuous, highly correlated predictors** (13 physicochemical properties × 8 positions).
- [[Strobl 2008 - Simulation Results for Conditional Importance]] — Over 500 replications of the 12-predictor design, **marginal** permutation importance does not reproduce the true coefficient pattern.

### Model Risk Governance / NIST AI RMF 1.0

- [[NIST AI RMF - Accountability, Explainability, Privacy and Fairness]] — This note covers the last four trustworthiness characteristics of the AI RMF (§§3.4-3.7).
- [[NIST AI RMF - MAP Function]] — **MAP** "establishes the context to frame risks related to an AI system" (§5.2, p. 24).
- [[NIST AI RMF - Profiles, Effectiveness and Framework Attributes]] — This note covers how the AI RMF is meant to be tailored, judged and maintained.

### Model Risk Governance / SR 11-7 - Model Risk Management Guidance

- [[SR 11-7 - Conceptual Soundness, Sensitivity Analysis and Stress Testing]] — The first core element of SR 11-7 validation (§V.1, pp. 11-12) assesses "the quality of the model design and construction" by critically reviewing the **developmental evidence** — theory, key assumptions, data, calculations — and adding independent analysis.
- [[SR 11-7 - Governance Roles, Policies, Internal Audit and External Resources]] — Pillar 3 of SR 11-7 (§VI, pp. 16-20): "a weak governance function will reduce the effectiveness of overall model risk management" even if development and validation are good.
- [[SR 11-7 - Outcomes Analysis and Back-Testing]] — The third core element of SR 11-7 validation (§V.3, pp. 13-15) compares model outputs to **actual outcomes** — accuracy, rank-ordering, or other tests chosen for the model's objective — using a **range of tests** because each has weaknesses.

### Overfitting and False Discovery / Breiman 2001 - Statistical Modeling The Two Cultures

- [[Breiman 2001 - Occam Dilemma and Random Forests vs Single Trees]] — §9 states the **Occam dilemma**: "Accuracy generally requires more complex prediction methods.

### Overfitting and False Discovery / Ioannidis 2005 - Why Most Published Findings Are False

- [[Ioannidis 2005 - Null Fields and Claimed Effects as Measures of Bias]] — In a **null field**, where nothing being studied is truly related to the outcome, observed effects should scatter around the null by chance alone.

### Overfitting and False Discovery / Riley et al 2020 - Sample Size for Prediction Models

- [[Riley 2020 - Extensions - Subgroups, Variable Selection, ML and Model Updating]] — Beyond Box 1: (1) accurate predictions in **key subgroups** need precisely estimated predictor effects; precision depends on effect size, predictor variance, collinearity, $n$ and prevalence, and sparse categories risk **separation**.

### Overfitting and False Discovery / Simmons Nelson Simonsohn 2011 - False-Positive Psychology

- [[Simmons 2011 - Six Disclosure Requirements and Four Reviewer Guidelines]] — The paper's remedy (Table 2, p. 1362) is **disclosure, not prohibition**.

### Simulation-Based Method Validation / Chan Perry 2017 - Challenges in Media Mix Modeling

- [[Chan Perry 2017 - Simulation-Based MMM Validation and Transparency]] — Section 5.6 of Chan & Perry (2017) proposes evaluating MMM methods on **simulated datasets with known ground truth**: a simulator produces MMM-like data under user-defined scenarios (e.g. types of selection bias), so modelers can see how each model type performs as conditions change, and advertisers can give vendors simulated data **with the truth withheld** as part of a request for proposals.

### Simulation-Based Method Validation / Morris White Crowther 2019 - Simulation Studies (ADEMP)

- [[Morris et al 2019 - Estimates Data Checks, n_sim Choice and Analysis Remarks]] — The analysis side of Morris, White & Crowther (2019, §5 minus the performance-measure table).
- [[Morris et al 2019 - Reporting, Tables and Zip and Lollipop Plots]] — How Morris, White & Crowther (2019, §6) say a simulation study should be written up and displayed.

### Simulation-Based Method Validation / Zhang Vaver 2017 - Aggregate Marketing System Simulator

- [[AMSS Paid Search Module (Queries, Auction, Organic vs Paid)]] — Paid search in AMSS is driven by **demand**.
- [[AMSS Sales Event - Demand Curves, Competition and Post-Purchase Migration]] — The last event each week turns hidden segment counts into **sales**.

### Time Series Validation / Bergmeir Hyndman Koo 2018 - CV for Time Series

- [[Bergmeir 2018 - Conclusions, Decision Rule and Scope Limits]] — [[Bergmeir Hyndman Koo 2018 - CV for Time Series - Overview|Bergmeir, Hyndman & Koo]] conclude that **standard K-fold CV is the better choice than OOS evaluation for purely autoregressive forecasters whose residuals are uncorrelated**.

## Stage 6

### Explanations, Causality and Proxies / Dillon et al - SHAP and Causal Insights

- [[Dillon et al - Summary, Limitations and Marketing Implications]] — The article concludes: "Unless features in a model are the result of experimental variation, applying SHAP to predictive models without considering confounding is generally not an appropriate tool to measure causal impacts used to inform policy."

### Explanations, Causality and Proxies / Janzing et al 2020 - Feature Relevance as a Causal Problem

- [[Janzing 2020 - Conclusions, Limitations and Model-vs-World Attribution]] — §5 restates the paper's claim.

### Explanations, Causality and Proxies / Manheim Garrabrant 2018 - Variants of Goodhart's Law

- [[Manheim Garrabrant - Goodhart Variants in Marketing Measurement and Model Validation]] — This note applies the Manheim-Garrabrant taxonomy to marketing analytics and model validation.

### Feature Importance and Stability / Fisher Rudin Dominici 2019 - Model Class Reliance

- [[Model Class Reliance - Recidivism Case Study]] — The authors use MCR to bound how much the proprietary COMPAS violent-recidivism score relies on race and sex, or their unmeasured proxies.

### Feature Importance and Stability / Meinshausen Buhlmann 2010 - Stability Selection

- [[Stability Selection Simulation Study - Designs A-G and Results]] — Seven design matrices (five simulated, two real: motif regression and riboflavin) with synthetic sparse $\beta$ give 64 scenarios.

### Feature Importance and Stability / Strobl et al 2008 - Conditional Variable Importance

- [[Strobl 2008 - Discussion, mtry Guidance and Limitations]] — §5 summarizes the paper.

### Model Risk Governance / NIST AI RMF 1.0

- [[NIST AI RMF - How AI Risks Differ and Human-AI Interaction]] — **Appendix B** explains why AI needs its own risk framework.
- [[NIST AI RMF - MEASURE Function]] — **MEASURE** "employs quantitative, qualitative, or mixed-method tools, techniques, and methodologies to analyze, assess, benchmark, and monitor AI risk and related impacts" (§5.3, p. 28).

### Model Risk Governance / SR 11-7 - Model Risk Management Guidance

- [[SR 11-7 - Applying Model Risk Management to Marketing Analytics]] — SR 11-7 is bank supervision, but none of its definitions are bank-specific: media-mix models, attribution models, key-driver models and budget optimisers all "process input data into quantitative estimates" that drive spending, so they are models under SR 11-7.
- [[SR 11-7 - Model Inventory and Documentation Standards]] — The last two subsections of SR 11-7 §VI (pp. 20-21).
- [[SR 11-7 - Ongoing Monitoring, Process Verification, Overrides and Benchmarking]] — The second core element of SR 11-7 validation (§V.2, pp. 12-13) confirms that a model in production "is appropriately implemented and is being used and is performing as intended," and detects when changing products, clients or market conditions require adjustment, redevelopment or replacement.

### Overfitting and False Discovery / Breiman 2001 - Statistical Modeling The Two Cultures

- [[Breiman 2001 - Information from a Black Box - Hepatitis, Liver and Microarray Examples]] — §11 resolves the Occam dilemma by changing the goal: "The goal is not interpretability, but accurate information."

### Overfitting and False Discovery / Ioannidis 2005 - Why Most Published Findings Are False

- [[Ioannidis 2005 - Remedies, Limitations and Later Critiques]] — Ioannidis's closing section admits that the true "gold standard" is unattainable but proposes four ways to raise post-study probability.

### Overfitting and False Discovery / Simmons Nelson Simonsohn 2011 - False-Positive Psychology

- [[Simmons 2011 - Criticisms, Nonsolutions and Concluding Remarks]] — The General Discussion (pp. 1364-1365) answers two kinds of criticism.

### Simulation-Based Method Validation / Morris White Crowther 2019 - Simulation Studies (ADEMP)

- [[Morris et al 2019 - Applying ADEMP to Marketing-Model Validation]] — Two worked ADEMP protocols that carry Morris, White & Crowther's framework into marketing analytics: **(1)** validating a Bayesian media mix model's ROAS recovery and interval coverage, and **(2)** validating a SHAP-based driver-ranking pipeline built from per-segment tree models of a shared aggregate KPI.
- [[Morris et al 2019 - Protocols, Code Release, Consortia and Limits]] — The discussion section of Morris, White & Crowther (2019, §8).
- [[Morris et al 2019 - Worked Example Exponential vs Weibull vs Cox]] — The paper's complete demonstration of ADEMP (§7).

### Simulation-Based Method Validation / Zhang Vaver 2017 - Aggregate Marketing System Simulator

- [[AMSS Ground Truth - Counterfactual Scenarios and Simulated ROAS]] — AMSS gets **ground truth** by running **virtual experiments**.

## Stage 7

### Feature Importance and Stability / Fisher Rudin Dominici 2019 - Model Class Reliance

- [[Model Class Reliance - Discussion, Limitations and Extensions]] — The authors' conclusion (§11) presents MCR as a "more comprehensive and robust" importance measure than single-model VI.

### Feature Importance and Stability / Meinshausen Buhlmann 2010 - Stability Selection

- [[Stability Selection Figs 5-6 - Per-Cell Power Readings]] — The paper's main power evidence is two bar charts.

### Model Risk Governance / NIST AI RMF 1.0

- [[NIST AI RMF - MANAGE Function]] — **MANAGE** "entails allocating risk resources to mapped and measured risks on a regular basis and as defined by the GOVERN function.

### Model Risk Governance / SR 11-7 - Model Risk Management Guidance

- [[SR 11-7 - Validation of Vendor and Third-Party Models]] — SR 11-7 (§V, pp. 15-16) holds vendor and third-party products — "data, parameter values, and complete models" — to the **same principles** as in-house models, with a modified process.

### Overfitting and False Discovery / Breiman 2001 - Statistical Modeling The Two Cultures

- [[Breiman 2001 - Discussion by Cox, Efron, Hoadley and Parzen and Rejoinder]] — Four published discussions and Breiman's rejoinder (pp. 216-231).

### Simulation-Based Method Validation / Zhang Vaver 2017 - Aggregate Marketing System Simulator

- [[AMSS MMM Evaluation - Simple Scenario and Lagged-Effects Study]] — The paper demonstrates AMSS with a deliberately easy two-channel world: TV and paid search, 156 observed weeks, 1,000 datasets, known seasonality, no lag, no interactions.

## Stage 8

### Feature Importance and Stability / Meinshausen Buhlmann 2010 - Stability Selection

- [[Stability Selection - Discussion, Limitations and Practice]] — The authors' discussion (§5) makes four claims:

### Model Risk Governance / NIST AI RMF 1.0

- [[NIST AI RMF - Applying the Framework to Marketing Analytics Models]] — This note works through the AI RMF Core for typical marketing-analytics models: media-mix models, per-segment driver models built with tree ensembles and SHAP, and demand forecasts.

### Simulation-Based Method Validation / Zhang Vaver 2017 - Aggregate Marketing System Simulator

- [[AMSS Discussion, Limitations and Validation Practice]] — The authors' conclusion (§5): simulation is "an essential tool" for comparing measurement methods.

## Cycles

Each line is a loop of prerequisites, read as "depends on" from left to right. The last link of each loop was ignored when ordering.

- [[Kumar et al 2020 - Problems with Shapley-Value Explanations - Overview]] → [[Shapley Values and SHAP Value Functions]] → [[Kumar et al 2020 - Problems with Shapley-Value Explanations - Overview]]
