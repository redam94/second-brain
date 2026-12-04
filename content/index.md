---
title: "Second Brain"
tags:
  - type/index
  - type/vault-root
---

# Second Brain

> [!abstract] About
> A structured knowledge base covering Bayesian statistics and applied Bayesian model families, econometrics, causal inference and causal discovery, market response modeling, Bayesian experimental design, evidence synthesis and privacy, model validation and interpretability, machine learning and AI, probabilistic numerics, and agent-based modeling. Notes are cross-linked by topic — use the graph view or search bar to explore connections across the collection.

> [!info] For AI assistants
> Reading this site with a language model? Start at [llms.txt](https://redam94.github.io/second-brain/llms.txt) — a routed index of every note. Any page is also available as raw markdown by appending `.md` to its URL.

<a href="./static/graph3d/" data-router-ignore>
  Explore the 3D knowledge graph →
</a>

---

<!-- vault:synthesis:start -->
## Synthesis

What the sources jointly say about one idea: where they agree, where they disagree and what stays open.

- [[Synthesis/Differences-in-Differences - Synthesis|Differences-in-Differences]] — The vault's sources agree that difference-in-differences (DiD) estimates the effect on the treated group by assuming that treated and comparison groups would have moved in parallel without treatment, and that this assumption carries the causal claim.
- [[Synthesis/Hierarchical Models - Synthesis|Hierarchical Models]] — Nine vault sources describe one mechanism.
- [[Synthesis/Instrumental Variables - Synthesis|Instrumental Variables]] — An instrument moves the treatment and reaches the outcome only through the treatment.
- [[Synthesis/Model Selection and Overfitting - Synthesis|Model Selection and Overfitting]] — The sources agree that a model's fit to its own data flatters it, more so the more parameters it has, and that models should be scored by estimated out-of-sample prediction: an information criterion, cross-validation or held-out data.
- [[Synthesis/Posterior Predictive Checking - Synthesis|Posterior Predictive Checking]] — The vault's sources agree on one procedure: simulate data from the model, before or after conditioning on the observed data, and compare the simulations with what was observed or with what is plausible.
- [[Synthesis/Potential Outcomes Framework - Synthesis|Potential Outcomes Framework]] — The vault's sources define a causal effect the same way: a unit's outcome with the treatment compared with the same unit's outcome without it, only one of which is ever observed.
- [[Synthesis/Power Analysis and Sample Size - Synthesis|Power Analysis and Sample Size]] — The vault's sources agree that the sample a study needs grows with the inverse square of the ratio of effect to noise.
- [[Synthesis/Researcher Degrees of Freedom - Synthesis|Researcher Degrees of Freedom]] — The vault's sources agree that the many defensible choices made while collecting and analysing data push the false-positive rate well above its nominal level, without intent to deceive and even when only one analysis is run.
<!-- vault:synthesis:end -->

## Selected Analyses

### [[Q - Partial Pooling Across Statistics and ML and When It Hurts|Partial pooling shows up as hierarchical models, James–Stein / empirical Bayes shrinkage, global-local shrinkage priors, the Gamma-Gamma and NBD customer models, global forecasting models and LLM pretraining. What is the shared mechanism, and when does pooling hurt?]]
*September 18, 2026 · Bayesian Statistics · Hierarchical Models · Machine Learning · Customer Lifetime Value · Forecasting*

The shared mechanism has three parts: (1) many parallel units are treated as draws from one population distribution; (2) that distribution is **learned from the pooled (marginal) data** rather than assumed; (3) each unit's estimate is a compromise between its own data and the population, with the weight set by relative precision.

---

### [[Q - How Adstock Breaks Switchback and Sequential Test Assumptions|How does advertising carryover (adstock) violate the assumptions of switchback experiments, always-valid sequential tests and geo tests, and what design changes fix it?]]
*September 18, 2026 · Online Experimentation · Market Response · Causal Inference · Time Series · Research Methodology*

Adstock is **interference across time**: today's outcome depends on the whole past assignment path.

---

### [[Q - Variational Bounds Compared from the ELBO to EIG Estimators|How do the ELBO, the Barber–Agakov posterior bound and the marginal / VNMC bounds on expected information gain, the contrastive PCE and ACE bounds, neural ratio estimation and the forward-KL objective of neural posterior estimation relate? Which direction of KL does each use, is each an upper or lower bound, and what failure does that choice cause?]]
*September 18, 2026 · Variational Inference · Bayesian Experimental Design · Likelihood Free Inference · Bayesian Statistics*

Every one of these objectives is the same identity, **intractable quantity = computable surrogate ± an expected KL**, obtained by replacing an intractable density with a learned .

---

### [[Q - Exchangeability and What Replaces It When It Fails|Exchangeability underlies permutation/randomization tests, conformal prediction and hierarchical priors. Which vault methods break when it fails (time series, covariate shift, interference, clustering), and what replaces it in each case?]]
*September 18, 2026 · Causal Inference · Conformal Prediction · Econometrics · Bayesian Statistics · Online Experimentation*

Exchangeability is a **symmetry**: the joint law is unchanged by permuting indices, so the rank of any one item among the rest is uniform.

---

### [[Q - Choosing a Simulation-Based Inference Method for ABM Calibration|For calibrating an agent-based model, how do I choose among SMM, indirect inference, EMM, synthetic likelihood, ABC, history matching, genetic-algorithm calibration and neural posterior / likelihood / ratio estimation?]]
*September 18, 2026 · Agent Based Modeling · Likelihood Free Inference · Simulation Estimation · Calibration · Bayesian Statistics*

The eleven methods differ on only three design choices: **what is compared** (hand-picked moments, an auxiliary model's parameters, or learned summaries), **how the comparison is scored** (a quadratic distance to minimise, a threshold to pass, a Gaussian or neural density to evaluate) and **whether the simulator is called inside the search loop or once up front**.

---


## Knowledge Base

| Domain | Notes | Core Topics | Learning Path |
|--------|------:|-------------|---------------|
| [[Research/Agent-Based Modeling/_Index\|Agent-Based Modeling]] | 47 | This topic covers agent-based modeling theory, consumer behavior models, social dynamics, calibration/validation methods, and applications. | [[Research/Agent-Based Modeling/Learning Path\|Learning path]] |
| [[Research/Applied Bayesian Model Families/_Index\|Applied Bayesian Model Families]] | 369 | This topic fills the method gaps found by auditing the vault against the 117 PyMC worked examples at [redam94.github.io/pymc-challenges/examples.html](https://redam94.github.io/pymc-challenges/examples.html). | [[Research/Applied Bayesian Model Families/Learning Path\|Learning path]] |
| [[Research/Bayesian Experimental Design/_Index\|Bayesian Experimental Design]] | 28 | Information-theoretic design of experiments: choose designs $\xi$ to maximize the **expected information gain (EIG)** about latents $\theta$. | [[Research/Bayesian Experimental Design/Learning Path\|Learning path]] |
| [[Research/Bayesian Statistics/_Index\|Bayesian Statistics]] | 221 | This folder covers comprehensive Bayesian statistics from BDA3, Statistical Rethinking, the **2026 *Bayesian Workflow* textbook** (Gelman, Vehtari & McElreath), the 2020 Bayesian Workflow paper, simulation-based calibration (SBC), synthetic likelihood, and PyMC tutorials. | [[Research/Bayesian Statistics/Learning Path\|Learning path]] |
| [[Research/Category Theory/_Index\|Category Theory]] | 27 | This folder contains notes ingested from *Basic Category Theory* by Tom Leinster (Cambridge, 2014; arXiv 1612.09375v2), plus a Monads sub-topic from Riehl's *Category Theory in Context* (Ch. 5). | [[Research/Category Theory/Learning Path\|Learning path]] |
| [[Research/Causal Discovery/_Index\|Causal Discovery]] | 10 | This folder covers **causal structure learning / discovery** — learning the structure of directed acyclic graphs (DAGs / Bayesian networks) from data. | [[Research/Causal Discovery/Learning Path\|Learning path]] |
| [[Research/Econometrics/_Index\|Econometrics]] | 187 | This folder covers applied econometrics and causal inference from Mostly Harmless Econometrics plus Bayesian DiD, synthetic control, DAG tutorials, Bayesian propensity weighting, classical propensity score matching (PSM), simulation-based estimation, staggered difference-in-differences, high-dimensional dependence (copula) modelling, and quasi-Bayesian GMM under plausible (non-exact) moment conditions. | [[Research/Econometrics/Learning Path\|Learning path]] |
| [[Research/Evidence Synthesis, Generalization and Privacy/_Index\|Evidence Synthesis, Generalization and Privacy]] | 209 | This topic covers **what we can legitimately conclude from many studies, from benchmark scores, from one population about another, and from data released under a privacy guarantee**. | [[Research/Evidence Synthesis, Generalization and Privacy/Learning Path\|Learning path]] |
| [[Research/Machine Learning and AI/_Index\|Machine Learning and AI]] | 29 | This folder covers modern machine learning and AI as seen from a statistician's desk: how transformers and large language models work, how LLMs are turned into reasoning systems and agents, and two places where ML meets classical inference — distribution-free predictive uncertainty (conformal prediction) and probabilistic forecasting. | [[Research/Machine Learning and AI/Learning Path\|Learning path]] |
| [[Research/Market Response Models/_Index\|Market Response Models]] | 109 | Empirical response models for marketing management using econometric and time series (ETS) analysis, plus modern Bayesian media mix modeling and classical geo-experiment methodology. | [[Research/Market Response Models/Learning Path\|Learning path]] |
| [[Research/Model Validation and Interpretability/_Index\|Model Validation and Interpretability]] | 186 | This topic covers **how to tell whether a predictive or measurement model can be trusted before it informs decisions**. | [[Research/Model Validation and Interpretability/Learning Path\|Learning path]] |
| [[Research/Physics/_Index\|Physics]] | 14 | This folder covers theoretical physics, from the foundations of quantum mechanics to quantum field theory and gauge theories. | [[Research/Physics/Learning Path\|Learning path]] |
| [[Research/Probabilistic Numerics/_Index\|Probabilistic Numerics]] | 36 | Ingest of the textbook **Hennig, Osborne & Kersting, *Probabilistic Numerics: Computation as Machine Learning*** (Cambridge, 2022). | [[Research/Probabilistic Numerics/Learning Path\|Learning path]] |
| [[Research/Research Methodology/_Index\|Research Methodology]] | 76 | This folder covers statistical methodology, the replication crisis, causal inference challenges, experimental design, and longitudinal methods. | [[Research/Research Methodology/Learning Path\|Learning path]] |

Browse the full collection via the **search bar** or explore topic connections in the **graph view**.
