---
type: model
name: ChatEV
category: Large Language Models / Text-to-Text Translation
tags:
  - model
  - large-language-models
  - text-to-text
  - ev-charging
---

# 💬 ChatEV

## Overview
ChatEV (Fan et al., 2024) reformulates electric vehicle charging demand prediction as a text-to-text sequence translation task using a fine-tuned Sentence-T5 backbone, serializing numerical time series and context into textual prompt strings.

## Literature Usage
- [[2026_STAR_Spatio_Temporal_Agentic_Reasoning_EV]] — Evaluated as primary SOTA LLM baseline on ST-EVCDP dataset (15-min RMSE 0.0297, 60-min RMSE 0.0713, latency 45.6 ms/sample).
