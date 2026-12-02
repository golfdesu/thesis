---
type: feature
name: Dual-Timescale Behavior Descriptors
tags:
  - feature
  - behavior
  - ev-charging
---

# 📊 Dual-Timescale Behavior Descriptors

## Overview
Introduced in [[2026_Li_Behavior_Guided_Online_Probabilistic_EV_Load]], this feature representation extracts 7 statistical descriptors from charging load windows:
1. Mean charging activity $\mu$
2. Load volatility $\sigma$
3. Zero-load ratio $z$
4. Peak-hour index $h_{pk}$
5. Ramping intensity $r$
6. High-load fraction $\phi$
7. Day-to-day variability $v_{day}$

Contrasts a fixed 60-day anchor $b_s^L$ against a 7-day rolling state $b_{s,t}^R$ to quantify behavior drift $\Delta b_{s,t}$.

## Literature Usage
- [[2026_Li_Behavior_Guided_Online_Probabilistic_EV_Load]] — Used to construct semantic prompts for frozen DistilGPT2 embedding.
