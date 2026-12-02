---
type: metric
name: "F1 Score"
category: Stub (auto-generated)
status: needs-review
tags:
  - metric
  - f1_score
---

## Definition
$$F_1 = 2 \cdot \frac{\text{precision} \cdot \text{recall}}{\text{precision} + \text{recall}}$$

Harmonic mean of precision and recall for classification tasks.

| Property | Value |
|----------|-------|
| Range | 0–1 (higher is better) |
| Related | [[Accuracy]] |

## Usage in EV / Load Forecasting Papers
Used in classification-flavored evaluations (anomaly/event detection, intrusion detection).
- [[2026_Pan_Multi_Timescale_EV_Charging_Load_FCW_NB]] — Discrete load regime classification Macro F1 (FCW-NB: 0.888, TAN: 0.866, GBM: 0.854, RF: 0.831, NB: 0.781).
