---
type: model
name: "Feature-Correlation-Weighted Naive Bayes"
category: "Bayesian Learning / Probabilistic Classifiers"
status: "active"
tags:
  - model
  - naive-bayes
  - feature-correlation
  - probabilistic-forecasting
---

# Feature-Correlation-Weighted Naive Bayes (FCW-NB)

## Overview
Feature-Correlation-Weighted Naive Bayes (FCW-NB) is a computationally efficient enhancement of the standard Naive Bayes classifier designed specifically to resolve the restrictive class-conditional independence assumption without the structural overhead of graphical network learning (such as Tree-Augmented Naive Bayes or Averaged One-Dependence Estimators).

## Mathematical Formulation
Standard Naive Bayes assumes independent attributes:
$$P(X \mid y_i) = \prod_{k=1}^n P(x_k \mid y_i)$$

FCW-NB computes pairwise feature correlation ratios $\tau(x_i, x_j)$ based on empirical co-occurrence frequencies relative to the marginal independent expectation:
$$\tau(x_i, x_j) = \frac{\psi(x_i, x_j)}{\frac{\psi(x_i)\psi(x_j)}{M}}$$

Pairwise coupling weights $\omega(x_i, x_j)$ map deviation from independence monotonically:
$$\omega(x_i, x_j) = \begin{cases} 1 + \ln \tau(x_i, x_j), & \tau(x_i, x_j) \ge 1 \\ \frac{1}{1 - \ln \tau(x_i, x_j)}, & 0 < \tau(x_i, x_j) < 1 \end{cases}$$

All $\binom{n}{2}$ pairwise weights are aggregated via geometric mean scaling into a single comprehensive feature vector coupling factor:
$$\omega_X = \left[ \prod_{1 \le i < j \le n} \omega(x_i, x_j) \right]^{\frac{1}{\binom{n}{2}}}$$

The adjusted posterior likelihood is then evaluated as:
$$P(X \mid y_i) = \omega_X \prod_{k=1}^n P(x_k \mid y_i)$$

Laplace smoothing ($\alpha = 1.0$) is applied to both prior and conditional probabilities to guard against zero-frequency traps.

## Strengths in EV Load Forecasting
- **Computational Speed**: Requires only $1.05\text{ s}$ training time and $0.11\text{ ms/sample}$ inference latency on multi-thousand sample datasets.
- **Dependency Awareness**: Accurately models non-linear cross-couplings between ambient temperature and HVAC load, and between traffic congestion speed and road-grade traction consumption.
- **Continuous & Discrete Versatility**: Enables multi-class discrete load regime classification (Low, Medium, High) and continuous quantitative load trajectory forecasting ($R^2 = 0.912$, $\text{RMSE} = 12.34\text{ kW}$).

## Literature Usage
- [[2026_Pan_Multi_Timescale_EV_Charging_Load_FCW_NB]] — Proposed model achieving 88.9% classification accuracy and outperforming standard NB, TAN, AODE, RF, and GBM on a 120-vehicle fleet.
