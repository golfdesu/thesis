---
type: model
name: "Naive Bayes"
category: "Probabilistic Classifiers"
status: "active"
tags:
  - model
  - naive-bayes
  - probabilistic
---

# Naive Bayes (NB)

## Overview
Naive Bayes is a foundational probabilistic classifier based on Bayes' theorem under the strict assumption that all input features are conditionally independent given the target class label:
$$P(y \mid X) \propto P(y) \prod_{k=1}^n P(x_k \mid y)$$

## Role in EV Load Forecasting
- Serves as an ultra-fast baseline for tabular classification and discrete state estimation.
- Prone to significant probability underestimation and miscalibration when strongly correlated variables (e.g. ambient temperature and AC load, traffic speed and trip travel duration) are included without dependency correction.

## Literature Usage
- [[2026_Pan_Multi_Timescale_EV_Charging_Load_FCW_NB]] — Standard baseline compared against FCW-NB, TAN, HNB, and AODE across 1,944 test intervals.
