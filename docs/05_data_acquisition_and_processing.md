# 05 — Data Acquisition and Processing

## 1. Introduction

A data acquisition system collects measurements from one or more sensors or instruments, associates those measurements with relevant metadata, and stores the resulting information in a structured format for subsequent analysis.

The Mobile RF and GNSS Data Acquisition Platform combines two different measurement systems:

- A software-defined radio (SDR) that measures radio-frequency signal power across selected frequency ranges.
- A GNSS receiver that provides geographical position, navigation information, and time-related data.

The Raspberry Pi coordinates these devices and provides the computing environment for acquisition, timestamp handling, data storage, and preliminary processing.

The purpose of this chapter is to explain the software architecture, device communication, measurement collection, data organization, timestamp handling, and processing workflow used by the platform.

The chapter also distinguishes between the current implementation and capabilities that remain part of future development.

## 2. Data Acquisition System Architecture

### 2.1 Overall architecture

The acquisition system uses the Raspberry Pi as its central computing platform.

The principal components are:

1. GNSS receiver.
2. Software-defined radio.
3. Raspberry Pi operating system.
4. Python acquisition and processing software.
5. Local data storage.
6. Ubuntu workstation for subsequent analysis and visualization.

The conceptual data flow is:

```text
                  GNSS ANTENNA
                       |
                       v
                u-blox ZED-F9P
                       |
                 UART / NMEA
                       |
                       v
                Raspberry Pi
                 GNSS interface
                       |
                       |
                       v
                 Python software
                 acquisition and
                  coordination
                       ^
                       |
                       |
                 RTL-SDR interface
                       |
                       ^
                       |
                  RTL-SDR Blog V3
                       |
                   RF ANTENNA


                Raspberry Pi
                       |
                 CSV data files
                       |
                       v
                 Data processing
                       |
                RF/GNSS alignment
                       |
                       v
                Combined dataset
                       |
                       v
                 Ubuntu workstation
                       |
                       v
                      QGIS
```

The diagram represents the functional relationship between the components. It does not imply that every operation is performed simultaneously or that the two receivers have identical sampling intervals.

### 2.2 Functional responsibilities

| Component | Responsibility |
|---|---|
| Raspberry Pi 4B | Central acquisition computer |
| ZED-F9P | GNSS positioning and time information |
| RTL-SDR Blog V3 | RF signal reception and measurement |
| UART interface | Transfers GNSS serial data |
| USB interface | Connects the RTL-SDR to the Pi |
| Python | Coordinates acquisition and processing |
| Linux operating system | Provides device interfaces, processes, and file management |
| CSV files | Store measurements and associated metadata |
| Ubuntu workstation | Performs additional analysis and visualization |
| QGIS | Displays geographically referenced measurements |

### 2.3 Centralized acquisition

The Raspberry Pi is responsible for coordinating the measurement process.

Centralizing acquisition provides several advantages:

- Both instruments operate within the same computing environment.
- Data can be stored in a common project directory.
- Acquisition processes can be automated.
- Measurement files can be processed without transferring them immediately to another computer.
- Device status and software output can be monitored through SSH.

The Raspberry Pi operates headlessly. A monitor and keyboard are not required during normal acquisition.

## 3. Raspberry Pi Computing Environment

### 3.1 Hardware and operating system

The current acquisition computer is a Raspberry Pi 4 Model B with 4 GB of RAM.

The platform uses Debian 12 Bookworm, configured for 64-bit ARM operation.

The Raspberry Pi provides:

- USB connectivity for the SDR.
- UART communication for the GNSS receiver.
- GPIO access for timing-related signals.
- Local storage for acquisition files.
- Processing resources for Python scripts.

### 3.2 Linux device interfaces

Linux exposes connected hardware through device files.

The platform uses the following interfaces:

| Device | Linux interface | Function |
|---|---|---|
| ZED-F9P UART | `/dev/serial0` | GNSS serial communication |
| ZED-F9P USB | `/dev/ttyACM0` | Alternative GNSS connection |
| RTL-SDR | USB device | RF acquisition |
| GNSS PPS | `/dev/pps0` | Pulse-per-second timing interface |

The primary GNSS data interface selected for the project is UART.

The UART connection operates at 38400 baud.

The `/dev/serial0` path provides a stable logical reference to the configured Raspberry Pi serial interface. The actual underlying hardware device is determined by the operating system configuration.

