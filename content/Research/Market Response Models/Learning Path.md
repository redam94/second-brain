---
title: Market Response Models - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/market-response
generated: true
date_updated: 2026-12-04
---

# Market Response Models - Learning Path

> [!summary]
> A reading order for the 109 notes of [[Research/Market Response Models/_Index|Market Response Models]], in 18 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Potential Outcomes Framework]] (Bayesian Statistics) — needed by 9 notes
- [[Instrumental Variables]] (Econometrics) — needed by 6 notes
- [[Activity Bias in Advertising]] (Research Methodology) — needed by 5 notes
- [[Omitted Variables Bias]] (Econometrics) — needed by 5 notes
- [[Single-Parameter Models]] (Bayesian Statistics) — needed by 5 notes
- [[Differences-in-Differences]] (Econometrics) — needed by 4 notes
- [[Local Average Treatment Effects]] (Econometrics) — needed by 4 notes
- [[Power Analysis and Sample Size]] (Research Methodology) — needed by 4 notes
- [[The Experimental Ideal]] (Econometrics) — needed by 4 notes
- [[The Selection Problem]] (Econometrics) — needed by 4 notes
- [[Survival Analysis]] (Research Methodology) — needed by 3 notes
- [[Common Support and Overlap]] (Econometrics) — needed by 2 notes
- [[Conditional Independence Assumption]] (Econometrics) — needed by 2 notes
- [[Hierarchical Models]] (Bayesian Statistics) — needed by 2 notes
- [[Propensity Score Matching - Overview]] (Econometrics) — needed by 2 notes
- [[Randomization Inference - Overview]] (Econometrics) — needed by 2 notes
- [[Bayesian Structural Time-Series Model]] (Bayesian Statistics) — needed by 1 note
- [[Covariate Balance Diagnostics]] (Econometrics) — needed by 1 note
- [[CUPED and Regression-Adjusted Variance Reduction]] (Research Methodology) — needed by 1 note
- [[DML Estimators for ATE and the Interactive Model]] (Econometrics) — needed by 1 note
- [[Empirical Bayes Interpretation of Shrinkage]] (Bayesian Statistics) — needed by 1 note
- [[Fisher Randomization Test and the Sharp Null]] (Econometrics) — needed by 1 note
- [[HMC and Stan in Practice]] (Bayesian Statistics) — needed by 1 note
- [[Instrumental Variables and Principal Stratification]] (Bayesian Statistics) — needed by 1 note
- [[MCMC Basics]] (Bayesian Statistics) — needed by 1 note
- [[Multiple Testing Corrections]] (Research Methodology) — needed by 1 note
- [[Observational vs Experimental Methods in Advertising]] (Research Methodology) — needed by 1 note
- [[Overfitting and Information Criteria]] (Bayesian Statistics) — needed by 1 note
- [[Propensity Score and the Balancing Property]] (Econometrics) — needed by 1 note
- [[Propensity Score Matching - Balancing Theorem and Failure Modes]] (Econometrics) — needed by 1 note
- [[Sensitivity Analysis in Observational Studies]] (Bayesian Statistics) — needed by 1 note
- [[Standard Errors and Clustering]] (Econometrics) — needed by 1 note
- [[Synthetic Control]] (Econometrics) — needed by 1 note
- [[Type S and Type M Errors]] (Research Methodology) — needed by 1 note

## Stage 1

### Customer Lifetime Value

- [[Customer Lifetime Value - Overview]] — **Customer lifetime value (CLV)** is the present value of the future cash flows attributable to a customer.

### Introduction

- [[Market Response Models - Overview]] — A market response model (MRM) is an empirical specification of the quantitative relationship between marketing decision variables and market outcomes (sales, market share).

### User-Level Ad Experiments

- [[Gordon et al 2019 - Facebook Experiment Design and Exposure Endogeneity]] — Sections 1-2 of Gordon, Zettelmeyer, Bhargava & Chapsky (2019).
- [[User-Level Ad Experiments - Overview]] — A **user-level ad experiment** randomizes *individual identifiers* (cookies, device IDs, logged-in accounts) into a group that is **eligible** for a campaign and a **holdout** that is not, and reads the causal ("incremental") effect of the campaign off the difference in outcomes.

