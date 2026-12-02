---
type: paper
title: "Thermal aware fast EV charging and intelligent energy management using CNN-BiLSTM under highly variable renewable energy conditions"
authors: ["Ishwar Chandra Yadav", "Ram Sharan Bajpai", "Sandeep Gupta", "Sandeep Dixit", "Anand Shukla"]
year: 2026
journal_conference: "Scientific Reports (Nature), Vol. 16, Article 69909"
doi_url: "https://doi.org/10.1038/s41598-026-69909-1"
models_used: ["[[CNN_BiLSTM]]", "[[Adaptive_Sliding_Mode_Control]]", "[[LSTM]]", "[[CNN]]", "[[PID]]", "[[Fuzzy_Logic]]"]
datasets_used: ["[[NASA_Li_Ion_Battery_Dataset]]", "[[Renewable_EV_Charging_Thermal_Dataset]]"]
features_used: ["[[Battery_Temperature]]", "[[State_of_Charge]]", "[[Battery_Current]]", "[[Battery_Voltage]]", "[[Solar_Irradiance]]", "[[Wind_Speed]]", "[[DC_Bus_Voltage]]"]
metrics: ["[[RMSE]]", "[[MSE]]", "[[MAE]]", "[[Total_Harmonic_Distortion]]"]
forecasting_horizon: "[[Short_Term_Forecasting]]"
tags:
  - paper
  - ev-fast-charging
  - battery-thermal-management
  - cnn-bilstm
  - adaptive-sliding-mode-control
  - renewable-energy-integration
  - dc-microgrid
---

# Summary: Thermal aware fast EV charging and intelligent energy management using CNN-BiLSTM under highly variable renewable energy conditions

## 🎯 Main Objective & Contribution
- Resolve the critical operational bottleneck where extremely fast EV charging (up to 2C rate) combined with highly intermittent renewable energy generation (solar PV and wind gusts) induces severe distribution transformer stress, DC bus voltage fluctuations, high total harmonic distortion (THD), and catastrophic battery thermal runaway.
- Propose a novel hybrid CNN-BiLSTM-assisted Adaptive Sliding Mode Control (CBA) framework for grid-connected renewable-powered EV fast charging stations. The CNN-BiLSTM operates as an intelligent feedforward predictor for battery state of charge (SoC), temperature dynamics, and renewable disturbance forecasting, while ASMC serves as a robust closed-loop feedback controller enforcing strict physical and thermal constraints.
- Integrate an advanced composite Battery Thermal Management System (BTMS) combining paraffin-based phase change material (PCM), graphene conductive additives, aluminum heat-dissipating fins, and active liquid cooling channels to clamp maximum cell temperatures below the 50 °C safety degradation ceiling.
- Rigorously validate the complete electro-thermal-mechanical system through both extensive numerical simulations and an experimental hardware-in-the-loop (HIL) laboratory testbench based on a dSPACE DS1103 real-time platform, a 40 kW DC-DC converter, an 18 kW solar array, a 15 kVA PMSG wind turbine emulator, and multi-capacity Li-ion battery packs.

## 🧠 Methodology & Model Architecture
- **Model Type**: CNN-BiLSTM Assisted Adaptive Sliding Mode Control (CBA) Architecture (Dual-Layer Feedforward AI Disturbance Compensator + Feedback Variable-Structure Controller).
- **DC Microgrid Topology**: Radial DC microgrid integrating solar PV (160 kW sim / 18 kW exp), wind turbine generation (130 kW sim / 15 kVA PMSG exp), battery energy storage system (BESS: 50 kWh / 20 kWh sim, 3–8 kWh exp), 400 V / 50 Hz 3-phase AC utility grid interface, and multi-bay fast EV charging loads connected across a regulated 700 V DC distribution bus.
- **CNN-BiLSTM Feedforward Architecture**:
  - Sequence input layer taking multivariate electro-thermal state vector $[V, I, T, I_{avg}, V_{avg}]^\top$.
  - 1D-CNN Layer (32 filters, kernel size 3, ReLU activation) to extract localized spatial cross-correlations between internal battery resistance, instantaneous current surges, and polarization voltage drops.
  - Bidirectional LSTM Layer (64 hidden units forward, 64 backward) capturing long-term and short-term bidirectional temporal dependencies in battery charge-discharge kinetics and ambient thermal propagation.
  - Fully connected dense layer outputting real-time estimates of battery State of Charge ($\widehat{\text{SoC}}$), core/surface temperature ($\widehat{T}_{core}, \widehat{T}_{surf}$), and renewable disturbance terms ($\hat{d}(t)$).
