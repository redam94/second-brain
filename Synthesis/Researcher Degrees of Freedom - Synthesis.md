---
title: "Researcher Degrees of Freedom - Synthesis"
tags:
  - source/ingested
  - type/synthesis
  - doc/synthesis
  - topic/research-methodology
  - topic/multiple-comparisons
  - topic/model-validation
doc_type: synthesis
concept: "[[Researcher Degrees of Freedom]]"
sources:
  - "[[Gelman Loken 2013 - Garden of Forking Paths - Overview]]"
  - "[[Simmons Nelson Simonsohn 2011 - False-Positive Psychology - Overview]]"
  - "[[Ioannidis 2005 - Why Most Published Findings Are False - Overview]]"
  - "[[Pre-registration and Open Science - Overview]]"
  - "[[Multiple Comparisons - Bayesian Perspective]]"
  - "[[Bayesian Workflow Book - Overview]]"
  - "[[Online Experimentation - Overview]]"
  - "[[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]]"
date_ingested: 2026-12-03
depends_on:
  - "[[Researcher Degrees of Freedom]]"
  - "[[Garden of Forking Paths]]"
used_by: []
aliases:
  - "Garden of Forking Paths synthesis"
---

# Researcher Degrees of Freedom - Synthesis

> [!summary]
> The vault's sources agree that the many defensible choices made while collecting and analysing data push the false-positive rate well above its nominal level, without intent to deceive and even when only one analysis is run. They agree that exploration is legitimate when labelled as such. They disagree on the remedy (disclosure, pre-registration, replication, or modelling all comparisons jointly) and on whether Bayesian methods shrink the problem or add to it.

## The idea in brief

