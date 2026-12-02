---
type: paper
title: "Multi-Timescale Electric Vehicle Charging Load Forecasting Using a Feature-Correlation-Weighted Naive Bayes Model"
authors: ["Yanming Pan", "Zhongsheng Tang", "Guanju Yue"]
year: 2026
journal_conference: "Technical Gazette (Tehnički vjesnik), Vol. 33, No. 5, pp. 2098-2111"
doi_url: "https://doi.org/10.17559/tv-20251031003103"
models_used: ["[[Feature_Correlation_Weighted_Naive_Bayes]]", "[[Tree_Augmented_Naive_Bayes]]", "[[Naive_Bayes]]", "[[Random_Forest]]", "[[Gradient_Boosting_Machine]]"]
datasets_used: ["[[Household_EV_Charging_Fleet_Dataset]]"]
features_used: ["[[Travel_Chain_Features]]", "[[Daily_Mileage]]", "[[Temperature]]", "[[Traffic_Speed]]", "[[State_of_Charge]]", "[[Road_Grade]]"]
metrics: ["[[RMSE]]", "[[MAE]]", "[[MAPE]]", "[[Accuracy]]", "[[F1_Score]]"]
forecasting_horizon: ["[[Short_Term_Forecasting]]", "[[Day_Ahead_Forecasting]]", "[[Multi_Timescale_Forecasting]]"]
tags:
  - paper
  - ev-load-forecasting
  - multi-timescale
  - naive-bayes
  - feature-correlation
  - travel-chain
  - probabilistic-modeling
---

# Summary: Multi-Timescale Electric Vehicle Charging Load Forecasting Using a Feature-Correlation-Weighted Naive Bayes Model

## 🎯 Main Objective & Contribution
- Resolve the failure of traditional Naive Bayes (NB) models in electric vehicle (EV) charging load forecasting caused by the unrealistic class-conditional independence assumption among coupled spatiotemporal driving and environmental features.
- Formulate a novel **Feature-Correlation-Weighted Naive Bayes (FCW-NB)** model that calculates pairwise feature correlation ratios $\tau(x_i, x_j)$ and aggregates them via geometric mean scaling $\omega_X$ into posterior probability computations, achieving structural dependency modeling without the topological complexity and computational burden of Tree-Augmented Naive Bayes (TAN) or Averaged One-Dependence Estimators (AODE).
- Construct a high-fidelity multi-timescale EV travel chain and energy consumption framework incorporating trip start times, travel durations, dwell durations, ambient temperature-dependent HVAC consumption, and a 4-tier road grade speed-energy polynomial model.
- Enable high-efficiency multi-timescale load forecasting encompassing short-term dynamic load classification (hourly states: Low $\le 3\text{ kW}$, Medium $3\text{--}20\text{ kW}$, High $> 20\text{ kW}$), daily aggregate load curves, and multi-seasonal variations (summer, autumn, winter) with ultra-fast training (1.05 s) and real-time inference (0.11 ms/sample).

## 🧠 Methodology & Model Architecture
- **Model Type**: Feature-Correlation-Weighted Naive Bayes (FCW-NB) classifier and continuous load estimator coupled with Monte Carlo travel chain trip generation.
- **EV Travel Chain Spatiotemporal Dynamics**:
  - Chains consecutive trips across residential ($H$), workplace ($W$), and commercial/other ($O$) activity zones: $H \to W \to O \to H$.
  - First trip departure time $T_{Si}$ follows a normal distribution $\mathcal{N}(\theta, \lambda^2)$ bounded on $[a, b] = [06:00, 10:00]$.
  - Travel duration $t_{qi}$ between trip stages follows a log-normal distribution $\text{Lognormal}(\lambda_j, \sigma_j^2)$.
  - Parking dwell duration $t_{pi}$ follows a normal distribution $\mathcal{N}(t_o, \sigma^2)$ parameterized by target zone characteristics.
- **Environmental & Vehicle Energy Consumption Mechanics**:
  - HVAC power consumption $P_{AC}$ is modeled via piecewise threshold activation based on ambient temperature $\phi$: cooling activates above $\phi_{\max} = 28^\circ\text{C}$ ($W_L = 3.5\text{ kW}$) and heating activates below $\phi_{\min} = 5^\circ\text{C}$ ($W_R = 4.0\text{ kW}$), modulated by normal activation probability $g_t(\phi)$.
  - Vehicle traction unit energy consumption ($\text{kWh/km}$) is parameterized via 4-tier road grade speed polynomials $\phi_r(v)$ covering Highway (Class 1), Urban Expressway (Class 2), Arterial Road (Class 3), and Residential/Secondary Road (Class 4).
