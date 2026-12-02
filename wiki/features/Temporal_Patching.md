---
type: feature
name: Temporal Patching
tags:
  - feature
  - time-series
  - patching
---

# 🧩 Temporal Patching

## Overview
Temporal patching groups adjacent continuous time steps into sub-series segments ($P$ patch length, $S$ stride) and maps them into dense high-dimensional semantic vectors via linear projection. It preserves numerical continuity, avoids text tokenization precision loss, and reduces sequence length from $L$ to $M = \lfloor (L-P)/S floor + 2$.

## Literature Usage
- [[2026_STAR_Spatio_Temporal_Agentic_Reasoning_EV]] — Used as core numerical alignment mechanism ($P=4, S=4, M=3, d_{model}=768$).
