---
title: "Power Analysis and Sample Size - Synthesis"
tags:
  - source/ingested
  - type/synthesis
  - doc/synthesis
  - topic/research-methodology
  - topic/experimental-design
  - topic/power-analysis
  - topic/statistical-errors
  - topic/market-response
doc_type: synthesis
concept: "[[Power Analysis and Sample Size]]"
sources:
  - "[[Power Analysis and Sample Size]]"
  - "[[Multiple Comparisons - Bayesian Perspective]]"
  - "[[Lewis Rao 2015 - Unfavorable Economics of Ad Measurement - Overview]]"
  - "[[Ioannidis 2005 - Why Most Published Findings Are False - Overview]]"
  - "[[Online Experimentation - Overview]]"
  - "[[Geo-Experiment Methodology - Overview]]"
  - "[[Riley et al 2020 - Sample Size for Prediction Models - Overview]]"
  - "[[Bayesian Workflow Book - Overview]]"
date_ingested: 2026-12-03
depends_on:
  - "[[Power Analysis and Sample Size]]"
  - "[[Type S and Type M Errors]]"
used_by: []
aliases:
  - "Statistical power synthesis"
  - "Type S and Type M Errors synthesis"
---

# Power Analysis and Sample Size - Synthesis

> [!summary]
> The vault's sources agree that the sample a study needs grows with the inverse square of the ratio of effect to noise. They also agree that low power does more than miss effects: the significant results of an underpowered study are exaggerated (Type M error), sometimes wrong in sign (Type S error), and less likely to be true. They differ on what a design should be planned around: the power of a test, the width of an interval, or the precision of a prediction.

## The idea in brief

Power is the probability of detecting a real effect, $1-\beta$. For a comparison of two means the vault's canonical formula is in [[Power Analysis and Sample Size#Sample Size Formulas]]:

$$
N_{\text{per group}} = \frac{2(Z_{\alpha/2} + Z_{1-\beta})^2 \sigma^2}{d^2}
$$

