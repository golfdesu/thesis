---
type: metric
name: Prediction Interval Normalized Average Width (PINAW)
category: Probabilistic Evaluation / Sharpness
tags:
  - metric
  - probabilistic-forecasting
  - sharpness
  - uncertainty-quantification
---

# 📏 Prediction Interval Normalized Average Width (PINAW)

## Overview
**PINAW** (also referred to as **NPIW** — Normalized Prediction Interval Width) measures the sharpness or compactness of prediction intervals relative to the underlying range of the target variable:

$$\text{PINAW} = \frac{1}{N \cdot R} \sum_{i=1}^{N} (\hat{y}_i^{U} - \hat{y}_i^{L})$$

where:
- $\hat{y}_i^{U}$ and $\hat{y}_i^{L}$ are the upper and lower quantile bounds (e.g. 95% and 5% quantiles for a 90% interval).
- $N$ is the number of evaluation time steps.
- $R = y_{\max} - y_{\min}$ is the range of the ground-truth series used to normalize the width.

Lower PINAW values indicate narrower, more informative prediction intervals (higher sharpness), provided that the nominal coverage ([[PICP]]) remains satisfied.

## Literature Usage
- [[2026_Li_Behavior_Guided_Online_Probabilistic_EV_Load]] — Evaluated on 10 Chinese charging stations; proposed model achieves 1-h PINAW@90 of 0.201 vs PatchTST 0.357 and OneNet 0.245.
