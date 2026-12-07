# 01 — System Overview and Architecture

## 1. Introduction

The Mobile RF and GNSS Data Acquisition Platform is an experimental system designed to collect, timestamp, combine and geographically analyze radio-frequency (RF) measurements and Global Navigation Satellite System (GNSS) positioning data.

The platform integrates a Raspberry Pi computer, a software-defined radio (SDR), and a GNSS receiver. Python software coordinates data acquisition and processing, while an Ubuntu workstation provides the environment for visualization and geospatial analysis using QGIS.

The central engineering concept is to associate RF measurements with geographical positions and measurement times. This makes it possible to investigate how radio-frequency signal characteristics vary across different locations.

The platform is intended to support stationary characterization, mobile RF surveys, spectrum observation and future geospatial RF analysis.

## 2. Engineering Objectives

The main objectives are:

1. Acquire RF spectrum measurements using an RTL-SDR receiver.
2. Acquire geographical position and UTC timestamp information using a GNSS receiver.
3. Establish a consistent time reference for the acquisition system.
4. Record RF and GNSS observations in structured datasets.
5. Associate RF measurements with corresponding GNSS observations.
6. Analyze the collected measurements using Python.
7. Visualize geographical and RF-related information using QGIS.
8. Evaluate measurement quality, timing behavior and system limitations through controlled experiments.

## 3. Overall System Architecture

The platform is organized into five functional stages:

1. Positioning and RF measurement.
2. Time reference and synchronization.
3. Data acquisition and control.
4. Data alignment and processing.
5. Geospatial visualization and analysis.

### 3.1 Hardware Architecture

The principal hardware components are:

| Component | Function |
|---|---|
| Raspberry Pi 4B, 4 GB | Main acquisition computer |
| RTL-SDR Blog V3 | RF signal observation and spectrum measurements |
| u-blox ZED-F9P | GNSS positioning and UTC information |
| GNSS antenna | Receives satellite navigation signals |
| RF antenna | Receives signals within the selected RF frequency range |
| Ubuntu workstation | Data analysis and visualization |

### 3.2 Functional Architecture

The data acquisition architecture can be represented as:

```text
                 GNSS SATELLITES
                       |
                       v
                GNSS ANTENNA
                       |
                       v
                 u-blox ZED-F9P
                       |
                 Position + UTC
                       |
                       v
                 GNSS DATA


                 RF TRANSMITTERS
                       |
                       v
                    RF ANTENNA
                       |
                       v
                    RTL-SDR
                       |
               RF Spectrum Data
                       |
                       v
                  RF DATA


             RASPBERRY PI 4B
             ----------------
             Python Controller
             Time Reference
             Data Acquisition
             ----------------
                       |
                       v
             Timestamp Alignment
                       |
                       v
             Combined RF/GNSS CSV
                       |
                       v
                UBUNTU PC
                       |
                       v
                 PYTHON / QGIS
                       |
                       v
             Geospatial RF Analysis
```

The diagram represents the functional data flow. The individual data streams are acquired through separate hardware interfaces and brought together by the acquisition and processing software.

## 4. Role of the Raspberry Pi

The Raspberry Pi 4B is the central acquisition computer.

Its responsibilities include:

- Communicating with the GNSS receiver.
- Controlling RF acquisition through RTL-SDR software.
- Running Python acquisition and processing scripts.
- Recording timestamps and measurement data.
- Managing data files and experiment directories.
- Supporting the system timing infrastructure.

The Raspberry Pi operates headlessly, meaning that a dedicated monitor, keyboard and mouse are not required during normal acquisition.

Remote access is provided through Secure Shell (SSH).

## 5. Role of the GNSS Subsystem

The u-blox ZED-F9P receiver provides geographical positioning information.

Its primary outputs include:

- Latitude.
- Longitude.
- Altitude.
- GNSS UTC time.
- Position fix information.
- Receiver-reported positioning uncertainty estimates.
- Speed and course information when available.

The receiver communicates with the Raspberry Pi through its UART interface, using NMEA messages at 38400 baud.

The GNSS subsystem provides the geographical reference required to associate RF measurements with locations.

The reported position is an estimate and must not automatically be treated as the exact physical antenna position.

## 6. Role of the RF Subsystem

The RTL-SDR Blog V3 is a software-defined radio receiver used to observe RF activity.

The receiver captures radio-frequency signals within its supported operating range and provides digitized signal samples to the host computer.

In this project, the `rtl_power` utility is used to produce frequency-dependent power measurements.

The resulting data contains information such as:

- Lower and upper frequency limits.
- Frequency resolution.
- Measurement timestamps.
- Sample or accumulation information.
- Power measurements for individual frequency bins.

The RF subsystem provides the signal measurement component of the platform.

