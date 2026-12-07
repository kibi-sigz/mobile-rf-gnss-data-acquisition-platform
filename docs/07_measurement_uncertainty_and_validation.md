# 07 — Measurement Uncertainty and Validation

## 1. Introduction

Measurement uncertainty and validation are fundamental aspects of experimental engineering.

A measurement system does not produce perfectly exact values. Every measurement is affected by limitations associated with the sensor, instrument, environment, signal processing, timing, and measurement procedure.

The Mobile RF and GNSS Data Acquisition Platform combines two measurement systems with different characteristics:

- A u-blox ZED-F9P GNSS receiver, which estimates geographical position and provides navigation-related information.
- An RTL-SDR receiver, which measures radio-frequency signal characteristics through software-based spectrum analysis.

The platform also associates RF measurements with geographical positions using timestamps.

Consequently, the reliability of the final dataset depends on more than the individual performance of the GNSS receiver and SDR. It also depends on the quality of their timing association, data processing, calibration, and experimental procedures.

The objectives of this chapter are to explain:

- Measurement uncertainty and measurement error.
- GNSS positional uncertainty.
- RF measurement uncertainty.
- Timing and spatial association uncertainty.
- Calibration and repeatability.
- Experimental validation methods.
- The results and limitations of the platform's completed experiments.
- Future validation requirements.

The central principle is that a measurement result should be interpreted in relation to its uncertainty, measurement conditions, and validation evidence.

## 2. Fundamentals of Measurement Uncertainty

### 2.1 What is measurement uncertainty?

Measurement uncertainty describes the doubt associated with a measurement result.

A measurement is an estimate of a physical quantity rather than an infinitely precise representation of its true value.

For example, a GNSS receiver may report a geographical position to several decimal places. The number of decimal places does not establish that the receiver knows its physical location with equivalent precision.

Likewise, an SDR may report RF power values with several decimal places without having been calibrated to establish traceable absolute power accuracy.

Measurement uncertainty must therefore be evaluated independently of the numerical resolution of the displayed result.

### 2.2 Measurement error

Measurement error is the difference between a measured value and a reference value.

For a measured quantity:

$$
e = x_m - x_{\mathrm{ref}}
$$

Where:

- $e$ is the measurement error.
- $x_m$ is the measured value.
- $x_{\mathrm{ref}}$ is the reference value.

A reference value must be available to calculate the error.

For example, evaluating the absolute horizontal error of a GNSS receiver requires a sufficiently accurate reference position.

Without a reference position, the variation of the receiver's reported coordinates can be analyzed, but absolute position error cannot be directly established.

### 2.3 Precision and accuracy

Precision and accuracy describe different measurement properties.

**Precision** concerns the agreement between repeated measurements.

**Accuracy** concerns the closeness of a measurement result to the true or reference value.

A receiver may produce tightly clustered positions that are consistently displaced from the actual antenna location.

Such a result may demonstrate good repeatability without establishing high absolute accuracy.

Conversely, individual measurements may be distributed around a reference position while exhibiting considerable variation.

The distinction is important when interpreting stationary GNSS experiments.

### 2.4 Repeatability and reproducibility

Repeatability describes agreement between measurements collected under similar conditions, using the same measurement system and procedure over a short period.

Reproducibility describes agreement when relevant conditions change, such as the operator, equipment, location, or measurement procedure.

For the platform:

- Repeating a stationary GNSS experiment at the same antenna location can evaluate repeatability.
- Repeating an RF survey with different antenna configurations can investigate the effect of measurement setup.
- Repeating an experiment on different days can help identify changes associated with environmental and satellite conditions.

These tests should document which conditions were held constant and which were changed.

## 3. Sources of GNSS Measurement Uncertainty

### 3.1 GNSS positioning uncertainty

GNSS positioning depends on satellite signals received by the antenna.

The receiver estimates its position from satellite observations and a mathematical navigation solution.

The estimated position is affected by several error sources.

Important contributors include:

- Satellite orbit uncertainty.
- Satellite clock uncertainty.
- Ionospheric delay.
- Tropospheric delay.
- Multipath.
- Receiver measurement noise.
- Satellite geometry.
- Antenna characteristics.
- Signal obstruction and interference.

The magnitude of these effects depends on the receiver, satellite configuration, environment, correction services, and operating conditions.

### 3.2 Satellite geometry

The spatial distribution of visible satellites influences positioning performance.

Poor satellite geometry can increase the effect of measurement errors on the calculated position.

Dilution of Precision (DOP) describes how satellite geometry affects the relationship between measurement uncertainty and position uncertainty.

Common indicators include:

- HDOP: horizontal dilution of precision.
- VDOP: vertical dilution of precision.
- PDOP: position dilution of precision.
- TDOP: time dilution of precision.

DOP values describe geometry-related amplification factors. They are not direct measurements of position error.

A low HDOP generally indicates more favorable horizontal satellite geometry than a high HDOP, but it does not guarantee a particular absolute positioning accuracy.

### 3.3 Multipath

Multipath occurs when satellite signals reach the GNSS antenna through more than one propagation path.

Reflections from buildings, walls, vehicles, and other objects can affect the receiver's measurements.

