---
type: model
name: Model00_Inverted_Custom_Transformer
category: Deep Learning / Inverted Variate Transformer with Orthogonal Regularization
tags:
  - model
  - deep-learning
  - transformer
  - proposed-architecture
  - ev-load-forecasting
  - orthogonal-regularization
---

# ⚡ Model 00: Inverted Variate-Centric Custom Transformer

## Overview
**Model 00 (Proposed Custom Transformer)** is the flagship canonical architecture designed for multi-horizon aggregated Electric Vehicle (EV) charging load forecasting ($L=96, H=48$ at 30-minute intervals). It resolves the catastrophic failure mode of traditional temporal Seq2Seq Transformers (which suffer from zero-placeholder decoder query collapse) by reformulating the forecasting task along inverted variate tokens, disentangling endogenous demand from exogenous weather physics, and enforcing multi-level orthogonal geometry across attention projection manifolds.

```text
Input: [B, L=96, N_vars]
   |
   |-- Invert Sequence Dimensions --> [B, N_vars, L=96]
   |
   |-- Dual-Stream Input Projections:
   |      * Endogenous Features (Load, Lags, Calendar) --> endo_proj --> [B, N_endo, d_model]
   |      * Exogenous Features (Temperature, Solar, Wind) --> exo_proj  --> [B, N_exo, d_model]
   |      * Concat Variates --> [B, N_vars, d_model]
   |
   |-- Transformer Encoder (RMSNorm + FastSDPA + SwiGLU FFN):
   |      * Cross-Variate Multi-Head Self-Attention
   |      * Regularization:
   |          1. Intra-Matrix Isometry (Q, K, V, Out projections)
   |          2. Inter-Head Subspace Diversity (Off-diagonal Gram penalty)
   |          3. EEO Cross-Subspace Orthogonality (endo_proj vs exo_proj)
   |
   |-- Dual-Context Readout Projection Head:
   |      * h_target = VariateToken(kWhDelivered) [B, d_model]
   |      * h_global = GlobalMean(Variates)       [B, d_model]
   |      * h_readout = [h_target || h_global]    [B, 2 * d_model]
   |      * 2-Layer MLP (GELU + LayerNorm + Dropout)
   |
   v
Output: Forecast [B, H=48] (Direct Multi-Step EV Charging Load)
```

## Mathematical Formulation

### 1. Inverted Variate Tokenization
Rather than projecting time steps $t \in \{1, \dots, L\}$ across channels, the lookback series for each variate $i \in \{1, \dots, N\}$ is treated as a continuous temporal token:
$$h_i^0 = W_{\text{proj}} X_{i, 1:L} \in \mathbb{R}^{d_{\text{model}}}$$

### 2. Endogenous-Exogenous Subspace Disentanglement (EEO)
To prevent meteorological noise from destabilizing internal load dynamics, the input features are projected through dual dedicated linear operators:
$$h_{\text{endo}} = W_{\text{endo}} X_{\text{endo}} \in \mathbb{R}^{N_{\text{endo}} \times d_{\text{model}}}$$
$$h_{\text{exo}} = W_{\text{exo}} X_{\text{exo}} \in \mathbb{R}^{N_{\text{exo}} \times d_{\text{model}}}$$
$$H^0 = [h_{\text{endo}} \,\|\, h_{\text{exo}}] \in \mathbb{R}^{N_{\text{vars}} \times d_{\text{model}}}$$

### 3. Vectorized Batched Orthogonal Regularization
The training loss combines forecasting error with three distinct geometric penalty terms:
$$\mathcal{L}_{\text{total}} = \mathcal{L}_{\text{Huber}}(Y, \hat{Y}) + \lambda_{\text{isometry}} \mathcal{L}_{\text{isometry}} + \lambda_{\text{inter}} \mathcal{L}_{\text{inter\_head}} + \lambda_{\text{eeo}} \mathcal{L}_{\text{eeo}}$$

1. **Intra-Matrix Isometry:** Enforces approximate isometry on un-fused attention weights ($W_q, W_k, W_v, W_o$) to prevent gradient explosion/vanishing:
   $$\mathcal{L}_{\text{isometry}} = \sum_{W} \|W^\top W - I\|_F^2$$
2. **Inter-Head Diversity:** Reshapes projection matrices into per-head slices and penalizes the off-diagonal entries of their normalized Gram matrix, preventing redundant attention subspaces:
   $$\mathcal{L}_{\text{inter\_head}} = \|\text{normalize}(W_{\text{heads}}) \text{normalize}(W_{\text{heads}})^\top - I\|_F^2$$
3. **EEO Cross-Subspace Orthogonality:** Penalizes cosine similarity between endogenous and exogenous projection weights:
   $$\mathcal{L}_{\text{eeo}} = \frac{|\langle W_{\text{endo}}, W_{\text{exo}} \rangle|}{\|W_{\text{endo}}\|_F \|W_{\text{exo}}\|_F}$$

### 4. Dual-Context Target Readout Projection Head
The target prediction combines local target variate identity with the global cross-variate context:
$$h_{\text{readout}} = [h_{\text{target}}^L \,\|\, \frac{1}{N}\sum_{i=1}^N h_i^L] \in \mathbb{R}^{2 d_{\text{model}}}$$
$$\hat{Y} = \text{MLP}(h_{\text{readout}}) \in \mathbb{R}^H$$

## Empirical Benchmark Performance (10-Seed Evaluation across 4 Datasets)

| Dataset | Metric | Model 00 (Proposed) | Nearest Baseline | Baseline Model | Rank |
|---|---|:---:|:---:|---|:---:|
| **Caltech (w/ Weather)** | Test MAE | **4.9421 ± 0.1053** | 5.0004 ± 0.1176 | Crossformer | **#1 / 32** 🏆 |
| **Caltech (No Weather)** | Test MAE | 5.1806 ± 0.0671 | 4.9814 ± 0.0447 | ModernTCN | #6 / 32 |
| **JPN (w/ Weather)** | Test MAE | **9.6589 ± 0.3597** | 10.1139 ± 0.0083 | LightGBM | **#1 / 32** 🏆 |
| **JPN (No Weather)** | Test MAE | **9.3842 ± 0.3378** | 9.9867 ± 0.2415 | Transformer Decoder | **#1 / 32** 🏆 |
| **Cross-Dataset Average** | **Avg Rank** | **2.25** | 3.75 | iTransformer | **Global #1** 🏆 |

## Key Novelties vs Global Literature
1. **First Inverted Variate Transformer for EV Load:** Solves the decoder query collapse of Seq2Seq models by capturing cross-variate semantic relationships rather than temporal point sequences.
2. **First EEO Subspace Disentanglement:** Isolates exogenous weather physics from internal load dynamics via dedicated projections and cross-subspace orthogonal penalty.
3. **First Multi-Objective Orthogonal Regularization in Time Series:** Concurrently enforces intra-matrix isometry, inter-head subspace diversity, and cross-feature orthogonality.
