---
type: paper
title: "STAR: Spatio-Temporal Agentic Reasoning for Interpretable Electric Vehicle Charging Demand Prediction"
authors: ["Nana Zhou", "Rui Wu", "Xueqiang Gao", "Li Wang", "Zhiquan Feng", "Bin Guo"]
year: 2026
journal_conference: "Electronics (MDPI), Vol. 15, Issue 17, Article 3833"
doi_url: "https://doi.org/10.3390/electronics15173833"
models_used: ["[[STAR]]", "[[Flan_T5]]", "[[ChatEV]]", "[[Time_LLM]]", "[[LLMTime]]", "[[STGCN]]", "[[Graph_WaveNet]]", "[[LSTM]]", "[[ARIMA]]"]
datasets_used: ["[[ST_EVCDP]]"]
features_used: ["[[Temporal_Patching]]", "[[Urban_Knowledge_Graph]]", "[[Chain_of_Thought_Reasoning]]", "[[Charging_Occupancy_Ratio]]", "[[Electricity_Price]]", "[[Historical_Load]]"]
metrics: ["[[RMSE]]", "[[MAE]]", "[[MAPE]]"]
forecasting_horizon: "[[Short_Term_Forecasting]]"
tags:
  - paper
  - ev-charging-demand
  - spatio-temporal
  - agentic-reasoning
  - large-language-models
  - graph-neural-networks
  - urban-computing
---

# Summary: STAR: Spatio-Temporal Agentic Reasoning for Interpretable Electric Vehicle Charging Demand Prediction

## 🎯 Main Objective & Contribution
- Re-architect urban EV charging demand prediction from a translation-based paradigm (text-to-text conversion) into a generative spatio-temporal agentic reasoning framework (STAR).
- Resolve the numerical precision loss of tokenized time series by introducing a **Temporal Patching Alignment** mechanism that projects continuous multi-variate segments into high-dimensional semantic tokens, avoiding string-token fragmentation.
- Capture non-Euclidean urban spatial dependencies through a **Graph-Conditioned Spatial Context Fusion (GCSAF)** module, actively querying an Urban Knowledge Graph (UKG) via cross-attention topological retrieval based on temporal query states.
- Emulate "System 2" deliberative cognition via an **Agentic Chain-of-Thought (CoT) Inference Engine**, forcing the LLM agent to articulate intermediate reasoning traces (trend identification, spatial causality, contextual synthesis) before generating numerical predictions.
- Deploy a two-stage training paradigm: Stage 1 multi-modal alignment pretraining (frozen LLM), followed by Stage 2 end-to-end LoRA fine-tuning optimizing a hybrid loss balancing discrete rationale generation with continuous regression.

## 🧠 Methodology & Model Architecture
- **Model Type**: Spatio-Temporal Agentic Reasoning Network (Temporal Patching + GAT Structural Vector Store + Cross-Attention Spatial Retrieval + Flan-T5 Reasoning Backbone + LoRA Adapter + Linear Prediction Head).
- **Urban Knowledge Graph (UKG)**: Represents $N = 247$ traffic zones as nodes $\mathcal{V}$ with road network topological connectivity. Edges $\mathcal{E}$ are thresholded by physical distance cutoff $D_{\max} = 10\text{ km}$. Edge weights $a_{ij}$ use a Gaussian kernel over road travel distance $d_{ij}$:
  $$a_{ij} = \begin{cases} \exp\left( -\left(\frac{d_{ij}}{\sigma}\right)^2 \right), & \text{if } d_{ij} \le D_{\max} \text{ and } i \ne j \\ 0, & \text{otherwise} \end{cases} \tag{1}$$
- **Generative Problem Formulation**: Replaces deterministic mappings with joint probability maximization of reasoning trace $R$ and multi-horizon demand $Y \in \mathbb{R}^{N \times H}$:
  $$\mathcal{L}_{STAR} = \sum_t \log P_\theta(Y_{t+1:t+H}, R_t \mid X_{t-L+1:t}, \mathcal{G}, C_t) \tag{2}$$
