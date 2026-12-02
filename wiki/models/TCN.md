---
type: model
name: TCN
category: Deep Learning / Temporal Convolutional Network
tags:
  - model
  - deep-learning
  - cnn
---

# TCN

## Literature Usage
- [[2026_Li_Behavior_Guided_Online_Probabilistic_EV_Load]] — Evaluated as online convolutional baseline (1-h MSE 0.653, Pinball 0.173, PICP 0.751); behavior adaptation reduces 1-h MSE to 0.378.
- [[2018_Empirical_TCN_Sequence_Modeling]]: Causal dilated 1-D convolutions with residual blocks, normalization and dropout provide a simple TCN with a large receptive field.
- [[2019_Graph_WaveNet_Spatial_Temporal_Modeling]]: Canonical WaveNet-style **gated TCN** ($h = g(\Theta_1 \star X + b) \odot \sigma(\Theta_2 \star X + c)$) with exponentially growing dilation {1,2,1,2,...} stacked before graph convolution in each spatiotemporal layer; receptive field engineered to equal input length so all 12 horizons decode non-recursively (2.27 s total inference on METR-LA — fastest vs DCRNN/STGCN). UGnet ([[2023_DiffSTG_Probabilistic_ST_Graph_Diffusion]]) later embeds the same gated temporal convolution inside a diffusion denoiser.
- 2024 — [[2024_MQ_TCN_Transfer_Learning_EV]] : MQ-TCN extends TCN with multi-quantile pinball heads + inductive transfer learning; 96.88% PICP on data-scarce NREL sites vs XGBoost max 80.21%.
- 2024 — [[2024_EV_Load_Forecasting_DAM]] : TCN_sc reached nMAE 6.177%/nRMSE 8.319% on Palo Alto day-ahead forecasts — the only DL model to beat persistence anywhere, yet still behind XGBoost (5.387%) and MLP.
- 2024 — [[2024_Attention_Spatiotemporal_MultiGraph_EV_Load]] : TCN-only ablation degrades to MAE 61.145 kW / RMSE 90.681 kW vs full STMGCN 53.287/78.831 kW on Beijing fast-charging stations.
- 2025 — [[2025_ResMMoT_Informer_Time_Series]] : plain TCN was the weakest deep baseline on NASDAQ100 — 20-step MAE 8.0328 vs ResMMoT-Informer 4.7171 (~41% higher error).
- 2025 — [[2025_Mansour_Hybrid_XGBoost_BiLSTM_EV_Load]] : TCN proved unstable on outlier-retained Caltech data (train MAE 3246 kWh) and fell outside the top-ranked models.
