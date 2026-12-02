---
type: dataset
name: "NASA Li-ion Battery Aging Dataset"
location: NASA Ames Prognostics Center of Excellence (PCoE)
access: Open Access (Public)
tags:
  - dataset
  - battery-degradation
  - electro-thermal
  - li-ion
---

# NASA Li-ion Battery Aging Dataset

The benchmark lithium-ion battery cycling and degradation dataset produced by the NASA Ames Prognostics Center of Excellence. Contains voltage, current, temperature, capacity, and electrochemical impedance spectroscopy (EIS) measurements across commercial 18650 cylindrical cells run through repeated charge, discharge, and thermal stress cycles.

## Dataset Details
- **Provider**: NASA Ames Research Center
- **Repository URL**: [NASA PCoE Data Repository](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/)
- **Variables**: Cell voltage, load current, thermocouple temperature, ampere-hour capacity, impedance spectra.

## Literature Usage
- [[2026_Yadav_Thermal_Aware_Fast_EV_Charging_CNN_BiLSTM]]: Used for offline pretraining of the CNN-BiLSTM battery electro-thermal state predictor across 80 epochs before deployment on the real-time charging testbench.
