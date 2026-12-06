
# EXPERIMENT 02
# Stationary GNSS Position Stability and Temporal Analysis

**Project:** Mobile RF and GNSS Data Acquisition Platform  
**Experiment:** 02 — Stationary GNSS Characterization  
**Date:** 6 December 2026  
**Duration:** 600 seconds (10 minutes)  
**Sampling interval:** 1 second  
**Number of observations:** 600  

---

## 1. Introduction

### 1.1 Background

Global Navigation Satellite Systems (GNSS) provide position, velocity and timing information using signals transmitted by navigation satellites.

Although a GNSS receiver may remain physically stationary, its estimated position can vary over time. These variations are important when GNSS is used in mobile data acquisition, geospatial mapping, navigation and sensor fusion applications.

In this experiment, a u-blox ZED-F9P receiver was used to investigate the temporal behaviour of GNSS position estimates while its antenna remained stationary.

The experiment examines horizontal position dispersion, altitude variation, receiver-reported uncertainty, temporal correlation and frequency-domain characteristics.

### 1.2 Objectives

The main objectives were:

1. Acquire a continuous ten-minute GNSS dataset at approximately 1 Hz.
2. Measure horizontal position variation while the antenna remains stationary.
3. Examine north-south and east-west displacement relative to the mean position.
4. Investigate altitude variation and receiver-reported uncertainty.
5. Determine whether consecutive GNSS position estimates are temporally correlated.
6. Apply detrending and autocorrelation analysis to investigate temporal dependence.
7. Apply Fast Fourier Transform (FFT) analysis to examine the frequency content of position variations.
8. Establish a baseline for understanding GNSS behaviour in the mobile RF and GNSS data acquisition platform.

---

## 2. Experimental Setup

### 2.1 Hardware

| Component | Description |
|---|---|
| Processing platform | Raspberry Pi 4 Model B, 4 GB RAM |
| GNSS receiver | u-blox ZED-F9P |
| GNSS interface | UART |
| GNSS communication | NMEA 0183 |
| UART baud rate | 38400 |
| Acquisition software | Python |
| Analysis computer | Ubuntu PC |

### 2.2 Experimental Configuration

The ZED-F9P receiver was connected to the Raspberry Pi through its UART interface.

The GNSS antenna was placed in a stationary position throughout the ten-minute acquisition period.

The Raspberry Pi collected GNSS observations through the GPSD service using a Python acquisition program.

The collected data was subsequently transferred to the Ubuntu computer for numerical analysis and visualization.

### 2.3 Data Acquisition

The experiment collected 600 valid GNSS position observations.

The acquisition program used the GNSS UTC timestamp to identify unique observations and retained valid three-dimensional position fixes.

The dataset covered the following UTC interval:

- Start: 2026-12-06 15:20:28 UTC
- End: 2026-12-06 15:30:27 UTC
- Duration: 600 seconds
- Expected sampling interval: 1 second

The resulting dataset contained 600 unique timestamps with no missing values and no irregular one-second intervals.

### 2.4 Recorded Parameters

The original dataset contained:

| Parameter | Description |
|---|---|
| GNSS UTC timestamp | Time associated with the GNSS observation |
| Latitude | Geographic latitude in decimal degrees |
| Longitude | Geographic longitude in decimal degrees |
| Altitude HAE | Height above the WGS 84 ellipsoid |
| Altitude MSL | Height above mean sea level |
| EPH | Receiver-reported horizontal position uncertainty estimate |
| EPV | Receiver-reported vertical position uncertainty estimate |
| Speed | Receiver-reported ground speed |

---

---

## 3. Mathematical Methodology

### 3.1 Mean Geographic Position

The mean latitude and longitude were calculated from the 600 recorded GNSS observations.

The mean latitude is:

\[
\bar{\phi}=\frac{1}{N}\sum_{i=1}^{N}\phi_i
\]

The mean longitude is:

\[
\bar{\lambda}=\frac{1}{N}\sum_{i=1}^{N}\lambda_i
\]

Where:

- \(N\) is the number of observations.
- \(\phi_i\) is the latitude of observation \(i\).
- \(\lambda_i\) is the longitude of observation \(i\).

For this experiment:

- Mean latitude: 53.211550647°
- Mean longitude: 50.174920041°

### 3.2 Conversion to Local Horizontal Displacement

