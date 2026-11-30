# Mobile RF and GNSS Data Acquisition Platform

A Raspberry Pi-based mobile RF and GNSS data acquisition platform designed for spectrum monitoring, positioning, signal analysis, and geospatial data collection.

The project combines embedded Linux, GNSS receivers, software-defined radio (SDR), and Python-based data processing to develop a portable system for collecting and analyzing real-world RF and positioning data.

## 1. Project Objectives

The main objective is to build a modular data acquisition platform capable of:

- Collecting GNSS positioning and timing data.
- Acquiring RF spectrum measurements using SDR technology.
- Recording measurements with timestamps.
- Processing and analyzing collected datasets.
- Integrating RF measurements with geographic coordinates.
- Preparing data for visualization and geospatial analysis.

## 2. Hardware

| Component | Specification |
|---|---|
| Main computer | Raspberry Pi 4B, 4 GB RAM |
| Storage | 32 GB microSD |
| GNSS receiver | u-blox ZED-F9P |
| SDR receiver | RTL-SDR Blog V3 |
| Operating system | Raspberry Pi OS Lite, 64-bit |
| Architecture | ARM64 |

## 3. Software and Technologies

- Linux / Debian 12
- Python 3
- Bash
- Git and GitHub
- NumPy
- PySerial
- pynmea2
- RTL-SDR utilities
- CSV data processing

## 4. System Architecture

The platform follows a headless data acquisition architecture.

### Mobile Acquisition Unit — Raspberry Pi

Responsible for:
- GNSS data reception.
- RF spectrum acquisition.
- Data logging and timestamping.
- Lightweight signal processing.
- Local data storage.

### Engineering Workstation — Ubuntu PC

Used for:
- Software development.
- Data analysis.
- RF spectrum visualization.
- Signal processing.
- Geospatial visualization.

### Future Visualization Tools

- SDR++ for SDR visualization.
- Python for numerical analysis and plotting.
- QGIS for geospatial data visualization.

## 5. Development Progress

### GNSS Subsystem

Implemented using the u-blox ZED-F9P receiver.

Completed:
- USB serial communication.
- NMEA sentence reception and parsing.
- GNSS fix validation.
- Satellite count monitoring.
- HDOP monitoring.
- Timestamped CSV logging.
- Historical GNSS data analysis.
- GNSS quality reporting.
- Data integrity validation.
- Automated GNSS processing pipeline.

### SDR / RF Subsystem

Integrated using the RTL-SDR Blog V3 receiver.

Completed:
- SDR hardware detection.
- RTL-SDR software installation.
- Initial device testing.
- RF spectrum scanning using rtl_power.
- FM-band scanning from 88 MHz to 108 MHz.
- RF measurement CSV generation.
- Initial study of I/Q samples, FFT, frequency bins, and power measurements.

Currently developing:
- Python-based RF spectrum analyzer.
- RF measurement analysis.
- SDR signal processing.
- Improved RF data acquisition and logging.

## 6. Repository Structure

```text
mobile-rf-gnss-data-acquisition-platform/
│
├── python/
├── bash/
├── data/
├── logs/
├── sdr/
├── gnss/
├── .gitignore
└── README.md
```

The directory structure will evolve as additional subsystems are developed.

## 7. Development Roadmap

- [x] Raspberry Pi environment setup
- [x] Linux development environment
- [x] ZED-F9P GNSS integration
- [x] NMEA reception and parsing
- [x] GNSS CSV logging
- [x] GNSS analysis and quality reporting
- [x] GNSS data validation
- [x] GNSS processing pipeline
- [x] RTL-SDR integration
- [x] Initial RF spectrum acquisition
- [ ] Python RF spectrum analyzer
- [ ] Advanced SDR and DSP processing
- [ ] GNSS and RF data integration
- [ ] Automated mobile data acquisition
- [ ] Geospatial RF mapping using QGIS
- [ ] Additional sensor integration

## 8. Engineering Direction

The platform is being developed as a practical engineering project focused on:

- Embedded Linux systems.
- Radio-frequency engineering.
- Software-defined radio.
- Digital signal processing.
- GNSS technology.
- Data acquisition and telemetry.
- Geospatial intelligence.

The long-term objective is to develop a flexible mobile platform capable of collecting, processing, and geographically analyzing RF and GNSS measurements from different environments.

## 9. Project Status

**Active development.**

The GNSS acquisition and processing subsystem is implemented. SDR integration and RF analysis are underway.

---

**Platform:** Raspberry Pi 4B  
**GNSS:** u-blox ZED-F9P  
**SDR:** RTL-SDR Blog V3  
**Languages:** Python and Bash  
**Repository:** https://github.com/kibi-sigz/mobile-rf-gnss-data-acquisition-platform