- **Temporal Patching Alignment**: Divides instance-normalized lookback series $x^{(i)} \in \mathbb{R}^L$ into patches $P^{(i)} \in \mathbb{R}^{M \times P}$ with patch length $P = 4$ and stride $S = 4$:
  $$M = \left\lfloor \frac{L - P}{S} \right\rfloor + 2 \tag{3}$$
  Linear projection layer maps continuous patches to LLM embedding dimension $d_{model} = 768$:
  $$e_k^{(i)} = p_k^{(i)} W_p + b_p \tag{4}$$
  Learnable positional encoding matrix $W_{pos}$ is injected to preserve sequence order:
  $$\tilde{e}_k^{(i)} = e_k^{(i)} + w_k^{pos} \tag{5}$$
- **Graph-Conditioned Spatial Context Fusion (GCSAF)**: A 2-layer Graph Attention Network (GAT, $K=2, \text{heads}=4, d_{graph}=256$) encodes UKG node features into structural embeddings $H_{graph}$:
  $$h_i^{(l+1)} = \sigma\left( W^{(l)} h_i^{(l)} + \sum_{j \in \mathcal{N}(i)} a_{ij} W^{(l)} h_j^{(l)} \right) \tag{6}$$
  Dynamic cross-attention retrieves spatial context using temporal patch representation as query:
  $$c_{spatial}^{(i)} = \text{softmax}\left( \frac{(H_{temp}^{(i)} W^Q)(H_{graph} W^K)^\top}{\sqrt{d_k}} \right) (H_{graph} W^V) \tag{7}$$
- **Multi-Modal Orchestration & CoT Reasoning**: Composite input vector $Z_{in}$ is constructed by concatenating system instruction, temporal tokens, spatial tokens, and external context:
  $$Z_{in} = \text{Concat}\left( I_{sys}, H_{temp}, S_{spatial}, E_{text} \right) \tag{8}$$
  Autoregressive generation of reasoning tokens $R = \{r_1, \dots, r_K\}$:
  $$P_\theta(R \mid Z_{in}) = \prod_{k=1}^K P_\theta(r_k \mid Z_{in}, r_{<k}) \tag{9}$$
  Linear prediction head projects final hidden state $h_{final}$ to forecast horizon $H$:
  $$\hat{Y} = \text{Linear}_\phi(h_{final}); \quad h_{final} = \text{LLM}_\theta(Z_{in}, R) \tag{10}$$
- **Two-Stage Optimization & Loss Formulation**:
  - **Stage 1 (Alignment Pretraining)**: Frozen LLM backbone, optimizing projection layers via MSE:
    $$\mathcal{L}_{align} = \frac{1}{N \times H} \sum_{i=1}^N \|\hat{Y}_i - Y_{gt,i}\|_2^2 \tag{11}$$
  - **Stage 2 (Agentic Fine-Tuning)**: LoRA applied to $W_q, W_v$ ($r=16, \alpha=32, p_{drop}=0.1$) optimizing hybrid multi-task loss:
    $$\mathcal{L}_{total} = \lambda \mathcal{L}_{reason} + (1 - \lambda) \mathcal{L}_{pred} \tag{12}$$
    where reasoning loss is teacher-distilled negative log-likelihood:
    $$\mathcal{L}_{reason} = -\frac{1}{K} \sum_{k=1}^K \log P_\theta(r_k \mid Z_{in}, r_{<k}) \tag{13}$$
    and prediction loss is normalized regression error:
    $$\mathcal{L}_{pred} = \frac{1}{H} \|\text{Linear}_\phi(h_{final}) - Y_{gt}\|_2^2 \tag{14}$$
- **Evaluation Metrics Formulas**:
  $$\text{RMSE} = \sqrt{\frac{1}{H \times N} \sum_{i=1}^H (Y_{t,i} - \hat{Y}_{t,i})^2} \tag{15}$$
  $$\text{MAE} = \frac{1}{H \times N} \sum_{i=1}^H |Y_{t,i} - \hat{Y}_{t,i}| \tag{16}$$
  $$\text{MAPE} = \frac{1}{H \times N} \sum_{i=1}^N \sum_{t=1}^H \left| \frac{Y_{t,i} - \hat{Y}_{t,i}}{Y_{t,i}} \right| \times 100\% \tag{17}$$