Geographic coordinates were converted into local north and east displacement relative to the mean position.

For a small geographic area, the local tangent-plane approximation is:

North displacement:

\[
N_i=R(\phi_i-\bar{\phi})
\]

East displacement:

\[
E_i=R\cos(\bar{\phi})(\lambda_i-\bar{\lambda})
\]

Where:

- \(R\) is the approximate Earth radius.
- Angles are expressed in radians.
- \(N_i\) represents north-south displacement in metres.
- \(E_i\) represents east-west displacement in metres.

This approximation is suitable for the small distances involved in this stationary experiment.

### 3.3 Horizontal Distance from Mean Position

The horizontal distance of each position estimate from the mean position was calculated using:

\[
D_i=\sqrt{N_i^2+E_i^2}
\]

This provides a measure of the horizontal spread of the recorded position estimates.

### 3.4 Position Dispersion

The mean horizontal distance from the mean position is:

\[
\bar{D}=\frac{1}{N}\sum_{i=1}^{N}D_i
\]

The maximum horizontal distance is:

\[
D_{\max}=\max(D_i)
\]

North and east standard deviations were also calculated to characterize the spread along each horizontal axis.

These quantities describe the dispersion of the recorded estimates. They do not independently establish absolute positioning accuracy.

### 3.5 Linear Trend Analysis

A linear model was fitted separately to the north and east displacement time series:

\[
x(t)=at+b
\]

Where:

- \(x(t)\) is displacement.
- \(t\) is elapsed time.
- \(a\) is the estimated linear trend.
- \(b\) is the intercept.

The trend was used to examine gradual changes in the estimated position over the observation period.

### 3.6 Autocorrelation Analysis

Autocorrelation measures the relationship between observations separated by a time lag.

For a mean-centred displacement series \(x_t\), the autocorrelation estimate used was:

\[
R(k)=
\frac{\sum_{t=k}^{N-1}x_t x_{t-k}}
{\sum_{t=0}^{N-1}x_t^2}
\]

Where:

- \(k\) is the time lag in samples.
- \(N\) is the number of observations.
- The sampling interval is one second.

At this sampling rate, a lag of 10 corresponds to a separation of 10 seconds.

The analysis was performed on both the original mean-centred series and the series after removal of a fitted linear trend.

### 3.7 Frequency-Domain Analysis Using FFT

The Fast Fourier Transform (FFT) was applied to investigate how displacement variation was distributed across different frequencies.

Before applying the FFT:

1. A linear trend was fitted and removed from each displacement series.
2. A Hann window was applied to reduce spectral leakage.
3. The real-valued FFT was calculated.
4. A single-sided amplitude spectrum was produced.

The frequency resolution is:

\[
\Delta f=\frac{f_s}{N}
\]

Where:

- \(f_s\) is the sampling frequency.
- \(N\) is the number of samples.

For this experiment:

\[
f_s=1\text{ Hz}
\]

\[
N=600
\]

Therefore:

\[
\Delta f=\frac{1}{600}
=0.001667\text{ Hz}
\]

The Nyquist frequency is:

\[
f_N=\frac{f_s}{2}=0.5\text{ Hz}
\]

The period corresponding to a non-zero frequency is:

\[
T=\frac{1}{f}
\]

The resulting amplitude spectrum describes the frequency content of the detrended position variations. It does not by itself identify the physical cause of those variations.

---

---

## 4. Experimental Results

### 4.1 Dataset Validation

The acquired dataset was checked for completeness and timestamp consistency.

| Parameter | Result |
|---|---:|
| Total observations | 600 |
| Unique timestamps | 600 |
| Missing values | 0 |
| Irregular sampling intervals | 0 |
| Sampling interval | 1 second |
| Acquisition duration | 600 seconds |

The dataset covered a continuous ten-minute observation period.

### 4.2 Mean Position

The calculated mean geographic position was:

| Parameter | Value |
|---|---:|
| Mean latitude | 53.211550647° |
| Mean longitude | 50.174920041° |

This mean position was used as the reference for calculating local north and east displacement.

### 4.3 Horizontal Position Dispersion

The horizontal displacement analysis produced the following results:

| Measurement | Result |
|---|---:|
| Mean horizontal distance from mean | 0.877 m |
| Maximum horizontal distance from mean | 2.061 m |
| Minimum horizontal distance from mean | 0.202 m |
| North-south range | 2.987 m |
| East-west range | 2.389 m |
| North standard deviation | 0.755 m |
| East standard deviation | 0.658 m |

