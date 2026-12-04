---
title: "Evidence Synthesis, Generalization and Privacy - Learning Path"
tags:
  - type/learning-path
  - source/generated
  - topic/differential-privacy
generated: true
date_updated: 2026-12-04
---

# Evidence Synthesis, Generalization and Privacy - Learning Path

> [!summary]
> A reading order for the 209 notes of [[Research/Evidence Synthesis, Generalization and Privacy/_Index|Evidence Synthesis, Generalization and Privacy]], in 10 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Potential Outcomes Framework]] (Bayesian Statistics) — needed by 7 notes
- [[Hierarchical Models]] (Bayesian Statistics) — needed by 4 notes
- [[Directed Acyclic Graphs]] (Econometrics) — needed by 3 notes
- [[Rosenman 2020 - Combining Observational and Experimental Datasets - Overview]] (Applied Bayesian Model Families) — needed by 3 notes
- [[Power Analysis and Sample Size]] (Research Methodology) — needed by 2 notes
- [[Propensity Score and the Balancing Property]] (Econometrics) — needed by 2 notes
- [[Athey Chetty Imbens Kang 2016 - Surrogate Index - Overview]] (Research Methodology) — needed by 1 note
- [[Causal Discovery - Overview]] (Causal Discovery) — needed by 1 note
- [[Causal Estimands]] (Bayesian Statistics) — needed by 1 note
- [[Common Support and Overlap]] (Econometrics) — needed by 1 note
- [[Conditional Independence Assumption]] (Econometrics) — needed by 1 note
- [[Do-Calculus in Summary Causal DAGs]] (Bayesian Statistics) — needed by 1 note
- [[Instrumental Variables]] (Econometrics) — needed by 1 note
- [[Missing Data Models]] (Bayesian Statistics) — needed by 1 note
- [[Nonparametric Models Overview]] (Bayesian Statistics) — needed by 1 note
- [[Q - The Common Structure of Doubly-Robust Estimators]] (Questions-and-Answers) — needed by 1 note

## Stage 1

### Benchmark Development / Dehghani 2021 - The Benchmark Lottery

- [[Dehghani 2021 - The Benchmark Lottery - Overview]] — Dehghani, Tay, Gritsenko, Zhao, Houlsby, Diaz, Metzler and Vinyals argue that many factors other than algorithmic superiority determine which method looks best on ML benchmarks.

### Benchmark Development / Deng 2009 - ImageNet

- [[Deng 2009 - ImageNet - Overview]] — Deng, Dong, Socher, Li, Li and Fei-Fei (CVPR 2009) introduce ImageNet, a large-scale image ontology built on the WordNet noun hierarchy: the goal is 500-1000 clean, full-resolution images for each of about 80,000 synsets (about 50 million images).

### Benchmark Development / Dorie 2019 - ACIC 2016 Causal Inference Competition

- [[Dorie 2019 - Motivation and Shortcomings of Method Comparisons]] — Method papers usually compare an inventor's method with a few, often naive, competitors on uncalibrated simulations or on a single constructed observational study, and inconclusive results go to the file drawer.

### Benchmark Development / Gebru 2021 - Datasheets for Datasets

- [[Gebru 2021 - Motivation, Objectives and Development Process]] — Models inherit the characteristics of their training and evaluation data, and there is no standard for documenting datasets.

### Benchmark Development / Liang 2022 - Holistic Evaluation of Language Models

- [[Liang 2022 - Holistic Evaluation Framework and Taxonomy]] — HELM defines three primitives, a scenario (what we want the model to do), an adaptation procedure (how the model is turned into a system), and metrics (what we want from it), and runs are (scenario, adaptation, metric) triples.

### Benchmark Development / Wang 2018 - GLUE

- [[Wang 2018 - Diagnostic Dataset]] — GLUE's diagnostic dataset is a small, manually curated NLI test (1,100 labeled examples from 550 sentence pairs, each labeled in both directions) tagged with linguistic phenomena under four coarse categories: Lexical Semantics, Predicate-Argument Structure, Logic, and Knowledge.

### Causal Transportability / Allcott 2015 - Site Selection Bias in Program Evaluation

- [[Allcott 2015 - Motivating Evidence from Microfinance and Clinical Trials]] — Two descriptive tests of whether RCT sites resemble policy-relevant target sites.

### Causal Transportability / Athey Chetty Imbens 2020 - Experimental Selection Correction

- [[Athey Chetty Imbens 2020 - Experimental Selection Correction - Overview]] — Athey, Chetty & Imbens combine an experiment that observes the treatment and a short-run (secondary) outcome with an observational dataset that observes the treatment, the secondary outcome and the long-run (primary) outcome but where treatment is not randomized.

### Causal Transportability / Dahabreh 2020 - Extending Inferences from Trial to Target Population

- [[Dahabreh 2020 - Extending Inferences from a Randomized Trial - Overview]] — Dahabreh, Robertson, Steingrimsson, Stuart and Hernán (2020, *Statistics in Medicine* 39(14), a tutorial; arXiv:1805.00550v3) show how to estimate the average treatment effect in a target population of trial *non-participants* using trial outcome data plus only baseline covariates from the target sample.

### Causal Transportability / Pearl Bareinboim 2014 - External Validity and Transportability

- [[Pearl Bareinboim 2014 - External Validity and Transportability - Overview]] — Pearl and Bareinboim replace the usual list of "threats to external validity" with a list of **licenses to transport**: explicit graphical assumptions (selection diagrams) under which a causal effect learned in an experiment on population $\Pi$ can be recomputed for a different population $\Pi^*$ where only observational data exist.

### Causal Transportability / Yang et al 2025 - Cross-Validated Causal Inference

- [[Yang et al 2025 - Cross-Validated Causal Inference - Overview]] — Yang, Lin, Athey, Jordan & Imbens estimate an average treatment effect from a small randomized experiment plus a larger, possibly confounded observational dataset by solving one weighted empirical-risk problem: $(1-\lambda)$ times an experimental loss (how far the causal parameter is from the experimental estimate) plus $\lambda$ times an observational loss (how well a full outcome model fits the observational data).

### Differential Privacy / Abadi 2016 - Deep Learning with Differential Privacy

- [[Abadi 2016 - DP-SGD Algorithm and Implementation]] — DP-SGD replaces the SGD minibatch gradient with a clipped, noised lot gradient: each example's gradient is clipped to $\ell_2$ norm $C$, the clipped gradients are summed over a lot sampled with probability $q=L/N$ per example, Gaussian noise $\mathcal N(0,\sigma^2C^2I)$ is added, the result is divided by $L$, and a normal descent step is taken.

### Differential Privacy / Abowd 2022 - 2020 Census TopDown Algorithm

- [[Abowd 2022 - Why Differential Privacy, zCDP and Curator Models]] — The Bureau adopted formal privacy because traditional disclosure avoidance fails to be transparent, to resist post-processing attacks, or to compose gracefully.

### Differential Privacy / Dong Roth Su 2022 - Gaussian Differential Privacy

- [[Dong Roth Su 2022 - Gaussian Differential Privacy - Overview]] — Dong, Roth and Su start from the hypothesis-testing meaning of DP and define **$f$-differential privacy**: a mechanism is $f$-DP if distinguishing neighboring datasets is at least as hard as the testing problem whose optimal type I / type II error trade-off is $f$.

### Differential Privacy / Dwork 2006 - Calibrating Noise to Sensitivity

- [[Dwork 2006 - Calibrating Noise to Sensitivity - Overview]] — Dwork, McSherry, Nissim and Smith introduce **$\varepsilon$-differential privacy** (originally "$\varepsilon$-indistinguishability") and show that adding Laplace noise of scale $S(f)/\varepsilon$, where $S(f)$ is the **global $\ell_1$ sensitivity** of the query $f$, is enough to release $f(x)$ privately, independent of database size and (for histograms, contingency tables, covariance) of output dimension.

### Differential Privacy / Mironov 2017 - Renyi Differential Privacy

- [[Mironov 2017 - Renyi Differential Privacy - Overview]] — Mironov defines $(\alpha,\varepsilon)$-Renyi differential privacy (RDP): the Renyi divergence of order $\alpha$ between output distributions on adjacent inputs is at most $\varepsilon$.

### Meta-Analysis / Andrews Kasy 2019 - Identification of and Correction for Publication Bias

- [[Andrews Kasy 2019 - Identification of and Correction for Publication Bias - Overview]] — Andrews and Kasy give the first nonparametric identification results for the *conditional publication probability* $p(\cdot)$ as a function of a study's result, using either **systematic replication studies** or **meta-studies** (estimates with varying standard errors), always up to scale.

### Meta-Analysis / Meager 2019 - Bayesian Hierarchical Analysis of Microcredit

- [[Meager 2019 - Bayesian Hierarchical Analysis of Microcredit - Overview]] — Meager (AEJ: Applied 2019) aggregates seven randomised microcredit trials with Bayesian hierarchical models that jointly estimate the average effect $\tau$ and the cross-site heterogeneity $\sigma_\tau$.

### Meta-Analysis / Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta

- [[Roever 2020 - Overview and Motivation of Bayesian Meta-Analysis]] — Meta-analyses typically include very few studies (Cochrane median 3, 75th percentile 6), where large-sample frequentist methods and plug-in heterogeneity estimates misbehave.

### Meta-Analysis / Sterne 2011 - Funnel Plot Asymmetry

- [[Sterne 2011 - Funnel Plot Asymmetry - Overview]] — Sterne et al. (BMJ 2011;342:d4002, a Research Methods & Reporting article by 13 methodologists) set out how to draw, test and interpret funnel plots in meta-analyses of randomised trials.

### Meta-Analysis / Viechtbauer 2010 - Conducting Meta-Analyses in R with the metafor Package

- [[Viechtbauer 2010 - Conducting Meta-Analyses in R with the metafor Package - Overview]] — Viechtbauer (2010) describes the `metafor` R package, which fits fixed-, random- and mixed-effects meta-analysis models (including meta-regression with continuous and categorical moderators) as special cases of the heteroscedastic linear mixed model with known sampling variances.
- [[Viechtbauer 2010 - Fixed, Random and Mixed-Effects Models]] — Meta-analysis starts from $k$ independent effect estimates $y_i=\theta_i+e_i$ with known sampling variances $v_i$.

## Stage 2

### Benchmark Development / Dehghani 2021 - The Benchmark Lottery

- [[Dehghani 2021 - Life of a Benchmark]] — Benchmarks pass through inception, gaining traction or fizzling out, an active phase, maturity or degeneration, and renewal.

### Benchmark Development / Deng 2009 - ImageNet

- [[Deng 2009 - Construction Pipeline and AMT Quality Control]] — ImageNet is built in two stages.