### User-Level Ad Experiments / Paid Search Field Experiment (Blake et al 2015)

- [[Blake 2015 - SEM Mechanics and the Endogeneity of Click-Priced Spend]] — The motivation of Blake, Nosko & Tadelis.

## Stage 2

### Customer Lifetime Value

- [[Gamma-Gamma Model of Monetary Value]] — The **gamma-gamma (GG)** model is the spend sub-model that turns a transaction forecast into a value forecast.
- [[Pareto-NBD Model]] — The **Pareto/NBD** model of Schmittlein, Morrison & Colombo (1987, "SMC") describes repeat buying in a **noncontractual, continuous-time** setting where customer "death" is never observed.
- [[Shifted-Beta-Geometric Model for Contractual Retention]] — In a **contractual, discrete-time** business (annual subscriptions, memberships) churn is observed, so the task is not to infer who is alive but to **project the survivor curve** beyond the data in order to compute expected tenure and CLV.

### Introduction

- [[Response Models for Marketing Management]] — Chapter 1 establishes the normative framework for using market response models in management.

### User-Level Ad Experiments

- [[Gordon et al 2019 - RCT Estimands, Unconfoundedness and Six Observational Estimators]] — The formal core of Gordon et al. (2019), §3-4.
- [[Gordon et al 2019 - Study Sample, Covariate Sets and Randomization Check]] — Section 5 of Gordon et al. (2019).
- [[Intent-to-Treat, PSA and Ghost Ad Designs]] — All user-level ad experiments share the same randomization — eligible vs held out — and differ in how they locate the control arm's **counterfactual treated** users.
- [[Lewis Rao 2015 - Unfavorable Economics of Ad Measurement - Overview]] — Lewis & Rao (QJE 2015; earlier circulated as "On the Near Impossibility of Measuring the Returns to Advertising") use 25 randomized display-ad experiments run on Yahoo!
- [[The Unfavorable Economics of Ad Experiments - Power and Signal-to-Noise]] — Lewis & Rao (2015) analyse 25 large Yahoo!

### User-Level Ad Experiments / Paid Search Field Experiment (Blake et al 2015)

- [[Blake 2015 - Brand Keyword Experiments and Paid-Organic Substitution]] — Three tests of eBay's **brand-keyword** paid search.

## Stage 3

### Customer Lifetime Value

- [[BG-NBD Model]] — The **beta-geometric/NBD (BG/NBD)** model (Fader, Hardie & Lee 2005, *Marketing Science*) changes one line of the [[Pareto-NBD Model]] story: instead of dying at an exponentially distributed *time*, a customer becomes inactive **immediately after a purchase with probability $p$**, with $p \sim \text{beta}(a,b)$ across customers.
- [[RFM Sufficient Statistics and Iso-Value Curves]] — Direct marketers have long scored customers on **recency, frequency and monetary value (RFM)**.

### Introduction

- [[Markets Data and Sales Drivers]] — Chapter 2 covers the empirical raw material for market response models: data sources (scanner, warehouse, panels, mail), measurement of marketing variables (stock variables, relative indices, GRPs), aggregation choices (brand/category, store/market/national, weekly/monthly), and response measures (sales, market share, baseline).

### User-Level Ad Experiments

- [[From ITT to Treatment-on-the-Treated in Ad Experiments]] — In an ad holdout, assignment $Z$ is random and exposure $W$ is not.
- [[Gordon et al 2019 - Propensity Estimation, Bootstrap Inference and Balance Diagnostics]] — Section 6 of Gordon et al. (2019).
- [[Lewis Rao 2015 - Reference List and Cited Literature]] — The paper's reference list (pp. 1972-1973) has 31 works.
- [[Lewis Rao 2015 - Table I Summary of the 25 Yahoo Display Experiments]] — Table I describes the 25 RCTs: 19 campaigns from 5 large retailers (outcome = in-store + online sales) and 6 from 2 financial-services firms (outcome = new online brokerage accounts), run 2007-2011.
- [[Predicted Ghost Ads and Ghost Bids Mechanics]] — A pure ghost ad requires the platform to *know* when it would have shown the focal ad to a control user.

## Stage 4