Although the antenna remained stationary, the calculated GNSS positions varied around the mean geographic position.

The results demonstrate measurable variation in the receiver's position estimates during stationary operation.

The measured dispersion should not be interpreted as absolute positioning error because no independently surveyed reference position was available.

### 4.4 Temporal Position Variation

The first-to-last displacement was:

| Parameter | Result |
|---|---:|
| North endpoint change | +1.503 m |
| East endpoint change | -0.289 m |
| First-to-last horizontal displacement | 1.530 m |
| North linear trend | +0.112 m/min |
| East linear trend | -0.040 m/min |
| Combined trend rate | 0.119 m/min |

The position estimates exhibited gradual changes over the observation period.

Because the antenna was stationary, these changes represent variation in the estimated coordinates rather than confirmed physical antenna movement.

### 4.5 Altitude Variation

| Measurement | HAE | MSL |
|---|---:|---:|
| Mean altitude | 122.790 m | 129.190 m |
| Observed range | 3.200 m | 3.200 m |

The vertical position estimates also varied during the experiment.

The altitude variation indicates that stationary horizontal positioning tests should be complemented by vertical stability analysis when evaluating GNSS performance.

### 4.6 Receiver-Reported Uncertainty

The receiver reported the following uncertainty estimates:

| Parameter | Mean | Maximum |
|---|---:|---:|
| EPH | 18.759 m | 26.220 m |
| EPV | 27.101 m | 34.040 m |

The receiver-reported horizontal and vertical uncertainty estimates were substantially larger than the observed horizontal dispersion.

These values represent receiver-reported uncertainty indicators. They are not direct measurements of actual positioning error and should not be treated as formal confidence intervals without reference to the receiver's specification.

### 4.7 Reported Ground Speed

| Measurement | Result |
|---|---:|
| Mean reported speed | 0.039 m/s |
| Maximum reported speed | 0.169 m/s |

Although the antenna was stationary, the receiver occasionally reported non-zero ground speed.

This is consistent with the broader observation that a stationary GNSS receiver can produce varying navigation estimates.

---

---

## 5. Temporal Correlation Analysis

### 5.1 Original Autocorrelation Results

Autocorrelation analysis was performed to investigate whether consecutive GNSS position estimates behaved independently.

The results showed strong positive autocorrelation in both horizontal displacement components.

| Lag (seconds) | North ACF | East ACF |
|---:|---:|---:|
| 0 | 1.0000 | 1.0000 |
| 1 | 0.9973 | 0.9962 |
| 2 | 0.9940 | 0.9916 |
| 5 | 0.9813 | 0.9743 |
| 10 | 0.9515 | 0.9364 |
| 15 | 0.9126 | 0.8894 |
| 30 | 0.7660 | 0.7511 |
| 45 | 0.6110 | 0.6367 |
| 60 | 0.4280 | 0.5010 |

The autocorrelation remained positive even at a lag of 60 seconds.

This indicates that nearby position estimates were strongly related in time rather than behaving as independent random observations.

### 5.2 Detrended Autocorrelation

A second analysis was performed after removing the fitted linear trend from the north and east displacement series.

| Lag (seconds) | North original | North detrended | East original | East detrended |
|---:|---:|---:|---:|---:|
| 1 | 0.9973 | 0.9986 | 0.9962 | 0.9962 |
| 2 | 0.9940 | 0.9965 | 0.9916 | 0.9915 |
| 5 | 0.9813 | 0.9869 | 0.9743 | 0.9742 |
| 10 | 0.9515 | 0.9608 | 0.9364 | 0.9367 |
| 15 | 0.9126 | 0.9240 | 0.8894 | 0.8909 |
| 30 | 0.7660 | 0.7756 | 0.7511 | 0.7589 |
| 45 | 0.6110 | 0.5961 | 0.6367 | 0.6405 |
| 60 | 0.4280 | 0.3820 | 0.5010 | 0.5000 |

Removing the linear trend did not eliminate the strong positive autocorrelation.

This indicates that the observed temporal dependence cannot be explained solely by the fitted linear trend.

Other slow variations and receiver-related processes may contribute, but this experiment does not establish their individual causes.

### 5.3 Engineering Interpretation