- **Adaptive Sliding Mode Control (ASMC)**:
  - Utilizes an integral sliding surface $S(t) = e(t) + c_1 \int_0^t e(\tau) d\tau$ to eliminate steady-state tracking error without requiring precise prior bounds on system parameter perturbations.
  - Implements an adaptive gain update law $\dot{\lambda}(t) = \gamma |S(t)|$ that dynamically scales switching gains according to instantaneous state deviation, combined with a boundary layer saturation function $\text{sat}(S/\Phi)$ to completely eliminate high-frequency chattering.
  - The CNN-BiLSTM feedforward estimate $\hat{d}(t)$ directly cancels non-deterministic renewable intermittency and EV load transients before they perturb the DC bus, drastically reducing the required switching effort $k_{sw}$.
- **Electro-Thermal Battery Equivalent Circuit Model (ECM)**:
  - Second-order dual-RC network ($R_0, R_{p1}, C_{p1}, R_{p2}, C_{p2}$) paired with an open-circuit voltage polynomial function $U_{oc}(\text{SoC})$.
  - Coupled 3-node lumped-parameter thermal model (core, inner layer, surface) accounting for Joule heating ($I^2 R_{int}$), entropic reversible heat ($I T \frac{\partial U_{oc}}{\partial T}$), and active/passive heat extraction via PCM latent heat absorption ($m_{pcm} \Delta H \frac{d\alpha}{dt}$) and forced liquid convection ($\dot{m} C_p [T_{out} - T_{in}]$).
