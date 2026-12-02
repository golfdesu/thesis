---
type: feature
name: Urban Knowledge Graph
tags:
  - feature
  - graph
  - urban-computing
---

# 🗺️ Urban Knowledge Graph

## Overview
An Urban Knowledge Graph (UKG) models city traffic zones as graph nodes $\mathcal{V}$ with road-network distance and topological connectivity edges $\mathcal{E}$, thresholded by distance cutoffs ($D_{\max} = 10	ext{ km}$) with Gaussian kernel weights $a_{ij} = \exp(-(d_{ij}/\sigma)^2)$.

## Literature Usage
- [[2026_STAR_Spatio_Temporal_Agentic_Reasoning_EV]] — Encoded with 2-layer GAT and queried via cross-attention topological retrieval across 247 Shenzhen traffic zones.