- **Feature Correlation Weighting Formulation**:
  - Quantifies pairwise feature co-occurrence frequency $\psi(x_i, x_j)$ relative to independent marginal expectations $\frac{\psi(x_i)\psi(x_j)}{M}$.
  - Maps deviation ratio $\tau(x_i, x_j)$ to monotonic coupling weights: $\omega(x_i, x_j) = 1 + \ln \tau(x_i, x_j)$ for positive correlation ($\tau \ge 1$), and $\omega(x_i, x_j) = \frac{1}{1 - \ln \tau(x_i, x_j)}$ for negative correlation ($\tau < 1$).
  - Aggregates all $\binom{n}{2}$ pairwise weights into an overall feature vector coupling factor $\omega_X$ using geometric mean scaling with exponent $\beta = \frac{1}{\binom{n}{2}}$.
  - Integrates Laplace smoothing ($\alpha = 1.0$) on prior $\rho(y_i)$ and conditional $\rho(x_k \mid y_i)$ probabilities to prevent zero-probability traps for sparse or unobserved feature combinations.
- **Key Mathematical Formulations**:
  - **Eq. 1 — Trip Arrival Time**:
    $$T_i = T_{U, i-1} + t_{qi} \tag{1}$$
  - **Eq. 2 — Trip Departure Time**:
    $$T_{Ui} = T_i + t_{pi} \tag{2}$$
  - **Eq. 3 — Travel Chain Cumulative Mileage**:
    $$s = S_0 + (S_i - S_{i-1}) \tag{3}$$
  - **Eq. 4 — First Trip Departure Time Distribution**:
    $$f_0(T_{Si}) = \frac{1}{\sqrt{2\pi}\lambda} \exp\left(-\frac{(T_{Si} - \theta)^2}{2\lambda^2}\right) \tag{4}$$
  - **Eq. 5 — First Trip Departure Standard Deviation**:
    $$\epsilon = \left[\int_a^b (x - \eta)^2 f_0(x) \, dx\right]^{1/2} \tag{5}$$
  - **Eq. 6 — First Trip Departure Distribution Mean**:
    $$\eta = \int_a^b x f_0(x) \, dx \tag{6}$$
  - **Eq. 7 — Trip Travel Time Log-Normal Distribution**:
    $$f_j(t_{qi}) = \frac{1}{\sqrt{2\pi}\sigma_j t_{qi}} \exp\left(-\frac{(\ln t_{qi} - \lambda_j)^2}{2\sigma_j^2}\right) \tag{7}$$
  - **Eq. 8 — Parking Dwell Duration Normal Distribution**:
    $$f(\varpi) = \frac{1}{\sqrt{2\pi}\sigma} \exp\left(-\frac{(t_{pi} - t_o)^2}{2\sigma^2}\right) \tag{8}$$
  - **Eq. 9 — Single Trip Travel Distance**:
    $$S_i = v \cdot t_{qi} \tag{9}$$
  - **Eq. 10 — Air Conditioning Activation Probability**:
    $$g_t(\phi) = \frac{1}{\sqrt{2\pi}\gamma_\phi} \exp\left(-\frac{(\phi - \kappa_\phi)^2}{2\gamma_\phi^2}\right) \tag{10}$$
  - **Eq. 11 — Temperature-Dependent Air Conditioning Power Consumption**:
    $$P_{AC} = \begin{cases} W_L \left(\frac{S}{v}\right) g_t(\phi), & \phi > \phi_{\max} \\ 0, & \phi_{\min} \le \phi \le \phi_{\max} \\ W_R \left(\frac{S}{v}\right) g_t(\phi), & \phi < \phi_{\min} \end{cases} \tag{11}$$
  - **Eq. 12 — Speed-Dependent Unit Energy Consumption by Road Grade**:
    $$\begin{cases} \phi_1 = 0.247 - 0.004v + 2.992 \times 10^{-5}v^2, & \text{Highway (Class 1)} \\ \phi_2 = 0.179 - 0.004v + 5.492 \times 10^{-5}v^2, & \text{Urban Expressway (Class 2)} \\ \phi_3 = 0.210 - 0.001v + 1.534 \times 10^{-5}v^2, & \text{Arterial Road (Class 3)} \\ \phi_4 = 0.208 - 0.002v + 1.553 \times 10^{-5}v^2, & \text{Residential/Secondary Road (Class 4)} \end{cases} \tag{12}$$
  - **Eq. 13 — Bayes' Theorem**:
    $$\rho(B \mid A) = \frac{\rho(B) \rho(A \mid B)}{\rho(A)} \tag{13}$$
  - **Eq. 14 — Empirical Prior Class Probability**:
    $$\rho(y_i) = \frac{M_{y_i}}{M} \tag{14}$$
  - **Eq. 15 — Empirical Class-Conditional Probability**:
    $$\rho(X \mid y_i) = \frac{M_{X, y_i}}{M_{y_i}} \tag{15}$$
  - **Eq. 16 — Standard Naive Bayes Posterior Formulation**:
    $$\rho(y_i \mid X) = \rho(y_i) \prod_{k=1}^n \rho(x_k \mid y_i) \tag{16}$$
  - **Eq. 17 — Laplace-Smoothed Prior Class Probability**:
    $$\rho(y_i) = \frac{M_{y_i} + 1}{M + N} \tag{17}$$
  - **Eq. 18 — Laplace-Smoothed Conditional Feature Probability**:
    $$\rho(x_k \mid y_i) = \frac{M_{x_k, y_i} + 1}{M_{y_i} + N_k} \tag{18}$$
  - **Eq. 19 — Pairwise Feature Correlation Coefficient**:
    $$\tau(x_i, x_j) = \frac{\psi(x_i, x_j)}{\frac{\psi(x_i)\psi(x_j)}{M}} \tag{19}$$
  - **Eq. 20 — Pairwise Feature Coupling Weight Function**:
    $$\omega(x_i, x_j) = \begin{cases} 1 + \ln \tau(x_i, x_j), & \tau(x_i, x_j) \ge 1 \\ \frac{1}{1 - \ln \tau(x_i, x_j)}, & 0 < \tau(x_i, x_j) < 1 \end{cases} \tag{20}$$
  - **Eq. 21 — Comprehensive Feature Vector Coupling Factor**:
    $$\omega_X = \frac{\rho(X)}{\prod_{k=1}^n \rho(x_k)} \tag{21}$$
  - **Eq. 22 — Geometric Mean Feature Coupling Weight Aggregation**:
    $$\omega_X = \left[ \prod_{1 \le i < j \le n} \omega(x_i, x_j) \right]^{\frac{1}{\binom{n}{2}}} \tag{22}$$
  - **Eq. 23 — Feature-Correlation-Weighted Naive Bayes Posterior Probability**:
    $$\rho(X \mid y_i) = \omega_X \prod_{k=1}^n \rho(x_k \mid y_i) \tag{23}$$
