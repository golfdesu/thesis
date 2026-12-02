---
title: Multi-Timescale Forecasting
concept: Multi-Timescale Forecasting
category: forecasting-horizon
time_range: "Intra-hour to Multi-Month Seasonal"
last_updated: 2026-09-15
tags: [horizon, multi-timescale, hierarchical, seasonal]
---

# ⏱️ Multi-Timescale Forecasting

## Definition
Multi-Timescale Forecasting simultaneously addresses multiple temporal granularities within a unified operational framework, bridging ultra-short-term dynamic dispatch (minutes to 1 hour), day-ahead scheduling (24 hours), and seasonal planning (months to quarters).

## Applications in EV Charging Infrastructure
1. **Intra-Hour / Hourly Level**: Real-time load state classification (e.g. Low, Medium, High) for fast reserve dispatch and transformer thermal monitoring.
2. **Day-Ahead Level**: Aggregate 24-hour load curve generation for day-ahead electricity market bidding and peak shaving.
3. **Multi-Seasonal Level**: Captures ambient temperature swings between summer AC cooling loads and winter cabin heating surges for substation transformer sizing and maintenance planning.

## Literature Usage
- [[2026_Pan_Multi_Timescale_EV_Charging_Load_FCW_NB]] — Evaluates hourly discrete load regimes, continuous daily aggregate curves, and summer/autumn/winter seasonal shifts.
- [[2026_Li_Behavior_Guided_Online_Probabilistic_EV_Load]] — Implements dual-timescale behavior representation linking 60-day anchors with 7-day rolling states.