The reflected signal may interfere with the direct signal or introduce additional propagation delay.

Multipath is particularly relevant in environments containing reflective structures.

A stationary antenna may therefore report changing positions even though its physical location remains unchanged.

However, position variation alone does not establish multipath as the cause. Additional investigation would be required.

### 3.4 Atmospheric effects

GNSS signals pass through the Earth's atmosphere before reaching the receiver.

The ionosphere and troposphere influence signal propagation.

Ionospheric effects are frequency-dependent and can be reduced through suitable dual-frequency processing.

Tropospheric delay is influenced by atmospheric conditions and the signal path through the lower atmosphere.

The receiver's positioning method and available corrections affect how these errors are handled.

### 3.5 Receiver-reported uncertainty

The ZED-F9P provides receiver-reported navigation and uncertainty information.

The project has examined fields such as:

- EPH: receiver-reported horizontal position uncertainty estimate.
- EPV: receiver-reported vertical position uncertainty estimate.
- HDOP: horizontal dilution of precision.

These values are useful for characterizing receiver output.

However, receiver-reported uncertainty estimates should not automatically be interpreted as measured errors or formal confidence bounds.

Their interpretation depends on the receiver's definitions, configuration, and estimation method.

A low reported uncertainty value does not independently prove that the position is close to the true location.

## 4. Statistical Analysis of GNSS Position Variation

### 4.1 Mean position

Repeated stationary GNSS observations can be used to calculate a mean position.

For a sequence of latitude observations:

$$
\bar{\phi} = \frac{1}{N}\sum_{i=1}^{N}\phi_i
$$

For a sequence of longitude observations:

$$
\bar{\lambda} = \frac{1}{N}\sum_{i=1}^{N}\lambda_i
$$

Where:

- $\bar{\phi}$ is mean latitude.
- $\bar{\lambda}$ is mean longitude.
- $N$ is the number of observations.
- $\phi_i$ and $\lambda_i$ are individual coordinates.

For a small local stationary dataset, the mean can be useful as a descriptive reference for the observed position distribution.

For larger geographical areas or positions close to coordinate boundaries, appropriate spherical or geodetic averaging methods should be considered.

The mean position is not automatically the true antenna position.

### 4.2 Position dispersion

Position dispersion describes how far observations vary around a selected central position.

For a local projected coordinate system, the horizontal distance of an observation from the mean position can be calculated as:

$$
r_i = \sqrt{(E_i-\bar{E})^2+(N_i-\bar{N})^2}
$$

Where:

- $r_i$ is the horizontal distance from the mean.
- $E_i$ is the east coordinate of observation $i$.
- $N_i$ is the north coordinate of observation $i$.
- $\bar{E}$ is the mean east coordinate.
- $\bar{N}$ is the mean north coordinate.

The average radial distance is:

$$
\bar{r} = \frac{1}{N}\sum_{i=1}^{N}r_i
$$

The maximum radial distance is:

$$
r_{\max} = \max(r_1,r_2,\ldots,r_N)
$$

These statistics describe the observed distribution of positions.

They do not establish absolute accuracy unless the reference position is independently known.

### 4.3 Standard deviation

Standard deviation describes the spread of a dataset around its mean.

For north-coordinate observations:

$$
s_N = \sqrt{\frac{1}{N-1}\sum_{i=1}^{N}(N_i-\bar{N})^2}
$$

For east-coordinate observations:

$$
s_E = \sqrt{\frac{1}{N-1}\sum_{i=1}^{N}(E_i-\bar{E})^2}
$$

Where:

- $s_N$ is the sample standard deviation in the north direction.
- $s_E$ is the sample standard deviation in the east direction.

These statistics can be used to describe horizontal position variation.

They do not independently describe the complete GNSS error distribution.

### 4.4 Temporal autocorrelation

Successive GNSS observations are not necessarily statistically independent.

A position estimate at one second may be related to the preceding estimate because of receiver filtering, satellite geometry, measurement conditions, and other effects.

Autocorrelation measures the relationship between a time series and a time-shifted version of itself.

A sample autocorrelation estimate can be expressed as:

$$
\rho(k)=\frac{\sum_{t=1}^{N-k}(x_t-\bar{x})(x_{t+k}-\bar{x})}{\sum_{t=1}^{N}(x_t-\bar{x})^2}
$$

Where:

- $\rho(k)$ is the autocorrelation at lag $k$.
- $x_t$ is an observation at time $t$.
- $\bar{x}$ is the sample mean.
- $N$ is the number of observations.

Strong positive autocorrelation indicates that nearby observations tend to vary together.

This matters because a large number of measurements does not necessarily represent an equally large number of independent observations.

### 4.5 Frequency-domain analysis

A time series of GNSS position variation can also be examined in the frequency domain.

The Fast Fourier Transform (FFT) transforms a sampled signal into its frequency components.

For a uniformly sampled time series, the frequency resolution is:

$$
\Delta f = \frac{f_s}{N}
$$

Where:

- $\Delta f$ is the frequency resolution.
- $f_s$ is the sampling frequency.
- $N$ is the number of samples.

