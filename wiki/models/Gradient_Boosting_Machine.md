---
type: model
name: "Gradient Boosting Machine"
category: "Ensemble Learning / Tree-Based Models"
status: "active"
tags:
  - model
  - ensemble
  - gradient-boosting
  - tabular
---

# Gradient Boosting Machine (GBM)

## Overview
Gradient Boosting Machine (GBM) is a powerful ensemble learning technique that sequentially trains weak decision tree regressors to minimize a differentiable loss function via gradient descent in function space.

## Role in EV Load Forecasting
- Handles non-linear feature interactions, non-Gaussian distributions, and tabular heterogeneous inputs (weather, historical loads, calendar indicators) effectively.
- Competes strongly against deep neural networks for short-term and day-ahead tabular load regression.

## Literature Usage
- [[2026_Pan_Multi_Timescale_EV_Charging_Load_FCW_NB]] — Benchmark model achieving 85.4% classification accuracy and continuous load curve forecasting with RMSE of 13.87 kW and R2 of 0.901.
