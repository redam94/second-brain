---
title: "Optimal Marketing Decisions and Forecasting"
aliases:
  - "Optimal Marketing Budget"
  - "Marketing Mix Optimization"
tags:
  - type/concept
  - topic/market-response
  - topic/optimization
  - topic/forecasting
  - source/hanssens-parsons-schultz-2001
  - doc/concept-note
date_created: 2026-04-11
date_updated: 2026-10-13
source: "Hanssens, Parsons & Schultz (2001) Chs. 9-10"
chapter: "9-10"
status: ingested
doc_type: concept-note
source_location: "Ch. 9, pp. 357-403"
depends_on:
  - "[[Advertising and Promotion Effects]]"
  - "[[Price and Distribution Effects]]"
  - "[[Shape of the Marketing Response Function]]"
  - "[[Multivariate Persistence and Cointegration]]"
  - "[[Functional Forms in Marketing]]"
  - "[[Response Models for Marketing Management]]"
used_by:
  - "[[Implementation of Market Response Models]]"
  - "[[Q - Budget Allocation Under Power Laws from Chinchilla to Media Mix]]"
  - "[[Q - Optimizing Media Spend on CLV with Delayed Feedback]]"
  - "[[Granger 2003 - Cointegration and the Error-Correction Representation]]"
date_ingested: 2026-04-11
---

# Optimal Marketing Decisions and Forecasting

> [!abstract] Summary
> Given estimated market response functions, Chapter 9 derives optimal marketing decisions (budget, allocation, timing) and optimal prices. Chapter 10 covers sales forecasting methods. This note summarizes the optimization conditions for static and dynamic models, the Dorfman-Steiner theorem, pulsing strategies, and the HP forecasting case study.

## Static Optimization: The Profit-Maximizing Budget

> [!theorem] Dorfman-Steiner Optimality Condition
> For a profit-maximizing firm with margin $m$ and sales response $Q(A)$:
>
> $$
> \max_A \Pi = (P - c) Q(A) - A
> $$
>
> First-order condition: $(P-c) \frac{\partial Q}{\partial A} = 1$
>
> Rearranging with the advertising elasticity $\eta_{QA} = \frac{\partial Q}{\partial A}\frac{A}{Q}$: $(P-c)\,\eta_{QA}\,\frac{Q}{A} = 1$, so $\frac{A}{(P-c)Q} = \eta_{QA}$ — advertising as a share of *gross margin* equals the advertising elasticity.
>
> Dividing by revenue $S = PQ$ instead, with $m = P - c$ the unit margin, gives the **optimal advertising-to-sales ratio**:
> $$
> \frac{A^*}{S^*} = \eta_{QA} \cdot \frac{m}{P} = \frac{\eta_{QA}}{\eta_{QP}}
> $$
>
> where $\eta_{QP}$ is the absolute price elasticity and the last step uses the optimal-pricing (Lerner) condition $\frac{P-c}{P} = \frac{1}{\eta_{QP}}$. The optimal advertising-to-sales ratio equals the ratio of advertising elasticity to price elasticity. With $\eta_{QA} = 0.10$ and $\eta_{QP} = 2.5$: optimal A/S = 4%.
> ^thm-dorfman-steiner

## ADBUDG Optimization

For the ADBUDG response function $Q = \beta_0 + (\beta_1 - \beta_0) A^{\beta_2}/(\beta_3^{\beta_2} + A^{\beta_2})$:

Set marginal profit = marginal cost of advertising:

$$
m \cdot \frac{\partial Q}{\partial A} = 1
$$

$$
m(\beta_1 - \beta_0) \frac{\beta_2 \beta_3^{\beta_2} A^{\beta_2-1}}{(\beta_3^{\beta_2} + A^{\beta_2})^2} = 1
$$

Solved numerically. The ADBUDG parameters are calibrated from managerial judgments (current sales, saturation, zero-advertising baseline, midpoint advertising) making the optimization directly actionable.

## Dynamic Optimization: Optimal Control

For dynamic systems, optimal advertising over time solves:

$$
\max_{A_t} \sum_{t=0}^T \rho^t [(P-c)Q_t - A_t]
$$

subject to the state equation (goodwill dynamics):

$$
G_t = A_t + \lambda G_{t-1}
$$

and $Q_t = f(G_t)$.

**Key result**: the optimal policy is generally to maintain advertising at a continuous rate (maintenance spending), with pulses justified only under S-shaped response. See [[Shape of the Marketing Response Function]].