Frequency-domain analysis can help identify periodic or slowly varying components.

However, a spectral peak does not automatically establish a physical periodic process.

The observation duration, windowing, detrending, noise, and number of observed cycles must be considered.

## 5. GNSS Uncertainty Results from Experiment 02

### 5.1 Experiment description

The platform completed a ten-minute stationary GNSS characterization experiment.

The receiver remained at a fixed antenna location while the system recorded navigation observations.

The experiment collected 600 valid GNSS fixes with one-second timestamp intervals.

The dataset was used to examine horizontal position variation, vertical variation, receiver-reported uncertainty, temporal correlation, and frequency-domain characteristics.

### 5.2 Mean position

The calculated mean coordinates were:

| Measurement | Result |
|---|---:|
| Mean latitude | 53.211550647° |
| Mean longitude | 50.174920041° |

These coordinates describe the mean of the recorded position estimates.

They are not independently surveyed reference coordinates.

### 5.3 Horizontal dispersion

The analysis produced the following results:

| Measurement | Result |
|---|---:|
| Average distance from mean | 0.877 m |
| Maximum distance from mean | 2.061 m |
| Minimum distance from mean | 0.202 m |
| North-south range | 2.987 m |
| East-west range | 2.389 m |
| North standard deviation | 0.755 m |
| East standard deviation | 0.658 m |

The observations show that the estimated horizontal position varied during the stationary experiment.

The range and standard deviation describe the distribution of the recorded position estimates.

They should not be presented as absolute GNSS positioning error.

### 5.4 First-to-last displacement and trend

The first-to-last displacement was approximately:

| Measurement | Result |
|---|---:|
| Horizontal displacement | 1.530 m |
| North endpoint change | +1.503 m |
| East endpoint change | -0.289 m |
| North linear trend | +0.112 m/min |
| East linear trend | -0.040 m/min |
| Combined trend rate | 0.119 m/min |

The calculated trend describes the change in the recorded position estimates over the observation interval.

It does not prove that the physical antenna moved.

It also does not identify the physical cause of the variation.

### 5.5 Vertical position variation

The receiver-reported altitude results were:

| Measurement | Result |
|---|---:|
| Mean HAE | 122.790 m |
| HAE range | 3.200 m |
| Mean MSL altitude | 129.190 m |
| MSL altitude range | 3.200 m |

HAE represents height above the reference ellipsoid.

MSL altitude is the receiver-reported height relative to mean sea level through its geoid model.

These quantities use different vertical references and should not be treated as interchangeable.

The observed altitude range describes variation in the receiver output rather than independently measured vertical error.

### 5.6 Receiver-reported uncertainty

The experiment produced the following receiver-reported uncertainty statistics:

| Measurement | Mean | Maximum |
|---|---:|---:|
| EPH | 18.759 m | 26.220 m |
| EPV | 27.101 m | 34.040 m |

These values are the receiver's reported uncertainty estimates.

They should not be confused with the calculated horizontal position dispersion.

The two measurements describe different aspects of the receiver output and should be interpreted according to their respective definitions.

### 5.7 Temporal autocorrelation results

The original mean-centered autocorrelation analysis produced the following values:

| Lag | North | East |
|---|---:|---:|
| 1 second | 0.9973 | 0.9962 |
| 2 seconds | 0.9940 | 0.9916 |
| 5 seconds | 0.9813 | 0.9743 |
| 10 seconds | 0.9515 | 0.9364 |
| 15 seconds | 0.9126 | 0.8894 |
| 30 seconds | 0.7660 | 0.7511 |
| 45 seconds | 0.6110 | 0.6367 |
| 60 seconds | 0.4280 | 0.5010 |

The results show strong positive temporal dependence between successive position observations.

After removing a least-squares linear trend, substantial positive autocorrelation remained.

For example, at a lag of one second:

| Coordinate | Original ACF | Detrended ACF |
|---|---:|---:|
| North | 0.9973 | 0.9986 |
| East | 0.9962 | 0.9962 |

Trend removal therefore did not eliminate the temporal dependence in the recorded series.

This is important when interpreting the 600 observations. They should not automatically be treated as 600 independent measurements.

### 5.8 Frequency-domain results

The experiment used 600 samples at one-second intervals.

The corresponding sampling characteristics were:

| Parameter | Result |
|---|---:|
| Number of samples | 600 |
| Sampling frequency | 1 Hz |
| Nyquist frequency | 0.5 Hz |
| Frequency resolution | Approximately 0.001667 Hz |

The detrended north and east position series were analyzed using a Hann window and FFT.

Some of the strongest low-frequency components were:

| Coordinate | Frequency | Approximate period | Amplitude |
|---|---:|---:|---:|
| North | 0.00333 Hz | 300 s | 0.90257 m |
| North | 0.00167 Hz | 600 s | 0.86125 m |
| North | 0.00500 Hz | 200 s | 0.60349 m |
| East | 0.00167 Hz | 600 s | 0.95623 m |
| East | 0.00333 Hz | 300 s | 0.81747 m |
| East | 0.00667 Hz | 150 s | 0.18336 m |

The lowest-frequency components correspond to periods that are long relative to the experiment duration.

