---
type: metric
name: "Total Harmonic Distortion (THD)"
category: Power Quality
status: active
tags:
  - metric
  - power-quality
  - harmonics
  - grid-compliance
---

# Total Harmonic Distortion (THD)

A standardized power quality metric measuring the ratio of the root-mean-square (RMS) sum of all harmonic components to the fundamental frequency RMS component:

$$\text{THD} = \frac{\sqrt{\sum_{h=2}^\infty V_h^2}}{V_1} \times 100\%$$

In power distribution systems, grid interconnection standards (such as IEEE 519) mandate THD values below 5.0% for voltage and current at the point of common coupling (PCC).

## Literature Usage
- [[2026_Yadav_Thermal_Aware_Fast_EV_Charging_CNN_BiLSTM]]: Evaluated across harmonic orders (3rd, 5th, 7th, 11th, 13th) under ASMC vs proposed CBA controller, demonstrating a reduction from 3.94% to 2.35% (a 40.4% improvement).
