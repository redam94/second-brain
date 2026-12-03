---
title: Causal Discovery - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/causal-discovery
generated: true
date_updated: 2026-12-03
---

# Causal Discovery - Learning Path

> [!summary]
> A reading order for the 10 notes of [[Research/Causal Discovery/_Index|Causal Discovery]], in 4 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Before you start

Notes outside this topic that notes here depend on, most needed first.

- [[Directed Acyclic Graphs]] (Econometrics) — needed by 2 notes
- [[Confirmatory Factor Analysis and SEM]] (Bayesian Statistics) — needed by 1 note
- [[Summary Causal DAGs]] (Bayesian Statistics) — needed by 1 note

## Stage 1

### Causal Discovery

- [[DAG Structure Learning Problem]] — Sets up the problem NOTEARS solves: given $n$ i.i.d. observations of a $d$-dimensional random vector, learn a DAG (Bayesian network) over the variables.

### Constraint and Score-Based Discovery

- [[Causal Discovery - Overview]] — **Causal discovery** (a.k.a. causal structure search/learning) infers causal relations among variables by analyzing the statistical properties of purely **observational** data, when controlled interventions or randomized experiments are too costly, slow, unethical, or impossible.

## Stage 2

### Causal Discovery

- [[NOTEARS - Overview]] — **NOTEARS** (Zheng, Aragam, Ravikumar & Xing, 2018) reformulates the NP-hard problem of learning the structure of a directed acyclic graph (DAG / Bayesian network) from a **combinatorial** search over graphs into a purely **continuous** optimization problem over real matrices.
- [[Smooth Characterization of Acyclicity]] — The **central technical contribution** of NOTEARS.

### Constraint and Score-Based Discovery

- [[Markov and Faithfulness Assumptions]] — Causal discovery from independence constraints rests on two assumptions that link the **graph** to the **probability distribution**.

## Stage 3

### Causal Discovery

- [[NOTEARS Algorithm]] — Given the smooth acyclicity function $h$ (see [[Smooth Characterization of Acyclicity]]), learning a DAG becomes the **equality-constrained program (ECP)** $\min_W F(W) \text{ s.t. } h(W)=0$, solved by the **augmented Lagrangian** method.

### Constraint and Score-Based Discovery

- [[GES and Score-Based Discovery]] — **Score-based** discovery searches the space of causal structures to **optimize a model-fit score** (e.g., BIC) rather than testing conditional independencies one at a time.
- [[PC Algorithm and Constraint-Based Discovery]] — **Constraint-based** methods recover causal structure from the **conditional-independence (CI) constraints** in data.

## Stage 4

### Causal Discovery

- [[NOTEARS Experiments]] — Empirical evaluation of NOTEARS against state-of-the-art baselines, chiefly **Fast Greedy Search (FGS)** ([Ramsey et al., 2016]).

### Constraint and Score-Based Discovery

- [[Functional Causal Models (LiNGAM, ANM)]] — Constraint-based and score-based methods can only recover a **Markov equivalence class** — they cannot orient an edge between two variables when no conditioning set distinguishes the directions.
