# Mobile RF and GNSS Data Acquisition Platform

## Project Documentation

This documentation presents the engineering principles, system architecture, hardware, software, experimental methods, data-processing procedures, and validation considerations behind the Mobile RF and GNSS Data Acquisition Platform.

The platform combines a software-defined radio (SDR), a Global Navigation Satellite System (GNSS) receiver, and a Raspberry Pi computer to acquire radio-frequency measurements alongside geographical positioning data.

The resulting datasets can be processed and analyzed on an Ubuntu workstation using Python and QGIS.

The central engineering objective is to associate RF measurements with geographical positions and timestamps, providing a foundation for geographically referenced RF analysis.

---

## 1. Documentation Structure

The documentation is organized into seven technical chapters.

| Chapter | Document | Main subject |
|---|---|---|
| 01 | [System Overview and Architecture](01_system_overview_and_architecture.md) | Overall system design, components, architecture, and implementation status |
| 02 | [GNSS Positioning Theory](02_gnss_positioning_theory.md) | Satellite navigation, positioning, coordinate systems, and GNSS uncertainty |
| 03 | [RF and Software-Defined Radio Theory](03_rf_and_sdr_theory.md) | RF fundamentals, SDR operation, sampling, FFT, and spectrum analysis |
| 04 | [Timing and Synchronization](04_timing_and_synchronization.md) | UTC, GNSS time, PPS, system-clock synchronization, and measurement timing |
| 05 | [Data Acquisition and Processing](05_data_acquisition_and_processing.md) | Acquisition workflow, software control, data organization, and processing |
| 06 | [Geospatial Processing and QGIS](06_geospatial_processing_and_qgis.md) | Coordinate systems, spatial datasets, QGIS, and geographical RF analysis |
| 07 | [Measurement Uncertainty and Validation](07_measurement_uncertainty_and_validation.md) | Measurement quality, uncertainty, experimental validation, and limitations |

---

## 2. System Overview

The platform consists of three principal hardware elements:

- **Raspberry Pi 4B:** Main acquisition computer and software-control platform.
- **RTL-SDR Blog V3:** Software-defined radio receiver used for RF spectrum measurements.
- **u-blox ZED-F9P:** GNSS receiver used to obtain geographical position and GNSS time information.

Python software coordinates the acquisition and processing workflow.

The Raspberry Pi operates headlessly and can be accessed remotely over SSH. An Ubuntu workstation is used for data visualization, Python-based analysis, and geographical processing with QGIS.

### Simplified system architecture

```text
                    GNSS SATELLITES
                          |
                          v
                   u-blox ZED-F9P
                          |
                    GNSS / PPS
                          |
                          v
+------------------------------------------------+
|                 RASPBERRY PI 4B                |
|                                                |
|          Python Acquisition Controller         |
|                    |                           |
|          +---------+---------+                 |
|          |                   |                 |
|          v                   v                 |
|       RTL-SDR             GNSS Data             |
|          |                   |                 |
|          v                   v                 |
|       RF Data            Position / Time       |
|          |                   |                 |
|          +---------+---------+                 |
|                    |                           |
|                    v                           |
|             Data Processing                    |
|                    |                           |
|                    v                           |
|              CSV Datasets                      |
+------------------------------------------------+
                     |
                     v
              UBUNTU WORKSTATION
                     |
             Python / QGIS Analysis
                     |
                     v
           Geographical Visualization
```

The diagram represents the functional data flow. It does not imply that every RF measurement and GNSS position has been validated for sub-second synchronization.

---

## 3. Hardware and Software

### Hardware

| Component | Role |
|---|---|
| Raspberry Pi 4B, 4 GB | Main computing and acquisition platform |
| RTL-SDR Blog V3 | RF signal reception and spectrum measurements |
| u-blox ZED-F9P | GNSS positioning and timing information |
| GNSS antenna | Reception of satellite navigation signals |
| RF antenna | Reception of radio-frequency signals |

### Software and tools

| Software / Tool | Purpose |
|---|---|
| Raspberry Pi OS / Debian 12 | Acquisition computer operating system |
| Python | Acquisition control, data processing, and analysis |
| `rtl_power` | RF spectrum scanning and measurement |
| `gpsd` | GNSS data interface |
| Linux PPS subsystem | Access to GNSS pulse-per-second timing signals |
| Chrony | System clock synchronization |
| Ubuntu | Workstation analysis environment |
| QGIS | Geospatial data visualization |
| Git and GitHub | Version control and project documentation |

