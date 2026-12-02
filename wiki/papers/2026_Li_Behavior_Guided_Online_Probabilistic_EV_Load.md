---
type: paper
title: "A Behavior-Guided Online Probabilistic Forecasting Method for Electric vehicle Charging Loads"
authors: ["Chenghan Li", "Qingxiang Liu", "Yinliang Xu", "Yuxuan Liang"]
year: 2026
journal_conference: "arXiv preprint arXiv:2608.24441"
doi_url: "https://doi.org/10.48550/arXiv.2608.24441"
models_used: ["[[Behavior_Guided_Online_Forecaster]]", "[[LSTM]]", "[[TCN]]", "[[PatchTST]]", "[[FSNet]]", "[[OneNet]]"]
datasets_used: ["[[China_Multi_Prototype_EV_Dataset]]"]
features_used: ["[[Historical_Load]]", "[[Calendar_Features]]", "[[Dual_Timescale_Behavior_Descriptors]]", "[[Behavior_Drift_Intensity]]"]
metrics: ["[[MSE]]", "[[Pinball_Loss]]", "[[PICP]]", "[[PINAW]]", "[[Coverage_Deviation]]"]
forecasting_horizon: "[[Short_Term_Forecasting]]"
tags:
  - paper
  - ev-load-forecasting
  - online-learning
  - probabilistic-forecasting
  - concept-drift
  - language-model-prompts
---

# Summary: A Behavior-Guided Online Probabilistic Forecasting Method for Electric vehicle Charging Loads

## 🎯 Main Objective & Contribution
- Address the dual challenges of strong behavioral heterogeneity across charging stations and severe temporal concept drift under evolving operating conditions in online EV load forecasting.
- Propose a behavior-guided online probabilistic forecasting framework integrating a fixed long-term behavioral anchor (60 days) with a rolling short-term state (7 days, 168 hours) to explicitly capture behavioral shifts.
- Introduce a semantic prompt encoding mechanism utilizing a frozen language model (DistilGPT2) to map numerical behavioral shifts into semantic representations for drift-aware residual correction.
- Implement a delayed-feedback online adaptation mechanism to guarantee temporally consistent model updates when observations become available across different forecasting horizons (1 h and 4 h).