### Customer Lifetime Value

- [[Bayesian and Hierarchical Extensions of CLV Models]] — The classical CLV models are already two-level hierarchical models — customers' latent rates are draws from a population distribution — but they are fitted by maximizing the *marginal* likelihood and then plugging point estimates into conditional expectations (parametric empirical Bayes).

### Static Response Models

- [[Functional Forms in Marketing]] — Chapter 3 is the technical core of the book, cataloguing ten functional forms for the sales response function $Q = f(X)$, each with full derivation, elasticity formula, shape properties, and marketing interpretation.

### User-Level Ad Experiments

- [[Conversion Lift Studies on Ad Platforms]] — Large ad platforms now sell (or give away) user-randomized holdout experiments as a product.
- [[Gordon et al 2019 - RCT ITT and ATT Lifts for 15 Studies]] — The experimental ground truth in Gordon et al. (2019), §7.1.
- [[Identity Fragmentation and the Privacy-Era Limits of User-Level Tests]] — A user-level experiment presumes that the unit randomized, the unit exposed and the unit whose outcome is measured are the same person.

## Stage 5

### Static Response Models

- [[Aggregation of Relations]] — Market response models are almost always estimated on aggregate data (stores, markets, or national), while the underlying behavioral processes occur at the individual level.
- [[Market Share Models]] — Market share models specify competitive share directly as a function of brand-level marketing variables, ensuring shares sum to one across brands.

### User-Level Ad Experiments

- [[Experimental Benchmarks for Observational Ad Measurement]] — Two Facebook studies apply LaLonde's (1986) within-study-comparison logic to advertising: take an RCT, **throw away the randomized control group**, estimate the ad effect from exposed vs unexposed users in the test arm with observational methods, and compare with the RCT's ATT lift.
- [[Gordon et al 2019 - Facebook RCTs vs Observational Ad Measurement - Overview]] — **Question.**
- [[Gordon et al 2019 - Observational Lift Estimates by Study and Method]] — The main empirical result of Gordon et al. (2019), §7.2-7.3.

## Stage 6

### Static Response Models

- [[Design of Static Response Models]] — A static response model estimates the contemporaneous (same-period) relationship between marketing instruments and sales.

### User-Level Ad Experiments

- [[Gordon et al 2019 - Reference List and Cited Literature]] — The paper's reference list (pp. 43-47) has **69 works**.
- [[Gordon et al 2019 - Sensitivity to Unobservables and Bias-Reduction Ratio]] — Section 8 and the online appendix of Gordon et al. (2019).

## Stage 7

### Dynamic Response Models

- [[Carryover Effects and Distributed Lags]] — Chapter 4 is the dynamic core of the book.

### User-Level Ad Experiments

- [[Gordon et al 2019 - Conclusions, Caveats and Related Literature]] — How Gordon et al. (2019) frame and qualify their findings.

## Stage 8

### Bayesian Media Mix Modeling

- [[Carryover (Adstock) Functional Forms]] — The **adstock** transformation captures advertising's carryover (lag) effect by replacing current spend with a finite, normalized weighted average of current and past spend over $L$ periods.

### Dynamic Response Models

- [[Reaction Functions and Competitive Dynamics]] — Competitors observe each other's marketing actions and respond.
- [[Shape of the Marketing Response Function]] — The shape of the response function (concave, convex, S-shaped, or linear) has profound implications for optimal budget allocation, pulsing strategies, and competitive dynamics.

## Stage 9

### Bayesian Media Mix Modeling

- [[Shape (Saturation) Effects]] — The **shape effect** captures diminishing returns: at high spend, advertising saturates.

### Dynamic Response Models

- [[Design of Dynamic Response Models]] — Dynamic models extend static response models by incorporating time: current sales depend on past advertising, past sales (carryover), and past competitive actions.

## Stage 10

### Bayesian Media Mix Modeling

- [[Bayesian Media Mix Modeling - Overview]] — Media mix models (MMM) are regression models advertisers use to measure media effectiveness and guide budget allocation.

### Estimation and Testing