The 300-second component represents approximately two cycles, while the 600-second component represents approximately one cycle within the observation period.

These peaks should therefore not be interpreted as proof of stable periodic behavior.

### 5.9 Interpretation of Experiment 02

The ten-minute experiment demonstrated that the platform could collect and analyze a continuous stationary GNSS dataset.

The analysis showed:

- Position estimates varied while the antenna remained stationary.
- Horizontal dispersion could be quantified.
- Vertical position estimates also varied.
- Receiver-reported uncertainty could be examined.
- Successive observations exhibited strong autocorrelation.
- The position time series contained low-frequency variation.

The experiment provides a useful baseline for future GNSS validation.

However, absolute positioning accuracy remains unverified because no independently surveyed reference coordinate was used.

## 6. Sources of RF Measurement Uncertainty

### 6.1 RF measurement chain

An RF measurement depends on the complete receiving chain.

The signal passes through the antenna, connectors, cables, and receiver before being processed by the SDR software.

Each component can influence the resulting measurement.

The principal components include:

1. RF antenna.
2. Antenna cable and connectors.
3. SDR tuner.
4. Receiver gain configuration.
5. Analog-to-digital conversion.
6. Digital signal processing.
7. FFT processing.
8. Power estimation and reporting.

A measurement should therefore be interpreted as the output of the complete measurement chain, not as an isolated property of the SDR software.

### 6.2 Antenna response

An antenna does not necessarily respond equally at all frequencies.

Its characteristics depend on:

- Frequency.
- Antenna design.
- Polarization.
- Orientation.
- Physical installation.
- Nearby objects.
- Ground and mounting conditions.

A change in antenna orientation can change the received signal level even if the transmitter and receiver positions remain unchanged.

This is particularly important during mobile RF surveys.

### 6.3 Cable and connector losses

RF cables and connectors introduce losses.

These losses depend on frequency, cable type, length, connector quality, and installation.

If the cable loss is not characterized, the power at the receiver input may differ from the power at the antenna output.

A complete measurement chain should document these components.

### 6.4 Receiver gain

The RTL-SDR tuner gain controls the amplification applied to the received signal.

Changing gain can affect:

- Signal amplitude.
- Noise level.
- Dynamic range.
- Overload behavior.
- Relative measurement values.

A high gain setting does not necessarily produce a more accurate measurement.

Excessive gain can cause strong signals to overload the receiver.

Gain settings should therefore be documented and kept consistent when comparing experiments.

### 6.5 Noise and interference

The measured spectrum may contain contributions from:

- Desired radio signals.
- Receiver noise.
- Environmental noise.
- Other transmitters.
- Interference.
- Internal receiver artifacts.

The measured power in a frequency bin is not necessarily the power of one isolated transmitter.

Interpretation requires knowledge of the measurement bandwidth, receiver response, signal environment, and processing configuration.

### 6.6 FFT and measurement bandwidth

The FFT converts sampled signal information into frequency-domain information.

The frequency spacing of FFT bins is related to sampling frequency and FFT size:

$$
\Delta f = \frac{f_s}{N_{\mathrm{FFT}}}
$$

Where:

- $\Delta f$ is FFT bin spacing.
- $f_s$ is the sampling frequency.
- $N_{\mathrm{FFT}}$ is the FFT size.

For the initial configuration:

- Sampling rate was approximately 2.5 MS/s.
- FFT size was 256.

The resulting nominal FFT bin spacing was approximately:

$$
\Delta f = \frac{2500000}{256} \approx 9765.625 \text{ Hz}
$$

This is distinct from the approximately 78.125 kHz frequency spacing reported in the configured `rtl_power` CSV output.

The difference is important.

The utility performs additional processing and aggregation as it scans frequency ranges. The reported CSV frequency-bin spacing should not be confused with the raw FFT-bin spacing.

### 6.7 Measurement accumulation

RF power estimates are formed through signal-processing operations over a measurement interval.

The resulting value depends on the signal, noise, accumulation procedure, and reporting configuration.

Changing the measurement duration can change the statistical behavior of the reported values.

A longer accumulation may reduce some short-term variation, but it can also reduce the ability to resolve rapid changes in the radio environment.

The accumulation interval must therefore be selected according to the intended experiment.

### 6.8 Sequential frequency scanning

The initial RF experiment used eight sequential frequency segments.

These segments were not acquired simultaneously.

The time difference between segments can become important during movement.

A mobile receiver may occupy different positions while scanning different parts of the frequency range.

The geographical association of each RF record must therefore preserve the timing of the corresponding measurement.

## 7. RF Calibration and Measurement Validation

### 7.1 Why calibration is necessary

Calibration establishes the relationship between an instrument's reported measurements and known reference values.

For an RF receiver, calibration is needed to evaluate how accurately the reported power values represent the input RF power under defined conditions.

A receiver output field named `power_dbm` or `dbm` does not independently establish traceable absolute power accuracy.

The complete RF measurement chain must be characterized.

### 7.2 Reference signal source

A controlled RF signal source can be used to evaluate the SDR response.

The reference source should provide a known signal frequency and output power.