### Benchmark Development / Dorie 2019 - ACIC 2016 Causal Inference Competition

- [[Dorie 2019 - ACIC 2016 Causal Inference Competition - Overview]] — Dorie, Hill, Shalit, Scott and Cervone ran the 2016 Atlantic Causal Inference Conference data analysis challenge "Is Your SATT Where It's At?": organisers who did not compete generated simulated observational data sets calibrated to real covariates, 30 competitor methods (15 black-box, 15 do-it-yourself) estimated the sample average treatment effect on the treated (SATT), and post-hoc analyses explained performance.
- [[Dorie 2019 - Estimands, Ignorability and Design Choices]] — The competition targets the sample average treatment effect on the treated (SATT) for a binary treatment under strong ignorability, with overlap guaranteed for the treated, and simulates both treatment and outcome from real covariates.

### Benchmark Development / Gebru 2021 - Datasheets for Datasets

- [[Gebru 2021 - Datasheets for Datasets - Overview]] — Gebru, Morgenstern, Vecchione, Vaughan, Wallach, Daumé III and Crawford propose that every dataset ship with a **datasheet**, modelled on electronics component datasheets, that documents its motivation, composition, collection process, preprocessing, uses, distribution and maintenance.
- [[Gebru 2021 - Questions I - Motivation, Composition and Collection Process]] — The first three of seven lifecycle sections of the datasheet: **Motivation** (why the dataset exists and who paid), **Composition** (what an instance is, sampling, labels, splits, noise, confidentiality, subpopulations) and **Collection Process** (how data was acquired, by whom, when, with what ethical review and consent).

### Benchmark Development / Liang 2022 - Holistic Evaluation of Language Models

- [[Liang 2022 - Core Scenarios and Dataset Selection]] — The 16 core scenarios are: 9 question answering (NaturalQuestions open-book and closed-book, NarrativeQA, QuAC, HellaSwag, OpenBookQA, TruthfulQA, MMLU, BoolQ), 2 information retrieval (MS MARCO regular and TREC), 2 summarization (CNN/DailyMail, XSUM), 1 sentiment (IMDB), 1 toxicity detection (CivilComments) and 1 miscellaneous text classification (RAFT).
- [[Liang 2022 - Models and Adaptation via Prompting]] — HELM evaluates 30 models from 12 organizations (16 families; 10 open, 17 limited-access, 3 closed) through a single adaptation method, 5-shot prompting with fixed in-context examples per scenario and three random seeds for example selection.
- [[Liang 2022 - Related Work, Missing Pieces and Limitations]] — HELM situates itself among benchmarks that assign a single score (ImageNet, SQuAD), a score vector (GLUE, SuperGLUE, GEM, XTREME) or large dataset collections (GPT-3 suite, EleutherAI harness, BIG-bench), and differs by a taxonomy-first, multi-metric, standardized design that outputs a score matrix.

### Benchmark Development / Wang 2018 - GLUE

- [[Wang 2018 - Diagnostic Results and Analysis]] — Each baseline's MNLI classifier is run on the diagnostic set (Table 5, $R_3\times100$).

### Causal Transportability / Allcott 2015 - Site Selection Bias in Program Evaluation

- [[Allcott 2015 - Model of External Validity and Site Selection Bias]] — Extends Hotz, Imbens and Mortimer (2005): the target ATE is identified from sample data if unconfoundedness, overlap, *external* unconfoundedness and *external* overlap hold.

### Causal Transportability / Athey Chetty Imbens 2020 - Experimental Selection Correction

- [[Athey Chetty Imbens 2020 - Setup and Linear Control Function]] — Two samples share a treatment $W_i$, a secondary outcome $Y_i^{\mathrm{S}}$ and covariates $X_i$; only the observational sample also has the primary outcome $Y_i^{\mathrm{P}}$, and only the experimental sample has randomized $W_i$.

### Causal Transportability / Bareinboim Pearl 2016 - Causal Inference and Data Fusion

- [[Bareinboim Pearl 2016 - Causal Inference and Data Fusion - Overview]] — The paper unifies three classical biases under one structural-causal-model language and one inference method (do-calculus on a graph): **confounding bias** (tasks 1 and 2), **sample selection bias** (task 3) and **transportability / cross-population bias** (task 4).

### Causal Transportability / Dahabreh 2020 - Extending Inferences from Trial to Target Population