The PPS device is a separate timing interface. It does not carry the NMEA navigation messages.

### 3.3 Python environment

Python is used for acquisition, data processing, and analysis.

A virtual environment is maintained inside the project directory:

```text
.venv/
```

A virtual environment isolates project-specific Python packages from the operating system's system-wide Python installation.

This improves dependency management and reduces the possibility of conflicts between project software and system packages.

The project software can be executed after activating the environment:

```bash
source .venv/bin/activate
```

### 3.4 Project directory organization

The project uses a structured directory layout to separate software, data, documentation, and experimental results.

A simplified representation is:

```text
mobile-rf-gnss-data-acquisition-platform/
|
|-- bash/
|
|-- data/
|   |-- gnss/
|   |-- combined/
|
|-- docs/
|
|-- experiments/
|
|-- logs/
|
|-- python/
|
|-- sdr/
|
|-- .venv/
|
|-- README.md
```

The directory structure separates raw acquisition data from processed datasets and analysis outputs.

Individual experiments may have additional directories containing their own data, scripts, figures, and reports.

This organization improves traceability and makes it easier to reproduce previous experiments.

## 4. GNSS Data Acquisition

### 4.1 GNSS receiver interface

The platform uses a u-blox ZED-F9P receiver to obtain geographical positioning information.

The selected data connection is UART through the Raspberry Pi serial interface:

```text
/dev/serial0
```

The configured serial communication rate is:

```text
38400 baud
```

The receiver transmits navigation information using the NMEA 0183 protocol.

NMEA messages are structured text records containing fields describing navigation and receiver status.

Examples of commonly used NMEA message types include:

- GGA: position, altitude, fix quality, and satellite information.
- RMC: time, date, position, speed, and course information.
- GSA: positioning mode and satellite information used in the solution.
- GSV: satellite visibility and signal information.

The exact messages available depend on receiver configuration.

### 4.2 NMEA message processing

NMEA messages are transmitted as serial character streams.

A software process reads the incoming data, identifies complete messages, and interprets their fields.

For example, a GGA message can provide:

- UTC time of the navigation solution.
- Latitude.
- Longitude.
- Fix quality.
- Number of satellites used.
- Horizontal dilution of precision.
- Antenna altitude.
- Geoid separation.

The receiver's NMEA output is not equivalent to a complete raw GNSS observation dataset.

NMEA messages generally provide navigation solutions and selected receiver information rather than all the raw satellite measurements used internally to calculate the position.

### 4.3 Position representation

Geographical coordinates are represented using latitude and longitude.

Latitude describes the north-south angular position relative to the Equator.

Longitude describes the east-west angular position relative to the Greenwich meridian.

For geographical mapping, the project uses WGS 84 coordinates.

The coordinate order in a typical geographical CSV dataset is:

```text
longitude, latitude
```

When importing the data into QGIS as point coordinates:

- X corresponds to longitude.
- Y corresponds to latitude.
- The geographical coordinate reference system is EPSG:4326.

### 4.4 GNSS timestamps

GNSS navigation messages include time information associated with the receiver's navigation solution.

The project uses UTC as the common time reference for organizing GNSS and RF measurements.

UTC is preferable to local computer time because it avoids ambiguity caused by time zones and daylight-saving changes.

A timestamp such as:

```text
2026-12-06T15:20:28.000Z
```

represents 15:20:28 UTC on 6 December 2026.

The `Z` suffix indicates UTC.

A consistent timestamp representation is important when comparing measurements collected by separate devices.

### 4.5 GNSS data storage

GNSS measurements are stored in CSV files.

A typical GNSS record may contain:

| Field | Description |
|---|---|
| timestamp | UTC time associated with the record |
| latitude | Geographical latitude |
| longitude | Geographical longitude |
| altitude | Receiver-reported altitude |
| fix quality | GNSS solution quality indicator |
| satellites | Number of satellites used |
| HDOP | Horizontal dilution of precision |
| eph | Receiver-reported horizontal position uncertainty estimate |
| epv | Receiver-reported vertical position uncertainty estimate |
| speed | Receiver-reported speed, when available |

The exact columns depend on the acquisition script and receiver output.

Not every NMEA message contains all these fields. Some values may be obtained from different message types or receiver interfaces.

Missing or unavailable values should be represented explicitly rather than silently replaced with assumed measurements.

## 5. RF Data Acquisition

### 5.1 RTL-SDR interface