A calibration procedure may involve:

1. Configuring the signal source.
2. Connecting it to the SDR through an appropriate RF connection.
3. Accounting for cable and connector losses.
4. Setting the SDR frequency and gain.
5. Collecting repeated measurements.
6. Comparing receiver output with the known reference level.
7. Repeating the test at different frequencies and power levels.
8. Recording the measurement conditions.

The signal source and connection arrangement must be suitable for the intended RF range and power levels.

### 7.3 Frequency response

The receiver response may vary with frequency.

A calibration performed at one frequency should not automatically be assumed valid across the entire operating range.

A frequency-response evaluation should compare the receiver's output at multiple known input frequencies.

This can help identify frequency-dependent deviations.

### 7.4 Gain and linearity

Receiver gain settings should be evaluated to understand how reported measurements change with input power.

A linear response means that changes in input level produce predictable changes in output over a defined operating region.

Receiver overload and compression can invalidate simple power comparisons.

Calibration should therefore examine a suitable range of input levels.

### 7.5 Noise-floor characterization

The receiver noise floor should be evaluated under documented conditions.

A noise-floor test may involve measuring the receiver output with an appropriate terminated input or another controlled setup.

The antenna and receiver configuration must be documented because environmental RF energy can affect the measured spectrum.

A measured noise floor should not be treated as a universal property of the SDR independent of gain, bandwidth, frequency, and measurement conditions.

### 7.6 Calibration records

A calibration record should document:

- Date.
- Instrument identification.
- Reference source identification.
- Reference frequency.
- Reference power.
- Cable and connector configuration.
- SDR gain.
- Sampling rate.
- FFT settings.
- Measurement procedure.
- Reported result.
- Observed deviation.
- Environmental conditions.
- Calibration limitations.

Calibration records allow later RF measurements to be interpreted in relation to the tested receiver configuration.

## 8. Timing and Synchronization Uncertainty

### 8.1 Timing uncertainty

The platform associates RF measurements with GNSS position observations using timestamps.

The association is affected by several timing-related factors:

- GNSS timestamp resolution.
- GNSS navigation update interval.
- PPS timing.
- Raspberry Pi system-clock discipline.
- SDR software timestamp behavior.
- Measurement accumulation duration.
- Frequency-hop duration.
- Data processing delays.

These factors should be evaluated separately.

### 8.2 Timestamp resolution versus timestamp accuracy

Timestamp resolution describes the smallest time increment represented by the timestamp.

Timestamp accuracy describes how closely the timestamp represents the actual time of the event.

A timestamp containing milliseconds does not automatically have millisecond accuracy.

Likewise, two records with identical whole-second timestamp labels may still differ in their actual measurement times.

The platform must distinguish between timestamp formatting, resolution, and timing accuracy.

### 8.3 PPS and application-level timing

The GNSS PPS signal provides a physical timing reference.

Chrony can use GNSS-derived time information and PPS events to discipline the Raspberry Pi system clock.

However, accurate system-clock discipline does not automatically establish the exact timestamp of an RF measurement.

The acquisition software and SDR utility determine when measurement timestamps are generated and what event those timestamps represent.

End-to-end timing validation must therefore include the measurement software.

### 8.4 Timing uncertainty converted into spatial uncertainty

During movement, timing uncertainty can produce geographical association uncertainty.

A first-order approximation is:

$$
e_t = v\delta t
$$

Where:

- $e_t$ is the distance associated with timing uncertainty.
- $v$ is receiver speed.
- $\delta t$ is timing uncertainty.

For example, if the receiver moves at 5 m/s and the timing uncertainty is 0.2 seconds:

$$
e_t = 5 \times 0.2 = 1 \text{ m}
$$

This represents the approximate distance travelled during the timing uncertainty interval.

It is not a complete positioning error estimate.

### 8.5 Measurement duration and spatial extent

A measurement accumulated over a period may represent signal conditions across a path segment.

If the receiver moves at approximately constant speed:

$$
L = vT
$$

Where:

- $L$ is the approximate distance travelled during acquisition.
- $v$ is receiver speed.
- $T$ is the measurement duration.

For example, a receiver travelling at 5 m/s during a 0.5-second accumulation interval travels approximately 2.5 metres.

A single point assigned to the measurement may therefore simplify a measurement that represents a finite spatial interval.

Future mobile acquisition should retain measurement start and end times where practical.

## 9. Combined Measurement Uncertainty

### 9.1 Multiple sources of uncertainty

The final geographically referenced RF dataset is affected by several uncertainty sources.

These include:

- GNSS position uncertainty.
- Timing uncertainty.
- RF measurement uncertainty.
- Antenna and installation effects.
- Spatial association method.
- Data processing and interpolation.

A high-quality RF measurement does not automatically produce a high-quality geographical RF observation if the associated position or timestamp is unreliable.

Likewise, accurate GNSS positioning does not guarantee accurate RF power measurements.

### 9.2 Conceptual uncertainty budget

A useful engineering practice is to identify uncertainty contributors separately.