## 🧠 Methodology & Model Architecture
- **Model Type**: Behavior-Guided Online Probabilistic Forecaster (Dual-Timescale Behavior Representation + Frozen LLM Prompt Encoder + Monotonic Quantile Decoder)
- **Dual-Timescale Behavior Representation**: Extracts a 7-descriptor behavioral vector $\phi(W) = [\mu, \sigma, z, h_{pk}, r, \phi, v_{day}]^\top$ representing mean activity, load volatility, zero-load ratio, peak-hour index, ramping intensity, high-load fraction, and day-to-day variability. Long-term anchor $b_s^L = \phi(H_s^{D_L})$ is computed on the initial 60 days ($D_L = 60$) and kept fixed, while recent behavior $b_{s,t}^R = \phi(\{y_{s,\tau}\}_{\tau=t-D_R+1}^t)$ is tracked over a 7-day rolling window ($D_R = 168$ h).
- **Behavior-Semantic Prompt Encoding**: Transforms descriptor deviations $\Delta b_{s,t} = b_{s,t}^R - b_s^L$ into descriptive natural language prompts $\mathcal{P}_{s,t}$. A frozen language model $\mathcal{E}_{LM}(\cdot)$ (DistilGPT2, 82M params) encodes prompts into semantic embeddings $\tilde{z}_{s,t} = W \mathcal{E}_{LM}(\mathcal{P})$, which are projected via trainable matrix $W$.
- **Drift-Controlled Adaptive Residual Adapter**: Merges recent behavior, deviation, and semantic features $u_{s,t} = [b_{s,t}^R; \Delta b_{s,t}; \tilde{z}_{s,t}]$. A two-layer MLP adapter with GELU produces residual correction $r_{s,t} = W_{A,2} \text{GELU}(W_{A,1} u_{s,t})$. Drift magnitude $d_{s,t} = \|b_{s,t}^R - b_s^L\|_2$ is normalized into drift intensity $g_{s,t} \in (0, 1)$ via sigmoid, which dynamically gates the residual addition $h_{s,t} = h_{s,t}^{TS} + g_{s,t} r_{s,t}$ and scales the online learning rate $\eta_{s,t} = \eta_0 [\lambda_{\min} + (\lambda_{\max} - \lambda_{\min}) g_{s,t}]$ between $7.5 \times 10^{-5}$ and $6.0 \times 10^{-4}$.
- **Monotonic Non-Crossing Quantile Decoder**: Solves quantile crossing mathematically by predicting anchor median $a_{s,t}$ and positive offsets via softplus activations: $\hat{q}_{s,t+H}^{0.50} = a_{s,t}$, $\hat{q}_{s,t+H}^{0.05} = a_{s,t} - \text{softplus}(w_{s,t}^-)$, and $\hat{q}_{s,t+H}^{0.95} = a_{s,t} + \text{softplus}(w_{s,t}^+)$, guaranteeing strict quantile monotonicity $\hat{q}^{0.05} \le \hat{q}^{0.50} \le \hat{q}^{0.95}$ by construction.
- **Delayed-Feedback Online Adaptation**: Retains prediction records $\pi_{s,t}^{(H)} = (s, t, t+H, x_{s,t}, c_{s,t+H}, \hat{q}_{s,t+H})$ in a pending buffer. When clock time reaches $u = t+H$, matured samples $\mathcal{M}_u^{(H)}$ trigger backpropagation using the pinball loss evaluated against newly observed $y_{s,u}$ to update model parameters $\theta_{u}^+$.
- **Key Mathematical Formulations**:
  - **Eq. 1 — Historical Input Vector**:
    $$x_{s,t} = [y_{s,t-L+1}, \dots, y_{s,t}]^\top \tag{1}$$
  - **Eq. 2 — Online Conditional Distribution Formulation**:
    $$y_{s,t+H} \sim p(y \mid x_{s,t}, c_{s,t+H}, \mathcal{H}_{s,t}; \theta_t) \tag{2}$$
  - **Eq. 3 — Quantile Prediction Output**:
    $$\hat{q}_{s,t+H} = f_{\theta_t}(x_{s,t}, c_{s,t+H}) = [\hat{q}_{s,t+H}^\alpha]_{\alpha \in \mathcal{Q}} \tag{3}$$
  - **Eq. 4 — Delayed-Feedback Pending Sample Representation**:
    $$\pi_{s,t}^{(H)} = \left(s, t, t+H, x_{s,t}, c_{s,t+H}, \hat{q}_{s,t+H}\right) \tag{4}$$
  - **Eq. 5 — Pinball Loss & Delayed Sample Gradient**:
    $$\mathcal{L}_{PB}(\tilde{y}_{s,u}, \hat{q}_{s,u}) = \frac{1}{|\mathcal{Q}|} \sum_{\alpha \in \mathcal{Q}} \left[ \alpha (\tilde{y}_{s,u} - \hat{q}_{s,u}^\alpha)_+ + (1-\alpha)(\hat{q}_{s,u}^\alpha - \tilde{y}_{s,u})_+ \right], \quad g_{s,t \to u}^{(H)} = \nabla_\theta \mathcal{L}_{PB}\left(\tilde{y}_{s,u}, f_\theta(x_{s,t}, c_{s,u})\right) \Big|_{\theta = \theta_u} \tag{5}$$
  - **Eq. 6 — Delayed-Feedback Parameter Update**:
    $$\theta_u^+ = \theta_u - \sum_{s \in \mathcal{S}} \eta_{s,u} \sum_{\pi_{s,t}^{(H)} \in \mathcal{M}_u^{(H)}} g_{s,t \to u}^{(H)} \tag{6}$$
  - **Eq. 7 — Online Optimization Objective**:
    $$\min_{\{\theta_t\}_{t \ge 1}} \sum_{s \in \mathcal{S}} \sum_{t \in \mathcal{T}_s} \mathcal{L}_{s,t}^{(H)} \tag{7}$$
  - **Eq. 8 — 7-Descriptor Behavior Extraction Operator**:
    $$\phi(W) = [\mu, \sigma, z, h_{pk}, r, \phi, v_{day}]^\top \tag{8}$$
  - **Eq. 9 — Rolling Recent Behavior State**:
    $$b_{s,t}^R = \phi\left(\{y_{s,\tau}\}_{\tau=t-D_R+1}^t\right), \quad D_R = 168 \text{ h} \tag{9}$$
  - **Eq. 10 — Temporal Dynamics Encoder**:
    $$h_{s,t}^{TS} = \mathcal{F}\left([\tilde{x}_{s,t}; c_{s,t+H}]\right) \tag{10}$$
  - **Eq. 11 — Descriptor-Specific Semantic Prompt Construction**:
    $$\mathcal{P}_{s,t} = \left\{ \mathcal{P}_j\left(b_{s,j}^L, b_{s,t,j}^R, \Delta b_{s,t,j}\right) \right\}_{j=1}^J \tag{11}$$
  - **Eq. 12 — Frozen Language Model Semantic Embedding**:
    $$\tilde{z}_{s,t} = \left[ W \mathcal{E}_{LM}(\mathcal{P}) \right] \tag{12}$$
  - **Eq. 13a-e — Behavior-Guided Adaptation & Dynamic Learning Rate**:
    $$\begin{aligned} u_{s,t} &= [b_{s,t}^R; \Delta b_{s,t}; \tilde{z}_{s,t}] \\ r_{s,t} &= W_{A,2} \text{GELU}(W_{A,1} u_{s,t}) \\ d_{s,t} &= \|b_{s,t}^R - b_s^L\|_2 \\ g_{s,t} &= \text{sigmoid}\left( \frac{d_{s,t} - \mu_{d,t}}{\sigma_{d,t} + \epsilon} \right) \\ \eta_{s,t} &= \eta_0 [\lambda_{\min} + (\lambda_{\max} - \lambda_{\min}) g_{s,t}] \end{aligned} \tag{13}$$
  - **Eq. 14 — Behavior-Adapted Temporal Representation**:
    $$h_{s,t} = h_{s,t}^{TS} + g_{s,t} r_{s,t} \tag{14}$$
  - **Eq. 15a-d — Monotonic Non-Crossing Quantile Decoder**:
    $$\begin{aligned} [a_{s,t}, w_{s,t}^-, w_{s,t}^+] &= \mathcal{F}_Q(h_{s,t}) \\ \hat{q}_{s,t+H}^{0.50} &= a_{s,t} \\ \hat{q}_{s,t+H}^{0.05} &= a_{s,t} - \text{softplus}(w_{s,t}^-) \\ \hat{q}_{s,t+H}^{0.95} &= a_{s,t} + \text{softplus}(w_{s,t}^+) \end{aligned} \tag{15}$$
  - **Eq. 16 — Mean Squared Error**:
    $$\text{MSE} = \frac{1}{N} \sum_{i=1}^N (y_i - \hat{y}_i)^2 \tag{16}$$
  - **Eq. 17 — Average Pinball Loss**:
    $$\text{Pinball} = \frac{1}{N |\mathcal{Q}|} \sum_{i=1}^N \sum_{\tau \in \mathcal{Q}} \rho_\tau(y_i - \hat{q}_i^\tau), \quad \rho_\tau(e) = \max\{\tau e, (\tau - 1)e\} \tag{17}$$
  - **Eq. 18 — Prediction Interval Coverage Probability (PICP@90)**:
    $$\text{PICP@90} = \frac{1}{N} \sum_{i=1}^N \mathbb{I}\left\{ \hat{q}_i^{0.05} \le y_i \le \hat{q}_i^{0.95} \right\} \tag{18}$$
  - **Eq. 19 — Prediction Interval Normalized Average Width (PINAW@90)**:
    $$\text{PINAW@90} = \frac{1}{N R_y} \sum_{i=1}^N \left( \hat{q}_i^{0.95} - \hat{q}_i^{0.05} \right), \quad R_y = y_{\max} - y_{\min} \tag{19}$$
  - **Eq. 20 — Coverage Deviation (CD@90)**:
    $$\text{CD@90} = \left| \text{PICP@90} - 0.90 \right| \tag{20}$$
