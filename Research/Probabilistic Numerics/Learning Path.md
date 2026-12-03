---
title: Probabilistic Numerics - Learning Path
tags:
  - type/learning-path
  - source/generated
  - topic/probabilistic-numerics
generated: true
date_updated: 2026-12-03
---

# Probabilistic Numerics - Learning Path

> [!summary]
> A reading order for the 36 notes of [[Research/Probabilistic Numerics/_Index|Probabilistic Numerics]], in 13 stages. Each note comes after the notes it depends on, so finish a stage before starting the next.

## Stage 1

### Probabilistic Numerics

- [[Probabilistic Numerics - Overview]] — **Probabilistic Numerics (PN)** treats a numerical computation — integration, linear algebra, optimisation, differential equations — as a problem of **statistical inference**: place a prior over the intractable latent quantity (an integral, a solution vector, a function optimum, an ODE trajectory), treat each expensive evaluation as data through a likelihood, and return a **posterior** rather than a point estimate.

### Foundations

- [[Gaussian Distributions and Algebra]] — The Gaussian (normal) distribution is the computational workhorse of PN because it is *closed* under all the linear operations computers do well: affine maps, marginalisation, conditioning, and (up to scale) products.

## Stage 2

### Foundations

- [[Computation as Probabilistic Inference]] — The central thesis of Probabilistic Numerics (PN): a numerical problem (integration, linear algebra, optimisation, ODEs) whose exact solution has no closed form can be recast as *Bayesian inference* on the intractable latent quantity.

## Stage 3

### Foundations

- [[Gaussian Process Regression]] — Regression — inferring a function $f:\mathbb{X}\to\mathbb{R}$ from finitely many (noisy) evaluations — is the low-level operation inside every numerical method and the canonical PN latent object.
- [[The Numerical Agent]] — The second central insight of PN: a numerical algorithm is an *agent*.

## Stage 4

### Foundations

- [[Gauss-Markov Processes and SDEs]] — Gauss–Markov processes are Gaussian processes on a one-dimensional (time) domain whose "finite memory" (Markov property) permits inference in *linear* time.

### Integration

- [[The Integration Problem]] — Numerical integration (quadrature) is the task of computing a definite integral $F=\int_{\mathcal X} f(x)\,\nu(\mathrm dx)$ that has no closed form, using only a finite number of evaluations $f(x_i)$ of the integrand.

### Linear Algebra

- [[The Linear Algebra Problem and Evaluation Strategies]] — The numerical task of Part III is to solve the symmetric positive-definite (spd) linear system $Ax=b$ — equivalently to invert $A$ or minimise a convex quadratic.

### Optimisation

- [[The Local Optimisation Problem]] — Local optimisation seeks a local minimiser $x_*$ of a (generally non-convex, twice-differentiable) objective $f:\mathbb{R}^N\to\mathbb{R}$ via an iterative loop that alternates a **search-direction** decision and a **step-size** (line-search) decision.

## Stage 5

### Differential Equations

- [[Solving ODEs as Inference]] — An ordinary differential equation (ODE) defines the solution curve $x(t)$ as the integral of a vector field $f$ along its own path.

### Foundations

- [[Bayesian Filtering and Smoothing]] — On a linear-Gaussian state-space model, exact Bayesian inference over the latent states is carried out by the **Kalman filter** (a forward pass of alternating predict/update steps) and the **RTS smoother** (a backward pass).

### Linear Algebra

- [[Classic Linear Solvers - A Review]] — This note casts the abstract iterative skeleton `LinSolve_Project` (Algorithm 17.2) in the language of classical numerical linear algebra: **projection methods**, **orthogonal / Galerkin methods**, **conjugate-direction methods**, and **Krylov subspace methods**.
- [[Gaussian Priors over Matrices and the Symmetric Kronecker Product]] — To build a concrete probabilistic linear solver we need tractable probability distributions over *matrices*.

### Optimisation

- [[Probabilistic Step-Size Selection and Line Searches]] — A line search decides the step size $\alpha$ along a fixed direction by probing the univariate objective $f(\alpha)$ and its projected gradient $f'(\alpha)$, stopping when the **Wolfe conditions** hold.

## Stage 6

### Foundations

- [[Hierarchical Inference in Gaussian Models]] — The parameters $\Theta=\{m,k,A,b,\Lambda\}$ of a Gaussian model shape its posterior, but the "right" ones are usually unknown.

### Linear Algebra

- [[Probabilistic Linear Solvers - Algorithmic Scaffold]] — This is the central note of Part III.

## Stage 7

### Integration

- [[Bayesian Quadrature]] — Bayesian quadrature (BQ) places a Gaussian-process prior on the integrand $f$; because integration is a *linear* operation and Gaussian measures are closed under linear maps, the integral $F=\int f\,\mathrm d\nu$ is itself Gaussian, jointly with the function values $Y$.

### Linear Algebra

- [[Conjugate Gradients as Probabilistic Inference]] — This note states and proves the central equivalence of Part III: the iterates of **Conjugate Gradients are the posterior means of a specific Gaussian probabilistic linear solver**.

## Stage 8

### Integration

- [[Classical Quadrature as Inference]] — The foundational thesis of Part II made concrete: classical quadrature rules are the posterior-mean (MAP) estimators of Bayesian quadrature under specific Gaussian-process priors.
- [[Kernel Quadrature and Kernel Means]] — The three integrals that make Bayesian quadrature tractable have a reproducing-kernel-Hilbert-space (RKHS) reading: the **kernel mean** $\mu_\nu=\int k(x,\cdot)\,\nu(\mathrm dx)$ is the embedding of the base measure $\nu$ into the RKHS $\mathcal H$ of $k$, and the BQ posterior variance $\mathfrak v$ equals the squared **worst-case (RKHS) error** of the quadrature rule.

