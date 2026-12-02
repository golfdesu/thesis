---
type: feature
name: "Road Grade"
category: "Transportation & Infrastructure Features"
status: "active"
tags:
  - feature
  - road-grade
  - speed
  - unit-energy-consumption
---

# Road Grade

## Overview
Road Grade (or Road Classification) categorizes segments of the municipal highway and street network according to functional design standards, design speeds, and traffic flow characteristics.

## Functional Road Classes & Energy Modeling
In electric vehicle energy consumption modeling, vehicle traction energy per unit distance ($\text{kWh/km}$) varies non-linearly with vehicle speed across road grades:
- **Class 1 (Highway)**: High free-flow speeds ($100\text{ km/h}$), polynomial: $\phi_1 = 0.247 - 0.004v + 2.992 \times 10^{-5}v^2$.
- **Class 2 (Urban Expressway)**: Moderate-to-high speeds ($75\text{ km/h}$), polynomial: $\phi_2 = 0.179 - 0.004v + 5.492 \times 10^{-5}v^2$.
- **Class 3 (Arterial Road)**: Signalized arterial traffic ($50\text{ km/h}$), polynomial: $\phi_3 = 0.210 - 0.001v + 1.534 \times 10^{-5}v^2$.
- **Class 4 (Residential / Secondary Road)**: Stop-and-go localized traffic ($35\text{ km/h}$), polynomial: $\phi_4 = 0.208 - 0.002v + 1.553 \times 10^{-5}v^2$.

## Literature Usage
- [[2026_Pan_Multi_Timescale_EV_Charging_Load_FCW_NB]] — Employs 4-tier road grade speed polynomials to compute trip-level EV traction energy consumption.