---

## 4. Experimental Work

The project has progressed through several experimental activities.

### Experiment 01 — Short stationary GNSS test

A short stationary GNSS acquisition was conducted to examine receiver-position variation.

The experiment provided an initial opportunity to inspect GNSS coordinates, timestamp alignment, and the relationship between repeated RF scan records and GNSS reporting events.

The results demonstrated that repeated GNSS coordinates can vary even when the antenna is stationary.

### Experiment 02 — Ten-minute stationary GNSS characterization

A longer stationary acquisition was conducted over approximately ten minutes.

The experiment produced 600 valid GNSS fixes at one-second intervals.

The dataset was analyzed to investigate:

- North–south and east–west position variation.
- Horizontal position dispersion.
- Distance from the mean position.
- Receiver-reported positioning uncertainty.
- Temporal autocorrelation.
- Frequency-domain characteristics of position variation.

The experiment provides a more detailed baseline for understanding the behavior of the GNSS receiver under stationary conditions.

It does not establish absolute positioning accuracy because an independently surveyed reference position was not used.

### Integrated RF and GNSS acquisition

An initial integrated acquisition combined RF spectrum measurements with GNSS positioning data.

The RF and GNSS records were associated using their timestamp labels, producing a combined dataset suitable for geographical analysis.

The initial test demonstrated the data-processing workflow. However, matching whole-second timestamps does not independently establish sub-second synchronization accuracy.

---

## 5. Data Processing and Geospatial Analysis

The acquisition platform produces structured datasets that can be processed and analyzed outside the Raspberry Pi.

The intended processing workflow is:

1. Acquire RF spectrum measurements.
2. Acquire GNSS positioning records.
3. Associate records using their timestamps.
4. Generate combined RF/GNSS datasets.
5. Transfer datasets to the Ubuntu workstation.
6. Analyze measurements using Python.
7. Import geographical data into QGIS.
8. Visualize RF measurements in their geographical context.

For geographical point data using EPSG:4326, longitude is used as the X coordinate and latitude as the Y coordinate.

A stationary dataset is useful for characterizing receiver variation. A meaningful geographical RF survey, however, requires measurements collected at multiple locations or during movement.

---

## 6. Current Engineering Status and Limitations

The project has established the main hardware and software architecture, GNSS acquisition workflow, RF spectrum-scanning workflow, timestamp-based data association, and initial geospatial processing.

The experiments provide a foundation for continued development.

Important limitations remain:

- GNSS position dispersion is not equivalent to absolute positioning error.
- RF measurements have not yet been established as traceable absolute power measurements through a complete calibration process.
- Sequential frequency hops are not simultaneous measurements across the full frequency range.
- Whole-second timestamp matching does not prove sub-second RF/GNSS synchronization accuracy.
- Stationary experiments do not establish the performance of a complete mobile RF survey.
- Additional validation is required under different environmental and operating conditions.

These limitations are discussed in greater detail in the individual technical chapters.

---

## 7. Recommended Reading Order

For readers approaching the platform for the first time, the recommended order is:

1. Begin with **Chapter 01** to understand the system architecture.
2. Read **Chapters 02 and 03** to understand GNSS positioning and RF measurement principles.
3. Continue with **Chapter 04** to understand timing and synchronization.
4. Read **Chapter 05** to follow the acquisition and processing workflow.
5. Continue with **Chapter 06** to understand geographical analysis.
6. Finish with **Chapter 07** to examine measurement uncertainty and experimental validation.

Together, these chapters connect the theoretical principles to the actual hardware, software, experiments, and engineering limitations of the platform.

---

## 8. Project Objective

The long-term objective is to develop a mobile RF and GNSS data acquisition platform capable of collecting geographically referenced radio-frequency measurements during movement.

The platform is intended to provide a foundation for further experiments involving:

- RF spectrum monitoring.
- Geographical RF measurement mapping.
- GNSS-assisted mobile data acquisition.
- Radio-frequency coverage analysis.
- Wireless signal characterization.
- Time-aligned sensor data collection.

The system is an experimental engineering platform. Its architecture and validation methods can be extended as additional sensors, measurement capabilities, and positioning technologies are integrated.

---

**Project:** Mobile RF and GNSS Data Acquisition Platform  
**Primary computing platform:** Raspberry Pi 4B  
**RF receiver:** RTL-SDR Blog V3  
**GNSS receiver:** u-blox ZED-F9P  
**Geospatial analysis:** QGIS  
**Documentation format:** Markdown
