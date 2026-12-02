---
type: model
name: "Bidirectional LSTM (BiLSTM)"
category: Stub (auto-generated)
status: needs-review
tags:
  - model
  - bilstm
---

## Overview
[[LSTM]] variant that processes the sequence in both forward and backward directions and concatenates the hidden states, giving each time step access to past and future context.

## Role in EV / Load Forecasting
Used in hybrid models (e.g. Transformer+BiLSTM) where full-sequence context is available at inference.

## Literature Usage
- [[2026_Yadav_Thermal_Aware_Fast_EV_Charging_CNN_BiLSTM]]: Employed in a bidirectional configuration (64 hidden units) to capture forward and backward temporal dependencies in battery charge-discharge kinetics.
- [[2025_CAT_Former_Short_Term_EV]] — Short term demand forecasting of electric vehicle charging stations using context aware temporal transformer model