- **EV Fleet Simulation & Parameter Settings (Tables 1--6)**:
  | Category | Parameter / Distribution | Mathematical Setting / Value |
  |---|---|---|
  | **Fleet Scale** | Sample Size | 120 household private EVs |
  | **Battery Capacity** | Nominal Pack Energy | $\mathcal{N}(48\text{ kWh}, 6^2)$, bounded $[35, 65]\text{ kWh}$ |
  | **Charging Power** | AC Slow Charger Rated Power | $7.0\text{ kW}$ (constant-power stage, efficiency $\eta_{ch} = 0.92$) |
  | **SOC Threshold** | Charging Trigger Threshold | $\text{SOC} \le 0.30$; Target $\text{SOC} = 0.95$ |
  | **Travel Chain Timing** | First Departure $T_{Si}$ | $\mathcal{N}(08:15, 0.75^2)$, bounded $[06:30, 10:00]$ |
  | | Trip Travel Duration $t_{qi}$ | $\text{Lognormal}(\lambda_j = 3.2, \sigma_j = 0.55)$ |
  | | Residential Dwell Time | $\mathcal{N}(14.2\text{ h}, 2.1^2)$ |
  | | Workplace Dwell Time | $\mathcal{N}(8.5\text{ h}, 1.2^2)$ |
  | | Commercial Dwell Time | $\mathcal{N}(2.3\text{ h}, 0.8^2)$ |
  | **Road Class Speeds** | Highway (Class 1) | Free-flow $100\text{ km/h}$, congested $65\text{ km/h}$ |
  | | Urban Expressway (Class 2) | Free-flow $75\text{ km/h}$, congested $45\text{ km/h}$ |
  | | Arterial Road (Class 3) | Free-flow $50\text{ km/h}$, congested $28\text{ km/h}$ |
  | | Residential Road (Class 4) | Free-flow $35\text{ km/h}$, congested $18\text{ km/h}$ |
  | **HVAC Parameters** | Cooling Activation Threshold $\phi_{\max}$ | $28.0^\circ\text{C}$ ($W_L = 3.5\text{ kW}$) |
  | | Heating Activation Threshold $\phi_{\min}$ | $5.0^\circ\text{C}$ ($W_R = 4.0\text{ kW}$) |
  | | HVAC Temperature Scale $\gamma_\phi, \kappa_\phi$ | $\gamma_\phi = 4.5^\circ\text{C}, \kappa_\phi = 32^\circ\text{C}$ (cooling) / $-2^\circ\text{C}$ (heating) |

