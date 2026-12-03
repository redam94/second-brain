---
title: Agent-Based Modeling - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/agent-based-modeling
generated: true
date_updated: 2026-12-03
---

# Agent-Based Modeling - Learning Path

> [!summary]
> A reading order for the 47 notes of [[Research/Agent-Based Modeling/_Index|Agent-Based Modeling]], in 8 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Poststratification]] (Bayesian Statistics) — needed by 2 notes
- [[Discrete Choice Models]] (Econometrics) — needed by 1 note

## Stage 1

### Calibration and Validation / Sensitivity Analysis

- [[Local vs Global Sensitivity Analysis]] — **Local sensitivity analysis (LSA / OAT)** perturbs one parameter at a time around a fixed baseline, measuring the local derivative $\partial f/\partial x_i$.

### Foundations / Core Concepts

- [[ABM Methodology and Principles]] — Agent-based modeling (ABM) is a computational simulation methodology where a system is modeled as a collection of autonomous decision-making entities called agents.

## Stage 2

### Calibration and Validation / Sensitivity Analysis

- [[Global Sensitivity Analysis - Overview]] — **Global sensitivity analysis (GSA)** apportions the uncertainty in a model's output across its uncertain inputs, with all inputs varied **simultaneously across their full ranges**.

### Consumer Behavior / CUBES Model

- [[Ben Said et al 2002 - Overview]] — This paper presents CUBES (CUstomer BEhavior Simulator), a multi-agent simulation platform for modeling consumer behavior in competing markets.

### Consumer Behavior / Karakaya Model

- [[Karakaya et al 2011 - Overview]] — This paper builds an agent-based simulation of a monopolistic market for a technological product to assess the efficiency and profitability of different marketing strategies (price, promotion, quality, opinion leader targeting) in the presence of word-of-mouth effects.

### Foundations / Core Concepts

- [[Emergent Phenomena in ABM]] — Emergent phenomena are macro-level patterns that arise from the micro-level interactions of individual agents but cannot be predicted or deduced from the properties of individual agents alone.
- [[Heterogeneity in Agent Models]] — Heterogeneity — the ability to give each agent unique attributes, preferences, and behavioral parameters — is one of ABM's defining advantages over aggregate models.

### Foundations / Modeling Approaches

- [[Agent Decision Rules and Bounded Rationality]] — ABM agents make decisions through a variety of rule-based mechanisms rather than perfect rational optimization.

## Stage 3

### Applications / Flows and Crowds

- [[Flow Simulation Applications]] — Bonabeau (2002) identifies flow simulations — evacuation, crowd dynamics, and traffic — as a major ABM application area where emergent phenomena (stampedes, traffic jams, panic) arise from individual agent movement rules.

### Applications / Markets and Finance

- [[Market and Financial Simulation]] — Bonabeau (2002) describes ABM applications in financial markets including stock markets, NASDAQ modeling, and shopbot/price discovery agents.

### Applications / Organizations

- [[Organizational Simulation]] — Bonabeau (2002) describes ABM applications in organizational simulation including business process modeling, store layout optimization, and workforce management.

### Applications / Risk

- [[Operational Risk Modeling with ABM]] — Bonabeau (2002) describes ABM applications in operational risk management, where traditional statistical approaches fail because risk events are rare, interdependent, and arise from complex interactions between human behavior and organizational processes.

### Calibration and Validation / Calibration Methods

- [[ABM Calibration Overview]] — Calibrating an ABM means finding agent-level parameter values that produce realistic macro-level outcomes.

### Calibration and Validation / Sensitivity Analysis

- [[Morris Elementary Effects Screening]] — The **Morris method** is a derivative-based **screening** technique.
- [[Variance-Based Sensitivity and Sobol Indices]] — **Sobol's method** decomposes the output variance $V(Y)$ into contributions from individual factors and their interactions (the **ANOVA / HDMR / Sobol-Hoeffding decomposition**), assuming inputs are **independent and uncorrelated**.

### Consumer Behavior / CUBES Model

- [[CUBES Simulator Architecture]] — CUBES (CUstomer BEhavior Simulator) is a multi-agent simulation platform built on the Swarm engine that simulates populations of consumer agents interacting concurrently in a virtual market with competing brands.

### Consumer Behavior / Karakaya Model