- [[Parameter Estimation in Market Response]] — Chapter 5 covers the estimation toolkit for market response models: OLS and its 8 assumptions, GLS/FGLS for autocorrelated errors, SUR for multi-equation systems, 2SLS/3SLS for simultaneous equations, and Bayesian approaches including hierarchical Bayes (HB) and Empirical Bayes (EB).

### Time Series Analysis

- [[Single Marketing Time Series]] — Chapter 6 applies Box-Jenkins ARIMA methodology to individual marketing time series (sales, advertising, price).

### User-Level Ad Experiments

- [[Lewis Rao 2015 - The Advertiser's Problem and Marginal ROI]] — Lewis & Rao model a campaign by its cost per user $c$ and a concave sales response $\beta(c)$.

## Stage 11

### Bayesian Media Mix Modeling

- [[Bayesian Estimation and Priors for MMM]] — The nonlinear MMM is estimated by MCMC (a customized C++ Gibbs/slice sampler and a STAN/HMC implementation), placing support-respecting priors on each parameter: beta/uniform for the retention rate $\alpha$ and half-saturation $\mathcal{K}$, uniform for the delay $\theta$, gamma for the slope $\mathcal{S}$, and half-normal for the nonnegative coefficients $\beta$.
- [[Jin 2017 MMM - Simulation Design, Signal Strength and Priors]] — Section 5.1 sets up the synthetic dataset that every simulation in the paper reuses (Sections 5, 6 and 7).

### Empirical Findings and Applications

- [[Marketing Generalizations Overview]] — Chapter 8 synthesizes empirical findings into marketing generalizations — regularities in market response relationships that hold across multiple studies and conditions.

### Estimation and Testing

- [[Flexible Functional Forms]] — Flexible functional forms provide second-order approximations to an arbitrary unknown response function without committing to a specific parametric shape.
- [[Model Testing and Specification]] — After estimation, models must be validated: coefficients tested for significance, overall fit assessed, and specification errors detected.

### Geo-Experiment Methodology

- [[Geo-Experiment Methodology - Overview]] — A **geo experiment** partitions a market into non-overlapping geographic regions ("geos"), randomly (or in small samples, deliberately "matched") assigns them to treatment/control, perturbs ad spend in the treatment geos, and estimates the incremental effect on a response metric from the resulting geo-level (or aggregate) time series.

### Time Series Analysis

- [[Transfer Function Model]] — Transfer function (TF) models relate a marketing output series $y_t$ (sales) to one or more input series $x_t$ (advertising, price) while accounting for the autocorrelated noise structure.

### User-Level Ad Experiments

- [[Lewis Rao 2015 - Impact-to-SD Ratio Derivation and Calibrated Campaign]] — For a two-arm experiment with equal arms and variances, the $R^2$ of the treatment dummy equals $\tfrac14(\Delta\bar y/\hat\sigma)^2$ and the $t$-statistic equals $\sqrt{N/2}\,(\Delta\bar y/\hat\sigma)$, so everything hinges on the impact-to-standard-deviation ratio (Cohen's $d$).

## Stage 12

### Bayesian Media Mix Modeling

- [[Jin 2017 MMM - Sample Size vs Bias Study (Two vs Sixty Years)]] — Section 6 of Jin, Wang, Sun, Chan & Koehler (2017) repeats the Section 5 estimation on **500 simulated datasets** at two sample sizes — **two years** (104 weeks) and **sixty years** of weekly data (about 3,120 weeks, 30 times as many rows) — with the same priors (Table 3).
- [[Jin 2017 MMM - STAN Sampler Code and MCMC Implementation]] — The paper's appendix gives a complete **Stan program** for the delayed-adstock + Hill MMM (Eq. 7) with the Table 3 priors.
- [[ROAS, mROAS, and Optimal Media Mix]] — From the fitted MMM, advertisers want attribution metrics: **ROAS** (return on ad spend — total incremental revenue per dollar of channel spend) and **mROAS** (marginal ROAS — extra revenue from one more unit of spend).

### Bayesian Media Mix Modeling / Heusch 2026 - Structural MMM Estimation from Geo-Experiments

- [[Heusch 2026 - Structural MMM Estimation from Geo-Experiments - Overview]] — Heusch (arXiv 2026) proposes to estimate one channel's MMM parameters (adstock decay $\alpha$, saturation $\lambda$, effectiveness $\beta$) directly from the weekly time series of geo-experiments instead of reducing each test to a single ROAS number.

### Empirical Findings and Applications

- [[Advertising and Promotion Effects]] — Empirical generalizations on advertising, consumer promotions (coupons), and trade promotions from brand-level market response studies.

### Estimation and Testing

- [[Model Selection and Exploratory Analysis]] — Model selection for market response models involves choosing among candidate functional forms, lag structures, and variable sets.

### Geo-Experiment Methodology

- [[Geo-Experiment Design and Power Analysis]] — **Geo-Based Regression (GBR)**, from Vaver & Koehler (2011), is the founding methodology for Google geo experiments.

### Geo-Experiment Methodology / Chen Au 2019 - Trimmed Match for Paired Geo Experiments

- [[Chen Au 2019 - Trimmed Match for Paired Geo Experiments - Overview]] — Chen & Au (Google; arXiv 2019, Annals of Applied Statistics 2022) show that in a randomized matched-pair geo experiment, if each geo's "uninfluenced response" $R_g-\theta_gS_g$ is unaffected by any assignment and all geos share one iROAS, the paired residuals $Y_i-\theta^*X_i$ are independent and symmetric about zero, even when ad budgets create interference between geos.

### Time Series Analysis

- [[Multivariate Persistence and Cointegration]] — When marketing variables are jointly evolving (nonstationary), VAR models capture the full dynamic system including six channels of total impact (contemporaneous, carryover, purchase reinforcement, feedback, decision rules, competitive reaction).

### User-Level Ad Experiments

- [[Lewis Rao 2015 - Table II Estimation Protocol, Windows and ROI Standard Errors]] — Section III.B estimates each experiment as precisely as the data allow (short post-campaign windows, filtering to post-exposure outcomes, PSA/active-user controls, lagged-sales and behavioural covariates) and still finds a median ROI standard error of **26.1%** for retailers (mean 61.8%) and **115%** for brokerages.

### User-Level Ad Experiments / Paid Search Field Experiment (Blake et al 2015)

- [[Blake 2015 - Non-Brand DMA Geo Experiment and DiD Estimates]] — eBay switched off **all non-brand paid search** on Google in **68 of 210 US DMAs**, chosen by a two-step procedure: random candidacy, then a split stratified on historical sales correlation, then a coin flip.
- [[Blake Nosko Tadelis 2015 - Paid Search Effectiveness - Overview]] — Blake, Nosko & Tadelis report a series of eBay field experiments that switched paid search (SEM) off.

## Stage 13

### Bayesian Media Mix Modeling

- [[Jin 2017 MMM - Prior Sensitivity Experiments on Beta and Half-Saturation]] — Section 7 reruns the two-year, 500-dataset simulation with different priors on the **maximum-effect coefficient $\beta$** and on the **half-saturation point $K$**.
- [[Jin 2017 MMM - Simulated ROAS, mROAS and Optimization Results]] — Section 5.2 applies the attribution and optimisation formulas of Section 4 (Eqs. 10-16) to the simulated dataset, where the true answer is known.
- [[MMM Model Selection and Application]] — The functional forms for carryover and shape are not known a priori, so Jin et al. fit competing specifications and pick among them by **BIC** ($-2\log\hat{\mathcal{L}} + k\log n$), which rewards fit and penalizes complexity.

### Bayesian Media Mix Modeling / Chen Lim 2026 - When Predictive Fit Misleads

- [[Chen Lim 2026 - When Predictive Fit Misleads - Overview]] — Chen & Lim (Measured Inc.; arXiv 2026) show that choosing among marketing mix model specifications by out-of-sample $R^2$, MAPE or RMSE can pick a model with clearly worse channel RoAS than a near-identically fitting alternative.

### Bayesian Media Mix Modeling / Heusch 2026 - Structural MMM Estimation from Geo-Experiments

- [[Heusch 2026 - Differencing Equation and Identification]] — In a geo-test of channel $A$, treatment and control outcomes share a common term $\mu_t$ (baseline, other channels, controls, unobserved factors) and differ only through channel $A$'s adstocked, saturated spend.

### Empirical Findings and Applications

- [[Price and Distribution Effects]] — Empirical generalizations on price own-elasticities, cross-price elasticities, asymmetric price effects, and distribution effects.

### Geo-Experiment Methodology

- [[Time-Based Regression Estimator for Geo Experiments]] — **Time-Based Regression (TBR)**, from Kerman, Wang & Vaver (2017), analyzes a geo experiment by aggregating all treatment geos into one time series $y_t$ and all control geos into one time series $x_t$, fitting a simple regression of $y_t$ on $x_t$ during the pretest period, and using that fitted relationship to predict the **counterfactual** treatment-group time series during the test period.

### Geo-Experiment Methodology / Chen Au 2019 - Trimmed Match for Paired Geo Experiments

- [[Chen Au 2019 - iROAS Estimand, Interference and Assumptions]] — Chen & Au define the overall iROAS of a geo experiment as the ratio of average incremental response to average incremental ad spend, and show that a geo's "uninfluenced response" $Z_g=R_g-\theta_gS_g$ does not depend on its assignment.

### Geo-Experiment Methodology / Chen et al 2023 - Supergeo Design

- [[Chen et al 2023 - Supergeo Design - Overview]] — Chen, Doudchenko, Jiang, Stein & Ying (Google and Columbia, 2023) generalise the matched pairs geo design: instead of pairing single geos, pair **supergeos**, small groups of geos whose summed pretest responses match.

### Time Series Analysis

- [[Empirical Causal Ordering]] — VAR models make no a priori causal distinction between variables.

### User-Level Ad Experiments

- [[Lewis Rao 2015 - Table III Power and Experiment Size Multipliers]] — Table III asks how many times larger (in new, independent users) each of the 25 experiments would need to be for adequate power, defined as an expected $t$ of 3 (91% power, one-sided 5% test), under four hypothesis pairs of shrinking ROI difference: 100, 50, 10 and 5 points.
- [[User-Level vs Geo-Level Experiments - When to Use Which]] — User-level and geo-level experiments answer the same question — what would sales have been without this advertising?

### User-Level Ad Experiments / Paid Search Field Experiment (Blake et al 2015)

- [[Blake 2015 - Consumer and Product Heterogeneity in Paid Search Response]] — The geo experiment is large enough to estimate the effect of paid search separately for user segments, since every segment appears in both test and control DMAs.
- [[Blake 2015 - Non-Brand Traffic Substitution (Clicks vs Visits)]] — Unlike brand terms, non-brand ads do generate extra **clicks**.
- [[Blake 2015 - OLS vs IV Spend Elasticities and the Endogeneity Gap]] — How badly does the usual industry regression of sales on ad spend mislead for paid search?
- [[Blake 2015 - Working Paper vs Econometrica Version Differences]] — The vault's notes are built on **NBER Working Paper 20171 (May 2014)**.

## Stage 14

### Bayesian Media Mix Modeling

- [[Jin 2017 MMM - Shampoo Case Study Data, Diagnostics and Posteriors]] — Section 8 fits the model to **2.5 years of weekly data** ($n=106$) for a shampoo brand: log volume sales, five media and three retail controls.

### Bayesian Media Mix Modeling / Chen Lim 2026 - When Predictive Fit Misleads

- [[Chen Lim 2026 - Motivating Example Fit vs RoAS]] — On one simulated 8-location, 6-channel, 208-week dataset generated with a concave Hill saturation, the misspecified Weibull C candidate has the highest out-of-sample $R^2$ (0.99480 against 0.99477 for the correct Hill C), yet its RoAS mean absolute error is 0.614 against 0.419, a ratio of 1.47.

### Bayesian Media Mix Modeling / Heusch 2026 - Structural MMM Estimation from Geo-Experiments

- [[Heusch 2026 - Data Preparation and Bayesian Model]] — Each week of a geo-test becomes one self-contained row: the control-minus-treatment outcome difference plus the current and lagged spends of both groups.

### Empirical Findings and Applications

- [[Optimal Marketing Decisions and Forecasting]] — Given estimated market response functions, Chapter 9 derives optimal marketing decisions (budget, allocation, timing) and optimal prices.

### Geo-Experiment Methodology

- [[TBR Design Sensitivity and the Stationarity Assumption]] — [[Time-Based Regression Estimator for Geo Experiments|TBR]]'s precision and validity both hinge on one condition: that the linear relationship between the aggregated treatment and control time series is **stable (stationary)** across the pretest, intervention, and cooldown periods, absent the ad intervention itself.

### Geo-Experiment Methodology / Chen Au 2019 - Trimmed Match for Paired Geo Experiments

- [[Chen Au 2019 - Symmetry-Test Estimators and Model-Based Alternatives]] — Before Trimmed Match, geo experiments were analysed with model-based estimators (Geo-Based Regression and Time-Based Regression) whose assumptions, the authors argue, are hard to justify: GBR is sensitive to its weights and its second stage can suffer endogeneity, and TBR assumes an untestable stable pre/post relationship.

### Geo-Experiment Methodology / Chen et al 2023 - Supergeo Design

- [[Chen et al 2023 - Supergeo Model and the Bias of Trimming]] — Supergeo design pairs **groups** of geos ("supergeos") and randomises treatment within each pair; with supergeos of size one it is the classical matched pairs design.

### User-Level Ad Experiments

- [[Lewis Rao 2015 - Robustness, Scale, Targeting and Measurement Technology]] — Section IV asks where the pessimistic result does and does not generalize.

### User-Level Ad Experiments / Paid Search Field Experiment (Blake et al 2015)

- [[Blake 2015 - ROI Derivation from Experimental Log-Sales Effects]] — The paper turns a log-sales treatment coefficient $\beta_1$ into a short-term ROI using only total revenue $R_1$ and channel spend $S_1$: $\text{ROI}\approx\frac{\beta_1}{1+\beta_1}\frac{R_1}{S_1}-1$, valid when spend in the "off" condition is about zero.

## Stage 15

### Bayesian Media Mix Modeling

- [[Jin 2017 MMM - Conclusions, Limitations and Extensions]] — The paper concludes that the flexible Bayesian MMM can be estimated well **on large datasets**.

### Bayesian Media Mix Modeling / Chen Lim 2026 - When Predictive Fit Misleads

- [[Chen Lim 2026 - MMM Specification and Constrained Estimation]] — The candidate MMMs are multiplicative (log-sales) models with location-specific media coefficients, geometric adstock and one of four saturation curves: Hill or Weibull, each concave ($0<O\le1$, "C-shape") or sigmoidal ($O>1$, "S-shape").

### Bayesian Media Mix Modeling / Heusch 2026 - Structural MMM Estimation from Geo-Experiments

- [[Heusch 2026 - Synthetic Geo-Test Results]] — On a synthetic three-year online retailer whose budgets respond to expected demand and whose bidding chases performance, the PLA channel has true ROAS 4.20x. An observational MMM with standard controls estimates 10.66x, and one given the true confounders still 8.45x; both 90% intervals exclude the truth.

### Empirical Findings and Applications

- [[Implementation of Market Response Models]] — Chapter 10 addresses the organizational and practical challenges of implementing market response models in firms.

### Geo-Experiment Methodology / Chen Au 2019 - Trimmed Match for Paired Geo Experiments

- [[Chen Au 2019 - Trimmed Match Estimator and Confidence Interval]] — Trimmed Match estimates the iROAS $\theta^*$ of a randomized paired geo experiment by solving "the trimmed mean of $\epsilon_i(\theta)=Y_i-\theta X_i$ equals zero" for a trim rate $\lambda\in[0,1/2)$.

### Geo-Experiment Methodology / Chen et al 2023 - Supergeo Design

- [[Chen et al 2023 - NP-Hardness and MIP Formulation]] — The supergeo design minimises $\sum_k(Z_{G_{k,+}}-Z_{G_{k,-}})^2$, where $Z$ is in practice the pretest response, subject to each supergeo pair containing between $\ell$ and $u$ geos (the paper uses $\ell=2$, $u=4$).

### User-Level Ad Experiments

- [[Lewis Rao 2015 - Market Implications, Persuasion Games and Conclusion]] — Because reliable feedback on ad returns is scarce, the authors draw four market-level implications: (1) weak "selective pressure" lets similar firms differ in ad spend by up to an order of magnitude; (2) noisy ROI estimates create moral hazard in reporting inside the firm (a Shin 1994 persuasion game in which media buyers pass on good news and filter bad, and managers rationally discount); (3) informative RCTs need tens of millions of users per cell, which only the largest publishers can supply, creating a new economy of scale; (4) the market as a whole may hold incorrect beliefs about advertising's causal impact, a problem masked by a "quantitative veneer" that consulting or supplements lack.

### User-Level Ad Experiments / Paid Search Field Experiment (Blake et al 2015)

- [[Blake 2015 - Discussion, Limitations and Lessons for Marketing Measurement]] — §6 asks why well-known brands spend so much on a channel that, measured causally, barely works.

## Stage 16

### Bayesian Media Mix Modeling / Chen Lim 2026 - When Predictive Fit Misleads

- [[Chen Lim 2026 - RoAS-Focused Evaluation Framework]] — When credible experimental RoAS estimates exist, fit every plausible specification on training data, compute each one's channel RoAS for the same contrast the experiments measure, and select the specification with the smallest RoAS mean absolute error against the benchmarks (Algorithm 1, Eq. 10).

### Bayesian Media Mix Modeling / Heusch 2026 - Structural MMM Estimation from Geo-Experiments

- [[Heusch 2026 - Calibration Methods and MMM Integration]] — The paper places its estimator against the three calibration routes in common MMM software: Meridian's ROAS priors, Robyn's lift-calibration objective and pymc-marketing's lift-test likelihood.

### Geo-Experiment Methodology / Chen Au 2019 - Trimmed Match for Paired Geo Experiments

- [[Chen Au 2019 - Trim Rate Selection and Simulation Study]] — The trim rate is chosen by minimising the width of a two-sided $100(1-\alpha_0)\%$ Trimmed Match interval with $\alpha_0=0.5$, an extension of Jaeckel's variance-minimising rule that also works under budget constraints.

### Geo-Experiment Methodology / Chen et al 2023 - Supergeo Design

- [[Chen et al 2023 - Empirical Evaluation on DMA Data]] — On two real online advertising datasets covering all 210 US DMAs, with artificial "heavy-up" treatment injected and 10,000 random assignments, supergeo design with the plain empirical estimator cuts RMSE sharply relative to matched pairs with the same estimator (dataset A 0.97 to 0.42, B 2.03 to 0.30 under homogeneous iROAS) and is comparable to Trimmed Match on matched pairs without discarding any geo.
- [[Chen et al 2023 - Supergeo Size, Robustness and Inference]] — Bigger supergeos fit the pretest data better but not the test data, and they leave fewer random assignments.

## Stage 17

### Bayesian Media Mix Modeling / Chen Lim 2026 - When Predictive Fit Misleads

- [[Chen Lim 2026 - Geo-Holdout Application Two Advertisers]] — On weekly national data from two advertisers (156 weeks; 10 and 6 paid channels) with 16 and 8 completed geo-holdout experiments, four saturation specifications fit almost equally well (in-sample $R^2$ 0.979-0.986 and 0.752-0.774) but give channel RoAS that differ by up to an order of magnitude.
- [[Chen Lim 2026 - Replicated Simulation Findings]] — Across 320 datasets per condition and three stress tests, the highest-$R^2$ MMM is also the most RoAS-accurate in 75.6% of datasets when the candidate set contains the true adstock and saturation and noise is low, in about half at high noise ($\sigma=0.2$: 52%), and in about a third when every candidate has the wrong carryover (35.0% for a delayed adstock, 32.8% when adstock is omitted).

### Geo-Experiment Methodology / Chen Au 2019 - Trimmed Match for Paired Geo Experiments

- [[Chen Au 2019 - Case Studies and Discussion]] — Three real randomized matched-pair geo experiments (60 to 105 pairs, in the United States or Canada) have heavy-tailed paired differences, with kurtosis from 10 to 80.

## Stage 18

### Bayesian Media Mix Modeling / Chen Lim 2026 - When Predictive Fit Misleads

- [[Chen Lim 2026 - Discussion and Practitioner Workflow]] — The paper's managerial message: good predictive fit is not enough for media investment decisions, because a model can fit past sales well and still credit the wrong channels.