| Measurement stage | Potential uncertainty source |
|---|---|
| GNSS positioning | Satellite geometry, multipath, receiver noise |
| RF reception | Antenna response, receiver noise, interference |
| RF processing | FFT configuration, accumulation, gain |
| Timing | PPS, system clock, application timestamps |
| Spatial association | GNSS update interval, matching method, movement |
| Data processing | Missing records, incorrect fields, coordinate errors |
| GIS visualization | CRS assignment, projection, interpolation |

This table identifies potential contributors. It does not assign numerical uncertainty values to them.

Numerical uncertainty estimates require suitable measurements, reference data, or validated models.

### 9.3 Combining independent uncertainty components

When uncertainty components are expressed in compatible units and are reasonably independent, a combined standard uncertainty may be estimated using root-sum-square propagation:

$$
u_c = \sqrt{u_1^2+u_2^2+\cdots+u_n^2}
$$

Where:

- $u_c$ is the combined standard uncertainty.
- $u_1,\ldots,u_n$ are individual standard uncertainty components.

This expression assumes the components can appropriately be treated as independent.

If the components are correlated, covariance terms must also be considered.

The equation should not be applied mechanically to every platform error source.

For example, RF power uncertainty and GNSS positional uncertainty describe different physical quantities and cannot be combined directly into one numerical uncertainty without a defined measurement model.

### 9.4 Error propagation in geographical association

A simplified geographical association model may consider both position and timing contributions.

For a moving receiver, the timing contribution depends on speed and timing uncertainty.

The total horizontal position uncertainty may also depend on GNSS uncertainty and other effects.

A complete uncertainty model should define:

- The measurement event being represented.
- The relevant time reference.
- The GNSS position estimator.
- Receiver velocity.
- Timing uncertainty.
- Position uncertainty.
- Correlations between the contributing quantities.

Until these quantities are measured and modeled, the platform should report the known limitations rather than claim a precise combined uncertainty.

## 10. Experimental Validation Methods

### 10.1 Purpose of validation

Validation evaluates whether a measurement system performs adequately for its intended purpose.

The validation procedure should be designed around the measurement objectives.

For the RF/GNSS platform, validation should consider:

1. GNSS positioning behavior.
2. RF measurement behavior.
3. Timing association.
4. Data integrity.
5. Geographical representation.
6. Repeatability under controlled conditions.

A system may successfully collect and process data without having been fully validated for accurate mobile RF mapping.

### 10.2 Stationary GNSS validation

A stationary test provides a controlled starting point for evaluating receiver behavior.

A suitable procedure includes:

1. Mount the GNSS antenna in a stable location.
2. Document the antenna position and surroundings.
3. Configure the receiver.
4. Record the acquisition duration and update interval.
5. Collect a sufficiently long dataset.
6. Check missing and duplicate timestamps.
7. Calculate mean position and dispersion.
8. Examine temporal correlation.
9. Compare with a surveyed reference position when available.
10. Repeat the test to evaluate repeatability.

The current ten-minute stationary experiment provides a baseline for this procedure.

### 10.3 GNSS reference-position validation

Absolute positioning accuracy should be evaluated against an independently established reference position.

A suitable reference may be obtained through an appropriately surveyed point or another measurement system with documented uncertainty.

The reference must be sufficiently accurate for the intended comparison.

The horizontal error can be calculated using the separation between the measured and reference positions after both have been represented in a suitable coordinate system.

A reference position with significant uncertainty must itself be considered in the validation.

### 10.4 RF stationary validation

A controlled RF validation experiment can use a known signal source.

The procedure may include:

1. Fixing the antenna and receiver configuration.
2. Providing a known RF signal.
3. Recording the reference frequency and input level.
4. Collecting repeated SDR measurements.
5. Comparing output values with reference values.
6. Repeating at different frequencies.
7. Repeating at different input power levels.
8. Documenting gain and bandwidth settings.

This can help evaluate frequency response, measurement repeatability, and receiver linearity.

### 10.5 Timing validation

Timing validation should investigate the complete relationship between the GNSS time reference, system clock, and RF measurement timestamps.

Possible checks include:

- Confirming that GNSS UTC timestamps are interpreted correctly.
- Confirming PPS pulse availability.
- Inspecting system-clock synchronization.
- Checking application timestamp behavior.
- Measuring the relationship between acquisition events and timestamp records.
- Evaluating timestamp differences over repeated experiments.

A successful PPS test demonstrates that the PPS interface is receiving timing events.

It does not alone establish the timing accuracy of every RF record.

### 10.6 Integrated RF/GNSS validation

An integrated validation experiment should evaluate the entire acquisition and processing chain.

A controlled procedure can include:

1. Verifying GNSS receiver operation.
2. Verifying SDR operation.
3. Recording the configuration of both devices.
4. Starting acquisition using a documented procedure.
5. Collecting simultaneous-session RF and GNSS data.
6. Checking timestamp interpretation.
7. Aligning the datasets.
8. Checking matched and unmatched records.
9. Verifying coordinate ranges.
10. Inspecting the resulting spatial layer.
11. Preserving logs and validation results.

For a moving experiment, a documented route and known or independently measured movement conditions would provide additional validation evidence.

## 11. Data Quality and Integrity Validation

### 11.1 Record completeness