## 📊 Dataset & Input Features
- **ST-EVCDP Dataset (Shenzhen, China)**:
  - Source: Real-world public charging station network in Shenzhen, China (Li et al., 2024, Ref. [44]; benchmark protocol from ChatEV, Ref. [10]).
  - Scale: $N = 18,061$ public EV charging piles distributed across 247 traffic zones.
  - Duration: 30 continuous days (19 June to 18 July 2022) sampled at $\Delta t = 5\text{ min}$ (8,640 timestamps, $>2.13 \times 10^6$ spatio-temporal data points).
  - Partition: Chronological split of 70% training, 10% validation, and 20% testing to preserve strict temporal causality.
- **Input Modalities**:
  - Continuous Historical Series: Charging occupancy ratio, charging duration, charging volume ($L=12$ steps = 60 min lookback).
  - Dynamic Covariates: Time-of-day electricity tariffs and charging service fees.
  - Spatial Topological Graph: Urban road network distance matrix with $D_{\max} = 10\text{ km}$ threshold, static pile capacity, zone perimeter, area, and POI distribution vectors.
  - External Context: Textual weather descriptions (temperature, relative humidity, precipitation) and calendar indicators (workday/holiday).

## 📈 Performance & Results
- **Full Benchmark Comparison Across Horizons (Table 3 p.16)**:
  *(Note: RMSE and MAE values are reported in $\times 10^{-2}$. Best in bold, second-best underlined).*

  | Model Type | Model | 15 min (RMSE / MAE / MAPE) | 30 min (RMSE / MAE / MAPE) | 60 min (RMSE / MAE / MAPE) |
  |---|---|---|---|---|
  | **Traditional** | ARIMA | 4.57 / 2.49 / 33.15% | 6.48 / 3.71 / 44.82% | 9.06 / 5.60 / 58.74% |
  | | Lasso | 4.34 / 2.50 / 32.80% | 6.27 / 3.69 / 44.20% | 9.22 / 5.57 / 58.12% |
  | **Deep Learning** | FCNN | 4.52 / 2.45 / 32.45% | 6.41 / 3.60 / 43.65% | 8.89 / 5.32 / 52.40% |
  | | LSTM | 3.53 / 1.87 / 27.60% | 5.62 / 3.19 / 39.80% | 8.91 / 6.28 / 50.15% |
  | | GCN-LSTM | 3.29 / 1.95 / 26.85% | 5.69 / 3.30 / 39.50% | 8.66 / 5.21 / 49.30% |
  | | STGCN | 3.45 / 2.01 / 27.10% | 5.33 / 3.39 / 38.60% | 7.54 / 4.66 / 46.25% |
  | | HSTGCN | 3.34 / 2.00 / 26.50% | 5.27 / 3.30 / 37.95% | 7.44 / 4.55 / 45.10% |
  | | PIAST | 3.36 / 1.91 / 26.20% | 5.22 / 3.11 / 37.40% | 7.45 / 4.81 / 45.50% |
  | | GWNet (Graph WaveNet) | 3.38 / 1.95 / 26.40% | 5.25 / 3.28 / 37.60% | 7.42 / 4.51 / 44.90% |
  | **LLM-Based** | PromptCast | 4.08 / 2.56 / 30.25% | 6.24 / 3.84 / 42.10% | 8.14 / 5.23 / 51.30% |
  | | LLMTIME | 3.04 / 1.98 / 24.60% | 5.20 / 3.26 / 36.80% | 7.28 / 4.47 / 43.50% |
  | | Time-LLM | 3.12 / 1.92 / 24.80% | 5.15 / 3.15 / 36.10% | 7.05 / 4.22 / 31.60% |
  | | ChatEV | 2.97 / 1.85 / 23.50% | 5.06 / 3.09 / 35.20% | 7.13 / 4.34 / 34.28% |
  | **Ours** | **STAR** | **2.81** / **1.68** / **20.12%** | **4.15** / **2.45** / **23.40%** | **5.18** / **3.12** / **26.35%** |