- **Key Mathematical Formulations**:
  - **Eq. 1 — DC Microgrid Power Balance Equation**:
    $$P_{PV}(t) + P_{Wind}(t) + P_{Grid}(t) \pm P_{BESS}(t) = P_{EV,Load}(t) + P_{Loss}(t) \tag{1}$$
  - **Eq. 2 — DC-DC Boost Converter Inductor Current Dynamics**:
    $$\frac{d i_L(t)}{dt} = \frac{1}{L} \left[ V_{in}(t) - (1 - u(t)) V_{dc}(t) \right] + \Psi_1 \tag{2}$$
  - **Eq. 3 — DC-DC Boost Converter DC-Link Voltage Dynamics**:
    $$\frac{d V_{dc}(t)}{dt} = \frac{1}{C_{dc}} \left[ (1 - u(t)) i_L(t) - \frac{V_{dc}(t)}{R_L} \right] + \Psi_2 \tag{3}$$
  - **Eq. 4 — First-Order Nonlinear Perturbed State Equation**:
    $$\dot{x}(t) = f(x, t) + g(x, t) u(t) + d(t) \tag{4}$$
  - **Eq. 5 — Integral Sliding Surface**:
    $$S(t) = e(t) + \int_0^t \lambda(\tau) e(\tau) d\tau \tag{5}$$
  - **Eq. 6 — ASMC Discontinuous Control Law with Boundary Layer**:
    $$u(t) = u_{eq}(t) - \lambda(t) \text{sat}\left(\frac{S(t)}{\Phi}\right), \quad 0 \le \lambda(t) \le \lambda^* \tag{6}$$
  - **Eq. 7 — Converter State Error Vector**:
    $$e(t) = x(t) - x_{ref}(t) = \begin{bmatrix} i_L(t) - i_{L,ref}(t) \\ V_{dc}(t) - V_{dc,ref}(t) \end{bmatrix} \tag{7}$$
  - **Eq. 8 — State Error Dynamics**:
    $$\dot{e}(t) = A x(t) + B u(t) + d(t) - \dot{x}_{ref}(t) \tag{8}$$
  - **Eq. 9 — Current Tracking Error Derivative**:
    $$\dot{e}_1(t) = \frac{1}{L} [V_{in} - (1 - u) V_{dc}] - \dot{i}_{L,ref} \tag{9}$$
  - **Eq. 10 — DC Voltage Error Derivative**:
    $$\dot{e}_2(t) = \frac{1}{C_{dc}} [(1 - u) i_L - I_{load}] - \dot{V}_{dc,ref} \tag{10}$$
  - **Eq. 11 — Inductor Reference Current from Real-Time Power Balance**:
    $$i_{L,ref}(t) = \frac{P_{ref}(t)}{V_{in}(t)} \tag{11}$$
  - **Eq. 12 — LSTM Forget Gate Formulation**:
    $$f_t = \sigma(W_f [h_{t-1}, x_t] + b_f) \tag{12}$$
  - **Eq. 13 — LSTM Input Gate Formulation**:
    $$i_t = \sigma(W_i [h_{t-1}, x_t] + b_i) \tag{13}$$
  - **Eq. 14 — Candidate Cell State**:
    $$\tilde{C}_t = \tanh(W_c [h_{t-1}, x_t] + b_c) \tag{14}$$
  - **Eq. 15 — Cell Memory State Update**:
    $$C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t \tag{15}$$
  - **Eq. 16 — LSTM Output Gate Formulation**:
    $$o_t = \sigma(W_o [h_{t-1}, x_t] + b_o) \tag{16}$$
  - **Eq. 17 — LSTM Hidden Activation State**:
    $$h_t = o_t \odot \tanh(C_t) \tag{17}$$
  - **Eq. 18 — 1D-CNN Spatial Feature Extraction**:
    $$h_{cnn} = \text{ReLU}(W_{cnn} * [V, I, T, I_{avg}, V_{avg}] + b_{cnn}) \tag{18}$$
  - **Eq. 19 — BiLSTM Bidirectional Hidden Representation**:
    $$h_t = [\vec{h}_t; \overleftarrow{h}_t], \quad \vec{h}_t = \text{LSTM}_{fwd}(h_{cnn,t}), \quad \overleftarrow{h}_t = \text{LSTM}_{bwd}(h_{cnn,t}) \tag{19}$$
  - **Eq. 20 — Mean Squared Error Training Loss**:
    $$\text{MSE} = \frac{1}{N} \sum_{k=1}^N (y_k - \hat{y}_k)^2 \tag{20}$$
  - **Eq. 21 — 2-RC Battery Equivalent Circuit Terminal Voltage**:
    $$U_o(k) = U_{oc}(\text{SoC}_k) - U_{p1}(k) - U_{p2}(k) - I(k) R_0 \tag{21}$$
  - **Eq. 22 — Polarization Network 1 Discrete Voltage Dynamics**:
    $$U_{p1}(k+1) = U_{p1}(k) e^{-\frac{\Delta t}{R_{p1} C_{p1}}} + I(k) R_{p1} \left(1 - e^{-\frac{\Delta t}{R_{p1} C_{p1}}}\right) \tag{22}$$
  - **Eq. 23 — Polarization Network 2 Discrete Voltage Dynamics**:
    $$U_{p2}(k+1) = U_{p2}(k) e^{-\frac{\Delta t}{R_{p2} C_{p2}}} + I(k) R_{p2} \left(1 - e^{-\frac{\Delta t}{R_{p2} C_{p2}}}\right) \tag{23}$$
  - **Eq. 24 — Open Circuit Voltage (OCV) Polynomial Relationship**:
    $$U_{oc}(\text{SoC}) = \sum_{i=0}^n p_i (\text{SoC})^i \tag{24}$$
  - **Eq. 25 — Coulomb Counting Integral for State of Charge**:
    $$\text{SoC}(t) = \text{SoC}(t_0) - \frac{1}{Q_0} \int_{t_0}^t \eta I(\tau) d\tau \tag{25}$$
  - **Eq. 26 — Discrete Battery Output Voltage Formulation**:
    $$U_o(k) = U_{oc}(k) - R_0 I(k) - \sum_{j=1}^2 U_{pj}(k) \tag{26}$$
  - **Eq. 27 — Lumped-Parameter Core Heat Conduction**:
    $$C_{th,1} \frac{d T_1}{dt} = Q_{gen} - \frac{T_1 - T_2}{R_{th,1}} \tag{27}$$
  - **Eq. 28 — Lumped-Parameter Intermediate Shell Heat Transfer**:
    $$C_{th,2} \frac{d T_2}{dt} = \frac{T_1 - T_2}{R_{th,1}} - \frac{T_2 - T_{surf}}{R_{th,2}} \tag{28}$$
  - **Eq. 29 — Battery Surface Boundary Thermal Dissipation**:
    $$C_{surf} \frac{d T_{surf}}{dt} = \frac{T_2 - T_{surf}}{R_{th,2}} - \frac{T_{surf} - T_{amb}}{R_{th,out}} - Q_{cool} \tag{29}$$
  - **Eq. 30 — Composite PCM-Liquid Cooling Heat Extraction Rate**:
    $$Q_{cool} = \dot{m} C_p (T_{out} - T_{in}) + m_{pcm} \Delta H \frac{d \alpha}{dt} + h_{fins} A_{fins} (T_{surf} - T_{amb}) \tag{30}$$
  - **Eq. 31 — Total Renewable Power Generation**:
    $$P_{ren}(t) = P_{PV}(t) + P_{Wind}(t) \tag{31}$$
  - **Eq. 32 — DC Bus Capacitor Energy Balance**:
    $$C_{dc} V_{dc} \frac{d V_{dc}}{dt} = P_{ren}(t) + P_{grid}(t) - P_{EV}(t) - P_{BESS}(t) \tag{32}$$
  - **Eq. 33 — Stochastic Renewable Intermittency Decomposition**:
    $$P_{ren}(t) = \bar{P}_{ren}(t) + \xi_{ren}(t) \tag{33}$$
  - **Eq. 34 — Complete Perturbed System State Space**:
    $$\dot{x}(t) = f(x, t) + g(x, t) u(t) + d(t) + \xi_{ren}(t) \tag{34}$$
  - **Eq. 35 — Linearized Local State Deviation Dynamics**:
    $$\dot{e}(t) = A_e e(t) + B_e \Delta u(t) + d_{total}(t) \tag{35}$$
  - **Eq. 36 — DC Voltage Tracking Derivative under Intermittency**:
    $$\dot{e}_V(t) = \frac{1}{C_{dc} V_{dc,ref}} [P_{ren} + P_{grid} - P_{EV}] - \dot{V}_{dc,ref} \tag{36}$$
  - **Eq. 37 — Voltage Integral Sliding Surface**:
    $$S_V(t) = e_V(t) + c_1 \int_0^t e_V(\tau) d\tau \tag{37}$$
  - **Eq. 38 — Composite Lyapunov Function Candidate**:
    $$V(S) = \frac{1}{2} S^2(t) + \frac{1}{2 \gamma} (\lambda(t) - \lambda^*)^2 \tag{38}$$
  - **Eq. 39 — Standalone ASMC Feedback Control Law**:
    $$u_{ASMC}(t) = - \frac{1}{g(x,t)} \left[ f(x,t) - \dot{x}_{ref}(t) + c_1 e(t) + \lambda(t) \text{sgn}(S(t)) \right] \tag{39}$$
  - **Eq. 40 — Adaptive Switching Gain Adaptation Dynamics**:
    $$\dot{\lambda}(t) = \gamma |S(t)|, \quad \text{if } |S(t)| > \epsilon \tag{40}$$
  - **Eq. 41 — CNN-BiLSTM Feedforward Disturbance Predictor**:
    $$\hat{d}(t) = \mathcal{F}_{CNN-BiLSTM}([V(t), I(t), T(t), \text{SoC}(t)]) \tag{41}$$
  - **Eq. 42 — Hybrid CBA Augmented Control Law**:
    $$u_{CBA}(t) = u_{ASMC}(t) - \frac{\hat{d}(t)}{g(x,t)} = - \frac{1}{g(x,t)} \left[ f(x,t) - \dot{x}_{ref}(t) + c_1 e(t) + \hat{d}(t) + k_{sw} \text{sat}\left(\frac{S(t)}{\Phi}\right) \right] \tag{42}$$
  - **Eq. 43 — Bounded Disturbance Estimation Error**:
    $$\tilde{d}(t) = d_{total}(t) - \hat{d}(t), \quad |\tilde{d}(t)| \le \bar{D}_{est} \tag{43}$$
  - **Eq. 44 — Residual Sliding Manifold Motion**:
    $$\dot{S}(t) = - k_{sw} \text{sat}\left(\frac{S(t)}{\Phi}\right) + \tilde{d}(t) \tag{44}$$
  - **Eq. 45 — Asymptotic Finite-Time Lyapunov Stability Proof**:
    $$\dot{V}(S) = S \dot{S} + \frac{1}{\gamma} (\lambda - \lambda^*) \dot{\lambda} \le - (k_{sw} - \bar{D}_{est}) |S| \le - \eta_0 |S| < 0 \tag{45}$$

