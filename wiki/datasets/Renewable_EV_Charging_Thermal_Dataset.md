---
type: dataset
name: "Renewable EV Charging & Thermal Testbench Dataset"
location: Sri Ramswaroop Memorial University & Graphic Era University, India
access: Proprietary / Experimental Hardware
tags:
  - dataset
  - ev-fast-charging
  - battery-thermal-management
  - renewable-energy
  - dc-microgrid
---

# Renewable EV Charging & Thermal Testbench Dataset

An experimental and simulation telemetry dataset generated from a grid-connected DC microgrid fast EV charging facility integrated with renewable energy sources and liquid-PCM thermal management.

## Telemetry Attributes
- **Sampling Frequency**: $100\ \mu\text{s}$ controller loop rate / real-time telemetry.
- **Generation Profiles**: 160 kW solar PV simulation / 18 kW rooftop PV experimental array; 130 kW wind turbine simulation / 15 kVA PMSG laboratory machine.
- **Battery Capacities**: Multi-pack modules from 2.0 kWh to 50 kWh (simulated) and 3.0 kWh to 8.0 kWh (experimental hardware).
- **Thermal Sensors**: Embedded battery core thermocouples and external PT100 sensors monitoring liquid coolant inlet/outlet temperatures.

## Literature Usage
- [[2026_Yadav_Thermal_Aware_Fast_EV_Charging_CNN_BiLSTM]]: Forms the primary evaluation benchmark demonstrating a 31.8% reduction in fast-charging time (15 min vs 22 min to reach 85% SoC) and clamping maximum battery temperature at 44 °C.