The RF acquisition subsystem uses an RTL-SDR Blog V3 receiver.

The receiver connects to the Raspberry Pi through USB.

The RTL-SDR provides a software-accessible radio-frequency reception interface.

Its tuner receives a selected RF frequency range, while the SDR hardware and software process the received signal.

The project uses `rtl_power` for spectrum-power measurements.

### 5.2 The rtl_power utility

`rtl_power` is a command-line utility that performs frequency-range scanning using an RTL-SDR receiver.

Instead of recording a continuous stream of raw I/Q samples, it performs spectrum measurements and reports accumulated power values across frequency bins.

The general command structure is:

```bash
rtl_power [options] <frequency_start>:<frequency_end>:<frequency_step> <output_file>
```

Important configuration parameters include:

| Parameter | Function |
|---|---|
| Frequency start | Beginning of the scan range |
| Frequency end | End of the scan range |
| Frequency step | Frequency increment or bin-related configuration |
| Sample rate | SDR sampling rate |
| FFT size | Number of samples used for an FFT |
| Gain | Receiver tuner gain |
| Reporting interval | Interval used for reporting accumulated measurements |
| Duration | Total acquisition time |

The exact interpretation of frequency-step and reporting options depends on the utility's implementation and command-line configuration.

### 5.3 Current RF experiment configuration

The initial FM-band experiment used the following configuration:

| Parameter | Experimental value |
|---|---:|
| Frequency range | 88–108 MHz |
| Number of sequential frequency hops | 8 |
| Sampling rate | Approximately 2.5 MS/s |
| FFT size | 256 |
| Reported frequency-bin spacing | Approximately 78.125 kHz |
| Reporting interval | 1 second |
| Tuner gain | Approximately 40.20 dB |
| Acquisition duration in timing test | 30 seconds |

These values describe the tested configuration, not a universal configuration for all future RF experiments.

The actual usable measurement bandwidth and frequency coverage depend on the receiver, tuner, sampling configuration, scan settings, and signal-processing implementation.

### 5.4 Frequency hopping

The RTL-SDR cannot observe all frequency ranges simultaneously when using the sequential scanning configuration described here.

The receiver tunes to a frequency segment, performs measurements, and then moves to another segment.

This process is called frequency hopping or sequential scanning.

For the initial FM experiment, eight frequency segments were scanned.

Consequently, measurements from different frequency segments are collected at different times.

This is important when associating RF measurements with geographical positions.

A measurement from the first frequency segment and a measurement from the eighth segment may not represent exactly the same receiver position if the platform is moving.

### 5.5 RF power measurements

The RF subsystem produces frequency-dependent power measurements.

The resulting values are stored in CSV output generated by `rtl_power`.

The output includes frequency information and power-related measurement values.

Although the output columns may contain names such as `dbm`, the presence of that label does not by itself establish that the receiver has been calibrated to provide traceable absolute power measurements.

Until calibration is performed, the measurements should be treated as receiver-reported relative measurements.

Factors affecting the measurements include:

- Antenna characteristics.
- Antenna orientation.
- Cable and connector losses.
- Receiver gain.
- Receiver noise.
- Frequency-dependent response.
- Environmental interference.
- Receiver calibration.

### 5.6 RF acquisition output

The RF measurement file contains records associated with individual frequency segments and acquisition intervals.

For analysis, it is important to preserve:

- Acquisition timestamps.
- Frequency range.
- Frequency-bin information.
- Power measurements.
- Receiver configuration.
- Experiment identification.

The original RF output should be retained whenever possible so that later processing can be repeated without performing the acquisition again.

## 6. Acquisition Timing and Measurement Intervals

### 6.1 Different timing quantities

The platform involves several different timing quantities.

They should not be treated as interchangeable.

| Timing quantity | Meaning |
|---|---|
| GNSS update interval | Time between successive GNSS navigation solutions |
| GNSS timestamp | Time associated with a GNSS navigation record |
| PPS interval | Period between consecutive pulse-per-second events |
| RF measurement accumulation time | Time used to accumulate RF measurement information |
| RF reporting interval | Interval at which accumulated measurements are reported |
| Frequency-hop duration | Time required to measure one frequency segment |
| Sweep duration | Time required to complete the configured sequence of frequency segments |

A reporting interval of one second does not necessarily mean that every RF frequency bin was measured simultaneously or continuously for exactly one second.

