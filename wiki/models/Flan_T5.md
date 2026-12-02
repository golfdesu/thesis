---
type: model
name: Flan-T5
category: Large Language Models / Sequence-to-Sequence Backbone
tags:
  - model
  - large-language-models
  - foundation-model
  - sequence-to-sequence
---

# 🦜 Flan-T5

## Overview
Flan-T5 (Chung et al., 2022) is an instruction-tuned encoder-decoder transformer backbone widely used as a reasoning engine for zero-shot and parameter-efficient adapted multi-modal tasks.

## Literature Usage
- [[2026_STAR_Spatio_Temporal_Agentic_Reasoning_EV]] — Used as underlying reasoning backbone (Flan-T5-Base, $d_{model}=768$) fine-tuned via LoRA for multi-modal spatio-temporal charging demand prediction.