## 📊 Dataset & Input Features
- **NASA Li-ion Battery Aging Dataset**: NASA Ames Prognostics Center of Excellence ([Source Link](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/))
  - Standard reference lithium 18650 battery cycling dataset (commercial 2.0 Ah Li-ion cells subjected to accelerated charge, discharge, and impedance cycles at room and elevated temperatures). Used for offline pretraining of the CNN-BiLSTM electro-thermal network across 80 epochs.
- **Renewable EV Charging & Thermal Testbench Dataset**: Real-time experimental and simulation telemetry from Sri Ramswaroop Memorial University / Graphic Era University lab facility.
  - Telemetry features sampled at $100\ \mu\text{s}$ controller loop rate:
    - Solar PV Generation: $160\text{ kW}$ simulation array / $18\text{ kW}$ experimental rooftop PV array (irradiance profiles $200\text{--}1000\text{ W/m}^2$).
    - Wind Turbine Generation: $130\text{ kW}$ simulation / $15\text{ kVA}$ 415 V 50 Hz PMSG laboratory machine driven by a $20\text{ kW}$ variable-speed DC motor emulator (wind speed $8\text{--}14\text{ m/s}$).
    - EV Battery Pack Configurations: 50 kWh, 20 kWh, 10 kWh, 8 kWh, 5 kWh, and 2 kWh lithium-ion battery modules (simulated); 3.0 kWh to 8.0 kWh hardware battery packs (experimental).