Similarly, a GNSS update interval of one second does not mean that every RF measurement corresponds to a single instantaneous GNSS position.

### 6.2 Relationship between movement and acquisition time

When the platform is stationary, geographical coordinates may be associated with measurements collected during a relatively stable receiver position.

When the platform is moving, the receiver position changes during acquisition.

The distance travelled during a measurement interval can be approximated by:

$$
d = v \Delta t
$$

Where:

- $d$ is the distance travelled.
- $v$ is the receiver velocity.
- $\Delta t$ is the elapsed time.

For example, if the receiver moves at 5 m/s during a measurement interval of 0.5 seconds:

$$
d = 5 \times 0.5 = 2.5 \text{ m}
$$

The receiver may therefore travel approximately 2.5 metres during that interval.

This demonstrates why measurement duration and timestamp interpretation matter for mobile RF mapping.

### 6.3 Sequential scanning and position association

Consider an RF sweep consisting of eight sequential frequency segments.

Each segment is measured at a different point in time.

If the receiver moves during the sweep, each segment may correspond to a different geographical position.

A single GNSS coordinate assigned to the entire sweep can therefore introduce spatial association error.

The magnitude of this error depends on:

- Receiver speed.
- Duration of each frequency segment.
- Total sweep duration.
- GNSS update interval.
- Timestamp accuracy.
- Position interpolation method.

The platform must consider these factors before interpreting mobile RF measurements as geographically precise observations.

## 7. System Time and Timestamp Handling

### 7.1 Multiple time sources

The platform uses different sources of time information.

The main sources are:

1. GNSS receiver time.
2. Raspberry Pi system clock.
3. PPS timing signal.
4. SDR measurement timestamps.

These sources have different functions.

GNSS navigation messages provide UTC-related time information.

The PPS signal provides a physical timing event associated with the GNSS time reference.

The Linux system clock maintains the computer's operating time.

The SDR software records timestamps according to its software and operating-system timing implementation.

### 7.2 UTC and local time

The Raspberry Pi may display local time according to its configured time zone.

However, the measurement dataset should use UTC for cross-device comparison.

For example:

```text
Local time: 2026-12-06 19:20:28
UTC time:   2026-12-06 15:20:28
```

These represent the same instant when the local time zone is UTC+4.

The conversion must account for the actual time-zone configuration and date.

A fixed four-hour subtraction should not be used as a general conversion method for arbitrary locations or dates.

### 7.3 PPS timing

The ZED-F9P provides a pulse-per-second output.

The Raspberry Pi receives this signal through a configured GPIO input.

The Linux kernel exposes the PPS interface as:

```text
/dev/pps0
```

The PPS signal provides a precise physical timing event.

It is distinct from the NMEA messages transmitted through UART.

The NMEA message provides information about the GNSS navigation solution and time.

The PPS pulse provides a physical event that can be timestamped by the computer.

Together, the two sources can support synchronization of the computer clock to GNSS time.

### 7.4 Chrony and system-clock discipline

Chrony is used as the system time synchronization service in the configured timing setup.

The intended arrangement uses GNSS-derived time information and PPS events to discipline the Raspberry Pi system clock.

A PPS reference can provide precise second-boundary timing, while associated GNSS time information identifies the corresponding UTC second.

The quality of the resulting synchronization depends on correct receiver configuration, signal connections, software configuration, and successful clock discipline.

A successful PPS test or a well-disciplined system clock does not automatically prove that every timestamp produced by every acquisition application has the same accuracy.

Application-level timestamping must also be evaluated.

### 7.5 Timestamp association

RF and GNSS records must be associated using a common time reference.

The process requires:

1. Reading or interpreting the RF timestamps.
2. Reading the GNSS timestamps.
3. Converting timestamps to a common time standard.
4. Comparing the timestamps.
5. Selecting or calculating the associated GNSS position.
6. Recording the association information in the combined dataset.

The timestamp difference can be expressed as:

$$
\Delta t = t_{\mathrm{RF}} - t_{\mathrm{GNSS}}
$$

Where:

- $t_{\mathrm{RF}}$ is the RF measurement timestamp.
- $t_{\mathrm{GNSS}}$ is the GNSS timestamp.
- $\Delta t$ is the timestamp difference.

A zero difference at whole-second precision does not establish zero sub-second timing error.

The actual timing resolution and uncertainty depend on the timestamps available and the methods used to generate them.

