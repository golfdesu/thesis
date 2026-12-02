---
type: model
name: "Tree-Augmented Naive Bayes"
category: "Bayesian Networks / Probabilistic Classifiers"
status: "active"
tags:
  - model
  - naive-bayes
  - bayesian-network
  - tree-augmented
---

# Tree-Augmented Naive Bayes (TAN)

## Overview
Tree-Augmented Naive Bayes (TAN) is a semi-naive Bayesian learning architecture that relaxes the standard Naive Bayes conditional independence assumption by allowing each attribute to depend on at most one other non-class attribute, forming a tree-structured Bayesian network over the feature set (Friedman et al., 1997).

## Characteristics
- **Structure Learning**: Employs maximum spanning tree algorithms based on conditional mutual information $I(X_i; X_j \mid Y)$ to construct the optimal 1-dependence tree topology.
- **Trade-offs**: Captures dominant pairwise attribute correlations, improving accuracy over standard Naive Bayes (e.g., 86.7% vs 78.3% in EV load classification). However, constructing and traversing the tree increases training time ($18.95\text{ s}$ vs $0.42\text{ s}$) and memory overhead.

## Literature Usage
- [[2026_Pan_Multi_Timescale_EV_Charging_Load_FCW_NB]] — Evaluated as a competitive semi-naive Bayesian benchmark for multi-timescale EV charging load classification.
