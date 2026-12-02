---
type: model
name: Behavior-Guided Online Probabilistic Forecaster
category: Deep Learning / Online Probabilistic Forecasting
tags:
  - model
  - deep-learning
  - online-learning
  - probabilistic-forecasting
  - concept-drift
  - language-model-prompts
---

# 🧠 Behavior-Guided Online Probabilistic Forecaster

## Overview
The **Behavior-Guided Online Probabilistic Forecaster** (Li et al., 2026, [[2026_Li_Behavior_Guided_Online_Probabilistic_EV_Load]]) is an online learning architecture designed for EV charging load forecasting under behavioral heterogeneity and concept drift.

It couples four primary mechanisms:
1. **Dual-Timescale Behavior Representation**: Extracts a 7-descriptor behavioral vector $\phi(W) = [\mu, \sigma, z, h_{pk}, r, \phi, v_{day}]^\top$ representing activity, volatility, zero-load fraction, peak hour, ramping, high-load ratio, and day-to-day variability. A fixed 60-day anchor $b_s^L$ provides station-specific baselines, while a rolling 7-day window ($D_R = 168$ h) tracks recent state $b_{s,t}^R$.
2. **Frozen Semantic Prompt Encoder**: Descriptors and deviations $\Delta b_{s,t}$ are encoded into textual prompts processed by a frozen language model (DistilGPT2) to obtain semantic behavioral embeddings $\tilde{z}_{s,t}$.
3. **Drift-Aware Residual Adaptation**: Dynamic drift intensity $g_{s,t} = \text{sigmoid}\left(\frac{d_{s,t} - \mu_{d,t}}{\sigma_{d,t} + \epsilon}\right)$ gates a 2-layer GELU residual adapter and modulates the online learning rate $\eta_{s,t}$.
4. **Monotonic Quantile Decoder**: Mathematically enforces non-crossing quantiles $\hat{q}^{0.05} \le \hat{q}^{0.50} \le \hat{q}^{0.95}$ via softplus positive offsets around the median.
5. **Delayed-Feedback Queue**: Holds pending forecasts $\pi_{s,t}^{(H)}$ until ground-truth observations mature at clock time $u = t+H$, ensuring temporally consistent gradient updates.

## Literature Usage
- [[2026_Li_Behavior_Guided_Online_Probabilistic_EV_Load]] — Proposed paper: Achieves 1-h MSE 0.360 (-15.3% vs FSNet) and Pinball loss 0.097 (-17.8% vs OneNet) on 10 heterogeneous charging stations in China.
