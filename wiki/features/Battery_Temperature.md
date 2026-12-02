---
type: feature
name: "Battery Temperature"
category: Physical / Thermal State
status: active
tags:
  - feature
  - temperature
  - battery-thermal-management
  - safety
---

# Battery Temperature

The internal core and surface thermal state of lithium-ion battery cells during high-current charging and discharging cycles. Governed by Joule internal resistance heating ($I^2 R$) and entropic reaction heat, constrained by cooling systems to prevent accelerated aging and thermal runaway.

## Literature Usage
- [[2026_Yadav_Thermal_Aware_Fast_EV_Charging_CNN_BiLSTM]]: Monitored and predicted in real-time by a CNN-BiLSTM feedforward model to enforce a strict 45 °C / 50 °C thermal safety threshold during 2C fast EV charging.