The measurements represent received power estimates and are affected by antenna characteristics, receiver gain, noise, interference and other measurement conditions.

## 7. Time Reference and Synchronization

Time is essential because RF measurements and GNSS positions are acquired through separate hardware and software processes.

The platform uses GNSS time information and a physical Pulse Per Second (PPS) signal as part of its timing infrastructure.

The distinction is important:

- NMEA messages provide time information in a digital data stream.
- PPS provides a physical timing event associated with the GNSS time reference.
- The Raspberry Pi system clock provides the computer's operating time reference.

The timing infrastructure includes the Linux PPS interface and Chrony.

However, configuring these components does not by itself establish the complete end-to-end timing uncertainty of every RF measurement. This requires dedicated validation.

## 8. Data Acquisition and Processing Workflow

The acquisition workflow consists of the following stages.

### 8.1 GNSS Acquisition

The GNSS receiver produces position and time observations. These are collected through the UART interface and processed by the acquisition software.

### 8.2 RF Acquisition

The RTL-SDR subsystem performs spectrum measurements over a selected frequency range.

The `rtl_power` utility scans frequency segments and produces power measurements for the configured frequency bins.

### 8.3 Timestamp Handling

The RF and GNSS data streams have different timestamp origins and formats.

The processing software must account for the difference between local computer time and GNSS UTC when associating the datasets.

Timestamp conversion and alignment must be performed consistently.

### 8.4 Data Alignment

RF observations are associated with GNSS observations according to their timestamps.

The resulting combined dataset contains both RF measurement information and geographical positioning information.

An important consideration is that timestamp matching at whole-second precision does not establish sub-second synchronization accuracy.

Furthermore, multiple sequential RF frequency hops may be associated with the same GNSS observation. These measurements must not be interpreted as simultaneous observations.

### 8.5 Data Storage

The platform uses CSV files for structured experimental data.

This format allows the datasets to be inspected, processed and transferred between Linux computers and geospatial applications.

The project maintains separate directories for acquisition data, analysis outputs, experiment reports, figures and software.

## 9. Geospatial Analysis

After acquisition and processing, datasets are transferred to an Ubuntu workstation.

Python is used for numerical analysis and visualization, while QGIS provides geospatial processing and mapping capabilities.

GNSS coordinates can be represented as geographical point features using:

- Longitude as the X coordinate.
- Latitude as the Y coordinate.
- Geographic Coordinate Reference System EPSG:4326.

RF measurement attributes can then be associated with geographical locations for further analysis.

Future development will investigate spatial RF power visualization, mobile survey coverage and the relationship between received signal characteristics and geographical position.

## 10. Current Implementation Status

The following capabilities have been implemented or initially demonstrated:

| Capability | Status |
|---|---|
| Raspberry Pi acquisition environment | Implemented |
| GNSS UART communication | Tested |
| RTL-SDR spectrum acquisition | Tested |
| GNSS PPS interface | Implemented |
| Chrony timing configuration | Implemented |
| Python acquisition and processing | Implemented |
| Initial RF/GNSS timestamp alignment | Demonstrated |
| CSV data storage | Implemented |
| Ubuntu-based numerical analysis | Demonstrated |
| QGIS point visualization | Demonstrated |
| Stationary GNSS characterization | Completed |
| Frequency-domain GNSS analysis | Completed |

Some capabilities require further validation. In particular, end-to-end synchronization accuracy, RF measurement calibration and mobile spatial measurement performance remain subjects for future experiments.

## 11. Current System Limitations

The current platform has several important limitations:

1. The GNSS position estimate contains measurement uncertainty.
2. RF measurements are affected by receiver gain, antenna characteristics and environmental conditions.
3. Sequential frequency scanning means that different frequency bins are not necessarily measured at the same instant.
4. Timestamp matching at one-second resolution cannot establish precise sub-second correspondence.
5. A stationary GNSS experiment does not establish the performance of mobile positioning.
6. Absolute GNSS accuracy requires comparison against an independently established reference position.
7. Quantitative RF power accuracy requires suitable calibration and measurement validation.

These limitations are important when interpreting experimental results and designing future improvements.

## 12. Conclusion

The Mobile RF and GNSS Data Acquisition Platform combines software-defined radio measurements with satellite-based positioning to create geographically referenced RF datasets.

The Raspberry Pi provides the acquisition and timing environment, the RTL-SDR performs RF measurements, and the ZED-F9P provides positioning and GNSS time information.

Python coordinates acquisition and data processing, while Ubuntu and QGIS support numerical and geospatial analysis.

The architecture provides the foundation for future mobile RF surveys, spectrum mapping and geospatial radio-frequency investigations.

The next stages of development will focus on improving timing validation, measurement quality, spatial accuracy and the reliability of the integrated acquisition process.
0R