- **Input Features to CNN-BiLSTM Feedforward Layer**:
  - Instantaneous battery terminal voltage ($V$)
  - Charging current ($I$)
  - Surface/core temperature ($T$)
  - Rolling average current ($I_{avg}$) and voltage ($V_{avg}$)
  - Estimated State of Charge ($\text{SoC}$)
  - Renewable generation references ($P_{PV}, P_{Wind}$) and DC bus error ($\Delta V_{dc}$)

## 📈 Performance & Results
- **Comprehensive Controller Benchmark (Table 7 p.13)**:
  | Performance Metric | Simulation (ASMC) | Simulation (Proposed CBA) | Experimental (ASMC) | Experimental (Proposed CBA) | Improvement (%) | Operational Remark |
  |---|---|---|---|---|---|---|
  | **Charging Time** (20% to 85% SoC) | 22 min | **15 min** | 22 min | **15 min** | **-31.8%** (Sim/Exp) | Predictive feedforward accelerates charging trajectory |
  | **Final SoC Achieved** (within 15 min) | 80% | **85%** | 80% | **84%** | **+6.25%** (Sim) / **+5.0%** (Exp) | Optimal current profile avoids premature thermal throttling |
  | **Maximum Battery Temperature** | 48 °C | **44 °C** | 49 °C | **44 °C** | **-8.33%** (Sim) / **-10.2%** (Exp) | Enhanced heat dissipation clamps core thermal surge |
  | **Temperature Safety Margin** (from 50 °C limit) | 2 °C | **6 °C** | 1 °C | **6 °C** | **+4 °C** (Sim) / **+5 °C** (Exp) | Wide thermal safety buffer prevents degradation |
  | **Thermal Stress Index** (Relative) | 1.00 | **0.80** | Not evaluated | Not evaluated | **-20.0%** (Sim) | Mitigates SEI layer cracking and capacity fade |
  | **Renewable Energy Utilization** | 68% | **84%** | Not evaluated | Not evaluated | **+23.5%** (Sim) | Predictive load matching absorbs solar/wind peaks |

- **CNN-BiLSTM Prediction Accuracy under Operating Scenarios (Table 6 p.8)**:
  | Operating Scenario | ASMC MSE | ASMC RMSE | CBA MSE | CBA RMSE | RMSE Improvement (%) |
  |---|---|---|---|---|---|
  | Nominal conditions | 0.0026 | 0.051 | **0.0018** | **0.042** | **-17.6%** |
  | Fast charging with higher C-rate (2C) | 0.0042 | 0.065 | **0.0027** | **0.052** | **-20.0%** |
  | High temperature ambient stress | 0.0058 | 0.076 | **0.0038** | **0.062** | **-18.4%** |
  | Renewable variability (intermittent wind/solar) | 0.0074 | 0.086 | **0.0051** | **0.071** | **-17.4%** |
  | Severe multi-stress (Temp + DoD + Variability) | 0.0098 | 0.099 | **0.0064** | **0.080** | **-19.2%** |
  | Improved performance control regime | 0.0032 | 0.056 | **0.0014** | **0.037** | **-33.9%** |

