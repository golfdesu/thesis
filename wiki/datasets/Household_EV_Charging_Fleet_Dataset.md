---
type: dataset
name: Household EV Charging Fleet Dataset
location: Deyang and Chengdu, Sichuan Province, China
data_type: Real-world residential EV charging sessions, CAN bus telemetry, GPS trajectories, and meteorological data
url: "https://doi.org/10.17559/tv-20251031003103"
tags:
  - dataset
  - ev-fleet
  - household-charging
  - travel-chain
  - multi-timescale
resolution: 1-hour intervals (aggregated load), continuous CAN bus telemetry
access: research-verified
---

# 📁 Household EV Charging Fleet Dataset

## Overview
The Household EV Charging Fleet Dataset captures real-world operational and charging dynamics from 120 residential battery electric vehicles (BEVs) monitored across 9 months (270 consecutive days spanning summer, autumn, and winter) in the Deyang and Chengdu metropolitan areas of Sichuan, China.

## Key Characteristics
- **Scale**: 120 household private pure EVs equipped with Level-2 AC slow charging stations ($7.0\text{ kW}$, efficiency $\eta_{ch} = 0.92$).
- **Volume**: 32,180 verified charging sessions and 6,480 hourly aggregated load samples.
- **Partitioning**: 70% training set (189 days, 4,536 hourly intervals) and 30% testing set (81 days, 1,944 hourly intervals).
- **Telemetry & Multimodal Inputs**:
  - OBD-II CAN bus telemetry: battery state-of-charge (SOC), pack terminal voltage, current, and cell internal temperatures.
  - Onboard GPS navigation trajectories: trip start/end timestamps, instantaneous speeds, trip distances, and parking dwell durations across residential ($H$), workplace ($W$), and commercial ($O$) zones.
  - Meteorological data: hourly dry-bulb ambient temperature, relative humidity, and solar irradiance.
  - Road network classification: 4-tier road categories (Highway, Urban Expressway, Arterial Road, Residential Road) with speed-dependent unit traction consumption polynomials.

## Papers Using This Dataset
- [[2026_Pan_Multi_Timescale_EV_Charging_Load_FCW_NB]] — Evaluated across short-term hourly load classification (Low $\le 3\text{ kW}$, Medium $3\text{--}20\text{ kW}$, High $> 20\text{ kW}$), continuous load curve regression, and multi-seasonal variations.