- [[Consumer Utility Function Components]] — Karakaya et al. (2011) define a four-component additive utility function for consumer agents: quality ($U_{i1}$), promotion ($U_{i2}$), word-of-mouth ($U_{i3}$), and price ($U_{i4}$).

### Foundations / Modeling Approaches

- [[ABM vs Equation-Based Modeling]] — Bonabeau (2002) provides a formal comparison between ABM and equation-based (system dynamics / differential equation) approaches using a product adoption model.

### LLM-Powered Agents

- [[LLM-Powered Agents - Overview]] — **LLM-powered agents** replace the hand-written decision rule at the heart of a classical ABM agent (threshold, logit, utility maximiser — see [[Agent Decision Rules and Bounded Rationality]]) with a call to a large language model that is *conditioned* on a natural-language description of the agent's identity, memory and situation.

### Social Dynamics / Networks and Diffusion

- [[Social Network Formation in Consumer Markets]] — Karakaya et al. (2011) form social networks based on preference similarity: consumers with similar product preferences are more likely to be connected, reflecting homophily.

## Stage 4

### Calibration and Validation / Calibration Methods

- [[HM-ABC Calibration Framework]] — McCulloch et al. (2022) present a novel calibration framework for ABMs combining History Matching (HM) with Approximate Bayesian Computation (ABC).
- [[Uncertainty Quantification for ABM Calibration]] — Calibrating ABMs requires explicitly identifying and quantifying four sources of uncertainty: parameter uncertainty (unknown parameters), model discrepancy (model is an imperfect abstraction), ensemble variance (stochastic variation across runs), and observation uncertainty (imperfect real-world measurement).

### Calibration and Validation / Experimental Design

- [[Population Initialization and Parameter Sensitivity]] — Karakaya et al. (2011) use a structured experimental design where consumer agent parameters are initialized from specified distributions (uniform, mixed) and five decision variables are varied one at a time across experiments, each replicated 100 times.

### Calibration and Validation / Sensitivity Analysis

- [[Sampling and Estimation for Sobol Indices]] — Sobol indices are integrals that must be **estimated** from model runs.

### Calibration and Validation / Validation

- [[ABM Validation Challenges]] — Validating agent-based models is fundamentally difficult because there is typically insufficient data to validate micro-level agent rules, the models are stochastic, and the micro-macro mapping is complex.

### Consumer Behavior / CUBES Model

- [[Behavioral Attitudes in CUBES]] — CUBES models consumer behavior through five behavioral attitudes (BA) — mistrust, opportunism, conditioning, innovativeness, and imitation — that collectively determine how agents perceive, filter, and respond to market stimuli.

### Consumer Behavior / Karakaya Model

- [[Logit Purchase Decision Model]] — Karakaya et al. (2011) use a two-stage purchase decision model combining a deterministic utility threshold with a stochastic logit function.

### LLM-Powered Agents

- [[Generative Agents Architecture - Memory, Reflection and Planning]] — Park et al. (2023, UIST) introduce **generative agents**: LLM-driven agents that "simulate believable human behavior" over long horizons by wrapping the language model (gpt-3.5-turbo) in an architecture with three components — a **memory stream** with scored retrieval, periodic **reflection** that synthesises memories into higher-level inferences, and recursive **planning** with reaction.
- [[Silicon Samples and Algorithmic Fidelity]] — Argyle, Busby, Fulda, Gubler, Rytting & Wingate (2022; published in *Political Analysis* 2023) propose that a language model is not one biased respondent but a **mixture of many conditional response distributions**, and that "structured curation of the conditioning context" can select the distribution of a particular human sub-population.

### Social Dynamics / Networks and Diffusion

- [[Product Adoption and Diffusion Models]] — Bonabeau (2002) presents a formal product adoption model where a product's value depends on the fraction of adopters, creating positive network externalities.

## Stage 5

### Calibration and Validation / Calibration Methods

- [[Genetic Algorithm Calibration for ABM]] — Ben Said et al. (2002) use genetic algorithms to calibrate the CUBES consumer agent population.
- [[History Matching for ABMs]] — History Matching (HM) is an iterative wave-based procedure that eliminates implausible parameter regions for an ABM.

### Consumer Behavior / CUBES Model

