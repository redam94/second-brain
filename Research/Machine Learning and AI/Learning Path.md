---
title: Machine Learning and AI - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/machine-learning
generated: true
date_updated: 2026-12-03
---

# Machine Learning and AI - Learning Path

> [!summary]
> A reading order for the 29 notes of [[Research/Machine Learning and AI/_Index|Machine Learning and AI]], in 9 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Quantile Regression]] (Econometrics) — needed by 3 notes
- [[Single Marketing Time Series]] (Market Response Models) — needed by 3 notes
- [[Model Comparison]] (Bayesian Statistics) — needed by 2 notes
- [[Overfitting and Information Criteria]] (Bayesian Statistics) — needed by 2 notes
- [[Permutation Tests and Exact Inference]] (Econometrics) — needed by 2 notes
- [[Probability and Bayesian Inference]] (Bayesian Statistics) — needed by 2 notes
- [[Bayesian Structural Time-Series Model]] (Bayesian Statistics) — needed by 1 note
- [[Cross Validation Checking]] (Bayesian Statistics) — needed by 1 note
- [[Discrete Choice Models]] (Econometrics) — needed by 1 note
- [[Generalized Linear Models]] (Bayesian Statistics) — needed by 1 note
- [[Hierarchical Models]] (Bayesian Statistics) — needed by 1 note
- [[Linear-Gaussian State-Space Models]] (Bayesian Statistics) — needed by 1 note
- [[Potential Outcomes Framework]] (Bayesian Statistics) — needed by 1 note
- [[Propensity Score and the Balancing Property]] (Econometrics) — needed by 1 note

## Stage 1

### Conformal Prediction

- [[Conformal Prediction - Overview]] — **Conformal prediction** (a.k.a. conformal inference) wraps *any* fitted predictor $\hat f$ — a neural net, a gradient-boosted forest, a Bayesian posterior predictive — and converts its heuristic notion of uncertainty into a **prediction set** $\mathcal C(X_{\text{test}})$ with a finite-sample, distribution-free guarantee $\mathbb P(Y_{\text{test}} \in \mathcal C(X_{\text{test}})) \ge 1-\alpha$.

### LLM Reasoning, Retrieval and Agents

- [[Reward Modeling from Human Preferences]] — The **reward model (RM)** is the statistical core of [[RLHF and Instruction Tuning|RLHF]]: a language model with its unembedding layer replaced by a scalar head, $r_\theta(x, y)$, trained so that the **difference in rewards equals the log-odds that a human prefers one response over another**.

### Probabilistic Forecasting

- [[Probabilistic Forecasting - Overview]] — **Probabilistic forecasting** replaces the point forecast $\hat y_{T+h}$ with a full predictive distribution $F_{T+h}(\cdot \mid y_{1:T})$ over future values.

### Transformers and LLM Foundations

- [[Transformers and LLM Foundations - Overview]] — Four papers define the technical core of modern large language models (LLMs).

## Stage 2

### Conformal Prediction

- [[Split Conformal Prediction and the Coverage Guarantee]] — **Split (inductive) conformal prediction** freezes a model trained on one fold, scores a disjoint **calibration fold** of size $n$, and thresholds test-time scores at the $\lceil(n+1)(1-\alpha)\rceil$-th smallest calibration score.

### LLM Reasoning, Retrieval and Agents

- [[Retrieval-Augmented Generation (RAG)]] — **RAG** (Lewis et al., NeurIPS 2020) couples a pre-trained seq2seq generator (BART-large, the **parametric memory**) with a dense vector index of Wikipedia accessed by a pre-trained neural retriever (DPR, the **non-parametric memory**).

### Probabilistic Forecasting

- [[Hierarchical Forecast Reconciliation (MinT)]] — Collections of time series with aggregation constraints (product or geographic hierarchies, or crossed "grouped" structures) need **coherent** forecasts: aggregates must equal the sum of their components.
- [[Proper Scoring Rules (CRPS, Log Score, Pinball Loss)]] — A **scoring rule** $S(P, x)$ assigns a numerical reward to a predictive distribution $P$ when outcome $x$ materialises.

### Transformers and LLM Foundations

- [[Scaled Dot-Product and Multi-Head Attention]] — An attention function maps "a query and a set of key-value pairs to an output": a weighted sum of the values, with weights given by a compatibility function between the query and each key (Vaswani et al., Sec. 3.2).

## Stage 3

### Conformal Prediction

- [[Conformity Scores and Adaptive Prediction Sets]] — The **score function** $s(x,y)$ is the only design choice in conformal prediction.

### Probabilistic Forecasting

- [[DeepAR and Global Autoregressive Neural Forecasters]] — **DeepAR** (Salinas, Flunkert & Gasthaus, Amazon, 2017) is the canonical *global* probabilistic forecaster.
- [[Forecast Evaluation and Backtesting]] — Evaluating forecasters needs three design choices, each illustrated by the evaluation sections of the cluster's papers.

### Transformers and LLM Foundations

- [[Transformer Architecture and Positional Encoding]] — The original Transformer (Vaswani et al. 2017) is an **encoder-decoder** stack of $N = 6$ identical layers on each side.

## Stage 4

### Conformal Prediction

