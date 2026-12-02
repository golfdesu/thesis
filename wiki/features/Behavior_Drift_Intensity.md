---
type: feature
name: Behavior Drift Intensity
tags:
  - feature
  - concept-drift
---

# ⚡ Behavior Drift Intensity

## Overview
Quantifies the normalized magnitude of concept drift between recent charging behavior and long-term historical anchors:
$$d_{s,t} = \|b_{s,t}^R - b_s^L\|_2, \quad g_{s,t} = \text{sigmoid}\left(\frac{d_{s,t} - \mu_{d,t}}{\sigma_{d,t} + \epsilon}\right)$$

Controls both residual model adapter contribution and dynamic online learning rates $\eta_{s,t} \in [7.5 \times 10^{-5}, 6.0 \times 10^{-4}]$.

## Literature Usage
- [[2026_Li_Behavior_Guided_Online_Probabilistic_EV_Load]] — Core gating variable for adaptive online probabilistic forecasting.