### Linear Algebra

- [[Computational Constraints on Probabilistic Solvers]] — A probabilistic linear solver is only useful if it costs essentially the same as CG.

### Optimisation

- [[First- and Second-Order Optimisation Methods]] — Choosing the search **direction** $d_i$ splits optimisers into *element-wise* first-order methods (gradient descent, momentum, Nesterov, Adam) and *second-order* methods that couple gradient elements (Newton, quasi-Newton).

## Stage 9

### Differential Equations

- [[Classical ODE Solvers as Regression]] — Every classical ODE solver extrapolates a numerical estimate forward using the flow map $\Phi_h$, whose Taylor expansion in the step $h$ it matches to some order $p$.

### Integration

- [[Convergence and Priors in Bayesian Quadrature]] — The convergence *rate* of Bayesian quadrature is controlled by the **smoothness of the prior kernel** (how many times sample paths are differentiable), while the *scale* $\theta$ of the error bar is set separately and should be estimated at runtime.

### Linear Algebra

- [[Uncertainty Calibration for Linear Solvers]] — CG gives an excellent posterior *mean* $A_M=\tilde Y\tilde Y^\top$; the remaining task is to attach a **trustworthy covariance**.

### Optimisation

- [[The Global Optimisation Problem]] — Global optimisation seeks the **global** minimiser $x_*$ of a possibly multimodal, **expensive black-box** objective $f(x)\in\mathbb{R}$ where gradients may not exist or be too costly, and each evaluation may be noisy.

## Stage 10

### Differential Equations

- [[ODE Filters and Smoothers]] — An ODE filter models the solution $x$ and its first $q$ derivatives jointly by a Gauss–Markov process — the $q$-times integrated Wiener process (IWP) prior — and conditions on the ODE by treating the residual $x'(t_n) - f(x(t_n))$ as a (zero-valued) observation.

### Integration

- [[Active Bayesian Quadrature and Bayesian Monte Carlo]] — Because a *Gaussian* BQ model has a posterior variance that is independent of the observed values, its optimal design is fixed a priori and no genuine adaptivity is possible.

### Optimisation

- [[Bayesian Optimisation]] — Bayesian optimisation (BO) is the probabilistic framework for [[The Global Optimisation Problem|global optimisation]].

## Stage 11

### Differential Equations

- [[Perturbative ODE Solvers]] — Perturbative solvers are **randomised, non-Bayesian** probabilistic ODE solvers: rather than computing a posterior, they perturb a classical solver so the injected noise matches the local numerical error, and treat repeated randomised runs as samples from the distribution of numerically possible trajectories.
- [[Theory of ODE Filters and Smoothers]] — ODE filters attain **global polynomial convergence rates $\mathcal{O}(h^q)$** when $q$ derivatives are modelled — on par with $q$th-order Runge–Kutta — with a posterior standard deviation that is **asymptotically well-calibrated** (contracts at the same rate).

### Integration

- [[Lessons from Integration]] — Integration is the pedagogical prototype that establishes the transferable design lessons of Probabilistic Numerics: (1) classical methods are MAP estimators under hidden priors, so PN is *no worse* than classical numerics; (2) priors encode assumptions, and good bespoke priors beget efficient, trustworthy bespoke methods; (3) meaningful error bars require good priors plus runtime calibration; (4) PN can be as *fast* as classical methods, and modelling cost is an *investment*; and (5) even Monte Carlo is a probabilistic method under a degenerate white-noise prior — from which the contentious conclusion follows that injecting random numbers into a deterministic computation is generally a bad idea.

### Optimisation

- [[Value Loss and Entropy Search]] — The **value loss (VL)** frames optimisation as uncovering the lowest function value; its canonical myopic acquisition is **Expected Improvement (EI)**, while **Knowledge Gradient (KG)** relaxes EI to value improvements in the *posterior mean* (a global rather than local method, more robust to noise).

## Stage 12

### Differential Equations

- [[Further Topics in ODE Solvers]] — Beyond forward IVPs, probabilistic ODE solvers extend to **boundary value problems** (add a Dirac likelihood on $x(T)$ to the SSM), **ODE inverse problems** (inserting a probabilistic solver's output as the likelihood yields an *uncertainty-aware* likelihood that removes overconfidence and, for the EKF0/EKS0, provides cheap gradient and Hessian estimators), and **PDEs** (Bayesian meshless methods, perturbative FEMs).

### Optimisation

- [[Acquisition Functions]] — An acquisition function is the [[Bayesian Optimisation|BO]] expected loss whose optimum places the next evaluation.

## Stage 13

### Optimisation

- [[Further Topics in Global Optimisation]] — Practical [[Bayesian Optimisation|BO]] extends beyond the single-point loop: **batch/parallel BO** proposes several evaluations at once via a joint distribution over $f(x_B)$; BO relates to but differs from **reinforcement learning**; and its flagship application is **AutoML** (hyperparameter tuning), where PN structure — conditional hyperparameters, partial training-curve information, and **multi-fidelity** (variable training-set size) — can be modelled to accelerate search by orders of magnitude.

## Cycles

Each line is a loop of prerequisites, read as "depends on" from left to right. The last link of each loop was ignored when ordering.

- [[Computation as Probabilistic Inference]] → [[Gaussian Distributions and Algebra]] → [[Computation as Probabilistic Inference]]
