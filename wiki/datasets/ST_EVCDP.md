---
type: dataset
name: ST-EVCDP (Shenzhen Spatio-Temporal EV Charging Demand Prediction)
location: Shenzhen, China
data_type: Real-world public EV charging pile occupancy, duration, volume, and tariff profiles
url: "https://doi.org/10.3390/electronics15173833"
tags:
  - dataset
  - ev-charging
  - spatio-temporal
  - benchmark
resolution: 5-minute intervals
access: open-benchmark
---

# 📁 ST-EVCDP (Shenzhen Spatio-Temporal EV Charging Demand Prediction)

## Overview
ST-EVCDP is a large-scale urban EV charging benchmark dataset collected in Shenzhen, China (Li et al., 2024, Ref. [44]; protocol by Fan et al., ChatEV).

## Key Characteristics
- **Scale**: $N = 18,061$ public EV charging piles distributed across 247 urban traffic zones.
- **Duration**: 30 continuous days (19 June to 18 July 2022) at $\Delta t = 5	ext{ min}$ (8,640 consecutive timestamps, $>2.13 	imes 10^6$ spatio-temporal points).
- **Partitioning**: Chronological split of 70% train, 10% validation, and 20% test to prevent temporal data leakage.
- **Features**: Charging occupancy ratio, charging duration, charging volume, dynamic electricity prices, service fees, road network topology, and POI vectors.

## Papers Using This Dataset
- [[2026_STAR_Spatio_Temporal_Agentic_Reasoning_EV]] — Evaluated across 15-min, 30-min, and 60-min horizons under standard and extreme cold-start zero-shot conditions.