- **Horizon Scaling & Precision Preservation**: At the 60-min horizon, STAR achieves an RMSE of $5.18 \times 10^{-2}$, representing a **27.3% improvement** over ChatEV ($7.13 \times 10^{-2}$) and **30.2% improvement** over Graph WaveNet ($7.42 \times 10^{-2}$). While text-tokenized models (ChatEV, PromptCast) suffer context exhaustion and numerical truncation at longer horizons, STAR's temporal patching maintains stable precision.
- **Ablation Study (Table 4 p.18, 60 min horizon)**:
  - Full STAR Framework: RMSE = **5.18**, MAE = **3.12**
  - w/o Temporal Patching (Tokenization baseline): RMSE = 6.42 (+23.9% error), MAE = 3.85 (+23.4%)
  - w/o GCSAF Module (No spatial graph retrieval): RMSE = 6.15 (+18.7% error), MAE = 3.68 (+17.9%)
  - w/o CoT Reasoning Engine (Direct numerical output): RMSE = 5.79 (+11.8% error), MAE = 3.46 (+10.9%)
- **Extreme Cold-Start Scenario (Table 6 p.20)**:
  Under zero target dynamic history (evaluating on completely unseen traffic zones without historical load data):
  - GCN-LSTM: RMSE = 11.45, MAE = 7.82
  - ChatEV: RMSE = 9.85, MAE = 6.42
  - STAR: RMSE = **7.12** (-27.7% vs ChatEV), MAE = **4.56** (-29.0% vs ChatEV), demonstrating zero-shot topological transfer.
- **Computational Resource & Latency Analysis (Table 7 p.22)**:
  - Hardware: Dual NVIDIA GeForce RTX 3090Ti GPUs.
  - Inference Latency: **12.4 ms/sample** (vs ChatEV 45.6 ms/sample — STAR is 3.68x faster due to patch compression from $L$ to $M$).
  - Training Time: 2.1 h for Stage 1 alignment, 4.8 h for Stage 2 LoRA fine-tuning.
  - VRAM Footprint: 6.8 GB during inference.

## 💡 Limitations & Identified Research Gaps
- **Teacher Distillation Dependency**: Ground-truth reasoning traces $\mathcal{R}_{gt}$ require distillation from proprietary closed-source models (GPT-4), which incurs API costs and limits fully self-contained on-premises offline training.
- **Static Graph Topology**: The UKG distance threshold $D_{\max} = 10\text{ km}$ and road-network distance matrix remain static, failing to reflect dynamic traffic congestion, road closures, or temporary charging station outages.
- **Deterministic Point Forecast Head**: While STAR generates rich qualitative reasoning traces explaining demand variance, its numerical output head produces deterministic point forecasts rather than full probabilistic distributions or quantile intervals ($P_{10}, P_{50}, P_{90}$).
- **Single-City Validation**: Validation is conducted exclusively on the Shenzhen ST-EVCDP dataset; cross-city transferability across differing national charging standards (e.g. US CCS/NACS or European Mennekes) remains unverified.

## 📚 BibTeX & Citation Reference
```bibtex
@article{zhou2026star,
  title   = {STAR: Spatio-Temporal Agentic Reasoning for Interpretable Electric Vehicle Charging Demand Prediction},
  author  = {Zhou, Nana and Wu, Rui and Gao, Xueqiang and Wang, Li and Feng, Zhiquan and Guo, Bin},
  journal = {Electronics},
  volume  = {15},
  number  = {17},
  pages   = {3833},
  year    = {2026},
  doi     = {10.3390/electronics15173833},
  url     = {https://doi.org/10.3390/electronics15173833}
}
```

## 🔗 Key References & Citation Graph
- [[2019_Graph_WaveNet_Spatial_Temporal_Modeling]] — Wu et al. (2019): Graph WaveNet benchmarked as primary spatio-temporal GNN baseline.
- [[2022_RevIN_Reversible_Instance_Normalization]] — Kim et al. (2022): Reversible instance normalization cited for mitigating non-stationary distribution shift in time series.
- [[2023_PatchTST_A_Time_Series_is_Worth_64_Words]] — Nie et al. (2023): Sub-series patch extraction principle adapted for multi-modal time-series-to-LLM token projection.
