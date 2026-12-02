---
type: model
name: "CNN-BiLSTM"
category: Hybrid Deep Learning Architecture
status: active
tags:
  - model
  - deep-learning
  - cnn
  - bilstm
  - hybrid-architecture
  - spatial-temporal
---

# CNN-BiLSTM

A hybrid deep neural network combining 1D or 2D Convolutional Neural Networks (CNN) with Bidirectional Long Short-Term Memory (BiLSTM) networks. The CNN module extracts localized spatial or cross-variable correlations across multi-channel inputs, while the BiLSTM processes temporal sequences in both forward and backward directions to capture full-context dependencies.

## Architecture Principles
1. **Spatial Feature Extraction**: 1D convolution filters slide across multivariate electro-thermal or spatial sensors to learn local representations.
2. **Bidirectional Temporal Context**: Forward LSTM tracks historical trends while backward LSTM integrates future or reverse dynamics across the window.
3. **Feedforward Disturbance Compensation**: In control systems, used to predict non-deterministic external disturbances (e.g. renewable fluctuations, thermal surges) for feedforward injection.

## Literature Usage
- [[2026_Yadav_Thermal_Aware_Fast_EV_Charging_CNN_BiLSTM]]: Deployed as a feedforward predictor for battery State of Charge (SoC), thermal rise, and renewable power variations, achieving 15-min fast charging (20% to 85% SoC) and reducing prediction RMSE to 0.042 (nominal) and 0.071 (renewable variability).