Researcher degrees of freedom are the decisions made "in the course of collecting and analyzing data": whether to collect more observations, which to exclude, which conditions to compare, which controls to add ([[Simmons 2011 - Ambiguity, Motivated Reasoning and the Cost of False Positives#^def-rdf-simmons|Simmons et al.'s definition]]). The vault's catalogue of such forks is [[Researcher Degrees of Freedom]].

Gelman and Loken put every analysis choice into a decision variable $\varphi$. A pre-registered test is $T(y;\varphi)$. A data-contingent test is $T(y;\varphi(y))$: one test is run, but different data would have led to a different one ([[Gelman Loken 2013 - Four Testing Procedures and the Data-Contingent Decision Variable#^def-gl-proc3|procedure 3]]). This is the [[Garden of Forking Paths]]. A p-value refers to other possible data sets, so it must average over the analyses those data would have prompted, even though "conditional on the data, each choice appears to be deterministic" ([[Gelman Loken 2013 - Way Forward - Preregistration, Replication and Analyzing All Comparisons#^thm-gl-average-paths|averaging over all paths]]).

## How the sources use it

| Source | What it uses the concept for | Key result |
|---|---|---|
| [[Gelman Loken 2013 - Garden of Forking Paths - Overview\|Gelman and Loken]] | Multiplicity without fishing | [[Gelman Loken 2013 - Four Testing Procedures and the Data-Contingent Decision Variable]] |
| [[Simmons Nelson Simonsohn 2011 - False-Positive Psychology - Overview\|Simmons et al.]] | Coins the term, simulates four forks, proposes disclosure | [[Simmons 2011 - Table 1 Simulations of Four Researcher Degrees of Freedom]] |
| [[Ioannidis 2005 - Why Most Published Findings Are False - Overview\|Ioannidis]] | Flexibility as a field-level bias $u$ | [[Ioannidis 2005 - Bias Parameter u and Reverse Bias]] |
| [[Pre-registration and Open Science - Overview\|Nosek et al.]] | The case for pre-registration | [[Prediction vs Postdiction]] |
| [[Multiple Comparisons - Bayesian Perspective\|Gelman, Hill and Yajima]] | Many comparisons as a modelling problem | same note |
| [[Bayesian Workflow Book - Overview\|Bayesian Workflow book]] | Dangers of fitting many models | [[Comparing Models Visually]] |
| [[Online Experimentation - Overview\|Johari et al.]] | The stopping rule of an A/B test | [[The Peeking Problem and Optional Stopping]] |
| [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview\|Chan and Perry]] | Equal-fit media mix specifications that disagree | [[Chan Perry 2017 - Five Plausible MMMs (Model Selection and Model Uncertainty)]] |

## Where the sources agree

**No bad intent is needed.** Simmons et al. attribute the behaviour to "the self-serving interpretation of ambiguity", not to "a willingness to deceive" ([[Simmons 2011 - Criticisms, Nonsolutions and Concluding Remarks#^concl|conclusion]]). Nosek et al. add that the biases involved operate outside conscious control, so good intentions are not sufficient ([[Prediction vs Postdiction]]).

**The inflation is large.** In the Simmons simulations each of four forks alone gives 7.7% to 12.6% false positives at p < .05, and all four together give 60.7% ([[Simmons 2011 - Table 1 Simulations of Four Researcher Degrees of Freedom#^tbl-1|Table 1]]). Johari et al. report that with 10,000 samples the type I error of a continuously monitored test "can easily increase fivefold", and a patient peeker rejects a true null with certainty ([[The Peeking Problem and Optional Stopping#^thm-foregone|sampling to a foregone conclusion]]).

**Small effects and noisy data make it worse.** Gelman and Loken note that multiplicity "would not be a huge problem" with large real differences, large samples and small measurement errors ([[Gelman Loken 2013 - Four Testing Procedures and the Data-Contingent Decision Variable]]). Ioannidis gives the field-level version: the greater the flexibility in designs, definitions, outcomes and analyses, the less likely findings are to be true ([[Ioannidis 2005 - Six Corollaries and the Proteus Phenomenon#^cor-4|Corollary 4]]).

**Exploration is fine when labelled.** Simmons et al. ask that exploratory work be reported as such or followed by an exact replication ([[Simmons 2011 - Criticisms, Nonsolutions and Concluding Remarks#^crit-exploratory|their reply]]). Nosek et al. say pre-registration does not favour prediction over postdiction and only makes clear which is which ([[Limits and Objections to Pre-registration#^governing-principle|governing principle]]).

**Counting tests does not fix it.** Simmons et al. reject Bonferroni-style correction because nobody knows which forks, or how many, contributed to a finding ([[Simmons 2011 - Criticisms, Nonsolutions and Concluding Remarks#^nonsol-alpha|nonsolution 1]]). For Nosek et al. the effective number of comparisons is unknowable once paths are chosen after seeing the data ([[Prediction vs Postdiction#^nhst-assumes-prediction|NHST assumes prediction]]).

## Where they disagree or differ in emphasis

**The remedy.** Simmons et al. propose disclosure, not prohibition: six requirements for authors and four guidelines for reviewers ([[Simmons 2011 - Six Disclosure Requirements and Four Reviewer Guidelines#^tbl-2|Table 2]]). Nosek et al. propose committing to the analysis before the outcomes are known ([[Pre-registration and Open Science - Overview#^preregistration-def|pre-registration]]). Gelman and Loken match the remedy to the field: a pre-registered replication where new data are cheap, and an analysis of all relevant comparisons where data are fixed. For most of their own research, they say, pre-registration "hardly seems possible" ([[Gelman Loken 2013 - Way Forward - Preregistration, Replication and Analyzing All Comparisons#^alg-gl-remedies|remedies by setting]]). The Bayesian Workflow book claims that a model whose assumptions withstood severe tests is often "more trustworthy than a preregistered model that has not been tested at all" ([[Model Selection and Overfitting#^imp-severe-tests|severe-tests claim]]).

**Whether Bayesian methods help.** Simmons et al. hold that the Bayesian approach "actually increases researcher degrees of freedom", because it adds analyses to try and judgments such as the prior ([[Simmons 2011 - Criticisms, Nonsolutions and Concluding Remarks#^nonsol-bayes|nonsolution 2]]). Gelman, Hill and Yajima argue that multilevel models handle multiplicity through partial pooling. In their example a claim with $p = 0.015$ comes from 20 possible comparisons, and a Bayesian analysis with a reasonable prior gives only a 58% probability of a positive effect ([[Multiple Comparisons - Bayesian Perspective]]). The two address different things: the Simmons note records that partial pooling handles multiplicity but does not remove forks in model specification. Gelman and Loken add that a Bayesian reading needs an informed prior and all the data, and that the practical difficulties of multilevel modelling "are not trivial" ([[Forking Paths and Bayesian Approaches]]). The Bayesian Workflow book states that no statistical paradigm is immune ([[The Replication Crisis and Multiple Levels of Variation]]).

## In practice

- **Media mix models.** Chan and Perry count "dozens of such choices underlying any single MMM". On one data set, five plausible specifications all reach $R^2$ of 0.98 or 0.99 and four reach 6-8% holdout MAPE, yet their sales predictions differ by up to 50% and their allocations disagree ([[Chan Perry 2017 - Five Plausible MMMs (Model Selection and Model Uncertainty)#^ex-cp-five-models|five-model case study]]).
- **Report the set, not the winner.** The Bayesian Workflow book recommends fitting every option that passes the checks and seeing how the conclusions change ([[Comparing Models Visually#^def-multiverse|multiverse analysis]]). A vault illustration in the Simmons notes says the same for the priors of a Bayesian media mix model: report the prior-sensitivity results and every fit attempted ([[Simmons 2011 - Criticisms, Nonsolutions and Concluding Remarks#^ex-generic-application|generic application]]).
- **Experiments.** Fix the stopping rule in advance, or report quantities whose guarantee holds at every stopping time, such as always-valid p-values and confidence sequences ([[The Peeking Problem and Optional Stopping]]).

## Open questions

- How should all potential comparisons be analysed in general? Gelman and Loken call this "an area for future research" (remedies by setting, linked above).
- Does pre-registration improve inference in practice? Nosek et al. describe the case as strong in principle but not yet fully established by experiment ([[Limits and Objections to Pre-registration]]).
- A spread across fitted models leaves out the models nobody fitted. How should those be accounted for ([[Comparing Models Visually#^wrn-researcher-dof|two dangers]])?

## Sources

- [[Gelman Loken 2013 - Garden of Forking Paths - Overview]] — the data-contingent test; remedies by setting.
- [[Simmons Nelson Simonsohn 2011 - False-Positive Psychology - Overview]] — the term, simulated error rates, disclosure rules.
- [[Ioannidis 2005 - Why Most Published Findings Are False - Overview]] — field-level bias; the flexibility corollary.
- [[Pre-registration and Open Science - Overview]] — prediction versus postdiction; limits of pre-registration.
- [[Multiple Comparisons - Bayesian Perspective]] — multilevel models as the response to multiplicity.
- [[Bayesian Workflow Book - Overview]] — multiverse analysis; the severe-tests defence.
- [[Online Experimentation - Overview]] — optional stopping in A/B tests.
- [[Chan Perry 2017 - Challenges in Media Mix Modeling - Overview]] — specification flexibility in media mix models.