## 8. RF and GNSS Data Alignment

### 8.1 Purpose of data alignment

The RF receiver measures radio-frequency characteristics but does not independently provide the geographical position of the receiving antenna.

The GNSS receiver provides geographical coordinates but does not measure the RF spectrum.

The two datasets must therefore be associated.

Data alignment is the process of matching RF measurements with corresponding GNSS position records using time information.

The result is a geographically referenced RF dataset.

### 8.2 Alignment workflow

The current processing workflow is:

```text
       RF CSV DATA
            |
            v
     Read RF timestamps
            |
            v
      Normalize time
            |
            |
            +------------------+
                               |
                               v
                        Timestamp matching
                               ^
                               |
            +------------------+
            |
            ^
      GNSS CSV DATA
            |
            v
     Read GNSS timestamps
            |
            v
      Normalize time
            |
            v
      Extract coordinates
            |
            v
      Associate RF and GNSS
            |
            v
      Combined CSV dataset
```

The alignment process uses the timestamp as the association key.

### 8.3 Current alignment implementation

The project includes the Python processing script:

```text
python/align_rf_gnss.py
```

The script processes RF and GNSS acquisition data and produces a combined dataset.

The initial integrated acquisition session demonstrated that the RF and GNSS records could be associated using their whole-second timestamps.

For the session identified as:

```text
20261205_230850
```

the alignment results were:

| Measurement | Result |
|---|---:|
| RF records | 240 |
| Matched RF records | 240 |
| Unmatched RF records | 0 |
| GNSS timestamp difference | 0 seconds at recorded whole-second precision |

The zero-second difference describes the timestamp labels used by the alignment process.

It does not prove that the underlying RF and GNSS measurements were synchronized with zero sub-second error.

### 8.4 Matching strategies

Several methods can be used to associate RF and GNSS measurements.

**Exact timestamp matching**

An RF record is matched to a GNSS record with the same timestamp.

This is straightforward when both datasets use compatible timestamp intervals and formatting.

However, exact matching can fail when records have different update rates or timestamp precision.

**Nearest-timestamp matching**

An RF record is associated with the GNSS record whose timestamp is closest to the RF timestamp.

The time difference should be retained so that the quality of the association can be evaluated.

**Interpolation**

A position can be estimated between two GNSS observations when the RF measurement time falls between their timestamps.

For a simple linear interpolation:

$$
P(t) = P_1 + \frac{t-t_1}{t_2-t_1}(P_2-P_1)
$$

Where:

- $P_1$ and $P_2$ are two position values.
- $t_1$ and $t_2$ are their timestamps.
- $t$ is the RF measurement time.

This expression illustrates linear interpolation of a scalar coordinate component.

For accurate geographical processing, interpolation should be performed using an appropriate coordinate representation and should account for movement, receiver uncertainty, and the measurement interval.

Interpolation does not create new measured GNSS observations. It produces an estimated position.

### 8.5 Association uncertainty

A successful timestamp match does not guarantee that the associated position represents the exact location at which an RF measurement was accumulated.

Potential sources of association uncertainty include:

- GNSS position uncertainty.
- Timestamp uncertainty.
- GNSS update interval.
- RF accumulation duration.
- Frequency-hop duration.
- Receiver movement.
- Processing delay.
- Differences between measurement time and file-writing time.

These factors must be considered when interpreting the resulting geographical RF measurements.

## 9. CSV Data Structure and Data Integrity

### 9.1 Why CSV is used

Comma-separated values (CSV) provide a simple and widely supported format for storing measurement records.

CSV files can be read by:

- Python.
- Spreadsheet applications.
- Statistical analysis software.
- QGIS.
- Other data-processing tools.

The format is suitable for the project's initial acquisition and analysis workflow.

### 9.2 Raw and processed data

The project distinguishes between raw acquisition output and processed datasets.

**Raw data**

Raw data consists of the original files generated by the acquisition devices or acquisition software.

Examples include:

```text
data/gnss/
data/
```

The exact directory depends on the experiment and acquisition script.

**Processed data**

Processed data is generated from the original records.

Examples include:

- Cleaned GNSS datasets.
- RF/GNSS aligned datasets.
- Analysis outputs.
- Statistical summaries.
- Frequency-domain results.

Processed files should not silently replace the original acquisition files.

Keeping both allows later verification and reprocessing.

### 9.3 Combined dataset