- [[Conformalized Quantile Regression]] — **CQR** (Romano, Patterson & Candès, NeurIPS 2019) fits lower and upper conditional quantile functions $\hat q_{\alpha_{lo}},\hat q_{\alpha_{hi}}$ on a training fold, then uses a calibration fold to compute a single additive correction $Q_{1-\alpha}(E,\mathcal I_2)$ that widens (or *narrows*) the plug-in band so that $\mathbb P\{Y_{n+1}\in C(X_{n+1})\}\ge1-\alpha$ in finite samples for any distribution and any quantile learner.
- [[Marginal vs Conditional Coverage]] — Conformal prediction guarantees **marginal coverage**, $\mathbb P(Y_{\text{test}}\in\mathcal C(X_{\text{test}}))\ge1-\alpha$, an *average* over the covariate distribution.

### Probabilistic Forecasting

- [[Time-Series Foundation Models (Chronos)]] — **Chronos** (Ansari et al., Amazon, TMLR 2024) asks: what if forecasting is just language modelling over a different vocabulary?

### Transformers and LLM Foundations

- [[Autoregressive Language Modeling and Pretraining]] — An autoregressive language model factorizes the probability of a token sequence by the chain rule, $p(x_{1:T}) = \prod_t p(x_t \mid x_{<t})$, and is trained by maximum likelihood: minimize the average cross-entropy (in nats per token) of the next token.

## Stage 5

### Conformal Prediction

- [[Conformal Prediction Under Covariate Shift]] — Tibshirani, Barber, Candès & Ramdas (NeurIPS 2019) extend conformal prediction beyond exchangeability.

### Probabilistic Forecasting

- [[Local vs Global Forecasting Models]] — A **local** model estimates separate parameters $\theta_i$ for each series $i$ (ARIMA, ETS, Theta, BSTS).

### Transformers and LLM Foundations

- [[Neural Scaling Laws]] — Kaplan et al. (2020) show that the test cross-entropy of an [[Autoregressive Language Modeling and Pretraining|autoregressive Transformer language model]] is a **power law** in each of three scale variables, non-embedding parameters $N$, dataset tokens $D$ and training compute $C$, "when not bottlenecked by the other two", with trends spanning six to eight orders of magnitude.

## Stage 6

### Conformal Prediction

- [[Conformal Inference for Counterfactuals and ITEs]] — Lei & Candès (JRSS-B 2021; arXiv 2006.06138) observe that, under SUTVA and strong ignorability, predicting a missing potential outcome is a **covariate-shift** problem: treated units are drawn from $P_{X\mid T=1}\times P_{Y(1)\mid X}$ while the target is $P_X\times P_{Y(1)\mid X}$.

### Transformers and LLM Foundations

- [[Compute-Optimal Training (Chinchilla)]] — Hoffmann et al. (2022) ask: given a fixed FLOP budget $C$, how should one split it between model size $N$ and training tokens $D$?
- [[In-Context Learning and Few-Shot Prompting]] — **In-context learning (ICL)** uses "the text input of a pretrained language model as a form of task specification": the model is conditioned on an instruction and/or a few input-output demonstrations and completes a new instance "simply by predicting what comes next", with **no gradient updates**.

## Stage 7

### LLM Reasoning, Retrieval and Agents

- [[Chain-of-Thought Prompting]] — **Chain-of-thought (CoT) prompting** (Wei et al., NeurIPS 2022) augments each few-shot exemplar from a pair $\langle \text{input}, \text{output}\rangle$ to a triple $\langle \text{input}, \textit{chain of thought}, \text{output}\rangle$, where the chain of thought is a short series of natural-language intermediate reasoning steps.
- [[LLM Reasoning, Retrieval and Agents - Overview]] — A pre-trained language model is a next-token predictor.
- [[RLHF and Instruction Tuning]] — **InstructGPT** (Ouyang et al., NeurIPS 2022) turns a pre-trained GPT-3 into an instruction follower in three steps: (1) **supervised fine-tuning (SFT)** on about 13k labeler-written demonstrations; (2) training a **reward model (RM)** on about 33k prompts' worth of human rankings of model outputs; (3) **reinforcement learning with PPO** against the RM, with a per-token **KL penalty** to the SFT policy and, in the **PPO-ptx** variant, a pre-training log-likelihood term that removes most of the "alignment tax".

## Stage 8

### LLM Reasoning, Retrieval and Agents

- [[ReAct - Reasoning and Acting Agents]] — **ReAct** (Yao et al., ICLR 2023) prompts a frozen LLM to emit **reasoning traces ("thoughts") and task-specific actions in an interleaved manner**.

## Stage 9

### LLM Reasoning, Retrieval and Agents

- [[Evaluating LLM Systems - Benchmarks, Hallucination and Human Preference]] — The four papers in this cluster collectively use **three families of evaluation**: (1) **automatic benchmark metrics** — exact match, accuracy / solve rate, BLEU, ROUGE-L, Q-BLEU, task success rate; (2) **human judgment** — pairwise preference win rates, 1–7 Likert quality scores, binary metadata flags, and manual audits of reasoning traces; and (3) **targeted probes of failure** — hallucination rates, TruthfulQA, RealToxicityPrompts, bias benchmarks.
- [[Tool Use and the Agent Loop]] — An **LLM agent** is a language model used as the policy $\pi(a_t \mid c_t)$ in a closed loop: the model emits an action as text, a harness executes it against a tool or environment, and the resulting observation is appended to the context before the next call.