The acquisition output should be checked for missing records.

For GNSS data, useful checks include:

- Expected record count.
- Missing timestamps.
- Duplicate timestamps.
- Invalid coordinates.
- Fix availability.
- Unexpected update intervals.

For RF data, useful checks include:

- Expected frequency segments.
- Missing frequency records.
- Invalid numerical values.
- Unexpected timestamps.
- Incomplete output files.
- Changes in measurement configuration.

### 11.2 Timestamp consistency

All records should use a clearly defined time standard.

UTC should be used for cross-device comparison.

Local timestamps must be converted correctly before matching.

The alignment process should retain enough information to inspect the difference between the RF and GNSS timestamps.

A successful match should not silently discard the timestamp difference.

### 11.3 Coordinate validation

Latitude and longitude should be checked against their valid numerical ranges.

The following conditions apply:

$$
-90^\circ \leq \phi \leq 90^\circ
$$

$$
-180^\circ \leq \lambda \leq 180^\circ
$$

These checks can detect invalid coordinate values.

They cannot determine whether a valid coordinate is geographically correct.

### 11.4 File integrity

Original acquisition files should be preserved.

After copying data between computers, checksums can be used to verify file integrity.

For example:

```bash
sha256sum filename.csv
```

If the source and destination checksums match, the file contents are identical.

This provides evidence that the file transfer did not alter the data.

### 11.5 Reproducibility

A reproducible experiment should preserve:

- Raw acquisition files.
- Acquisition scripts.
- Processing scripts.
- Configuration settings.
- Experiment metadata.
- Analysis outputs.
- Validation results.
- Software and dependency information.

This allows the same processing steps to be repeated and checked later.

## 12. Current Platform Validation Status

### 12.1 GNSS validation

The platform has completed stationary GNSS experiments.

The initial short experiment and the ten-minute experiment demonstrated that GNSS observations could be collected and analyzed.

The ten-minute experiment established a useful statistical baseline for position dispersion and temporal behavior.

However, a surveyed reference position has not been used to establish absolute positioning accuracy.

### 12.2 RF validation

The RTL-SDR has been used to perform spectrum scanning and generate frequency-dependent measurement records.

The initial FM-band experiment demonstrated operation with a configured frequency range, sampling rate, FFT size, gain, and reporting interval.

The receiver's complete RF measurement chain has not yet been calibrated against a traceable RF reference.

The current measurements should therefore be interpreted as receiver-reported values rather than established traceable absolute power measurements.

### 12.3 Timing validation

The GNSS PPS interface has been configured and tested.

The Linux system exposes the PPS device through:

```text
/dev/pps0
```

Chrony was configured to use GNSS-derived time information and PPS events for system-clock discipline.

Previous timing checks showed successful PPS operation and system-clock synchronization.

However, end-to-end sub-second timing accuracy for the complete RF measurement process has not been established.

### 12.4 Integrated data validation

The initial integrated acquisition session demonstrated:

| Measurement | Result |
|---|---:|
| RF records | 240 |
| RF reporting events | 30 |
| RF frequency segments per reporting event | 8 |
| Valid GNSS fixes | 34 |
| Matched RF records | 240 |
| Unmatched RF records | 0 |
| Recorded whole-second timestamp difference | 0 seconds |

These results demonstrate successful functional association using the recorded timestamp labels.

They do not demonstrate zero actual timing error or exact sub-second spatial association.

### 12.5 Geospatial validation

The combined dataset was imported into QGIS as a geographical point layer.

The coordinate fields were assigned as:

- X: longitude.
- Y: latitude.
- CRS: EPSG:4326.

A frequency filter was applied to isolate the first RF frequency segment.

The resulting visualization demonstrated that the combined data could be represented geographically.

Because the initial experiment was stationary, the displayed position distribution represented GNSS solution variation rather than a physical mobile survey route.

### 12.6 Overall assessment

The current platform has demonstrated the main functional stages of the measurement workflow:

- Hardware communication.
- GNSS data acquisition.
- RF spectrum acquisition.
- Data storage.
- Timestamp association.
- Combined dataset generation.
- Statistical analysis.
- Geographical visualization.

The system is therefore an operational experimental data acquisition and processing platform.

However, complete measurement validation remains an ongoing engineering task.

Functional operation, measurement repeatability, absolute accuracy, calibration, and end-to-end synchronization are separate properties and should be evaluated independently.

## 13. Recommended Validation Programme

The next stage should use a sequence of controlled experiments.

| Stage | Experiment | Main objective |
|---|---|---|
| 1 | Repeated stationary GNSS test | Evaluate repeatability |
| 2 | GNSS test against surveyed reference | Evaluate absolute position error |
| 3 | Controlled RF reference test | Evaluate RF measurement response |
| 4 | RF gain and frequency tests | Characterize receiver behavior |
| 5 | PPS and application timestamp test | Evaluate end-to-end timing |
| 6 | Stationary integrated RF/GNSS test | Validate combined acquisition |
| 7 | Controlled mobile survey | Evaluate spatial association during movement |
| 8 | Repeat mobile survey | Evaluate repeatability of geographical RF results |