A combined RF/GNSS dataset associates each RF measurement record with geographical and timing information.

A conceptual record may contain:

| Field | Description |
|---|---|
| RF timestamp | Timestamp associated with the RF record |
| GNSS timestamp | Timestamp of the associated GNSS solution |
| GNSS time difference | Difference between the two recorded timestamps |
| Latitude | Associated geographical latitude |
| Longitude | Associated geographical longitude |
| Altitude | Associated receiver-reported altitude |
| Frequency information | RF frequency or frequency-bin information |
| Power measurement | Receiver-reported RF power value |
| Experiment identifier | Identification of the acquisition session |

The exact column names and available fields depend on the acquisition and alignment scripts.

The original RF and GNSS records should remain available for checking the combined dataset.

### 9.4 Data validation

Data validation helps identify incomplete, inconsistent, or incorrectly formatted records.

The platform should check:

- Whether files exist and can be opened.
- Whether CSV headers are present.
- Whether timestamps can be parsed.
- Whether required numerical fields contain valid values.
- Whether latitude and longitude are within valid geographical ranges.
- Whether timestamps are duplicated unexpectedly.
- Whether records are missing.
- Whether RF and GNSS timestamps use the same time standard.
- Whether the number of input and output records is consistent with the processing method.

A valid latitude must satisfy:

$$
-90^\circ \leq \phi \leq 90^\circ
$$

A valid longitude must satisfy:

$$
-180^\circ \leq \lambda \leq 180^\circ
$$

Where:

- $\phi$ represents latitude.
- $\lambda$ represents longitude.

These range checks identify invalid coordinate values but do not establish positional accuracy.

### 9.5 Missing and invalid records

Missing data can occur for several reasons:

- GNSS receiver has not obtained a valid fix.
- Serial communication is interrupted.
- RF acquisition process fails.
- USB device disconnects.
- A CSV record is incomplete.
- A timestamp cannot be interpreted.
- Processing encounters invalid input.

The software should distinguish between a missing measurement and a measured value of zero.

For example, a missing RF measurement must not be interpreted as a zero-power signal.

Similarly, an unavailable GNSS position must not be replaced with an assumed coordinate.

### 9.6 Data traceability

Each experiment should preserve enough information to identify how its data was produced.

Useful metadata includes:

- Experiment identifier.
- Acquisition date and time.
- Device configuration.
- GNSS interface and communication rate.
- RF frequency range.
- SDR sample rate.
- FFT configuration.
- Receiver gain.
- Reporting interval.
- Acquisition duration.
- Software version or script identification.
- Processing method.

This information supports reproducibility and comparison between experiments.

## 10. Acquisition Software and Processing Responsibilities

### 10.1 Role of Python

Python provides the main software environment for acquisition coordination and data processing.

Its responsibilities can include:

- Reading GNSS serial data.
- Starting and monitoring RF acquisition.
- Organizing acquisition files.
- Interpreting timestamps.
- Validating measurement records.
- Aligning RF and GNSS data.
- Generating processed CSV files.
- Producing analysis outputs.

Not every responsibility is necessarily implemented in one program.

Separating acquisition, alignment, and analysis into different scripts makes the software easier to maintain and test.

### 10.2 Acquisition control

An acquisition controller coordinates the collection process.

A typical acquisition workflow is:

1. Initialize the acquisition environment.
2. Check that the GNSS receiver is available.
3. Check that the SDR is available.
4. Configure the measurement parameters.
5. Start GNSS data collection.
6. Start RF scanning.
7. Monitor acquisition processes.
8. Save measurement files.
9. Record experiment metadata.
10. Validate the output files.

The actual implementation may use separate processes or scripts for individual devices.

### 10.3 Separation of acquisition and processing

Acquisition and processing are different engineering operations.

Acquisition collects observations from the hardware.

Processing interprets, validates, transforms, and combines those observations.

Keeping these responsibilities separate has several advantages:

- Raw measurements remain available.
- Processing can be repeated without collecting new data.
- Errors can be isolated more easily.
- Different alignment methods can be tested.
- Analysis scripts can be developed independently of the hardware.

For these reasons, the platform maintains separate acquisition and processing stages.

## 11. Error Handling and Reliability

### 11.1 Hardware communication errors

The acquisition system depends on reliable communication with the GNSS receiver and SDR.

Possible failures include:

- Serial port unavailable.
- Incorrect serial communication settings.
- USB disconnection.
- SDR device not detected.
- Permission errors.
- Device access conflicts.
- Unexpected process termination.

Software should detect these conditions and report them clearly.

### 11.2 Process monitoring

Longer acquisition sessions should not rely solely on the assumption that a process is still running.

Useful monitoring information includes:

- Process status.
- Acquisition start time.
- Acquisition end time.
- Exit status.
- Standard output.
- Error output.
- Number of records produced.

Log files help identify the cause of failed or incomplete acquisition sessions.

### 11.3 Storage reliability

Measurement files should be written to organized project directories.

For longer experiments, storage capacity must be considered before acquisition begins.

The system should avoid overwriting earlier experimental data unintentionally.

A completed acquisition should be checked for:

- File existence.
- File size.
- Readable CSV structure.
- Expected record count.
- Valid timestamps.
- Successful closure of output files.

### 11.4 Repeatability

A repeatable acquisition process should use documented measurement settings.

For example, two stationary GNSS experiments should record their acquisition duration, receiver configuration, update interval, and environmental conditions.

Likewise, RF experiments should record their frequency range, gain, sampling rate, FFT settings, antenna configuration, and reporting interval.

Without this information, differences between experiments may be difficult to interpret.

## 12. Transfer and Analysis on the Ubuntu Workstation

### 12.1 Separation of computing environments

The project uses two main computing environments.

The Raspberry Pi is responsible for hardware acquisition and initial processing.

The Ubuntu workstation is used for more extensive analysis and visualization.

This division is practical because the Pi is a compact embedded computer, while the workstation provides a more convenient environment for plotting, geospatial processing, and larger analysis tasks.

### 12.2 Data transfer

Acquisition files can be transferred from the Raspberry Pi to Ubuntu using network-based file transfer or removable storage.

The transferred files should retain their original names and directory organization.

After transfer, file integrity can be checked by comparing files or using cryptographic checksums.

For example:

```bash
sha256sum filename.csv
```

The checksum generated on the source computer can be compared with the checksum generated on the destination computer.

Matching checksums provide evidence that the transferred file contents are identical.

### 12.3 Analysis workflow

A typical analysis workflow is:

```text
Raspberry Pi acquisition
          |
          v
Raw GNSS and RF files
          |
          v
Timestamp alignment
          |
          v
Combined CSV dataset
          |
          v
Transfer to Ubuntu
          |
          v
Python analysis
          |
          v
Plots and statistical results
          |
          v
QGIS visualization
```

Python can be used to examine the numerical properties of the data before it is imported into QGIS.

This includes checking coordinate ranges, timestamp intervals, measurement distributions, and missing records.

## 13. Current Implementation Status

The platform has progressed beyond a conceptual design and has demonstrated several practical acquisition and processing operations.

### 13.1 Implemented components

| Component | Current status |
|---|---|
| Raspberry Pi acquisition computer | Operational |
| Headless Linux environment | Operational |
| ZED-F9P UART communication | Tested |
| GNSS NMEA acquisition | Tested |
| GNSS PPS interface | Configured and tested |
| Linux PPS device | Available as `/dev/pps0` |
| Chrony GNSS/PPS timing setup | Configured and previously tested |
| RTL-SDR USB communication | Operational |
| `rtl_power` spectrum scanning | Tested |
| GNSS CSV acquisition | Demonstrated |
| RF CSV acquisition | Demonstrated |
| RF/GNSS timestamp alignment | Demonstrated |
| Combined CSV generation | Demonstrated |
| Stationary GNSS analysis | Completed |
| Ubuntu-based plotting | Demonstrated |
| QGIS point visualization | Demonstrated |

The status table describes the project configuration and tests performed. It does not imply that every component has been validated for all operating conditions.

### 13.2 Integrated RF/GNSS experiment

The initial integrated experiment demonstrated that RF and GNSS measurements could be collected and associated through timestamps.

The session produced:

- 240 RF records.
- 30 RF reporting events.
- Eight frequency-segment records per reporting event.
- 34 valid GNSS fixes.
- 240 matched RF records in the aligned output.
- No unmatched RF records in that alignment result.

The matching was based on recorded whole-second timestamps.

The experiment demonstrated functional data integration but did not establish sub-second measurement synchronization or calibrated RF power accuracy.

### 13.3 Stationary GNSS characterization

A separate ten-minute stationary GNSS experiment was completed.