- **Grid Power Quality & Harmonic Decomposition (Table 8 p.23)**:
  | Harmonic Component | Frequency (Hz) | ASMC (% Fundamental) | Proposed CBA (% Fundamental) | Attenuation Effect |
  |---|---|---|---|---|
  | Fundamental ($1^{\text{st}}$) | 50 Hz | 100.00% | 100.00% | Baseline carrier |
  | $3^{\text{rd}}$ harmonic | 150 Hz | 2.20% | **1.44%** | -34.5% reduction |
  | $5^{\text{th}}$ harmonic | 250 Hz | 2.00% | **1.28%** | -36.0% reduction |
  | $7^{\text{th}}$ harmonic | 350 Hz | 1.80% | **1.00%** | -44.4% reduction |
  | $11^{\text{th}}$ harmonic | 550 Hz | 1.40% | **0.72%** | -48.6% reduction |
  | $13^{\text{th}}$ harmonic | 650 Hz | 1.12% | **0.48%** | -57.1% reduction |
  | **Total Harmonic Distortion (THD)** | — | 3.94% | **2.35%** | **-40.4% total THD reduction** |

- **Dynamic Similarity Validation between 160 kW Simulation and 18 kW Hardware (Table 9 p.28)**:
  - Both setups maintain identical normalized per-unit voltage, per-unit current, renewable power profiles, charging rate (2C), initial SoC (20%), target SoC (85%), and maximum allowable temperature ($45\ ^\circ\text{C}$).
  - Thermal time constants match within 1.6% ($310\text{ s}$ simulation vs $305\text{ s}$ experimental testbench), rigorously confirming scale invariance.

## 💡 Limitations & Identified Research Gaps
- **Lack of Theoretical CNN-BiLSTM Error Bounds**: The feedforward neural network disturbance estimation error $\tilde{d}(t)$ is assumed to be bounded by a constant $\bar{D}_{est}$ in the Lyapunov stability proof, but an analytical error bound derived directly from neural network weights and Lipschitz continuity is not established.
- **Hardware Computational Overhead**: While the dSPACE DS1103 handles the $100\ \mu\text{s}$ sampling loop for ASMC switching, executing bidirectional LSTM recurrent inferences at microsecond timescales requires dedicated FPGA coprocessors or downsampled multi-rate control loops ($100\ \mu\text{s}$ for ASMC, $10\text{ ms}$ for CNN-BiLSTM).
- **Battery Degradation & Aging Coupling**: The experimental evaluation focuses on short-term 15-minute fast-charging profiles (20% to 85% SoC). The long-term impact on solid-electrolyte interphase (SEI) growth, lithium plating, and capacity fade over 1,000+ fast-charging cycles was not experimentally tracked.
- **Uniform Cell Temperature Assumption**: The lumped-parameter thermal model discretizes the cell into core, shell, and surface nodes, neglecting localized spatial thermal gradients and micro-channel coolant flow maldistribution across large multi-cell battery packs (e.g. 100+ cells in series).

## 📚 BibTeX & Citation Reference
```bibtex
@article{yadav2026thermal,
  title   = {Thermal aware fast EV charging and intelligent energy management using CNN-BiLSTM under highly variable renewable energy conditions},
  author  = {Yadav, Ishwar Chandra and Bajpai, Ram Sharan and Gupta, Sandeep and Dixit, Sandeep and Shukla, Anand},
  journal = {Scientific Reports},
  volume  = {16},
  number  = {1},
  pages   = {69909},
  year    = {2026},
  doi     = {10.1038/s41598-026-69909-1},
  url     = {https://www.nature.com/articles/s41598-026-69909-1}
}
```

## 🔗 Key References & Citation Graph
- Zhang et al. (2024): Sustainable plug-in electric vehicle integration into power systems (*Nature Reviews Electrical Engineering*) — Cited for system-level microgrid EV integration architecture.
- Liang et al. (2025): Adaptive integral terminal sliding mode control to improve maneuverability of electric vehicle (*IEEE Trans. Transport. Electrific.*) — Cited for adaptive sliding surface formulations.
- Islam et al. (2025): Thermal modeling of lithium-ion batteries using composite phase change materials and deep learning techniques (*Journal of Energy Storage*) — Cited for composite PCM and graphene thermal conductivity modeling.
- Singh et al. (2025): A scalable cloud-integrated AI platform for real-time optimization of EV charging (*Scientific Reports*) — Cited for renewable energy integration and cloud AI management.