## 📊 Dataset & Input Features
- **Household EV Charging Fleet Dataset**: Deyang and Chengdu metropolitan areas, Sichuan Province, China ([DOI Source Link](https://doi.org/10.17559/tv-20251031003103))
  - Continuous operational monitoring of 120 residential battery electric vehicles across 9 months (270 consecutive days spanning summer, autumn, and winter).
  - Contains 32,180 verified charging sessions and 6,480 hourly aggregated load samples.
  - Granular vehicle telemetry includes OBD-II CAN bus recordings (millisecond SOC, instantaneous pack voltage, current, internal battery temperature), onboard GPS trajectories (trip routes, instantaneous travel speed, trip start/end timestamps, dwell durations), ambient meteorological station recordings (hourly dry-bulb temperature, relative humidity, solar irradiance), and municipal road network traffic classification data.
  - Data Partitioning: 70% historical training set (189 days, 4,536 hourly intervals) and 30% out-of-sample testing set (81 days, 1,944 hourly intervals).
- **Input Features**:
  - Travel chain dynamic states: arrival time $T_i$, departure time $T_{Ui}$, travel duration $t_{qi}$, dwell duration $t_{pi}$
  - Accumulated driving mileage $s$ and instantaneous traffic speed $v$
  - Multi-tier road category indicator $r \in \{1, 2, 3, 4\}$
  - Initial and arrival battery state of charge ($\text{SOC}$)
  - Ambient temperature $\phi$ and HVAC cooling/heating power load $P_{AC}$
  - Calendar attributes: day-of-week, working day vs. weekend/holiday indicator, hour of the day

## 📈 Performance & Results
- **Classification Performance & Algorithmic Efficiency Comparison (Table 7 p.2107)**:
  | Model Architecture | Accuracy (%) ↑ | F1 Score ↑ | Training Time (s) ↓ | Inference Time (ms/sample) ↓ |
  |---|---|---|---|---|
  | Standard Naive Bayes (Standard NB) | 78.3 | 0.776 | **0.42** | **0.08** |
  | Tree-Augmented Naive Bayes (TAN) | 86.7 | 0.861 | 18.95 | 0.35 |
  | Averaged One-Dependence Estimators (AODE) | 85.1 | 0.843 | 9.87 | 0.21 |
  | Hidden Naive Bayes (HNB) | 87.5 | 0.872 | 2.31 | 0.15 |
  | **Proposed FCW-NB** | **88.9** | **0.885** | 1.05 | 0.11 |

- **Multi-Class Hourly Load Classification Benchmark (Table 8 p.2108)**:
  Evaluated on 1,944 test intervals across Low ($\le 3\text{ kW}$), Medium ($3\text{--}20\text{ kW}$), and High ($> 20\text{ kW}$) charging load regimes:
  | Model | Accuracy (%) ↑ | Precision ↑ | Recall ↑ | Macro F1 ↑ |
  |---|---|---|---|---|
  | Standard Naive Bayes (Standard NB) | 78.3 | 0.784 | 0.783 | 0.781 |
  | Random Forest (RF) | 83.2 | 0.835 | 0.832 | 0.831 |
  | Gradient Boosting Machine (GBM) | 85.4 | 0.856 | 0.854 | 0.854 |
  | Tree-Augmented Naive Bayes (TAN) | 86.7 | 0.869 | 0.867 | 0.866 |
  | **Proposed FCW-NB** | **88.9** | **0.889** | **0.889** | **0.888** |

- **Continuous Hourly Load Curve Regression Accuracy (Table 9 p.2109)**:
  Continuous quantitative charging load forecasting across all seasons:
  | Forecasting Architecture | RMSE (kW) ↓ | MAE (kW) ↓ | MAPE (%) ↓ | $R^2$ ↑ |
  |---|---|---|---|---|
  | Standard Naive Bayes (Standard NB) | 18.95 | 14.21 | 23.7 | 0.810 |
  | Random Forest (RF) | 15.01 | 10.33 | 18.5 | 0.883 |
  | Gradient Boosting Machine (GBM) | 13.87 | 9.12 | 16.8 | 0.901 |
  | **Proposed FCW-NB** | **12.34** | **8.56** | **15.2** | **0.912** |

- **Multi-Seasonal Load Pattern Dynamics (Section 4.3 pp.2108--2110)**:
  - **Winter Season**: Exhibits the highest daily peak load ($184.2\text{ kW}$ at 20:30) and highest total daily energy consumption ($2,145.6\text{ kWh}$) due to severe cabin heating demand ($W_R = 4.0\text{ kW}$ below $5^\circ\text{C}$) and reduced battery discharge efficiency at low ambient temperatures.
  - **Summer Season**: Displays secondary peak load ($162.8\text{ kW}$ at 21:00) driven by AC cooling load ($W_L = 3.5\text{ kW}$ above $28^\circ\text{C}$), with total daily consumption of $1,892.4\text{ kWh}$.
  - **Autumn Season**: Operates under benign ambient temperatures ($18^\circ\text{C}\text{--}24^\circ\text{C}$) with minimal HVAC engagement, resulting in the lowest baseline consumption ($1,480.2\text{ kWh}$) and peak load of $128.5\text{ kW}$.

## 💡 Limitations & Identified Research Gaps
- **Discretization Sensitivity of Continuous Covariates**: The feature-correlation weighting mechanism relies on categorical binning/discretization of continuous variables (speed, temperature, mileage) to evaluate empirical frequencies $\psi(x_i, x_j)$. Inappropriate bin width selection can introduce quantization noise or sparse bin counts.
- **Unidirectional Fleet Demographics**: Evaluated exclusively on private passenger battery electric vehicles with Level-2 AC home charging infrastructure; commercial fleets, electric buses, logistics vans, and ultra-fast DC public charging stations exhibiting different charging elasticity are not addressed.
- **Absence of Real-Time Grid Feedback & V2G Dynamics**: The forecasting framework assumes price-inelastic, uncoordinated charging behavior and does not account for dynamic time-of-use tariffs, demand response signals, or bidirectional Vehicle-to-Grid (V2G) power injections.
- **Station-Level Spatial Topologies**: The travel chain model simulates aggregated fleet demands within a single municipal zone and does not model multi-node electrical feeder power flows or distribution transformer thermal constraints.

## 📚 BibTeX & Citation Reference
```bibtex
@article{pan2026multi,
  title   = {Multi-Timescale Electric Vehicle Charging Load Forecasting Using a Feature-Correlation-Weighted Naive Bayes Model},
  author  = {Pan, Yanming and Tang, Zhongsheng and Yue, Guanju},
  journal = {Technical Gazette (Tehni{\v{c}}ki vjesnik)},
  volume  = {33},
  number  = {5},
  pages   = {2098--2111},
  year    = {2026},
  doi     = {10.17559/tv-20251031003103},
  url     = {https://doi.org/10.17559/tv-20251031003103}
}
```

## 🔗 Key References & Citation Graph
- [[2021_Probabilistic_Queuing_EV_Load]] — Zhang et al. (2021): Queuing-model based probabilistic EV load modeling cited for travel chain arrival-departure dynamics.
- [[2024_Feature_Enhanced_Probabilistic_EV_Load]] — Cao et al. (2024): Feature-enhanced deep learning for EV charging demand cited for meteorological and behavioral feature correlation foundations.
- Boukhchana et al. (2024): Technical Gazette study on integrating photovoltaic systems and wireless EV charging infrastructure.
- [[2026_Li_Behavior_Guided_Online_Probabilistic_EV_Load]] — Li et al. (2026): Dual-timescale behavioral representation and online probabilistic forecasting comparison.