Here $\sigma$ is the pooled standard deviation and $d$ the smallest difference worth detecting; only their ratio matters. Conventional power analysis leaves out two errors, defined in [[Type S and Type M Errors#Definitions]]: claiming the wrong sign, and an estimate far from the true size.

## How the sources use it

| Source | What it uses the concept for | Note with the key result |
|---|---|---|
| [[Power Analysis and Sample Size\|Review article]] | Closed-form sample sizes for common tests | the same note |
| [[Multiple Comparisons - Bayesian Perspective\|Gelman, Hill and Yajima]] | Sign and magnitude errors in place of Type I and II | [[Type S and Type M Errors]] |
| [[Lewis Rao 2015 - Unfavorable Economics of Ad Measurement - Overview\|Lewis and Rao]] | The power of 25 advertising experiments | [[Lewis Rao 2015 - Table III Power and Experiment Size Multipliers]] |
| [[Ioannidis 2005 - Why Most Published Findings Are False - Overview\|Ioannidis]] | Power and the probability that a finding is true | [[Ioannidis 2005 - PPV of Research Findings and the 2x2 Framework]] |
| [[Online Experimentation - Overview\|Larsen, Deng, Johari et al.]] | Underpowered A/B tests, variance reduction, peeking | [[CUPED and Regression-Adjusted Variance Reduction]] |
| [[Geo-Experiment Methodology - Overview\|Vaver and Koehler; Kerman et al.]] | Predicting a geo test's interval width before running it | [[Geo-Experiment Design and Power Analysis]] |
| [[Riley et al 2020 - Sample Size for Prediction Models - Overview\|Riley et al.]] | Sample size for developing a prediction model | the overview |
| [[Bayesian Workflow Book - Overview\|Gelman, Vehtari and McElreath]] | The significance filter and design analysis | [[The Replication Crisis and Multiple Levels of Variation]] |

## Where the sources agree

- **Sample size grows with the inverse square of the effect-to-noise ratio.** This is the formula above. The online rule of thumb for 80% power at the 5% level is $16\sigma^2/\delta^2$ per arm, so detecting a 0.5% change needs 100 times the users of a 5% change ([[Online Experimentation - Overview#^ex-power]]). Lewis and Rao scale an experiment by $(3/E[t])^2$ to reach their power target ([[Lewis Rao 2015 - Table III Power and Experiment Size Multipliers#^def-lr-multiplier]]).
- **Low power corrupts the significant results as well as the misses.** With a large standard error, the estimates that reach significance are large because of the noise ([[Type S and Type M Errors#^thm-type-m-inflation]]). Ioannidis adds that a significant result multiplies the prior odds of a true effect by 16 at 80% power but only by 4 at 20% power ([[Ioannidis 2005 - PPV of Research Findings and the 2x2 Framework]]).
- **Planned effect sizes should not come from inflated estimates.** The concept note warns that optimistic effect sizes produce underpowered studies. The Workflow book describes the loop: selection on significance overstates effects, later researchers plan for large effects and accept noisy designs, which only very large estimates survive ([[The Replication Crisis and Multiple Levels of Variation#^def-significance-filter]]).
- **A fixed-sample test is valid only at the sample size chosen in advance.** Stopping at the first significant result inflates the false-positive rate ([[The Peeking Problem and Optional Stopping]]).

## Where they disagree or differ in emphasis

**Which errors to plan against.** The concept note plans against Type I and Type II errors at conventional levels. Gelman, Hill and Yajima argue that in social science an effect is rarely exactly zero, so the errors that matter are those of sign and magnitude, and that corrections which widen intervals lower power and can raise both. Their remedy is partial pooling in a multilevel model ([[Type S and Type M Errors]]). The concept note accepts the point: these errors "are not controlled by conventional power analysis" ([[Power Analysis and Sample Size]]).

**Power, interval width or precision.** The concept note targets 80% or 90% power ([[Power Analysis and Sample Size]]); Lewis and Rao call a test adequate at an expected $t$ of 3, which is 91% power in a one-sided 5% test ([[The Unfavorable Economics of Ad Experiments - Power and Signal-to-Noise]]). Other sources do not plan around a test at all. The geo-experiment papers predict the half-width of the confidence interval for return on ad spend ([[Geo-Experiment Design and Power Analysis#^thm-gbr-variance]]). Riley and co-authors take the largest sample demanded by four criteria on precision and overfitting, and reject the rule of ten events per variable as too simple ([[Riley et al 2020 - Sample Size for Prediction Models - Overview#^summary]]). The Workflow book prefers the term "design analysis": simulate fake data and check that the planned analysis recovers the parameters ([[Simulated-Data Experimentation as Virtual Replication#^imp-preregistration]]).

**How much covariates buy.** On Bing, adjusting for the pre-period value of the metric cut variance by about 50%, equivalent to doubling traffic ([[CUPED and Regression-Adjusted Variance Reduction]]). In Lewis and Rao's ad experiments lagged sales cut variance by up to 40%, a 23% reduction in standard errors, and a tenfold reduction would need covariates that explain 99% of sales ([[The Unfavorable Economics of Ad Experiments - Power and Signal-to-Noise#^thm-covariates]]). That note gives the reason for the gap: the gain depends on the correlation between pre-period and test-period outcomes, which is low for infrequent, lumpy retail purchases.

## In practice

- **Start from the ratio.** Lewis and Rao's calibrated campaign has an effect of 0.0047 standard deviations. With 2,000,000 users the expected $t$ is 3.30. With 200,000 it is 1.04, and a profitable campaign fails to reject zero effect 74% of the time; when such a test does reject, the estimate is exaggerated ([[Lewis Rao 2015 - Impact-to-SD Ratio Derivation and Calibrated Campaign#^ex-lr-power-two-sizes]]).
- **Ask which question the test can answer.** The median retail experiment could tell whether the ads did anything, but would need to be 62 times larger to separate a 0% from a 10% return. The largest gains come from design: identifying which control users would have been exposed, large control groups and a higher dose ([[The Unfavorable Economics of Ad Experiments - Power and Signal-to-Noise]]).
- **Running longer is not the same as a larger sample.** That note also shows that lengthening the outcome window usually lowers power, and for cumulative count metrics a longer run barely narrows the interval ([[Online Experimentation - Overview]]).
- **Geo tests.** Predict the interval half-width from historical data before spending. A regression across geos needs tens of geos, while time-based regression draws its power from pretest time points ([[Geo-Experiment Methodology - Overview]]).
- **Screening many variants.** In one note's own illustration, 200 creative tests at 50% power with one true winner in 20 leave about two of three declared winners as noise ([[Ioannidis 2005 - PPV of Research Findings and the 2x2 Framework#^ex-creative-testing]]).

## Open questions

- How should a design be planned against Type S and Type M errors directly? The vault defines them and explains the mechanism, but no note gives a procedure for computing the expected exaggeration of a planned study ([[Type S and Type M Errors]]).
- Which effect size should enter the formula when published estimates are inflated? The Workflow book offers priors on the signal-to-noise ratio, and notes that such a prior makes the assumed effect depend on the size of the new study ([[The Replication Crisis and Multiple Levels of Variation]]).

## Sources

- [[Power Analysis and Sample Size]] — formulas and conventional error rates; a single note on a review article.
- [[Multiple Comparisons - Bayesian Perspective]] — Type S and Type M errors, and partial pooling as the remedy.
- [[Lewis Rao 2015 - Unfavorable Economics of Ad Measurement - Overview]] — power in advertising experiments.
- [[Ioannidis 2005 - Why Most Published Findings Are False - Overview]] — power and the truth of significant findings.
- [[Online Experimentation - Overview]] — variance reduction and optional stopping.
- [[Geo-Experiment Methodology - Overview]] — design by predicted interval width.
- [[Riley et al 2020 - Sample Size for Prediction Models - Overview]] — sample size by precision and overfitting criteria.
- [[Bayesian Workflow Book - Overview]] — the significance filter; design analysis.
