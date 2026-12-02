---
type: feature
name: "Travel Chain Features"
category: "Behavioral & Mobility Features"
status: "active"
tags:
  - feature
  - travel-chain
  - mobility
  - dwell-time
  - departure-time
---

# Travel Chain Features

## Overview
Travel Chain Features represent the sequential spatiotemporal transitions of vehicles moving between activity locations (e.g. Home $\to$ Work $\to$ Shopping $\to$ Home). In EV charging demand forecasting, modeling the travel chain allows synthetic or empirical estimation of when, where, and with what battery depletion level vehicles arrive at charging facilities.

## Key Descriptors
- **First Trip Departure Time ($T_{Si}$)**: Governed by normal or truncated normal distributions capturing morning commute patterns.
- **Trip Travel Duration ($t_{qi}$)**: Log-normally distributed duration representing trip transit times under variable road congestion.
- **Parking Dwell Duration ($t_{pi}$)**: Normal distributions parameterized by functional zone (residential, commercial, industrial).
- **Cumulative Trip Mileage ($s$)**: Accumulation of distance driven across successive stages determining dynamic state of charge (SOC) degradation.

## Literature Usage
- [[2026_Pan_Multi_Timescale_EV_Charging_Load_FCW_NB]] — Couples travel chain Monte Carlo trip generation with feature-correlation-weighted Naive Bayes.
- [[2021_Probabilistic_Queuing_EV_Load]] — Formulates queuing arrival times from trip departure distributions.