- [[Imitation and Conditioning Processes]] — CUBES defines two distinct social processes that drive the evolution of consumer behavioral attitudes: the imitation process (agents adopt behaviors observed in their social surroundings) and the conditioning process (repeated exposure to stimuli reinforces attitudes through classical reinforcement).

### LLM-Powered Agents

- [[Homo Silicus - LLMs as Simulated Economic Agents]] — Horton (2023; substantially revised 2026 with Filippas & Manning) argues that LLMs, "because of how they are trained and designed, are implicit computational models of humans — a *Homo silicus*".
- [[LLM Agents vs Rule-Based Agents in ABM]] — A classical ABM agent is a **transparent, cheap, hand-specified function** of a small numeric state; an LLM agent is an **opaque, expensive, pretrained function** of an arbitrary text state.
- [[Opinion Alignment Metrics for Language Models]] — Santurkar, Durmus, Ladhak, Lee, Liang & Hashimoto (2023) build **OpinionQA** — 1,498 multiple-choice questions from 15 Pew American Trends Panel surveys, with weighted human answer distributions for the U.S. population and **60 demographic groups** — and define three metrics that compare a language model's answer *distribution* with human ones using a normalised **1-Wasserstein distance** over ordinal answer options: **representativeness** (default, unprompted alignment), **steerability** (alignment to a group when prompted with that group's identity) and **consistency** (whether the best-aligned group is the same across topics).

### Social Dynamics / Networks and Diffusion

- [[Network Topology Effects on Diffusion]] — Bonabeau (2002) demonstrates that network topology qualitatively changes product adoption dynamics.

## Stage 6

### Calibration and Validation / Calibration Methods

- [[Approximate Bayesian Computation for ABMs]] — Approximate Bayesian Computation (ABC) calibrates ABMs by sampling parameter sets from a prior, running the model, and accepting samples where the model error is below a threshold $\varepsilon$.
- [[GA Fitness Evaluation and the RAM]] — The Result-Analysis Module (RAM) is the fitness evaluation component in CUBES's GA calibration system.

### Consumer Behavior / CUBES Model

- [[Behavioral Primitives and Thresholds]] — Behavioral primitives (BP) are the core decision mechanism in CUBES.

### LLM-Powered Agents

- [[Persona Mixture Calibration of LLM Agents]] — An off-the-shelf LLM is a poor stand-in for a human population, but an LLM told to follow a *simple, theory-defined rule* follows it almost perfectly.

### Social Dynamics / Word of Mouth

- [[Word of Mouth Mechanisms]] — Word of mouth (WOM) is the influence an individual receives from others that affects purchasing decisions.

## Stage 7

### Calibration and Validation / Calibration Methods

- [[ABM Calibration Case Studies]] — McCulloch et al. (2022) validate the HM+ABC framework on three ABMs of increasing complexity: SugarScape (toy, 2 continuous parameters), territorial birds (2 continuous parameters, compared against alternative calibration methods), and RISC Scottish cattle farms (16 binary model variants, real-world policy application).

### LLM-Powered Agents

- [[Validity, Bias and Calibration of LLM-Simulated Populations]] — An LLM-simulated population can be wrong in ways a rule-based ABM or a human sample cannot.

### Social Dynamics / Market Dynamics

- [[Market Share Equilibrium and Lock-In]] — Ben Said et al. (2002) demonstrate two emergent market share phenomena using the CUBES simulator: brand lock-in (a dominant brand maintaining dominance despite competitor efforts) and cyclic market share competition (brands cyclically trading customers in initially equilibrated markets).

### Social Dynamics / Word of Mouth

- [[Opinion Leaders and Social Influence]] — Opinion leaders are individuals who have disproportionate influence on other consumers' purchasing decisions.

## Stage 8

### Applications / Marketing

- [[ABM in Marketing Strategy]] — ABM enables marketers to simulate the effects of different marketing strategies (price, promotion, quality, opinion leader targeting) in a virtual market with heterogeneous consumers connected through social networks.

## Cycles

Each line is a loop of prerequisites, read as "depends on" from left to right. The last link of each loop was ignored when ordering.

- [[Global Sensitivity Analysis - Overview]] → [[Local vs Global Sensitivity Analysis]] → [[Global Sensitivity Analysis - Overview]]