The strong temporal correlation has important implications for mobile GNSS data acquisition.

A sequence of 600 observations does not necessarily represent 600 statistically independent position measurements.

In a mobile RF mapping system, consecutive GNSS positions may therefore contain correlated errors or variations.

This is important when designing:

- Position filtering algorithms.
- GNSS and inertial sensor fusion.
- Spatial sampling strategies.
- Position uncertainty models.
- Geospatial RF measurement systems.

The results establish the need to consider temporal dependence when processing GNSS measurements.

---

## 6. Frequency-Domain Analysis

### 6.1 FFT Configuration

The north and east displacement series were independently analysed using the Fast Fourier Transform.

The analysis used:

| Parameter | Value |
|---|---:|
| Number of samples | 600 |
| Sampling frequency | 1 Hz |
| Frequency resolution | 0.001667 Hz |
| Nyquist frequency | 0.5 Hz |
| Window function | Hann |
| Trend removal | Linear detrending |

### 6.2 North Displacement Spectrum

The ten largest non-zero frequency components in the north displacement spectrum were:

| Frequency (Hz) | Period (s) | Amplitude (m) |
|---:|---:|---:|
| 0.00333 | 300.00 | 0.90257 |
| 0.00167 | 600.00 | 0.86125 |
| 0.00500 | 200.00 | 0.60349 |
| 0.00667 | 150.00 | 0.26691 |
| 0.01333 | 75.00 | 0.10431 |

The largest spectral amplitude occurred at approximately 0.00333 Hz, corresponding to a period of 300 seconds.

### 6.3 East Displacement Spectrum

The ten largest non-zero frequency components in the east displacement spectrum were:

| Frequency (Hz) | Period (s) | Amplitude (m) |
|---:|---:|---:|
| 0.00167 | 600.00 | 0.95623 |
| 0.00333 | 300.00 | 0.81747 |
| 0.00667 | 150.00 | 0.18336 |
| 0.00500 | 200.00 | 0.14178 |
| 0.00833 | 120.00 | 0.09478 |

The largest spectral amplitude occurred at approximately 0.00167 Hz, corresponding to a period of 600 seconds.

### 6.4 Frequency-Domain Interpretation

Both horizontal displacement components contained substantial low-frequency spectral energy.

The dominant components occurred at long periods relative to the one-second sampling interval.

However, the 600-second component corresponds to the first non-zero frequency bin of the ten-minute dataset. It spans approximately the entire observation window and cannot establish a repeating ten-minute oscillation.

Similarly, the 300-second component is represented by only about two cycles during the experiment.

These components should therefore be interpreted as dominant low-frequency variations within the recorded dataset, rather than confirmed periodic behaviour.

A longer stationary observation would be required to investigate whether these low-frequency characteristics persist over time.

---

---

## 7. Experimental Visualizations

All figures were generated from the acquired GNSS dataset using Python and Matplotlib.

The visualizations provide complementary views of horizontal position variation, temporal behaviour, receiver-reported uncertainty and frequency-domain characteristics.

### Figure 1 — North Displacement Over Time

![North displacement](figures/01_north_displacement.png)

This figure illustrates north-south displacement relative to the calculated mean position throughout the ten-minute stationary experiment.

The variations demonstrate that the receiver's estimated north coordinate changed over time despite the stationary antenna.

### Figure 2 — East Displacement Over Time

![East displacement](figures/02_east_displacement.png)

This figure shows east-west displacement relative to the mean position.

The time series provides an additional view of horizontal position variation along the east-west axis.

### Figure 3 — Horizontal Position Scatter

![Horizontal position scatter](figures/03_horizontal_scatter.png)

This figure presents the north and east displacement components together.

The resulting distribution illustrates the horizontal spatial spread of the receiver's estimated positions during stationary operation.

### Figure 4 — Distance from Mean Position

![Distance from mean](figures/04_distance_from_mean.png)

This figure shows the horizontal distance of each position estimate from the calculated mean position.

The observed distances ranged from approximately 0.202 m to 2.061 m.

### Figure 5 — Receiver-Reported Uncertainty

![Receiver uncertainty](figures/05_receiver_uncertainty.png)

This figure presents the receiver-reported horizontal and vertical uncertainty indicators over time.

The values provide insight into how the receiver's own uncertainty estimates varied throughout the experiment.

