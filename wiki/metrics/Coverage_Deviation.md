---
type: metric
name: Coverage Deviation (CD)
tags:
  - metric
  - probabilistic-evaluation
  - calibration
---

# 📏 Coverage Deviation (CD)

## Overview
Measures the absolute calibration error between the empirical Prediction Interval Coverage Probability (PICP) and the nominal confidence level:
$$\text{CD}@\alpha = |\text{PICP}@\alpha - \alpha|$$

For a 90% prediction interval ($\alpha = 0.90$), $\text{CD}@90 = |\text{PICP}@90 - 0.90|$. Lower values indicate superior calibration.

## Literature Usage
- [[2026_Li_Behavior_Guided_Online_Probabilistic_EV_Load]] — Evaluated on online EV streams; proposed method achieves CD@90 = 0.002 for 1-h ahead and 0.003 for 4-h ahead.