- **Training & Online Adaptation Parameters (Table IV p.9)**:
  | Stage | Hyperparameter / Setting | Value |
  |---|---|---|
  | **Offline Pretraining** | Initial Training Period $D_L$ | 60 days |
  | | Pretraining Epochs | 30 |
  | | Batch Size | 128 |
  | | Optimizer | AdamW |
  | | Initial Learning Rate | $3 \times 10^{-4}$ |
  | | Weight Decay | $1 \times 10^{-5}$ |
  | | Quantile Levels $\mathcal{Q}$ | $\{0.05, 0.50, 0.95\}$ |
  | | Training Objective | Pinball loss |
  | | Gradient Clipping Norm | 1.0 |
  | | Random Seed | 42 |
  | **Online Adaptation** | Recent Behavior Window $D_R$ | 7 days (168 h) |
  | | Online Batch Size | 1 |
  | | Online Updates per Label | 1 |
  | | Online Optimizer | AdamW |
  | | Base Online Learning Rate $\eta_0$ | $3 \times 10^{-4}$ |
  | | Online Weight Decay | $1 \times 10^{-5}$ |
  | | Learning Rate Factors $[\lambda_{\min}, \lambda_{\max}]$ | $[0.25, 2.0]$ |
  | | Effective Learning Rate Range | $[7.5 \times 10^{-5}, 6.0 \times 10^{-4}]$ |
  | | Drift-History Window | 168 samples |
  | | Drift Warm-up Period | 24 samples |
  | | Initial Drift Intensity $g_{s,0}$ | 0.5 |
  | | Label Feedback Delay $H$ | $H \in \{1, 4\}$ h |
  | | Frozen Semantic Encoder | DistilGPT2 (81.93M parameters) |