The experiment collected 600 valid GNSS fixes at one-second intervals.

The dataset was used to investigate:

- Position dispersion.
- North-south and east-west displacement.
- Distance from the mean position.
- Receiver-reported uncertainty.
- Temporal autocorrelation.
- Frequency-domain characteristics of position variation.

The experiment provides a baseline for understanding the behavior of the GNSS receiver under stationary conditions.

It does not establish absolute positioning accuracy because a surveyed reference position was not used.

### 13.4 Current limitations

The current platform has several limitations:

1. The initial integrated alignment uses whole-second timestamp labels.
2. Sub-second RF-to-GNSS association accuracy has not yet been established.
3. Sequential frequency scanning means different RF segments are not measured simultaneously.
4. The RF receiver has not been fully calibrated for traceable absolute power measurements.
5. Mobile RF acquisition and spatial validation remain future development tasks.
6. GNSS position variation under stationary conditions does not independently establish absolute accuracy.
7. The current workflow does not provide a complete raw I/Q recording and processing pipeline.

These limitations define the next engineering tasks rather than invalidating the existing experiments.

## 14. Future Software and Data Processing Development

The platform can be extended in several directions.

### 14.1 Automated acquisition controller

A more integrated Python controller could coordinate GNSS and RF acquisition through a common experiment configuration.

The controller could:

- Initialize devices.
- Verify receiver availability.
- Configure acquisition parameters.
- Start and stop acquisition processes.
- Monitor process health.
- Record experiment metadata.
- Detect incomplete output.
- Produce a standardized experiment directory.

### 14.2 Improved timing association

Future development should investigate more precise timestamp association.

Possible improvements include:

- Recording higher-resolution timestamps.
- Evaluating application-level timestamp behavior.
- Comparing GNSS navigation timestamps with PPS events.
- Measuring RF acquisition timing.
- Characterizing timing offsets and jitter.
- Associating measurements with GNSS positions using an explicit time tolerance.
- Testing position interpolation during movement.

The purpose is to establish the relationship between the actual measurement interval and the geographical position associated with that measurement.

### 14.3 Improved data formats

CSV is suitable for the current project, but larger datasets may benefit from additional storage formats.

Possible future options include:

- SQLite for structured local databases.
- GeoPackage for spatial datasets.
- Parquet for efficient analytical storage.
- HDF5 for larger scientific datasets and multidimensional measurements.

The original acquisition files should remain preserved even if additional storage formats are introduced.

### 14.4 Mobile acquisition

A major future objective is to operate the platform while moving.

Mobile acquisition will require additional attention to:

- GNSS update rate.
- RF measurement duration.
- Frequency-hop timing.
- Receiver speed.
- Antenna position and orientation.
- Data gaps.
- Time synchronization.
- Spatial association uncertainty.

A mobile experiment should begin with a controlled route and documented acquisition settings.

### 14.5 Automated quality control

Future software could automatically generate a quality report for every acquisition session.

Such a report could include:

- Total acquisition duration.
- Number of GNSS records.
- Number of RF records.
- Missing-record count.
- Duplicate timestamps.
- GNSS fix availability.
- Timestamp differences.
- RF measurement range.
- Device errors.
- File integrity information.

This would make experimental validation more consistent.

## 15. Conclusion

The data acquisition and processing subsystem connects the platform's hardware components with its analytical objectives.

The Raspberry Pi provides a centralized computing environment for GNSS and RF acquisition. The ZED-F9P supplies geographical positioning and GNSS time information, while the RTL-SDR provides frequency-dependent RF measurements.

Python software supports acquisition coordination, timestamp handling, data validation, and RF/GNSS alignment.

The resulting datasets can be transferred to an Ubuntu workstation for statistical analysis and geographical visualization using QGIS.

The integrated acquisition experiment demonstrated that RF and GNSS records could be combined using their recorded timestamps. The stationary GNSS experiment also demonstrated the platform's ability to collect and analyze a longer sequence of navigation observations.

However, functional data alignment should not be confused with proof of precise sub-second synchronization. Likewise, receiver-reported RF power values should not be treated as calibrated absolute measurements without appropriate calibration.

The next stages of development will focus on improving timing characterization, automating acquisition, strengthening data validation, and extending the platform toward mobile RF and GNSS surveys.

The resulting system provides a foundation for geographically referenced RF measurement, spectrum analysis, and future mobile radio-environment investigations.