They should not be interpreted as direct measurements of actual positioning error.

### Figure 6 — North Displacement Frequency Spectrum

![North frequency spectrum](figures/06_north_frequency_spectrum.png)

This figure presents the single-sided FFT amplitude spectrum of the detrended north displacement series.

The largest non-zero spectral component occurred at approximately 0.00333 Hz, with an amplitude of 0.90257 m.

### Figure 7 — East Displacement Frequency Spectrum

![East frequency spectrum](figures/07_east_frequency_spectrum.png)

This figure presents the single-sided FFT amplitude spectrum of the detrended east displacement series.

The largest non-zero spectral component occurred at approximately 0.00167 Hz, with an amplitude of 0.95623 m.

---

---

## 8. Engineering Discussion

The experiment demonstrated that a stationary GNSS receiver can produce position estimates that vary over time.

The horizontal displacement analysis identified measurable position dispersion, while the temporal analysis revealed strong positive autocorrelation between consecutive observations.

Detrending did not eliminate this autocorrelation, indicating that the observed temporal dependence was not explained solely by a linear position trend.

The FFT analysis identified substantial low-frequency components in both horizontal displacement series. However, the limited ten-minute observation period does not establish that these components represent stable periodic oscillations.

These findings are relevant to mobile RF and GNSS data acquisition because the geographic coordinates associated with RF measurements may contain time-dependent positioning variations.

The experiment therefore provides a baseline for evaluating GNSS behaviour before introducing mobile measurements, RF mapping and additional sensor systems.

## 9. Experimental Limitations

The following limitations should be considered when interpreting the results:

1. **No surveyed reference position:** Absolute GNSS positioning accuracy could not be established.
2. **Limited observation duration:** Ten minutes is insufficient to characterize long-term GNSS behaviour or confirm the persistence of low-frequency spectral components.
3. **Single observation environment:** The experiment represents one stationary measurement setup and cannot characterize all operating environments.
4. **Receiver-reported uncertainty:** EPH and EPV are receiver-generated estimates rather than independently measured errors.
5. **No independent motion reference:** The experiment did not use an external reference instrument to verify the antenna's physical position.
6. **Frequency analysis limitations:** The low-frequency FFT peaks are based on a finite observation window and should not be treated as proof of periodic motion.
7. **Autocorrelation methodology:** The reported ACF values use a simple mean-centred estimator. They are descriptive and are not accompanied by statistical confidence intervals.

## 10. Recommendations for Future Experiments

The following investigations are recommended:

### 10.1 Extended Stationary GNSS Observation

Repeat the stationary experiment for 30–60 minutes or longer.

The objective is to investigate whether the observed temporal correlation and low-frequency spectral characteristics persist over longer observation periods.

### 10.2 GNSS Timing Characterization

Investigate the relationship between GNSS UTC timestamps, receiver measurement timing and the physical PPS signal.

This will support more precise synchronization between GNSS observations and RF measurements.

### 10.3 Mobile GNSS Characterization

Perform a controlled movement experiment to examine position variation under dynamic conditions.

Compare the GNSS trajectory with an independently established reference where possible.

### 10.4 RF and GNSS Integration

Combine GNSS position observations with RTL-SDR spectrum measurements.

Investigate the effect of GNSS temporal behaviour on the geographic assignment of RF measurements.

### 10.5 GNSS Filtering and Sensor Fusion

Investigate suitable filtering approaches for reducing position variation and improving the consistency of mobile geospatial measurements.

Potential future investigations include moving-average filtering, Kalman filtering and integration with inertial sensors.

---

## 11. Conclusion

A ten-minute stationary GNSS characterization experiment was successfully conducted using a u-blox ZED-F9P receiver connected to a Raspberry Pi 4B.

A total of 600 valid position observations were acquired at one-second intervals.

The analysis quantified horizontal position dispersion, altitude variation, receiver-reported uncertainty, temporal trends, autocorrelation and frequency-domain characteristics.

The results demonstrated that GNSS position estimates can exhibit substantial temporal dependence and low-frequency variation even when the antenna remains stationary.

The experiment establishes a useful baseline for understanding GNSS position behaviour in the Mobile RF and GNSS Data Acquisition Platform.

Future work will extend the observation duration, investigate timing performance and evaluate the integration of GNSS positioning with RF spectrum measurements.

---

**End of Experiment 02 Report**