## 📊 Dataset & Input Features
- **China Multi-Prototype EV Charging Dataset**: China (10 heterogeneous stations: A1 to A10) ([Source Link](https://doi.org/10.1038/s41597-026-00000-0))
  - Real-world multi-prototype EV charging dataset introduced by Liu et al. (Scientific Data, 2026, Ref. [26]). Contains 10 highly heterogeneous charging stations across commercial, residential, highway, and fleet operational profiles. The first 60 days ($D_L=60$) serve as the initial offline training period, followed by continuous rolling sequential online evaluation over subsequent weeks. Resolution: 1-hour intervals.
- **Input Features**:
  - Historical charging load sequence $x_{s,t} = [y_{s,t-L+1}, \dots, y_{s,t}]^\top$ with lookback length $L=24$ hours
  - Target-time calendar covariates $c_{s,t+H}$ (hour-of-day, day-of-week, holiday indicators)
  - Dual-timescale behavior descriptors (7 load-derived features): Mean activity $\mu$, Volatility $\sigma$, Zero-load ratio $z$, Peak-hour index $h_{pk}$, Ramping intensity $r$, High-load fraction $\phi$, and Day-to-day variability $v_{day}$
  - Behavior-semantic textual prompts encoded via frozen DistilGPT2 language model $\tilde{z}_{s,t}$
  - Normalized concept drift magnitude $d_{s,t} = \|b_{s,t}^R - b_s^L\|_2$ and dynamic drift intensity $g_{s,t}$

## 📈 Performance & Results
- **Full Benchmark Comparison Across Horizons (Table I p.8)**:
  | Model | 1-h MSE ↓ | 1-h Pinball ↓ | 1-h PICP@90 | 1-h PINAW@90 ↓ | 1-h CD@90 ↓ | 4-h MSE ↓ | 4-h Pinball ↓ | 4-h PICP@90 | 4-h PINAW@90 ↓ | 4-h CD@90 ↓ |
  |---|---|---|---|---|---|---|---|---|---|---|
  | TCN | 0.653 | 0.173 | 0.751 | 0.329 | 0.149 | 0.984 | 0.239 | 0.703 | 0.430 | 0.197 |
  | PatchTST | 0.678 | 0.179 | 0.812 | 0.357 | 0.088 | 0.923 | 0.212 | 0.768 | 0.417 | 0.132 |
  | LSTM | 0.674 | 0.164 | 0.751 | 0.362 | 0.149 | 0.896 | 0.225 | 0.743 | 0.391 | 0.157 |
  | FSNet | 0.425 | 0.124 | 0.848 | 0.240 | 0.052 | 0.516 | 0.142 | 0.852 | 0.283 | 0.048 |
  | OneNet | 0.453 | 0.118 | 0.873 | 0.228 | 0.027 | 0.495 | 0.137 | 0.844 | 0.278 | 0.056 |
  | **Proposed** | **0.360** | **0.097** | **0.898** | **0.201** | **0.002** | **0.412** | **0.106** | **0.897** | **0.223** | **0.003** |

- **Computational Efficiency & Latency Benchmark (Table II p.8)**:
  | Model | Params (M) | Inference (ms/sample) | Update (ms/step) | P95 Latency (ms) | Memory (MB) |
  |---|---|---|---|---|---|
  | TCN | 0.06 | 0.61 | 3.48 | 4.58 | 18.2 |
  | PatchTST | 0.60 | 2.15 | 9.24 | 14.79 | 11.4 |
  | LSTM | 0.05 | 0.21 | 2.97 | 4.21 | 1.8 |
  | FSNet | 0.07 | 0.84 | 4.51 | 6.70 | 2.1 |
  | OneNet | 0.13 | 1.42 | 6.99 | 11.30 | 3.0 |
  | **Proposed** | **81.93** | **1.85** | **8.67** | **20.62** | **17.4** |

- **Scalability Across Temporal Backbones (Table III p.9)**:
  | Backbone Encoder | Adaptation Setting | 1-h MSE ↓ | 1-h Pinball ↓ | 1-h PICP@90 | 4-h MSE ↓ | 4-h Pinball ↓ | 4-h PICP@90 |
  |---|---|---|---|---|---|---|---|
  | LSTM | Without Adaptation | 0.674 | 0.164 | 0.751 | 0.896 | 0.225 | 0.743 |
  | LSTM | **With Behavior Guidance** | **0.360** | **0.097** | **0.898** | **0.412** | **0.106** | **0.897** |
  | TCN | Without Adaptation | 0.653 | 0.173 | 0.751 | 0.984 | 0.239 | 0.703 |
  | TCN | **With Behavior Guidance** | **0.378** | **0.103** | **0.891** | **0.446** | **0.116** | **0.886** |
  | PatchTST | Without Adaptation | 0.678 | 0.179 | 0.812 | 0.923 | 0.212 | 0.768 |
  | PatchTST | **With Behavior Guidance** | **0.365** | **0.104** | **0.895** | **0.429** | **0.127** | **0.892** |
  *(Note: The paper text p.9 explicitly notes that behavior-guided TCN and PatchTST entries are illustrative placeholders pending final experimental runs in future revisions).*

- **Station-Wise Ablation Analysis (Fig. 8 p.8)**:
  Relative Pinball loss improvement of full model over Time-Series-only baseline across the 10 individual charging stations:
  - Station A1: +5.2%
  - Station A2: +5.8%
  - Station A3: +9.6%
  - Station A4: +10.0%
  - Station A5: +3.6%
  - Station A6: +7.3%
  - Station A7: **+15.5%** (Maximum performance gain)
  - Station A8: +11.3%
  - Station A9: +5.0%
  - Station A10: +7.6%

- **Drift-Stratified Analysis (Fig. 10 p.9)**: Forecasting gains over temporal-only baselines scale directly with concept-drift intensity: from ~5% under low drift to over **20%** under high drift conditions, proving that behavioral guidance is maximally beneficial when operational distributions deviate sharply.

## 💡 Limitations & Identified Research Gaps
- **Memory Footprint of Language Model**: Although DistilGPT2 remains strictly frozen during training and adaptation, storing 81.93M parameters requires noticeably more static storage than lightweight pure-recurrent baselines (LSTM: 0.05M params), which may constrain ultra-low-power micro-RTUs.
- **Delayed-Feedback Horizon Penalty**: Because model parameter updates $\theta_u^+$ can only be evaluated once true labels arrive at $u = t+H$, longer forecasting horizons (e.g. Day-Ahead $H=24$) induce a 24-hour feedback lag, making real-time adaptation less responsive to sudden intraday anomalies.
- **Station-Isolated Modeling without Spatial Transfer**: The framework models each of the 10 charging stations independently without an underlying spatial-temporal graph adjacency matrix, failing to capture load migration between adjacent charging stations during localized traffic congestion.
- **Fixed Anchor Rigidity under Structural Station Changes**: The long-term anchor $b_s^L$ is fixed to the initial 60-day distribution. If a charging station undergoes physical infrastructure expansion (e.g. adding 10 high-power DC chargers), the fixed anchor will permanently misrepresent the baseline, necessitating manual re-anchoring.

## 📚 BibTeX & Citation Reference
```bibtex
@article{li2026behavior,
  title   = {A Behavior-Guided Online Probabilistic Forecasting Method for Electric vehicle Charging Loads},
  author  = {Li, Chenghan and Liu, Qingxiang and Xu, Yinliang and Liang, Yuxuan},
  journal = {arXiv preprint arXiv:2608.24441},
  year    = {2026},
  doi     = {10.48550/arXiv.2608.24441},
  url     = {https://arxiv.org/abs/2608.24441}
}
```

## 🔗 Key References & Citation Graph
- [[2021_Probabilistic_Queuing_EV_Load]] — Zhang et al. (2021): Queuing-model based probabilistic EV charging load forecasting cited for probabilistic uncertainty quantification foundations.
- [[2024_DiffPLF_Conditional_Diffusion_EV]] — Li et al. (2024): Conditional diffusion probabilistic load forecasting cited for predictive distribution modeling.
- [[2024_Feature_Enhanced_Probabilistic_EV_Load]] — Cao et al. (2024): Feature-enhanced deep learning for EV charging demand probabilistic forecasting cited for external feature correlations.
- [[2023_PatchTST_A_Time_Series_is_Worth_64_Words]] — Nie et al. (2023): Patch-based Transformer time-series baseline compared in online empirical evaluation and scalability analysis.
