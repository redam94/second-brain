---
title: Category Theory - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/category-theory
generated: true
date_updated: 2026-12-03
---

# Category Theory - Learning Path

> [!summary]
> A reading order for the 27 notes of [[Research/Category Theory/_Index|Category Theory]], in 10 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Stage 1

### Category Theory

- [[Basic Category Theory - Overview]] — Tom Leinster's *Basic Category Theory* (Cambridge, 2014; arXiv 1612.09375v2) is a concise introduction to category theory emphasising universal properties.

### Foundations

- [[Categories]] — A category consists of objects and morphisms with composition.

## Stage 2

### Foundations

- [[Functors]] — A functor is a structure-preserving map between categories, sending objects to objects and morphisms to morphisms while respecting composition and identities.

### Universal Properties

- [[Universal Properties - Introduction]] — A universal property defines a mathematical object by specifying a canonical map it participates in that is "universal" in the sense that every other such map factors through it uniquely.

## Stage 3

### Foundations

- [[Natural Transformations]] — A natural transformation is a coherent family of morphisms between two functors, one component per object.

### Limits and Colimits

- [[Products and Equalizers]] — Binary products and equalizers are the two fundamental building blocks of all limits.

## Stage 4

### Adjunctions

- [[Adjoint Functors]] — An adjunction $F \dashv G$ between functors $F: \mathcal{A} \to \mathcal{B}$ and $G: \mathcal{B} \to \mathcal{A}$ is a natural bijection $\mathcal{B}(FA, B) \cong \mathcal{A}(A, GB)$.

### Foundations

- [[Functor Categories]] — The functor category $[\mathcal{A}, \mathcal{B}]$ has functors $\mathcal{A} \to \mathcal{B}$ as objects and natural transformations as morphisms.

### Limits and Colimits

- [[Pullbacks]] — The pullback (fibred product) of $f: Y \to Z$ and $g: X \to Z$ is the universal object $P$ with maps to $X$ and $Y$ such that the two composites to $Z$ agree.

## Stage 5

### Adjunctions

- [[Adjunctions via Initial Objects]] — An adjunction $F \dashv G$ is equivalent to: for each $A \in \mathcal{A}$, a universal map (= initial object of the comma category $(A \downarrow G)$).
- [[Units and Counits]] — An adjunction $F \dashv G$ is equivalent to natural transformations $\eta: 1_\mathcal{A} \Rightarrow GF$ (unit) and $\varepsilon: FG \Rightarrow 1_\mathcal{B}$ (counit) satisfying the triangle identities.

### Limits and Colimits

- [[General Limits]] — A limit of a diagram $D: \mathcal{I} \to \mathcal{A}$ is a terminal cone: an object $\lim D$ with a natural transformation $\lambda: \Delta(\lim D) \Rightarrow D$ through which every cone factors uniquely.

### Representables

- [[Representable Functors]] — A functor $F: \mathcal{A} \to \mathbf{Set}$ is **representable** if it is naturally isomorphic to the hom-functor $\mathcal{A}(A, -)$ for some object $A$.

### Synthesis

- [[Cartesian Closed Categories]] — A cartesian closed category (CCC) has finite products and, for any two objects $B, C$, an **exponential object** $C^B$ representing the functor $\mathcal{A}(- \times B, C)$.

## Stage 6

### Limits and Colimits

- [[Colimits]] — A colimit is a limit in the opposite category — an **initial cocone**.

### Monads

- [[Monads - Overview]] — A **monad** is the "shadow" cast by an adjunction $F \dashv U \colon \mathsf{C} \rightleftarrows \mathsf{D}$ on the category $\mathsf{C}$ serving as the codomain of its right adjoint: from $\mathsf{C}$ only the composite endofunctor $UF$, the unit, and a whiskered counit are visible.

### Representables

- [[Yoneda Lemma]] — The Yoneda lemma states that for a locally small category $\mathcal{A}$, any functor $X: \mathcal{A}^{\mathrm{op}} \to \mathbf{Set}$, and any $A \in \mathcal{A}$, there is a natural bijection $[\mathcal{A}^{\mathrm{op}}, \mathbf{Set}](H_A, X) \cong X(A)$.

## Stage 7

### Limits and Colimits

- [[Functors and Limits]] — A functor **preserves** a limit if it sends limit cones to limit cones.

### Monads

- [[Monads and the Monad Laws]] — A **monad** on a category $\mathsf{C}$ is an endofunctor $T\colon\mathsf{C}\to\mathsf{C}$ equipped with two natural transformations — a **unit** $\eta\colon\mathrm{id}_\mathsf{C}\Rightarrow T$ and a **multiplication** $\mu\colon T^2\Rightarrow T$ — satisfying an **associativity law** $\mu\cdot T\mu = \mu\cdot\mu T$ and a **unit law** $\mu\cdot\eta T = \mathrm{id}_T = \mu\cdot T\eta$.

### Representables

- [[Yoneda Embedding and Consequences]] — The Yoneda embedding $H^\bullet: \mathcal{A} \to [\mathcal{A}^{\mathrm{op}}, \mathbf{Set}]$, $A \mapsto H_A = \mathcal{A}(-,A)$, is fully faithful: every category embeds into its presheaf category without loss of information.

### Synthesis

- [[Limits via Representables]] — The cone functor $\mathrm{Cone}(-,D): \mathcal{A}^{\mathrm{op}} \to \mathbf{Set}$ sending $A \mapsto \mathrm{Cone}(A,D)$ is a presheaf.

## Stage 8

### Monads

- [[Adjunctions Induce Monads]] — **Every adjunction induces a monad.**

### Synthesis

- [[Adjoints and Limits]] — Right adjoint functors preserve all small limits; left adjoint functors preserve all small colimits.
- [[Limits in Presheaf Categories]] — Limits (and colimits) in functor categories $[\mathcal{A}, \mathcal{B}]$ are computed pointwise when $\mathcal{B}$ has the relevant limits.

## Stage 9

### Monads

- [[Algebras for a Monad - Eilenberg-Moore and Kleisli]] — Every monad $(T,\eta,\mu)$ on $\mathsf{C}$ arises from an adjunction — in two canonical, universal ways.

### Synthesis

- [[Adjoint Functor Theorems]] — The General Adjoint Functor Theorem (GAFT) says: a continuous functor (preserves all small limits) from a complete locally small category has a left adjoint if and only if it satisfies the solution-set condition.

## Stage 10

### Monads

- [[Beck's Monadicity Theorem]] — A right adjoint $U\colon\mathsf{D}\to\mathsf{C}$ is **monadic** — meaning the comparison functor $K\colon\mathsf{D}\to\mathsf{C}^T$ to the [[Algebras for a Monad - Eilenberg-Moore and Kleisli|Eilenberg–Moore category]] of its induced monad is an equivalence, so $\mathsf{D}$ "is" the category of algebras — **if and only if $U$ creates coequalizers of $U$-split pairs** (Beck, Theorem 5.5.1).