- [[Dahabreh 2020 - Trial Participation Process, Designs and Estimands]] — Defines the trial participation process (eligible, invited, participant), separates *generalizability* from *transportability*, distinguishes nested from non-nested trial designs, fixes the observed-data structure (Table 1), and states the causal quantity $E[Y^a-Y^{a'}\mid S=0]$ as the target.

### Causal Transportability / Pearl Bareinboim 2014 - External Validity and Transportability

- [[Pearl 2014 - Threats vs Licenses and SCM Preliminaries]] — The paper argues that external-validity thinking has been dominated by *threats* (what could go wrong) rather than *licensing assumptions* (formal conditions under which transport is valid), and that causal diagrams plus the do-calculus finally let us state licenses precisely.

### Causal Transportability / Yang et al 2025 - Cross-Validated Causal Inference

- [[Yang et al 2025 - CVCI Procedure and ERM Formulation]] — CVCI fits a full outcome model $\theta$ whose treatment coefficient $\beta(\theta)$ is the causal parameter, by minimizing $(1-\lambda)$ times an experimental loss $(\beta(\theta)-\hat\tau^{\mathrm{exp}})^2$ plus $\lambda$ times an observational loss (the model's fit to the observational data).

### Differential Privacy / Abadi 2016 - Deep Learning with Differential Privacy

- [[Abadi 2016 - Moments Accountant Theorems and Proofs]] — The moments accountant tracks the log moment-generating function $\alpha_{\mathcal M}(\lambda)$ of the privacy-loss random variable.

### Differential Privacy / Abowd 2022 - 2020 Census TopDown Algorithm

- [[Abowd 2022 - Policy Constraints, Invariants and the Redistricting Schema]] — Production DP for the census had to output **non-negative integer microdata** that tabulates consistently, honor **invariants** (state populations; housing units and occupied group quarters per block) that bypass the DP mechanism, respect **edit constraints and structural zeros**, and serve competing use cases (redistricting vs population estimates).

### Differential Privacy / Dong Roth Su 2022 - Gaussian Differential Privacy

- [[Dong Roth Su 2022 - Trade-off Functions and f-DP]] — DP is recast as a hypothesis test between neighboring datasets $S,S'$.

### Differential Privacy / Dwork 2006 - Calibrating Noise to Sensitivity

- [[Dwork 2006 - Motivation, Contributions and Related Work]] — The paper starts from noisy-sum privacy ($f=\sum_i g(x_i)$, $g\in[0,1]$) studied by Dinur-Nissim, Dwork-Nissim and Blum et al., and extends it to arbitrary $f$ by calibrating noise to **sensitivity**.

### Differential Privacy / Dwork Roth 2014 - Algorithmic Foundations of Differential Privacy Ch 1-3

- [[Dwork Roth 2014 - Algorithmic Foundations of Differential Privacy Ch 1-3 - Overview]] — The standard textbook on differential privacy (Foundations and Trends in Theoretical Computer Science 9(3-4):211-407).

### Differential Privacy / Mironov 2017 - Renyi Differential Privacy

- [[Mironov 2017 - Renyi Divergence and the RDP Definition]] — Section II reviews $\varepsilon$-DP, $(\varepsilon,\delta)$-DP, the Laplace and Gaussian mechanisms and why $(\varepsilon,\delta)$ is an imperfect fit for them.

### Differential Privacy / Wasserman Zhou 2010 - A Statistical Framework for Differential Privacy

- [[Wasserman Zhou 2010 - A Statistical Framework for Differential Privacy - Overview]] — Wasserman and Zhou re-read differential privacy in statistical language: a data release mechanism is a conditional distribution $Q_n(\cdot\mid X)$, DP caps the power of any hypothesis test about one individual at $\gamma e^{\alpha}$ for level $\gamma$, and mechanisms are compared by the **rate of convergence** of the released data's empirical distribution or density to the truth.

### Meta-Analysis / Andrews Kasy 2019 - Identification of and Correction for Publication Bias

- [[Andrews Kasy 2019 - Setting and the Truncated Sampling Model]] — A population of latent studies draws true effects $\Theta^*\sim\mu$ and results $X^*|\Theta^*$; each is published with probability $p(X^*)$.

### Meta-Analysis / Meager 2019 - Bayesian Hierarchical Analysis of Microcredit

- [[Meager 2019 - Studies, Data and Outcomes]] — Seven randomised evaluations of expanded access to microcredit (Bosnia, Ethiopia, India, Mexico, Mongolia, Morocco, Philippines) supply individual-level data on three business outcomes (profit, expenditures, revenues) and, where collected, consumption, consumer durables and temptation goods.

### Meta-Analysis / Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta

- [[Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta - Overview]] — Röver (2020) shows that the two-parameter normal-normal hierarchical model (NNHM) behind random-effects meta-analysis can be analysed fully Bayesianly without MCMC.
- [[Roever 2020 - Normal-Normal Hierarchical Model and Likelihood]] — The NNHM has two unknowns: the effect $\mu$ and the heterogeneity $\tau\ge0$.

### Meta-Analysis / Sterne 2011 - Funnel Plot Asymmetry

- [[Sterne 2011 - Funnel Plots and the Causes of Asymmetry]] — A funnel plot scatters study effect estimates against a measure of precision; absent bias and heterogeneity it is a symmetric inverted funnel.

### Meta-Analysis / Viechtbauer 2010 - Conducting Meta-Analyses in R with the metafor Package

- [[Viechtbauer 2010 - Effect Size Measures and escalc]] — Before any model is fitted a meta-analyst needs, for every study, an effect size $y_i$ and its sampling variance $v_i$.
- [[Viechtbauer 2010 - tau2 Estimators, Q-Test and Heterogeneity Statistics]] — Random and mixed-effects models are fitted in two steps: estimate $\tau^2$, then weight by $1/(v_i+\hat\tau^2)$. metafor offers seven estimators (HS, HE, DL, SJ, ML, REML, EB), defaulting to REML.

## Stage 3

### Benchmark Development / Dehghani 2021 - The Benchmark Lottery

- [[Dehghani 2021 - Task Selection Bias Case Studies]] — Using leaderboard data from SuperGLUE, VTAB, Long Range Arena and RL Unplugged, the authors recompute aggregate scores on subsets of tasks and show the identity of the top-ranked model changes with the subset.

### Benchmark Development / Deng 2009 - ImageNet

- [[Deng 2009 - Dataset Properties and Comparison with Other Datasets]] — The paper argues ImageNet is distinguished by four properties: scale (3.2M images, 5,247 synsets, over 600 images per synset), hierarchy (a dense WordNet IS-A tree), accuracy (99.7% precision on 80 sampled synsets) and diversity (measured via the lossless-JPEG file size of the per-synset average image).

### Benchmark Development / Dorie 2019 - ACIC 2016 Causal Inference Competition

- [[Dorie 2019 - Simulation Design and Knobs]] — Data sets were simulated from 58 real covariates (4,802 children, Collaborative Perinatal Project) with randomly generated assignment mechanisms and response surfaces controlled by six "knobs": degree of nonlinearity, percentage treated, overlap, alignment, treatment effect heterogeneity and effect magnitude.

### Benchmark Development / Gebru 2021 - Datasheets for Datasets

- [[Gebru 2021 - Questions II - Preprocessing, Uses, Distribution and Maintenance]] — The last four lifecycle sections: **Preprocessing/cleaning/labeling** (is the raw data preserved; is the tooling available), **Uses** (what has the dataset been used for; what should it not be used for), **Distribution** (licence, DOI, export controls) and **Maintenance** (who maintains, erratum, update policy, retention, versioning, contributions).

### Benchmark Development / Liang 2022 - Holistic Evaluation of Language Models

- [[Liang 2022 - The Seven Metrics]] — HELM measures seven categories of desiderata for each core scenario: accuracy (scenario-specific: exact match, F1, RR@K, NDCG@K, ROUGE-2, BPB), calibration (10-bin uniform-mass ECE plus selective classification acc@10% and the coverage-accuracy area), robustness (worst-case accuracy over invariance and equivariance perturbations), fairness (counterfactual perturbations and performance disparities), bias (TVD of demographic representation and stereotypical associations from uniform), toxicity (Perspective API on generations) and efficiency (training energy and CO$_2$; denoised and idealized inference runtime).

### Benchmark Development / Wang 2018 - GLUE

- [[Wang 2018 - GLUE - Overview]] — GLUE (Wang, Singh, Michael, Hill, Levy and Bowman; ICLR 2019) is a benchmark and online platform for evaluating general natural language understanding: nine English sentence or sentence-pair tasks drawn from existing datasets, scored by a macro-average, with four tasks using privately-held test labels and a hand-built 1,100-example diagnostic set tagged with linguistic phenomena.

### Causal Transportability / Allcott 2015 - Site Selection Bias in Program Evaluation

- [[Allcott 2015 - Opower Program, Selection Mechanisms and Data]] — The Opower Home Energy Report is a mailed neighbor-comparison treatment run as RCTs at 111 sites (58 utilities, 8.6M households).

### Causal Transportability / Athey Chetty Imbens 2020 - Experimental Selection Correction

- [[Athey Chetty Imbens 2020 - Latent Unconfoundedness and Identification]] — In the general nonparametric case the estimand is the average effect on the primary outcome in the observational population.

### Causal Transportability / Bareinboim Pearl 2016 - Causal Inference and Data Fusion

- [[Bareinboim 2016 - SCM Principles and Confounding Bias]] — This note covers the paper's setup: the four data-fusion "tasks" of Fig. 1, the structural causal model with its two principles (structural counterfactuals and structural independences), the do-calculus, and the complete treatment of **confounding bias**: backdoor adjustment, front-door adjustment, and identification using an experiment on an auxiliary variable $Z$ (**z-identification**).

### Causal Transportability / Dahabreh 2020 - Extending Inferences from Trial to Target Population

- [[Dahabreh 2020 - Identifiability Conditions and Identification]] — Five conditions (consistency, mean exchangeability over $A$ in the trial, positivity of treatment, mean exchangeability over $S$, positivity of participation) identify the target potential-outcome mean as the trial outcome regression averaged over the *target* covariate distribution: $E[Y^a\mid S=0]=E\big[E[Y\mid X,S=1,A=a]\mid S=0\big]$.

### Causal Transportability / Degtiar Rose 2023 - Generalizability and Transportability Review

- [[Degtiar Rose 2023 - Generalizability and Transportability Review - Overview]] — Degtiar and Rose give a potential-outcomes-based framework for **external validity bias**: define the target population and the population average treatment effect (PATE), state the identifying assumptions (internal validity plus external validity), quantify how far study and target populations differ and whether effects are heterogeneous, and then apply a weighting/matching, outcome-regression or doubly robust estimator to move the study estimate to the target.

### Causal Transportability / Pearl Bareinboim 2014 - External Validity and Transportability

- [[Pearl 2014 - Motivating Examples and Transport Formulas]] — Three Los Angeles to New York City examples show that the right way to reuse an LA experiment depends on the *causal role* of the variable $Z$ whose distribution differs between cities.

### Causal Transportability / Yang et al 2025 - Cross-Validated Causal Inference

- [[Yang et al 2025 - Finite-Sample and Robustness Guarantees]] — Three results.
- [[Yang et al 2025 - LaLonde Case Study]] — The National Supported Work (NSW) experiment (185 treated, 260 controls after the Dehejia-Wahba selection) is combined with non-experimental control groups from the PSID and CPS to estimate the effect of job training on 1978 earnings.
- [[Yang et al 2025 - Simulation Comparisons]] — Across synthetic and semi-synthetic (IHDP, Tennessee STAR) designs with seven sources of observational bias, "No estimator performs universally well across settings."

### Differential Privacy / Abadi 2016 - Deep Learning with Differential Privacy

- [[Abadi 2016 - Deep Learning with Differential Privacy - Overview]] — Abadi, Chu, Goodfellow, McMahan, Mironov, Talwar and Zhang (CCS 2016) show how to train non-convex, multi-layer neural networks with a differential privacy (DP) guarantee in the "single-digit" $\varepsilon$ regime.
- [[Abadi 2016 - Hyperparameter Tuning and Privacy Cost of Search]] — Trying several hyperparameter settings on private data costs privacy: naively the costs add.

### Differential Privacy / Abowd 2022 - 2020 Census TopDown Algorithm

- [[Abowd 2022 - Discrete Gaussian, Queries and the Optimization Problem]] — Noisy measurements are $\tilde M=Qx+y$ with $y_j\sim\mathcal N_{\mathbb Z}(0,\sigma_j^2)$ independent (the **discrete Gaussian mechanism**, which satisfies $\rho$-zCDP when the rescaled query has $\ell_2$ sensitivity at most $\sqrt{2\rho}$).

### Differential Privacy / Dong Roth Su 2022 - Gaussian Differential Privacy

- [[Dong Roth Su 2022 - Gaussian Differential Privacy Definition and Gaussian Mechanism]] — $\mu$-GDP is $f$-DP with $f=G_\mu=T(\mathcal N(0,1),\mathcal N(\mu,1))$, $G_\mu(\alpha)=\Phi(\Phi^{-1}(1-\alpha)-\mu)$.

### Differential Privacy / Dwork 2006 - Calibrating Noise to Sensitivity

- [[Dwork 2006 - Differential Privacy Definition and Basic Examples]] — A mechanism is $\varepsilon$-differentially private if its output distribution changes by at most a factor $e^{\varepsilon}$ when one individual's data is added, removed or changed.

### Differential Privacy / Dwork Roth 2014 - Algorithmic Foundations of Differential Privacy Ch 1-3

- [[Dwork Roth 2014 - Motivation, Attacks and Why Anonymization Fails]] — Chapter 1 argues that the classical approaches to privacy (anonymization, large-set queries, query auditing, summary statistics, "ordinary facts", "just a few") each fail, and that the right goal is not "learn nothing about an individual" (Sec. 2.2 proves this unattainable) but "your outcome is essentially the same whether or not your data are in the database".

### Differential Privacy / Mironov 2017 - Renyi Differential Privacy

- [[Mironov 2017 - Appendix Renyi Divergence Properties]] — The appendix recalls and re-proves four facts about Renyi divergence used throughout: non-negativity (Prop.

### Meta-Analysis / Andrews Kasy 2019 - Identification of and Correction for Publication Bias

- [[Andrews Kasy 2019 - Identification Using Meta-Studies]] — Meta-studies report estimates with varying standard errors.
- [[Andrews Kasy 2019 - Identification Using Replication Studies]] — If each published original estimate $X$ has an independent replication $X^r$ of the same parameter, and selection acts only on $X$, then the joint density of $(X,X^r)$ is asymmetric with $f(b,a)/f(a,b)=p(b)/p(a)$.
- [[Andrews Kasy 2019 - Median-Unbiased Estimation and Corrected Confidence Sets]] — For known $p(\cdot)$ and a normal estimate, inverting the truncated CDF $F_{X|\Theta}(x|\theta)$ in $\theta$ gives an $\alpha$-quantile-unbiased estimator $\hat\theta_\alpha(X)$.

### Meta-Analysis / IntHout 2014 - HKSJ vs DerSimonian-Laird Random-Effects Meta-Analysis

- [[IntHout 2014 - HKSJ and DerSimonian-Laird Formal Specification]] — DL and HKSJ share the same pooled estimate $\hat y_R$ (weights $w_i^\tau=1/(\hat\epsilon_i^2+\hat\tau^2)$).
- [[IntHout 2014 - HKSJ vs DerSimonian-Laird Random-Effects Meta-Analysis - Overview]] — The DerSimonian-Laird (DL) random-effects method has inflated Type I error when studies are few and heterogeneity is non-trivial, and worse when study sizes differ.

### Meta-Analysis / Meager 2019 - Bayesian Hierarchical Analysis of Microcredit

- [[Meager 2019 - Hierarchical Model Specifications]] — Four nested model specifications: the Rubin (1981) model on reported estimates (eq. 1), a full-data model with control means and a correlated bivariate upper level (eq. 2), a fully interacted subgroup model (eq. 3) and a model with site-level covariates (eq. 4).

### Meta-Analysis / Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta

- [[Roever 2020 - Priors for the Effect and Heterogeneity]] — The effect $\mu$ gets a uniform (improper) or normal prior; the heterogeneity $\tau$ gets one of four classes: proper informative (half-normal, half-$t$, half-Cauchy, log-normal, exponential), proper "non-informative" depending on the $\sigma_i$ (uniform shrinkage, DuMouchel, Berger-Deely conventional), improper $\sigma$-dependent (Jeffreys/Tibshirani, Berger-Deely) and improper scale-invariant ($\tau^a$).

### Meta-Analysis / Sterne 2011 - Funnel Plot Asymmetry

- [[Sterne 2011 - Tests for Asymmetry and the Egger Regression]] — A test for funnel plot asymmetry asks whether the association between effect size and study size exceeds what chance allows.

### Meta-Analysis / Viechtbauer 2010 - Conducting Meta-Analyses in R with the metafor Package

- [[Viechtbauer 2010 - Fitting Models with rma, Moderators and Knapp-Hartung]] — `rma.uni()` (alias `rma()`) fits fixed, random and mixed-effects models from `(yi, vi)` or raw 2x2/continuous data, with moderators supplied as a matrix or an R formula.

## Stage 4

### Benchmark Development / Dehghani 2021 - The Benchmark Lottery

- [[Dehghani 2021 - Community Bias and the GLUE Example]] — Community bias is the higher-level process by which reviewers and readers decide which benchmarks are acceptable, so that "gamemasters" and the community jointly create the lottery.
- [[Dehghani 2021 - Score and Rank Aggregation and Human Evaluation Bias]] — Reporting one aggregate score hides how tasks differ in difficulty, headroom, size, class count and distribution shift, and tasks that share inputs are over-weighted.

### Benchmark Development / Deng 2009 - ImageNet

- [[Deng 2009 - Applications and Future Work]] — Three small demonstrations show what clean, full-resolution, hierarchical data buys: (1) non-parametric recognition, where clean ImageNet beats a noisy TinyImage-like pool and full-resolution NBNN beats downsampled NN-voting; (2) a "tree-max" classifier that takes the max of classifier scores over a synset's subtree and beats independent classifiers at nearly every tree height without extra training; (3) automatic bounding-box localization and clustering that reveals viewpoint diversity.

### Benchmark Development / Dorie 2019 - ACIC 2016 Causal Inference Competition

- [[Dorie 2019 - Submitted Methods and Taxonomy]] — Submissions are classified by ten features: stratification, matching, weighting, propensity-score fit (with nonparametric and variable-selection variants), response-surface fit (with nonparametric and variable-selection variants) and ensembling.

### Benchmark Development / Gebru 2021 - Datasheets for Datasets

- [[Gebru 2021 - Example Datasheet for the Movie Review Polarity Dataset]] — The appendix answers the full question set for Pang and Lee's *Movie Review Polarity* dataset (from *Thumbs Up?

### Benchmark Development / Liang 2022 - Holistic Evaluation of Language Models

- [[Liang 2022 - Findings 1 to 13 Core Scenarios]] — The first 13 of HELM's 25 findings concern the core scenarios and metrics: instruction-tuned models (text-davinci-002, Anthropic-LM v4-s3) lead on accuracy, robustness and fairness; a consistent accuracy gap separates open from non-open models; the accuracy-calibration relationship depends on the scenario; accuracy, robustness and fairness are strongly correlated but with sharp worst-case drops; disparities persist; generative harms are low on average but non-zero; accuracy and efficiency do not trade off strongly; and per-task results (QA, IR, summarization, sentiment, toxicity detection, RAFT) are heterogeneous.
- [[Liang 2022 - Targeted Evaluations]] — Beyond the 16 user-facing core scenarios, HELM runs 7 targeted evaluations (26 scenarios) that probe components of capability (language, knowledge, reasoning) and harm (memorization and copyright, disinformation, bias, toxicity generation).

### Benchmark Development / Wang 2018 - GLUE

- [[Wang 2018 - Task Suite and Selection Criteria]] — GLUE comprises nine English tasks: single-sentence (CoLA, SST-2), similarity and paraphrase (MRPC, QQP, STS-B), and inference (MNLI, QNLI, RTE, WNLI).

### Causal Transportability / Allcott 2015 - Site Selection Bias in Program Evaluation

- [[Allcott 2015 - Microdata Extrapolation and the Prediction Failure]] — Using standard extrapolation (linear prediction and Hellerstein-Imbens reweighting) on microdata from the first ten sites, Allcott predicts a nationwide first-year effect of about 1.7% of electricity use (\$2.3 billion).
- [[Allcott 2015 - Site Selection Bias in Program Evaluation - Overview]] — Allcott (2015, *Quarterly Journal of Economics* 130(3); NBER WP 18373, rev.

### Causal Transportability / Athey Chetty Imbens 2020 - Experimental Selection Correction

- [[Athey Chetty Imbens 2020 - Estimators and Inference]] — Because the model is just-identified, control-function, imputation, weighting and influence-function estimators of $\tau$ are first-order equivalent.

### Causal Transportability / Bareinboim Pearl 2016 - Causal Inference and Data Fusion

- [[Bareinboim 2016 - Sample Selection Bias and Recoverability]] — Sample selection bias arises when units enter the data by a mechanism (indicator $S=1$) that depends on treatment, outcome or their causes.

### Causal Transportability / Dahabreh 2020 - Extending Inferences from Trial to Target Population

- [[Dahabreh 2020 - Outcome Model, Inverse Odds Weighting and Doubly Robust Estimators]] — Three families of estimators of $\mu(a)=E\{E[Y\mid X,S=1,A=a]\mid S=0\}$: outcome-model (OM), inverse-odds weighting (IOW1 unnormalized, IOW2 normalized), and three doubly robust estimators (DR1-DR3).

### Causal Transportability / Degtiar Rose 2023 - Generalizability and Transportability Review

- [[Degtiar 2023 - Populations, Estimands and External Validity Bias]] — Sets the vocabulary: target, study and analysis populations and samples; generalizability (study $\subseteq$ target) versus transportability (study partly external); internal versus external validity; and the estimand, the **population average treatment effect** $\tau=E(Y^1-Y^0)$ in the target, versus the **sample average treatment effect** $\tau_s$ the study directly estimates.

### Causal Transportability / Pearl Bareinboim 2014 - External Validity and Transportability

- [[Pearl 2014 - Selection Diagrams and Definition of Transportability]] — A **selection diagram** augments the common causal diagram of two populations with square $S$-nodes pointing at exactly those mechanisms (functions or exogenous distributions) that may differ between them.

### Causal Transportability / Shi Pan Miao 2021 - Data Integration in Causal Inference

- [[Shi Pan Miao 2021 - Data Integration in Causal Inference - Overview]] — Shi, Pan & Miao (arXiv 2021) review causal inference methods that combine several datasets gathered under different designs from possibly different populations.

### Causal Transportability / Yang et al 2025 - Cross-Validated Causal Inference

- [[Yang et al 2025 - Related Work and Discussion]] — The paper borrows cross-validation from stacking, aggregation and the super learner but changes its objective from predictive fit to agreement of a causal parameter with experimental evidence, and splits only the experimental data.

### Differential Privacy / Abadi 2016 - Deep Learning with Differential Privacy

- [[Abadi 2016 - DP Background and Gaussian Mechanism]] — The paper uses approximate $(\varepsilon,\delta)$-DP over adjacent datasets that differ in one example, the Gaussian additive-noise mechanism calibrated to $\ell_2$ sensitivity, and the "privacy accountant" idea of McSherry.
- [[Abadi 2016 - MNIST and CIFAR-10 Experiments]] — The moments accountant certifies $\varepsilon=1.26$ where strong composition gives $9.34$ (100 epochs) and $2.55$ where it gives $24.22$ (400 epochs).

### Differential Privacy / Abowd 2022 - 2020 Census TopDown Algorithm

- [[Abowd 2022 - The TopDown Algorithm and Privacy Accounting Proof]] — TDA has a **measurement phase** (noisy discrete-Gaussian measurements of key queries at every geographic level) and an **estimation phase** (sequential top-down constrained non-negative least squares plus controlled rounding, each level conditioned on the fixed estimate above).

### Differential Privacy / Dong Roth Su 2022 - Gaussian Differential Privacy

- [[Dong Roth Su 2022 - Composition Theorem and Central Limit Theorems]] — Adaptive composition of $f_i$-DP mechanisms is $f_1\otimes\cdots\otimes f_n$-DP, where $\otimes$ is the tensor product of trade-off functions (Theorem 3.2), and the bound is tight.
- [[Dong Roth Su 2022 - Post-Processing, Blackwell, Primal-Dual and Group Privacy]] — $f$-DP is closed under post-processing, is the **most informative** privacy notion compatible with post-processing (its induced order equals the Blackwell order), is dual to an infinite family of $(\varepsilon,\delta)$ guarantees via the convex conjugate ($\delta(\varepsilon)=1+f^*(-e^\varepsilon)$), and degrades under groups of size $k$ as $1-(1-f)^{\circ k}$, which turns $\mu$-GDP into $k\mu$-GDP.

### Differential Privacy / Dwork 2006 - Calibrating Noise to Sensitivity

- [[Dwork 2006 - Postprocessing, Composition and Group Privacy]] — Three structural properties of $\varepsilon$-DP: anything computed from a private output (without more access to the data) is still $\varepsilon$-DP; privacy losses add under (adaptive) composition up to a budget; and $(1,\varepsilon/k)$-DP implies $(k,\varepsilon)$-DP for groups of size $k$.

### Differential Privacy / Dwork Roth 2014 - Algorithmic Foundations of Differential Privacy Ch 1-3

- [[Dwork Roth 2014 - Differential Privacy Definition and Model of Computation]] — A trusted curator holds a histogram database $x\in\mathbb{N}^{|\mathcal{X}|}$; a randomized mechanism $\mathcal{M}$ is $(\varepsilon,\delta)$-differentially private if $\Pr[\mathcal{M}(x)\in S]\le e^{\varepsilon}\Pr[\mathcal{M}(y)\in S]+\delta$ for all neighbours $x,y$ ($\|x-y\|_1\le1$) and all events $S$.

### Differential Privacy / Mironov 2017 - Renyi Differential Privacy

- [[Mironov 2017 - RDP Properties and Composition]] — RDP inherits the properties that make DP useful: a "bad outcomes" guarantee (weaker than $e^\varepsilon$ but never a total breach), a Bayes-factor interpretation, closure under post-processing, **additive adaptive composition at each order** (Proposition 1), and group privacy under stable transformations (Proposition 2).

### Differential Privacy / Wasserman Zhou 2010 - A Statistical Framework for Differential Privacy

- [[Wasserman Zhou 2010 - Setup, Data Release Mechanisms and Differential Privacy]] — The paper models disclosure limitation as a **data release mechanism** $Q_n(\cdot\mid X)$, a conditional distribution of a sanitized database $Z=(Z_1,\dots,Z_k)$ given the input database $X=(X_1,\dots,X_n)$.

### Meta-Analysis / Andrews Kasy 2019 - Identification of and Correction for Publication Bias

- [[Andrews Kasy 2019 - Estimation and Replication Applications in Economics and Psychology]] — Fitting parametric step-function selection models by maximum likelihood to the Camerer et al. (18 economics lab experiments) and Open Science Collaboration (73 psychology z-type studies) replication data, significant results are over 30 times (economics) and over 100 times (psychology, relative to results insignificant at 10%) more likely to be published than insignificant ones.
- [[Andrews Kasy 2019 - Meta-Study Applications - Minimum Wage and Deworming]] — With no replication estimates available, the meta-study route is applied to minimum-wage employment elasticities (about 1000 estimates, 37 studies) and to mass-deworming effects on weight (22 estimates, 20 studies).
- [[Andrews Kasy 2019 - Relation to Existing Approaches and Meta-Regressions]] — Three existing approaches are re-read inside the selection model: (i) the probability that a result "replicates" can be low with no selection at all; (ii) Egger/Card-Krueger meta-regressions are valid tests of no selection but their coefficients are biased as estimates of the mean effect under selection; (iii) bunching or discontinuities in the p-value or z-statistic distribution indicate selection or inflation.

### Meta-Analysis / IntHout 2014 - HKSJ vs DerSimonian-Laird Random-Effects Meta-Analysis

- [[IntHout 2014 - Converting DL Results to HKSJ Worked Examples]] — Given only a published DL forest plot (effect sizes $y_i$ and DL weights $w_i$, e.g. in percent), you can recompute a HKSJ interval and $p$-value by hand: form $\sum w_i(y_i-\bar y)^2/\sum w_i$, divide by $k-1$, take the square root for the SE, and use a $t_{k-1}$ quantile.
- [[IntHout 2014 - Simulation Design]] — The simulation generates null meta-analyses (true overall effect 0) of 2 to 20 trials with explicit trial-size mixtures (equal sizes; one small trial; 25/50/75% large trials; one large trial ten times larger), five heterogeneity levels ($I^2=0,0.25,0.5,0.75,0.9$) and three outcome types (continuous, OR, RR), with 10,000 replications per scenario.

### Meta-Analysis / Meager 2019 - Bayesian Hierarchical Analysis of Microcredit

- [[Meager 2019 - Bayesian Estimation, Priors and Computation]] — The paper argues for Bayesian estimation because with $K=7$ the challenge is variance, not bias: priors regularise, improve mean squared error at the upper level, and allow joint inference on $(\tau,\sigma_\tau)$ and all $\tau_k$ instead of the plug-in of Empirical Bayes.

### Meta-Analysis / Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta

- [[Roever 2020 - Marginal Likelihood and Conditional Posteriors]] — With a uniform or normal prior on $\mu$, integrating $\mu$ out of the NNHM likelihood is Gaussian and gives a closed-form marginal likelihood for $\tau$, and the conditional posterior $\mu\mid\tau,y$ is exactly normal with the familiar inverse-variance mean $\hat\mu(\tau)$ and SD $\hat\sigma(\tau)$.

### Meta-Analysis / Sterne 2011 - Funnel Plot Asymmetry

- [[Sterne 2011 - Magnesium Example, Model Choice and Adjustment]] — With funnel plot asymmetry, a random-effects estimate weights small studies more evenly than a fixed-effect one and so is pulled toward them; random effects are therefore not always "conservative".

### Meta-Analysis / Viechtbauer 2010 - Conducting Meta-Analyses in R with the metafor Package

- [[Viechtbauer 2010 - BCG Vaccine Worked Example]] — Thirteen trials of the BCG tuberculosis vaccine (Colditz et al. 1994) run through the whole metafor workflow.

## Stage 5

### Benchmark Development / Dehghani 2021 - The Benchmark Lottery

- [[Dehghani 2021 - Stateful Benchmarks and Adaptive Overfitting]] — Benchmarks are stateful: each new method is designed knowing the test results and published tricks of its predecessors.

### Benchmark Development / Dorie 2019 - ACIC 2016 Causal Inference Competition

- [[Dorie 2019 - Evaluation Metrics and Results by Method]] — Performance was judged by RMSE and bias for the SATT, interval coverage and length, PEHE for individual effects, and computation time.

### Benchmark Development / Gebru 2021 - Datasheets for Datasets

- [[Gebru 2021 - Impact, Challenges and a Marketing Measurement Datasheet]] — Since the March 2018 draft, datasheets have been adopted in academic dataset releases and piloted at Microsoft, Google and IBM, and have inspired model cards, data cards, factsheets and the Dataset Nutrition Label.

### Benchmark Development / Liang 2022 - Holistic Evaluation of Language Models

- [[Liang 2022 - Experiments Meta-Analysis and Prompting Ablations]] — Section 8.1 analyzes the full results grid across models and metrics: accuracy, robustness and fairness are extremely correlated; calibration and bias relations are scenario-dependent; toxicity is near-constant; efficiency correlates weakly with accuracy.
- [[Liang 2022 - Findings 14 to 25 Targeted Evaluations and Prompting]] — Findings 14-20 report the targeted evaluations (language, knowledge, reasoning, memorization, disinformation, bias, toxicity generation); finding 21 states that comprehensive standardized evaluation surfaces results "lying in plain sight" (text-davinci-002 sets a new state of the art on NarrativeQA at 74.4% ROUGE-L); findings 22-23 show extreme prompt and multiple-choice-adaptation sensitivity (accuracy from 79.1% to 30.2% for the same model and scenario); finding 24 shows upstream perplexity predicts downstream accuracy poorly across families; finding 25 shows scale predicts accuracy within a family but a threshold near 50B parameters separates top models.

### Benchmark Development / Wang 2018 - GLUE

- [[Wang 2018 - Evaluation Protocol and Scoring]] — GLUE follows the SemEval/Kaggle model: run a system on the provided test inputs, upload predictions to gluebenchmark.com, and receive per-task scores plus an unweighted macro-average that ranks the leaderboard.

### Causal Transportability / Allcott 2015 - Site Selection Bias in Program Evaluation

- [[Allcott 2015 - Metadata Analysis of Site Selection Mechanisms]] — With effect estimates from all 111 sites, Allcott shows efficacy falls 0.173 pp per year of site start date, separates a within-utility decline (heavy-user targeting, then expansion) from a between-utility decline (environmentalist, high-income, non-IOU utilities adopt early), and shows the 111-site sample is *still* positively selected from the national population: naive extrapolation overpredicts by \$350-$710$ million.

### Causal Transportability / Athey Chetty Imbens 2020 - Experimental Selection Correction

- [[Athey Chetty Imbens 2020 - Class Size and Graduation Application]] — Tennessee STAR (randomized class size, test scores but no usable graduation data) is combined with New York City administrative records (non-random class size, test scores and high-school graduation).

### Causal Transportability / Bareinboim Pearl 2016 - Causal Inference and Data Fusion

- [[Bareinboim 2016 - Transportability and Data Fusion]] — Task 4 asks how to extrapolate experimental findings across populations that differ in distributions *and* in causal mechanisms.

### Causal Transportability / Dahabreh 2020 - Extending Inferences from Trial to Target Population

- [[Dahabreh 2020 - CASS Coronary Surgery Application]] — Re-analysis of the Coronary Artery Surgery Study (CASS), a randomized trial nested in a cohort of 2099 eligible patients (780 randomized, 1319 declined), estimating 10-year mortality for surgery versus medical therapy among *non-participants*.
- [[Dahabreh 2020 - Practical Issues, Diagnostics and Discussion]] — Practical guidance on the untestable exchangeability assumption (sensitivity analysis), covariate selection, flexible modelling with cross-fitting, positivity violations, and weight diagnostics, followed by the paper's discussion and recommendation of doubly robust estimators with normalized weights.
- [[Dahabreh 2020 - Simulation Study of Estimators]] — A 36-scenario proof-of-concept simulation (100,000 runs each) with correctly specified parametric models.

### Causal Transportability / Degtiar Rose 2023 - Generalizability and Transportability Review

- [[Degtiar 2023 - Identifying Assumptions]] — Identifying the PATE needs two parallel sets of assumptions: **internal validity** (conditional treatment exchangeability, positivity of treatment, SUTVA) and **external validity** (conditional exchangeability for study selection $Y^a\perp S\mid X$, positivity of selection, SUTVA for selection).

### Causal Transportability / Pearl Bareinboim 2014 - External Validity and Transportability

- [[Pearl 2014 - S-Admissibility and the Graphical Criterion]] — Theorem 2 gives a simple test for transporting $z$-specific effects: they transport directly if $Z$ d-separates $Y$ from $S$ in the $X$-manipulated selection diagram.

### Differential Privacy / Abadi 2016 - Deep Learning with Differential Privacy

- [[Abadi 2016 - Related Work, Limitations and Marketing Relevance]] — The paper positions DP-SGD against secure computation, k-anonymity, convex private learning and earlier neural-network privacy schemes, and names the moments accountant as closely related to Renyi DP and concentrated DP.

### Differential Privacy / Abowd 2022 - 2020 Census TopDown Algorithm

- [[Abowd 2022 - 2020 Census TopDown Algorithm - Overview]] — The U.S.
- [[Abowd 2022 - Geography Spines, Computing Environment and Block-by-Block Baseline]] — Off-spine geographies (places, minor civil divisions, tribal areas) accumulate independent noise from every on-spine piece needed to build them.
- [[Abowd 2022 - Least Squares and Rounder Estimators]] — TDA's estimation phase is post-processing of noisy measurements.

### Differential Privacy / Dong Roth Su 2022 - Gaussian Differential Privacy

- [[Dong Roth Su 2022 - Composition of Approximate DP and Berry-Esseen]] — $(\varepsilon,\delta)$-DP is $f_{\varepsilon,\delta}=f_{\varepsilon,0}\otimes f_{0,\delta}$, so the $\varepsilon$-part and the $\delta$-part compose separately: $\delta$'s combine as $1-\prod(1-\delta_i)$ and the $\varepsilon$-part converges to GDP.
- [[Dong Roth Su 2022 - Privacy Amplification by Subsampling]] — If $M$ is $f$-DP on datasets of size $m$, then running $M$ on a uniformly random $m$-subset of an $n$-dataset is $C_p(f)$-DP with $p=m/n$ and $C_p(f)=\min\{f_p,f_p^{-1}\}^{**}$, $f_p=pf+(1-p)\text{Id}$.

### Differential Privacy / Dwork 2006 - Calibrating Noise to Sensitivity

- [[Dwork 2006 - Sensitivity and the Laplace Mechanism]] — Define the $\ell_1$ sensitivity $S(f)=\sup_{x,x'\text{ neighbours}}\|f(x)-f(x')\|_1$.

### Differential Privacy / Dwork Roth 2014 - Algorithmic Foundations of Differential Privacy Ch 1-3

- [[Dwork Roth 2014 - Post-Processing, Group Privacy and What DP Promises]] — $(\varepsilon,\delta)$-DP is closed under arbitrary post-processing (Prop.
- [[Dwork Roth 2014 - Randomized Response]] — Warner's two-coin randomized response (1965) predates DP by four decades and is $(\ln3,0)$-differentially private.

### Differential Privacy / Mironov 2017 - Renyi Differential Privacy

- [[Mironov 2017 - From RDP to Approximate DP and Advanced Composition]] — An $(\alpha,\varepsilon)$-RDP mechanism is $\big(\varepsilon+\frac{\log(1/\delta)}{\alpha-1},\delta\big)$-DP for every $0<\delta<1$ (Proposition 3).
- [[Mironov 2017 - RDP of Randomized Response, Laplace and Gaussian]] — Section VI computes the RDP budget curves of the three basic mechanisms (Table II): randomized response, Laplace, and Gaussian.

### Differential Privacy / Wasserman Zhou 2010 - A Statistical Framework for Differential Privacy

- [[Wasserman Zhou 2010 - Differential Privacy as a Hypothesis-Testing Constraint]] — If $Q_n$ is $\alpha$-DP, then *any* level-$\gamma$ test of $H_0:X_i=s$ versus $H_1:X_i=t$ based on the released $Z$ (even one that knows $P$ and $Q_n$) has power at most $\gamma e^{\alpha}$.
- [[Wasserman Zhou 2010 - Informative Mechanisms and the Impossibility Theorem]] — A mechanism is *consistent* if the empirical cdf of the released data $\hat F_Z$ converges in probability to the true cdf $F$ in a chosen distance $\rho$, and *$\epsilon_n$-informative* if $\rho(F,\hat F_Z)=O_P(\epsilon_n)$.

### Meta-Analysis / Andrews Kasy 2019 - Identification of and Correction for Publication Bias

- [[Andrews Kasy 2019 - Conclusion, Optimal Publication Rules and Limitations]] — The paper contributes identification of selective publication, bias-corrected inference for known selection, and applications showing selection varies widely across literatures.

### Meta-Analysis / IntHout 2014 - HKSJ vs DerSimonian-Laird Random-Effects Meta-Analysis

- [[IntHout 2014 - Simulation Results and Error Rates]] — HKSJ error rates are closer to the nominal 5% than DL in every simulated scenario.

### Meta-Analysis / Meager 2019 - Bayesian Hierarchical Analysis of Microcredit

- [[Meager 2019 - Pooling Factors and Measuring External Validity]] — External validity is measured by $\sigma_\tau^2$, the posterior predictive distribution of the next site's effect $\tau_{K+1}$, and three pooling metrics: the conventional $\omega(\tau_k)=\widehat{se}_k^2/(\tilde\sigma_\tau^2+\widehat{se}_k^2)$ (eq. 6), a proximity-based "brute force" $\breve\omega_b(\tau_k)$ (eq. 7) and the Gelman-Pardoe $\lambda_\tau$ (eq. 8).

### Meta-Analysis / Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta

- [[Roever 2020 - DIRECT Algorithm Implementation and Calibration]] — `bayesmeta()` evaluates the 2-D posterior without MCMC: the marginal of $\tau$ is computed by one-dimensional numerical integration, and the marginal of $\mu$ (and of each $\theta_i$ and the prediction) is a finite mixture of normals whose support points $\tau_j$ and weights $w_j$ are chosen by the DIRECT algorithm (Röver and Friede 2017) to bound the Kullback-Leibler divergence by $\delta$ (default 1%).
- [[Roever 2020 - Posterior Predictive Checks and Frequentist Connection]] — Two bridges to classical practice.
- [[Roever 2020 - Prediction, Shrinkage and Credible Intervals]] — Conditional on $\tau$, both the predictive distribution of a future study's effect $\theta_{k+1}$ and the posterior of each study's own true effect $\theta_j$ are normal, with closed-form moments.

### Meta-Analysis / Viechtbauer 2010 - Conducting Meta-Analyses in R with the metafor Package

- [[Viechtbauer 2010 - LRT, Permutation Tests, BLUPs and Model Fit]] — Beyond Wald tests, metafor offers likelihood-ratio tests (requiring ML, not REML, when fixed effects differ), exact or Monte Carlo permutation tests that avoid normality assumptions, and BLUPs of study-specific true effects whose shrinkage toward $\hat\mu$ grows with sampling variance and shrinks as $\tau^2$ grows.
- [[Viechtbauer 2010 - Residuals, Influence Diagnostics and Plots]] — Because studies differ in precision, outliers and influential cases must be judged relative to each study's standard error. metafor adapts regression diagnostics (externally standardized residuals, DFFITS, Cook's distance, covariance ratios, DFBETAS, leave-one-out $\hat\tau^2$ and $Q_E$, hat values, weights) and offers forest, funnel, radial and normal Q-Q plots.

## Stage 6

### Benchmark Development / Dehghani 2021 - The Benchmark Lottery

- [[Dehghani 2021 - Rigging the Lottery - RecSys and ALE]] — Where no canonical benchmark or protocol exists, or many protocols coexist, researchers can unknowingly or knowingly "make their own luck" by choosing the setup that suits their model.

### Benchmark Development / Dorie 2019 - ACIC 2016 Causal Inference Competition

- [[Dorie 2019 - Predicting Performance and Variance Decomposition]] — The authors described each simulated data set with 25 metrics (knob levels, oracle metrics known only to the organisers, and non-oracle metrics computable from observed data) and tried to predict method performance.
- [[Dorie 2019 - Toy ACIC-Style Simulation in Python]] — A 60-line numpy-only miniature of the ACIC design: random nonlinear assignment and response functions with an alignment knob, an optional overlap-penalty corner, a SATT estimand, and three estimators (OLS main effects, IPTW-ATT with a logistic propensity score, flexible response-surface regression-adjustment).

### Benchmark Development / Liang 2022 - Holistic Evaluation of Language Models

- [[Liang 2022 - HELM - Overview]] — HELM (Liang, Bommasani, Lee, Tsipras, Soylu et al., TMLR 2023, arXiv 2211.09110) is a benchmark design for language models built top-down: a taxonomy of scenarios (task, domain, language) and metrics (desiderata), from which it selects 16 core scenarios, each measured on 7 metrics (accuracy, calibration, robustness, fairness, bias, toxicity, efficiency; 98 of 112 pairs, 87.5%), plus 7 targeted evaluations (26 scenarios).

### Benchmark Development / Wang 2018 - GLUE

- [[Wang 2018 - Baselines and Benchmark Results]] — Baselines: a BiLSTM sentence encoder with optional attention, ELMo or CoVe embeddings, trained either single-task or multi-task; and five pre-trained sentence-to-vector encoders (CBoW, Skip-Thought, InferSent, DisSent, GenSen) with task-specific classifiers on top.

### Causal Transportability / Allcott 2015 - Site Selection Bias in Program Evaluation

- [[Allcott 2015 - Conclusions, Remedies and Marketing Implications]] — Replication is valuable but cannot remove site selection bias unless replication sites are randomly or quasi-randomly chosen.

### Causal Transportability / Athey Chetty Imbens 2020 - Experimental Selection Correction

- [[Athey Chetty Imbens 2020 - Surrogates, Holdout Tests and Related Work]] — The surrogate approach needs (i) treatment to affect the primary outcome only through the secondary outcome and (ii) no unobserved confounding of the secondary-primary relation in the observational data; it does not need treatment in the observational data.

### Causal Transportability / Degtiar Rose 2023 - Generalizability and Transportability Review

- [[Degtiar 2023 - Assessing Dissimilarity Between Study and Target]] — Before estimating anything, quantify how different study and target populations are.
- [[Degtiar 2023 - Outcome Regression Methods]] — Outcome-regression (response-surface) methods fit conditional means in the study, allowing effects to vary with all effect modifiers, and then **marginalize over the target covariate distribution**.
- [[Degtiar 2023 - Weighting and Matching Methods]] — Weighting and matching estimators correct external validity bias by modelling the **probability of selection into the study** (not the probability of treatment).

### Causal Transportability / Pearl Bareinboim 2014 - External Validity and Transportability

- [[Pearl 2014 - Appendix Derivations of Transport Formulas]] — The Appendix derives, line by line, the transport formulas (5.9) for Fig. 6(d) and (5.10) for Fig. 7, justifying each step by a condition of Theorem 3 or a do-calculus rule.
- [[Pearl 2014 - Marketing Application Transporting Geo and Lift Results]] — The paper's LA-to-NYC examples map onto a daily marketing-measurement problem: a randomized geo or conversion-lift test gives an experimental effect in the test markets, and the question is what the same media change would do in other markets or later periods where only observational data exist.

### Causal Transportability / Shi Pan Miao 2021 - Data Integration in Causal Inference

- [[Shi Pan Miao 2021 - Setup, Biases and Exchangeability Assumptions]] — Section 2 fixes one notation for every setting in the review.

### Differential Privacy / Abowd 2022 - 2020 Census TopDown Algorithm

- [[Abowd 2022 - Privacy-Loss Budget Allocation and Tuning]] — TDA was tuned on 2010 data (never on the 2020 data it protects) through demonstration data products.

### Differential Privacy / Dong Roth Su 2022 - Gaussian Differential Privacy

- [[Dong Roth Su 2022 - Noisy SGD Privacy Analysis]] — Noisy SGD with clipping $C$, batch size $m$ out of $n$, noise multiplier $\sigma$ and $T$ steps is $C_{m/n}(G_{\sigma^{-1}})^{\otimes T}$-DP (Theorem 5.1), and asymptotically $\mu$-GDP with $\mu=\sqrt2\,c\sqrt{e^{\sigma^{-2}}\Phi(1.5/\sigma)+3\Phi(-0.5/\sigma)-2}$ when $m\sqrt T/n\to c$ (Corollary 5.4).

### Differential Privacy / Dwork 2006 - Calibrating Noise to Sensitivity

- [[Dwork 2006 - Interactive versus Non-Interactive Separation Results]] — Any single low-sensitivity query can be answered with $\mathrm{Lap}(1/\varepsilon)$ noise, but a single non-interactive $\varepsilon$-DP synopsis cannot answer most parity-sum queries over $d$-bit rows unless $n$ is about $2^{d/3}$ (Thm.
- [[Dwork 2006 - Low-Sensitivity Functions and Applications]] — Four families of functions have small $\ell_1$ sensitivity independent of output dimension: disjoint analyses (histograms, contingency tables), distance from a property, mean and covariance (via a $3\varepsilon$-DP ratio-of-sums mechanism), and functions approximable from a random subsample (Lemma 3.5: $S(f)\le2\sigma$).
- [[Dwork 2006 - Sensitivity in General Metric Spaces]] — If one edit to the data moves $f(x)$ by at most $S_Z(f)$ in *any* metric $d_Z$ on the output space, one can release $f(x)$ privately by sampling $y$ with density proportional to $\exp\!\big(\tfrac{\varepsilon}{2S_Z(f)}d_Z(y,f(x))\big)$ (negative exponent, i.e. decaying in distance) - Theorem 3.7.

### Differential Privacy / Dwork Roth 2014 - Algorithmic Foundations of Differential Privacy Ch 1-3

- [[Dwork Roth 2014 - Basic Composition and Divergence Tools]] — Simple composition: running an $(\varepsilon_1,\delta_1)$-DP and an $(\varepsilon_2,\delta_2)$-DP algorithm yields $(\varepsilon_1+\varepsilon_2,\delta_1+\delta_2)$-DP (Thm.
- [[Dwork Roth 2014 - Laplace Mechanism]] — For numeric queries $f:\mathbb{N}^{|\mathcal{X}|}\to\mathbb{R}^k$, adding independent $\mathrm{Lap}(\Delta f/\varepsilon)$ noise to each coordinate gives $(\varepsilon,0)$-DP (Thm.

### Differential Privacy / Mironov 2017 - Renyi Differential Privacy

- [[Mironov 2017 - Discussion, Budget Curves and Open Questions]] — RDP never permits a total privacy breach with no residual uncertainty, even at weak parameters: $\Pr[R_{\text{post}}>\beta R_{\text{prior}}]<e^{\varepsilon}/\beta^{1/(\alpha-1)}$.

### Differential Privacy / Wasserman Zhou 2010 - A Statistical Framework for Differential Privacy

- [[Wasserman Zhou 2010 - Exponential Mechanism and Small Ball Probabilities]] — For an exponential mechanism whose loss is $\rho(\hat F_x,\hat F_z)$, accuracy is controlled by a **small ball probability** $R(k,\epsilon)=P^k(\rho(F,\hat G)\le\epsilon)$, the chance that an i.i.d. sample of size $k$ from $P$ has empirical cdf within $\epsilon$ of $F$ (Thm.
- [[Wasserman Zhou 2010 - Histogram Release Mechanisms]] — Two ways to release a private database drawn from a histogram.

### Meta-Analysis / IntHout 2014 - HKSJ vs DerSimonian-Laird Random-Effects Meta-Analysis

- [[IntHout 2014 - Cochrane Empirical Comparison]] — Applied to the first qualifying meta-analysis of each 2012 Cochrane review (689 analyses, $\ge3$ studies each), switching from DL to HKSJ turns 25.1% of the "positive" DL findings (79 of 315) into non-significant ones, while only 13 to 14 go the other way (text says 14, Table 2 sums to 13).

### Meta-Analysis / Meager 2019 - Bayesian Hierarchical Analysis of Microcredit

- [[Meager 2019 - Average Treatment Effects - Results]] — Posterior mean effects of microcredit access are small and positive on profit, expenditures, revenues, consumption and durables (and slightly negative on temptation goods), all with 95% intervals including zero.

### Meta-Analysis / Roever 2020 - Bayesian Random-Effects Meta-Analysis with bayesmeta

- [[Roever 2020 - Pediatric Liver Transplant Worked Example]] — Six controlled studies of interleukin-2 receptor antagonists (IL-2RA) after pediatric liver transplantation (Crins et al. 2014) are meta-analysed with `bayesmeta`.

### Meta-Analysis / Viechtbauer 2010 - Conducting Meta-Analyses in R with the metafor Package

- [[Viechtbauer 2010 - Publication Bias, Trim-and-Fill and Cumulative Meta-Analysis]] — If small or non-significant studies stay unpublished, a funnel plot becomes asymmetric. metafor tests asymmetry with rank-correlation (Begg-Mazumdar) and regression (Egger and variants) tests, estimates the number of missing studies with Duval-Tweedie trim and fill (only for models without moderators), and tracks how evidence accumulates with `cumul()`.

## Stage 7

### Benchmark Development / Dehghani 2021 - The Benchmark Lottery

- [[Dehghani 2021 - Guidelines, Statistical Testing and Living Benchmarks]] — The recommendations section proposes (1) shared guidelines for creating benchmarks, using them and reviewing papers about them, (2) benchmark designs accompanied by a statistical-testing recipe with multiple fixed splits, and (3) "living" benchmarks that change over time to resist creeping overfitting.

### Benchmark Development / Dorie 2019 - ACIC 2016 Causal Inference Competition

- [[Dorie 2019 - Discussion, Lessons and Marketing Measurement Relevance]] — Four themes: (1) nonlinear response surfaces and treatment effect heterogeneity created the most difficulty, so methods that flexibly model the response surface distinguished themselves; (2) lack of alignment between assignment mechanism and response surface was among the hardest data features; (3) good coverage was hard even when bias was low; (4) several good options exist for accurate estimation, with caveats because the testbed assumed ignorability, overlap for the treated and iid data.

### Benchmark Development / Liang 2022 - Holistic Evaluation of Language Models

- [[Liang 2022 - Appendix Guide]] — The 45 pages of appendices (A-J, after the reference list) hold per-dataset details, formal metric definitions, perturbation lists, targeted-evaluation implementation, the comparison of 33 prior LM evaluations (405 datasets), known contamination evidence, a prioritization section, model provenance and adaptation defaults.

### Benchmark Development / Wang 2018 - GLUE

- [[Wang 2018 - Appendices and Implementation Details]] — The appendices give QNLI's construction, the exact attention and training procedures, the five sentence-representation models, development-set results for all baselines (Table 6), the website's architecture, and the full definitions of the diagnostic phenomena.

### Causal Transportability / Degtiar Rose 2023 - Generalizability and Transportability Review

- [[Degtiar 2023 - Doubly Robust and Combined Methods]] — Doubly robust estimators combine an **outcome regression** with a **selection-propensity model**; they are consistent if either is correct and efficient if both are.
- [[Degtiar 2023 - Testing Treatment Effect Heterogeneity]] — Population differences matter only through effect modifiers, so the review catalogues tests of whether effects vary: pre-specified subgroup and interaction tests (low power), data-driven subgroup discovery (qualitative-interaction methods, tree and BART variants), and global tests (baseline-risk interaction, Crump et al. test of constant CATE, variance and distribution-shift tests).

### Causal Transportability / Pearl Bareinboim 2014 - External Validity and Transportability

- [[Pearl 2014 - Conclusions, Extensions and Limits]] — The paper's results are *worst-case* nonparametric licenses: they assume any variable may be an effect modifier, and they require the analyst to state where populations differ.

### Causal Transportability / Shi Pan Miao 2021 - Data Integration in Causal Inference

- [[Shi Pan Miao 2021 - Distributed, Bayesian and Causal Discovery Settings]] — Section 5 surveys three more integration settings.

### Differential Privacy / Abowd 2022 - 2020 Census TopDown Algorithm

- [[Abowd 2022 - Utility Experiments]] — At production settings the redistricting criterion is met for places and off-spine entities with populations of 200-249 (target was 500) and for block groups with 450-499.

### Differential Privacy / Dong Roth Su 2022 - Gaussian Differential Privacy

- [[Dong Roth Su 2022 - Divergence Conversion, Discussion and Limitations]] — Any $f$-DP guarantee converts losslessly to every divergence-based guarantee: $f$-DP implies $(\alpha,l_\alpha^{\text{R\'enyi}}(f))$-RDP, and in particular $\mu$-GDP implies $(\alpha,\mu^2\alpha/2)$-RDP.

### Differential Privacy / Dwork 2006 - Calibrating Noise to Sensitivity

- [[Dwork 2006 - Proof of the Separation Lemma]] — Both separation results use a **hybrid argument** over $2n$ steps; each step is bounded by Lemma 4.3: if a randomized map $Z$ is $\varepsilon$-DP across *all* pairs of inputs, then for most $r$ the output distribution on the half-space $D_r=\{x:r\odot x=0\}$ is statistically within $O\big((\varepsilon^2/(\alpha2^d))^{1/3}\big)$ of the output on the uniform distribution.

### Differential Privacy / Dwork Roth 2014 - Algorithmic Foundations of Differential Privacy Ch 1-3

- [[Dwork Roth 2014 - Advanced Composition and the Gaussian Mechanism]] — Over $k$ adaptive uses of $(\varepsilon,\delta)$-DP mechanisms, the privacy loss grows like $\sqrt{k}\,\varepsilon$ rather than $k\varepsilon$ if one accepts a small extra $\delta'$: $\varepsilon'=\sqrt{2k\ln(1/\delta')}\,\varepsilon+k\varepsilon(e^{\varepsilon}-1)$ with $\delta_{\text{total}}=k\delta+\delta'$ (Thm.
- [[Dwork Roth 2014 - Report Noisy Max and the Exponential Mechanism]] — Two ways to privately *select* the best item from a discrete set.

### Differential Privacy / Wasserman Zhou 2010 - A Statistical Framework for Differential Privacy

- [[Wasserman Zhou 2010 - Orthogonal Series Density Estimation]] — For $r=1$ and a density in a Sobolev ellipsoid of order $\gamma$, the minimax squared-$L_2$ rate is $n^{-2\gamma/(2\gamma+1)}$.

### Meta-Analysis / IntHout 2014 - HKSJ vs DerSimonian-Laird Random-Effects Meta-Analysis

- [[IntHout 2014 - Discussion, Limitations and Recommendations]] — The authors conclude that DL "should not be used" as the default and HKSJ "should be the standard approach" because it gave error rates closer to 5% in every study they cite and every scenario they simulated.

### Meta-Analysis / Meager 2019 - Bayesian Hierarchical Analysis of Microcredit

- [[Meager 2019 - Heterogeneity, Pooling Results and Predictive Distributions]] — About 60% of observed variation in treatment effects is sampling variation (average of the pooling metrics across outcomes), whereas there is essentially no pooling of control means - so similar treatment effects do not reflect similar populations.

### Meta-Analysis / Viechtbauer 2010 - Conducting Meta-Analyses in R with the metafor Package

- [[Viechtbauer 2010 - Technical Details, Validation and Package Comparison]] — The paper closes with the assumptions every standard meta-analytic fit rests on (known sampling variances, plug-in $\hat\tau^2$, approximate normality of effects, independence), validation against Stata, SAS, SPSS, `meta` and `rmeta`, a feature comparison (Table 2) showing metafor uniquely offers mixed-effects models, Knapp-Hartung, LRT and permutation tests, and a note on Mantel-Haenszel and Peto fixed-effects methods for sparse 2x2 data.

## Stage 8

### Benchmark Development / Dehghani 2021 - The Benchmark Lottery

- [[Dehghani 2021 - Reviewer Checklist and Marketing Measurement Applications]] — Appendix G gives a nine-item benchmarking checklist for reviewers and area chairs aimed at reducing the benchmark lottery effect, and notes that Gebru et al.'s datasheet questions can be used as a creation checklist.

### Causal Transportability / Degtiar Rose 2023 - Generalizability and Transportability Review

- [[Degtiar 2023 - Marketing Application Transporting Experiment Results]] — A fully reproducible simulation of the review's central problem in a marketing frame: a randomized geo test over-represents large-covariate markets, effects vary with that covariate, and the planner needs the average effect in a rollout population with a different covariate mix.
- [[Degtiar 2023 - Recommendations, Summary-Level Methods and Comparison Tables]] — The Discussion gives seven recommendations: define the target, plan for generalization in design, state and test assumptions, quantify dissimilarity (using several metrics), apply at least one generalizability estimator, use all available data, and release code.

### Causal Transportability / Shi Pan Miao 2021 - Data Integration in Causal Inference

- [[Shi Pan Miao 2021 - Generalizability and Transportability Estimators]] — Section 3.1 and Table 1 give outcome-regression (OR), inverse-probability-weighting (IPW) and augmented IPW (AIPW) formulas for extending a randomized trial to a target population.

### Differential Privacy / Abowd 2022 - 2020 Census TopDown Algorithm

- [[Abowd 2022 - Conclusion, Limitations and Marketing Relevance]] — The TopDown Algorithm was developed from 2016, tested through public demonstration products, revised after public comment, and put into production on June 25, 2021; the redistricting file was released on August 12, 2021 with all code and parameters published in September 2021.

### Differential Privacy / Dwork Roth 2014 - Algorithmic Foundations of Differential Privacy Ch 1-3

- [[Dwork Roth 2014 - Sparse Vector Technique]] — When a long (possibly adaptive) stream of sensitivity-1 queries must be monitored but only a few exceed a public threshold $T$, the sparse vector technique answers "above/below" at privacy cost that depends only on the number $c$ of above-threshold queries, not the stream length.

### Differential Privacy / Wasserman Zhou 2010 - A Statistical Framework for Differential Privacy

- [[Wasserman Zhou 2010 - Rate Tables, Simulation and Open Questions]] — The paper's two results tables compare releases by convergence rate: only perturbation under $L_2$ loss reaches the minimax rate.

### Meta-Analysis / Meager 2019 - Bayesian Hierarchical Analysis of Microcredit

- [[Meager 2019 - Covariates - Prior Business Experience and Site-Level Ridge]] — Household-level: only prior business ownership varies within enough sites.

## Stage 9

### Causal Transportability / Shi Pan Miao 2021 - Data Integration in Causal Inference

- [[Shi Pan Miao 2021 - Bias Correction and External Controls]] — The review covers three uses of a trial alongside other data.
- [[Shi Pan Miao 2021 - Data Combination Without Complete Data]] — Section 4.1 treats the case where no sample holds every variable.

### Meta-Analysis / Meager 2019 - Bayesian Hierarchical Analysis of Microcredit

- [[Meager 2019 - Conclusion, Limitations and Marketing Analogues]] — Microcredit access does not transform the lives of poor households measurably, nor causes over-indebtedness; heterogeneity is moderate (about 60% of observed variation is sampling variation) so RCTs are reasonably externally valid; but the Bayesian predictive effect differs from classical meta-analysis.

## Stage 10

### Causal Transportability / Shi Pan Miao 2021 - Data Integration in Causal Inference

- [[Shi Pan Miao 2021 - Two-Sample IV and Mendelian Randomization]] — In two-sample IV, one sample has the instrument and the treatment, and the other has the instrument and the outcome.

## Cycles

Each line is a loop of prerequisites, read as "depends on" from left to right. The last link of each loop was ignored when ordering.

- [[Dehghani 2021 - Life of a Benchmark]] → [[Dehghani 2021 - The Benchmark Lottery - Overview]] → [[Dehghani 2021 - Life of a Benchmark]]
- [[Deng 2009 - Applications and Future Work]] → [[Deng 2009 - Dataset Properties and Comparison with Other Datasets]] → [[Deng 2009 - Construction Pipeline and AMT Quality Control]] → [[Deng 2009 - ImageNet - Overview]] → [[Deng 2009 - Applications and Future Work]]
- [[Deng 2009 - Construction Pipeline and AMT Quality Control]] → [[Deng 2009 - ImageNet - Overview]] → [[Deng 2009 - Construction Pipeline and AMT Quality Control]]
- [[Deng 2009 - Dataset Properties and Comparison with Other Datasets]] → [[Deng 2009 - Construction Pipeline and AMT Quality Control]] → [[Deng 2009 - ImageNet - Overview]] → [[Deng 2009 - Dataset Properties and Comparison with Other Datasets]]
- [[Dorie 2019 - ACIC 2016 Causal Inference Competition - Overview]] → [[Dorie 2019 - Motivation and Shortcomings of Method Comparisons]] → [[Dorie 2019 - ACIC 2016 Causal Inference Competition - Overview]]
- [[Gebru 2021 - Datasheets for Datasets - Overview]] → [[Gebru 2021 - Motivation, Objectives and Development Process]] → [[Gebru 2021 - Datasheets for Datasets - Overview]]
- [[Liang 2022 - Appendix Guide]] → [[Liang 2022 - HELM - Overview]] → [[Liang 2022 - Appendix Guide]]
- [[Liang 2022 - HELM - Overview]] → [[Liang 2022 - Core Scenarios and Dataset Selection]] → [[Liang 2022 - Holistic Evaluation Framework and Taxonomy]] → [[Liang 2022 - HELM - Overview]]
- [[Liang 2022 - HELM - Overview]] → [[Liang 2022 - Related Work, Missing Pieces and Limitations]] → [[Liang 2022 - HELM - Overview]]
- [[Wang 2018 - Appendices and Implementation Details]] → [[Wang 2018 - Baselines and Benchmark Results]] → [[Wang 2018 - Evaluation Protocol and Scoring]] → [[Wang 2018 - Task Suite and Selection Criteria]] → [[Wang 2018 - GLUE - Overview]] → [[Wang 2018 - Appendices and Implementation Details]]
- [[Wang 2018 - Baselines and Benchmark Results]] → [[Wang 2018 - Evaluation Protocol and Scoring]] → [[Wang 2018 - Task Suite and Selection Criteria]] → [[Wang 2018 - GLUE - Overview]] → [[Wang 2018 - Baselines and Benchmark Results]]
- [[Wang 2018 - GLUE - Overview]] → [[Wang 2018 - Diagnostic Dataset]] → [[Wang 2018 - GLUE - Overview]]
- [[Wang 2018 - Task Suite and Selection Criteria]] → [[Wang 2018 - GLUE - Overview]] → [[Wang 2018 - Diagnostic Dataset]] → [[Wang 2018 - Task Suite and Selection Criteria]]
- [[Wang 2018 - Baselines and Benchmark Results]] → [[Wang 2018 - Evaluation Protocol and Scoring]] → [[Wang 2018 - Task Suite and Selection Criteria]] → [[Wang 2018 - GLUE - Overview]] → [[Wang 2018 - Diagnostic Results and Analysis]] → [[Wang 2018 - Baselines and Benchmark Results]]
- [[Wang 2018 - Evaluation Protocol and Scoring]] → [[Wang 2018 - Task Suite and Selection Criteria]] → [[Wang 2018 - GLUE - Overview]] → [[Wang 2018 - Evaluation Protocol and Scoring]]
- [[Wang 2018 - Task Suite and Selection Criteria]] → [[Wang 2018 - GLUE - Overview]] → [[Wang 2018 - Task Suite and Selection Criteria]]
- [[Allcott 2015 - Model of External Validity and Site Selection Bias]] → [[Allcott 2015 - Motivating Evidence from Microfinance and Clinical Trials]] → [[Allcott 2015 - Model of External Validity and Site Selection Bias]]
- [[Dahabreh 2020 - Trial Participation Process, Designs and Estimands]] → [[Dahabreh 2020 - Extending Inferences from a Randomized Trial - Overview]] → [[Dahabreh 2020 - Trial Participation Process, Designs and Estimands]]
- [[Abadi 2016 - DP Background and Gaussian Mechanism]] → [[Abadi 2016 - Deep Learning with Differential Privacy - Overview]] → [[Abadi 2016 - DP Background and Gaussian Mechanism]]
- [[Abadi 2016 - DP Background and Gaussian Mechanism]] → [[Abadi 2016 - Deep Learning with Differential Privacy - Overview]] → [[Abadi 2016 - DP-SGD Algorithm and Implementation]] → [[Abadi 2016 - DP Background and Gaussian Mechanism]]
- [[Abadi 2016 - DP Background and Gaussian Mechanism]] → [[Abadi 2016 - Deep Learning with Differential Privacy - Overview]] → [[Abadi 2016 - Moments Accountant Theorems and Proofs]] → [[Abadi 2016 - DP Background and Gaussian Mechanism]]
- [[Abowd 2022 - 2020 Census TopDown Algorithm - Overview]] → [[Abowd 2022 - The TopDown Algorithm and Privacy Accounting Proof]] → [[Abowd 2022 - Discrete Gaussian, Queries and the Optimization Problem]] → [[Abowd 2022 - Policy Constraints, Invariants and the Redistricting Schema]] → [[Abowd 2022 - Why Differential Privacy, zCDP and Curator Models]] → [[Abowd 2022 - 2020 Census TopDown Algorithm - Overview]]
- [[Dong Roth Su 2022 - Composition Theorem and Central Limit Theorems]] → [[Dong Roth Su 2022 - Gaussian Differential Privacy Definition and Gaussian Mechanism]] → [[Dong Roth Su 2022 - Trade-off Functions and f-DP]] → [[Dong Roth Su 2022 - Gaussian Differential Privacy - Overview]] → [[Dong Roth Su 2022 - Composition Theorem and Central Limit Theorems]]
- [[Dong Roth Su 2022 - Gaussian Differential Privacy Definition and Gaussian Mechanism]] → [[Dong Roth Su 2022 - Trade-off Functions and f-DP]] → [[Dong Roth Su 2022 - Gaussian Differential Privacy - Overview]] → [[Dong Roth Su 2022 - Gaussian Differential Privacy Definition and Gaussian Mechanism]]
- [[Dong Roth Su 2022 - Trade-off Functions and f-DP]] → [[Dong Roth Su 2022 - Gaussian Differential Privacy - Overview]] → [[Dong Roth Su 2022 - Trade-off Functions and f-DP]]
- [[Mironov 2017 - RDP Properties and Composition]] → [[Mironov 2017 - Appendix Renyi Divergence Properties]] → [[Mironov 2017 - Renyi Divergence and the RDP Definition]] → [[Mironov 2017 - Renyi Differential Privacy - Overview]] → [[Mironov 2017 - RDP Properties and Composition]]
- [[Mironov 2017 - Renyi Divergence and the RDP Definition]] → [[Mironov 2017 - Renyi Differential Privacy - Overview]] → [[Mironov 2017 - Renyi Divergence and the RDP Definition]]