Each experiment should have a defined objective, documented configuration, measurement procedure, and acceptance criteria.

Acceptance criteria should be selected according to the intended application rather than chosen arbitrarily after collecting the data.

### 13.1 Repeated stationary GNSS test

The existing ten-minute experiment can be repeated under comparable conditions.

The results can be compared using:

- Mean position.
- Horizontal dispersion.
- Standard deviation.
- Vertical variation.
- Receiver-reported uncertainty.
- Temporal autocorrelation.

Differences should be interpreted in relation to the measurement environment and satellite conditions.

### 13.2 Surveyed reference test

A suitable surveyed reference position should be established.

The GNSS receiver should collect repeated observations at that location.

The difference between the measured positions and reference coordinates can then be evaluated.

The uncertainty of the reference position must also be documented.

### 13.3 Controlled RF calibration test

A known RF source should be used to evaluate the SDR measurement chain.

The tests should cover multiple frequencies and input levels within the intended operating range.

The resulting calibration information can be used to characterize the receiver response and identify limitations.

### 13.4 Timing validation test

A dedicated timing experiment should evaluate:

- GNSS navigation timestamps.
- PPS event timing.
- System-clock discipline.
- SDR timestamp generation.
- RF measurement accumulation.
- Timestamp association behavior.

The objective is to determine the relationship between the actual measurement interval and the timestamp assigned to the resulting RF record.

### 13.5 Controlled mobile survey

A mobile survey should begin with a documented route and controlled acquisition settings.

The experiment should record:

- Receiver speed.
- GNSS update interval.
- RF measurement settings.
- Frequency-hop sequence.
- Measurement duration.
- Timestamp differences.
- Antenna configuration.
- Survey route.

The results should be inspected in QGIS and evaluated against the expected route and measurement conditions.

## 14. Limitations and Future Development

### 14.1 Current limitations

The current platform has several validation limitations:

1. Absolute GNSS position accuracy has not been established using surveyed truth.
2. RF power measurements have not been fully calibrated against a traceable reference.
3. End-to-end sub-second RF/GNSS timing accuracy has not been demonstrated.
4. The initial integrated experiment used whole-second timestamp association.
5. Sequential RF frequency scanning introduces time differences between frequency segments.
6. Stationary GNSS measurements do not establish mobile spatial performance.
7. The initial experiments do not establish repeatability across different locations and environmental conditions.
8. The uncertainty of the complete combined measurement chain has not yet been quantified.

These limitations should remain explicit in reports and future experiment descriptions.

### 14.2 Improved GNSS validation

Future work should use an independently established reference position.

Repeated measurements under different environmental conditions can help characterize the receiver's performance.

Additional analysis could compare:

- Standalone GNSS positioning.
- Different antenna installations.
- Open-sky and obstructed environments.
- Different satellite geometries.
- Different correction configurations, where available.

### 14.3 Improved RF validation

Future work should include:

- Controlled RF reference signals.
- Frequency-response characterization.
- Gain-response characterization.
- Noise-floor measurements.
- Antenna characterization.
- Cable-loss measurements.
- Repeatability testing.

This would provide a stronger basis for interpreting RF power measurements quantitatively.

### 14.4 Improved timing validation

Future work should measure the complete relationship between PPS, GNSS time, system time, and RF acquisition timestamps.

This should include application-level timestamp testing and characterization of the actual measurement intervals.

The objective is not merely to demonstrate that the computer clock is synchronized, but to determine how accurately each RF measurement is associated with its corresponding time and position.

### 14.5 Complete uncertainty model

A future uncertainty model should quantify the relevant components of the measurement chain.

This may include:

- GNSS horizontal position uncertainty.
- RF power measurement uncertainty.
- Timing uncertainty.
- Spatial association uncertainty.
- Antenna and installation effects.
- Processing and interpolation effects.

The uncertainty model should be based on measured or justified uncertainty components and should account for correlations where necessary.

## 15. Conclusion

Measurement uncertainty and validation determine how confidently the results of the Mobile RF and GNSS Data Acquisition Platform can be interpreted.

The GNSS subsystem produces position estimates whose variation can be investigated through statistical analysis. The RF subsystem produces frequency-dependent measurements whose interpretation depends on receiver configuration, antenna characteristics, noise, bandwidth, and calibration.

The combined dataset introduces additional considerations because RF measurements must be associated with geographical positions through timestamps.

The completed ten-minute stationary GNSS experiment established a useful baseline for position dispersion, temporal autocorrelation, and frequency-domain analysis. The integrated RF/GNSS experiment demonstrated functional data acquisition, timestamp association, and geographical visualization.

However, these results do not independently establish absolute GNSS accuracy, traceable RF power accuracy, or end-to-end sub-second synchronization.

Future validation will focus on surveyed GNSS reference measurements, controlled RF calibration, application-level timing tests, and controlled mobile RF surveys.

By separating functional operation from accuracy, repeatability, calibration, and uncertainty, the project can develop from an experimental acquisition platform into a more thoroughly characterized measurement system.

The ultimate objective is not simply to collect RF and GNSS data, but to understand the quality, limitations, and scientific meaning of the measurements produced.
