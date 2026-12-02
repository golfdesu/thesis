---
type: model
name: "Adaptive Sliding Mode Control (ASMC)"
category: Nonlinear Robust Control
status: active
tags:
  - model
  - control-theory
  - sliding-mode-control
  - adaptive-control
  - power-electronics
---

# Adaptive Sliding Mode Control (ASMC)

A nonlinear variable-structure control technique that drives system trajectories onto a predetermined sliding manifold and retains them there despite bounded parametric uncertainties and external disturbances. Adaptive gain mechanisms dynamically tune the switching gain online to balance fast response times with chattering reduction.

## Key Properties
1. **Robust Disturbance Rejection**: Invariant to matched uncertainties once system states reach the sliding surface.
2. **Adaptive Switching Gain**: $\dot{\lambda}(t) = \gamma |S(t)|$ automatically adapts to disturbance intensity without requiring prior knowledge of strict uncertainty upper bounds.
3. **Chattering Suppression**: Replaces the discontinuous sign function $\text{sgn}(S)$ with boundary layer saturation $\text{sat}(S/\Phi)$ or sigmoid smooth functions.

## Literature Usage
- [[2026_Yadav_Thermal_Aware_Fast_EV_Charging_CNN_BiLSTM]]: Serves as the robust closed-loop tracking controller for DC-DC boost converters in a 700 V DC microgrid EV fast charging station, augmented with CNN-BiLSTM feedforward disturbance compensation.
