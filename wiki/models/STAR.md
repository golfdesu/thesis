---
type: model
name: STAR (Spatio-Temporal Agentic Reasoning)
category: Large Language Models / Spatio-Temporal Graph Reasoning
tags:
  - model
  - large-language-models
  - agentic-reasoning
  - spatio-temporal
  - graph-neural-networks
  - urban-computing
---

# 🌟 STAR (Spatio-Temporal Agentic Reasoning)

## Overview
**STAR** (Zhou et al., Electronics 2026, [[2026_STAR_Spatio_Temporal_Agentic_Reasoning_EV]]) reframes urban EV charging demand forecasting from a translation-based paradigm into a generative spatio-temporal agentic reasoning process.

Key components:
1. **Temporal Patching Alignment**: Maps continuous time-series patches ($P=4, S=4$) into dense semantic vectors ($d_{model}=768$), eliminating text token fragmentation and numerical precision loss.
2. **Graph-Conditioned Spatial Context Fusion (GCSAF)**: Aggregates an Urban Knowledge Graph (UKG) with 2-layer GAT and uses temporal query cross-attention to dynamically retrieve topological dependencies.
3. **Agentic CoT Inference Engine**: Emulates System 2 deliberative cognition, prompting a LoRA-fine-tuned [[Flan_T5]] backbone to articulate structured reasoning traces before emitting numerical predictions via a linear head.

## Literature Usage
- [[2026_STAR_Spatio_Temporal_Agentic_Reasoning_EV]] — Proposed paper: Achieves 60-min RMSE of 0.0518 (-27.3% vs ChatEV, -30.2% vs Graph WaveNet) and 12.4 ms/sample latency across 18,061 charging piles in Shenzhen.