## Competitive Pricing Optimization

For Nash equilibrium in price competition (Bertrand-Nash):

$$
P^*_i = \frac{c_i \eta_{ii}}{\eta_{ii} + 1} + \frac{\text{competitive adjustments}}{\eta_{ii} + 1}
$$

Cross-price effects shift the Nash equilibrium prices. Markets with higher cross-price elasticities equilibrate at lower prices (more competitive).

## Multi-Instrument Optimization (Marketing Mix)

With multiplicative response $Q = K \cdot A^{\alpha} P^{-\beta} D^{\gamma}$, optimal conditions yield:

$$
\frac{A^*}{S^*} = \alpha m = \frac{\alpha}{\beta}, \quad \frac{d^*}{S^*} = \gamma m = \frac{\gamma}{\beta}, \quad P^* = \frac{c\beta}{\beta - 1}
$$

where $d$ is distribution spending and $m = (P-c)/P$ is the margin ratio, which equals $1/\beta$ at the optimal price. (The first-order condition $(P-c)\,\alpha\,Q/A = 1$ gives $A = \alpha (P-c) Q$, hence $A/S = \alpha m$ — the multi-instrument form of the Dorfman–Steiner result above. Corrected 2026-09-18; an earlier version of this note had $\alpha/m$.)

## Forecasting Methods

> [!example] Sales Forecasting Framework
> Four types of forecasting models in market response:
>
> 1. **Univariate ARIMA**: pure time-series forecast, no marketing inputs. Benchmark model.
>
> 2. **Transfer function**: ARIMA with marketing inputs (TF model of Ch.7). Better than ARIMA if marketing variables are predictable.
>
> 3. **Regression / ADL**: includes marketing mix and controls. Standard in practice.
>
> 4. **VAR/ECM**: captures feedback between sales and marketing spending. Best for long horizons when cointegration exists (ECM improves 63% over univariate — Hanssens 1998).
>
> **HP Inkjet Printer Case**: 6 years of data sufficient for reliable regression-based forecasts. Model: $\text{sales}(t) = f(\text{sales}(t-1), \text{ad spend}, \text{distribution}, \text{price}, \text{product feature index})$. Explains up to 90% of sales variance ex post.
> ^ex-hp-forecasting

## Forecasting Accuracy Metrics

| Metric | Formula | Use |
|--------|---------|-----|
| MAPE | $100 \cdot E[|Q_t - \hat Q_t|/Q_t]$ | Overall accuracy |
| RMSE | $\sqrt{E[(Q_t - \hat Q_t)^2]}$ | Penalizes large errors |
| Theil U | RMSE / RMSE of random walk | Relative to naive benchmark |
| MAE | $E[|Q_t - \hat Q_t|]$ | Robust to outliers |

## Implementation Success Factors

From Chapter 10 (Implementation):
1. **Model simplicity**: complex models are harder to use and explain to management
2. **Manager involvement**: response to model calibration increases acceptance
3. **Gradual rollout**: pilot in one product/market before full deployment
4. **Adaptive updating**: re-estimate quarterly as new data arrive
5. **Scenario planning**: present multiple scenarios (optimistic/base/pessimistic) rather than point forecasts

## Cross-Links

- ADBUDG form for calibration: [[Functional Forms in Marketing]]
- Dynamic optimization and carryover: [[Carryover Effects and Distributed Lags]]
- Pulsing strategies: [[Shape of the Marketing Response Function]]
- VAR/ECM forecasting: [[Multivariate Persistence and Cointegration]]
- Implementation context: [[Implementation of Market Response Models]]

## See Also

- [[Hierarchical Forecast Reconciliation (MinT)]] — forecasts that add up across planning levels
- [[Granger 2003 - Cointegration and the Error-Correction Representation]] — VAR/ECM long-horizon forecasts under cointegration
- [[ROAS, mROAS, and Optimal Media Mix]] — Bayesian MMM approach to budget optimization and marginal ROAS computation
- [[Bayesian Estimation and Priors for MMM]] — Bayesian priors and posterior-based optimization for the same marketing-mix problem
- [[MMM Model Selection and Application]] — model comparison in the Bayesian MMM context, complementing the static regression approach here
- [[Activity Bias in Advertising]] — why observational market response estimates may not be causal, complicating optimization
- [[Bayesian Workflow - Overview]] — iterative modeling workflow applicable to market response model building
