# 03 — RF and Software-Defined Radio Theory

## 1. Introduction

Radio frequency (RF) engineering deals with the generation, transmission, propagation, reception, and measurement of electromagnetic signals.

Radio-frequency signals are used in many communication and navigation systems, including:

- Cellular networks
- FM and digital radio broadcasting
- Satellite communications
- Global Navigation Satellite Systems (GNSS)
- Wi-Fi and Bluetooth
- Radar and remote sensing
- Wireless telemetry and control systems

The Mobile RF and GNSS Data Acquisition Platform uses a software-defined radio (SDR) to observe RF activity across selected frequency ranges. The receiver collects frequency-dependent power measurements, while the GNSS subsystem provides geographical positions and time information.

The objective is to associate RF measurements with geographical locations, making it possible to investigate how received radio-frequency energy varies across an area.

This chapter introduces the RF principles, signal-processing concepts, SDR architecture, and measurement considerations required to understand the platform.

---

## 2. Fundamentals of Radio Frequency

### 2.1 Electromagnetic waves

Radio waves are electromagnetic waves that propagate through space at approximately the speed of light in a vacuum.

An electromagnetic wave consists of oscillating electric and magnetic fields that are perpendicular to one another and to the direction of propagation.

The speed of light is approximately:

$$
c = 299792458 \text{ m/s}
$$

The relationship between frequency, wavelength, and propagation speed is:

$$
c = f\lambda
$$

Where:

- \(c\) = propagation speed in metres per second
- \(f\) = frequency in hertz
- \(\lambda\) = wavelength in metres

Rearranging:

$$
\lambda = \frac{c}{f}
$$

Frequency describes how many complete wave cycles occur per second. Wavelength describes the physical distance occupied by one complete cycle.

For example, an RF signal at 100 MHz has a free-space wavelength of approximately:

$$
\lambda = \frac{299792458}{100000000} \approx 3.00 \text{ m}
$$

Frequency and wavelength are inversely proportional. Higher frequencies have shorter wavelengths.

### 2.2 Frequency

Frequency is measured in hertz (Hz).

Common units include:

| Unit | Equivalent |
|---|---:|
| 1 kHz | 1,000 Hz |
| 1 MHz | 1,000,000 Hz |
| 1 GHz | 1,000,000,000 Hz |

Examples of RF frequency ranges include:

- FM broadcasting: approximately 88–108 MHz in many regions
- VHF communications: approximately 30–300 MHz
- UHF communications: approximately 300 MHz–3 GHz
- Cellular and other wireless systems: frequency bands vary by technology and country

The platform's initial spectrum experiment examined the FM broadcasting band from 88 MHz to 108 MHz.

### 2.3 Frequency bands and spectrum

The radio-frequency spectrum is divided into frequency bands. Different services operate in assigned portions of this spectrum.

A spectrum measurement represents the distribution of received signal power across frequency.

A spectrum analyser or SDR can be used to investigate:

- Occupied frequency ranges
- Strong and weak received signals
- Signal bandwidth
- Interference
- Noise-floor variation
- Frequency-dependent propagation characteristics

The platform uses an SDR to collect this information digitally.

---

## 3. Bandwidth and Frequency Range

### 3.1 Bandwidth

Bandwidth is the width of a frequency range.

For a signal occupying frequencies between a lower frequency and an upper frequency:

$$
B = f_{\text{high}} - f_{\text{low}}
$$

Where:

- \(B\) = bandwidth in hertz
- \(f_{\text{high}}\) = upper frequency limit
- \(f_{\text{low}}\) = lower frequency limit

For the initial FM spectrum experiment:

$$
B = 108000000 - 88000000
$$

$$
B = 20000000 \text{ Hz} = 20 \text{ MHz}
$$

The receiver therefore examined a total frequency range of 20 MHz.

### 3.2 Instantaneous bandwidth and scanned bandwidth

An important distinction exists between the bandwidth that an SDR can observe at one time and the total frequency range covered by a scanning process.

The RTL-SDR receiver processes a limited instantaneous frequency range determined by its sampling configuration and hardware characteristics.

When a wider frequency range is required, the receiver can tune to successive frequency segments.

This process is known as frequency scanning or spectrum sweeping.

The platform's initial experiment covered 20 MHz by dividing the range into multiple sequential tuning segments.

The measurements were therefore not simultaneous observations of the entire 20 MHz range.

### 3.3 Frequency resolution

Frequency resolution describes the spacing between frequency points or bins in a spectrum measurement.

For an FFT containing \(N\) frequency points and a sample rate \(f_s\):

$$
\Delta f = \frac{f_s}{N}
$$

Where:

- \(\Delta f\) = frequency-bin spacing
- \(f_s\) = sample rate
- \(N\) = FFT length

In the initial experiment:

- Sample rate: approximately 2.5 MS/s
- FFT length: 256 points

Therefore:

$$
\Delta f = \frac{2500000}{256}
$$

$$
\Delta f = 9765.625 \text{ Hz}
$$

This is the theoretical FFT-bin spacing for one 256-point transform at that sample rate.

However, the platform's reported `rtl_power` CSV frequency-bin spacing was approximately 78,125 Hz.

This distinction is important. The FFT size used internally for an individual transform is not necessarily the same as the number of frequency bins represented by each reported CSV measurement.

For the initial 88–108 MHz experiment, the effective reported bin spacing was approximately:

$$
\Delta f_{\text{reported}} = 78125 \text{ Hz}
$$

The reported frequency-bin spacing must be distinguished from the internal FFT resolution.

---

## 4. RF Signal Power

### 4.1 Signal power

Signal power describes the amount of energy received or transmitted by a radio system per unit time.

In RF engineering, power is commonly expressed in watts or logarithmic units such as dBm.

The watt is the SI unit of power.

Because received radio signals can be extremely weak, logarithmic power measurements are widely used.

### 4.2 Decibels

A decibel (dB) expresses a ratio between two power levels.

For a power ratio:

$$
G_{\text{dB}} = 10\log_{10}\left(\frac{P_2}{P_1}\right)
$$

A positive value represents an increase in power, while a negative value represents a decrease.

Examples:

| Power ratio | Difference |
|---|---:|
| 2 | +3.01 dB |
| 10 | +10 dB |
| 100 | +20 dB |
| 0.1 | -10 dB |

Decibels are useful because they allow large power ratios to be represented using manageable numerical values.

### 4.3 dBm

dBm is an absolute power measurement referenced to 1 milliwatt.

It is calculated using:

$$
P_{\text{dBm}} = 10\log_{10}\left(\frac{P_{\text{mW}}}{1\text{ mW}}\right)
$$

Examples:

| Power | Equivalent |
|---|---:|
| 1 mW | 0 dBm |
| 0.1 mW | -10 dBm |
| 0.01 mW | -20 dBm |
| 0.001 mW | -30 dBm |

Unlike a simple decibel value, dBm represents power relative to a defined reference.

A receiver must be calibrated if its digital measurements are to be interpreted as accurate absolute input power in dBm.

### 4.4 Important measurement consideration: RTL-SDR power values

The platform's initial RF acquisition used `rtl_power` to produce frequency-dependent power measurements.

The resulting dataset contains fields named:

`power_bin_000_dbm`, `power_bin_001_dbm`, and subsequent frequency-bin fields.

However, a CSV field name does not establish that the measurement is calibrated in dBm.

Without a documented calibration procedure accounting for the receiver, tuner, gain configuration, frequency response, and measurement chain, these values should be treated as receiver-reported relative power measurements.

For engineering accuracy, the project should distinguish between:

- Relative received power measurements
- Receiver-reported digital power values
- Calibrated absolute RF power in dBm

A future calibration procedure can use a known RF signal source and suitable attenuation to establish the relationship between the receiver's reported values and actual input power.

Until that calibration is performed, the measurements are useful for relative comparisons under consistent receiver settings, but they should not be presented as verified absolute dBm measurements.

---

## 5. Noise Floor and Signal-to-Noise Ratio

### 5.1 Noise

Noise is unwanted electrical or electromagnetic energy that affects a received signal.

Noise can originate from:

- Thermal noise in electronic components
- Atmospheric sources
- Electrical equipment
- Other radio transmissions
- Receiver circuitry
- External interference

An SDR does not receive only the desired signal. Its output also contains noise and potentially interfering signals.

### 5.2 Noise floor

The noise floor is the observed background noise level of a measurement system over a specified frequency range and measurement bandwidth.

A signal that is only slightly above the noise floor can be difficult to distinguish from background noise.

The measured noise floor depends on:

- Receiver noise characteristics
- Antenna characteristics
- Receiver gain
- Measurement bandwidth
- Filtering
- Environmental RF conditions
- Measurement and averaging settings

The noise floor is therefore not a fixed universal value for an SDR.

### 5.3 Signal-to-noise ratio

The signal-to-noise ratio (SNR) describes the relationship between signal power and noise power.

$$
SNR_{\text{dB}} = 10\log_{10}\left(\frac{P_{\text{signal}}}{P_{\text{noise}}}\right)
$$

A larger SNR generally indicates that the signal is stronger relative to the noise.

The platform's current measurements provide frequency-dependent received power estimates. A reliable SNR measurement would require a suitable method for estimating the signal and noise contributions separately.

A high measured power value does not automatically mean that the desired transmitter is present. It could also represent interference or another signal.

---

## 6. Receiver Gain and Dynamic Range

### 6.1 Receiver gain

Gain controls how strongly the received signal is amplified within the receiver.

Increasing gain can make weak signals more visible. However, excessive gain can cause strong signals to overload the receiver.

Possible consequences include:

- Clipping
- Distortion
- Intermodulation products
- Reduced ability to distinguish nearby signals
- Changes in the apparent noise floor

Gain must therefore be selected with consideration of the RF environment.

### 6.2 RTL-SDR gain configuration

The platform uses an RTL-SDR Blog V3 receiver with an R820T tuner.

During the initial spectrum experiment, the configured tuner gain was approximately 40.20 dB.

This was the receiver gain setting used for that particular experiment.

It should not be assumed that the same setting is optimal for every frequency band or RF environment.

For comparative measurements, receiver gain should remain consistent unless a documented experiment specifically investigates gain variation.

### 6.3 Dynamic range

Dynamic range describes the range between the weakest and strongest signals a system can represent or measure under defined conditions.

A receiver with insufficient dynamic range may be unable to observe weak signals accurately when strong signals are also present.

Dynamic range is affected by:

- ADC performance
- Receiver architecture
- Gain settings
- Noise characteristics
- Signal bandwidth
- Strong-signal overload

The RTL-SDR is a useful low-cost experimental receiver, but it does not have the same performance characteristics as a laboratory-grade spectrum analyser.

---

## 7. Software-Defined Radio Architecture

### 7.1 What is an SDR?

A software-defined radio is a radio communication or measurement system in which significant signal-processing functions are implemented in software.

Traditional radio systems often use dedicated hardware for many signal-processing operations.

An SDR converts received radio signals into digital data, allowing software to perform operations such as:

- Filtering
- Frequency analysis
- Demodulation
- Signal detection
- Spectrum measurement
- Data recording

This makes an SDR flexible because the same hardware can support different experiments through changes in software configuration.

### 7.2 General SDR signal chain

A simplified receive architecture is:

```text
Antenna
   |
   v
RF Front End
   |
   v
Tuner and Frequency Conversion
   |
   v
Analog-to-Digital Conversion
   |
   v
Digital I/Q Samples
   |
   v
Digital Signal Processing
   |
   v
Measurements and Data Output
```

The antenna receives electromagnetic energy and converts it into an electrical signal.

The RF front end and tuner select and condition the desired frequency range.

The analog-to-digital converter (ADC) converts the receiver's analog signal into digital samples.

The digital signal-processing stage performs operations such as filtering and frequency analysis.

Software can then extract measurements and save them for later analysis.

### 7.3 I/Q sampling

Many SDR receivers represent signals using two digital components:

- In-phase (I)
- Quadrature (Q)

These components represent the real and imaginary parts of a complex signal.

The complex representation is:

$$
x[n] = I[n] + jQ[n]
$$

Where:

- \(x[n]\) = complex digital sample
- \(I[n]\) = in-phase sample
- \(Q[n]\) = quadrature sample
- \(j\) = imaginary unit

I/Q sampling preserves amplitude and phase information, allowing software to perform digital frequency conversion and other signal-processing operations.

The platform currently uses `rtl_power` for spectrum-power acquisition rather than storing a continuous raw I/Q recording.

This distinction matters because a spectrum-power dataset does not contain all the information available in the original I/Q samples.

---

## 8. Sampling Rate and the Nyquist Principle

### 8.1 Sampling rate

Sampling rate describes how many digital samples are acquired per second.

It is measured in samples per second.

For example:

- 1 MS/s = 1 million samples per second
- 2.5 MS/s = 2.5 million samples per second

The sampling rate influences the instantaneous bandwidth that can be represented by the digitized signal.

### 8.2 Nyquist principle

The Nyquist sampling principle states that a band-limited signal must be sampled at a rate greater than twice its highest frequency component, subject to the assumptions of the sampling theorem.

For a real-valued signal:

$$
f_s > 2f_{\text{max}}
$$

For a complex I/Q baseband signal, the interpretation of sample rate and represented bandwidth differs. An ideal complex baseband stream sampled at \(f_s\) can represent a bandwidth of approximately \(f_s\), subject to filtering and implementation constraints.

The RTL-SDR uses complex I/Q sampling. Its usable instantaneous bandwidth is also limited by practical hardware characteristics, not only the theoretical sampling relationship.

### 8.3 Sampling rate in the platform

The initial spectrum experiment used a configured sample rate of approximately:

$$
f_s = 2500000 \text{ samples/s}
$$

This is approximately 2.5 MS/s.

The actual reported value was approximately 2,500,000.107620 samples per second.

The configured sample rate determines how the receiver samples each tuned frequency segment. It does not mean that the receiver simultaneously captures the entire 20 MHz FM band.

The receiver must tune across the requested frequency range.

---

## 9. Fast Fourier Transform and Spectrum Analysis

### 9.1 Time domain and frequency domain

A radio signal can be represented in two major ways.

**Time domain:** describes how the signal changes over time.

**Frequency domain:** describes how the signal's energy is distributed across frequency.

An SDR can convert sampled time-domain data into a frequency-domain representation using digital signal processing.

### 9.2 Fourier transform

The Fourier transform represents a signal as a combination of frequency components.

For a discrete signal, the discrete Fourier transform (DFT) is:

$$
X[k] = \sum_{n=0}^{N-1}x[n]e^{-j2\pi kn/N}
$$

Where:

- \(x[n]\) = input samples
- \(X[k]\) = frequency-domain output
- \(N\) = number of samples
- \(n\) = time-domain sample index
- \(k\) = frequency-bin index

The DFT provides information about the frequency components contained in the sampled signal.

### 9.3 Fast Fourier Transform

The Fast Fourier Transform (FFT) is an efficient algorithm for computing the DFT.

Instead of calculating the transform using the direct computational approach, FFT algorithms reduce the computational effort for common transform sizes.

FFT processing is widely used in:

- Spectrum analysers
- SDR receivers
- Digital communications
- Radar processing
- Audio analysis
- Signal detection

The platform uses FFT-based spectrum processing through `rtl_power`.

### 9.4 Frequency bins

An FFT divides the represented frequency range into discrete frequency points called bins.

Each bin corresponds to a frequency location.

The frequency spacing depends on the sample rate and FFT length:

$$
\Delta f = \frac{f_s}{N}
$$

Increasing FFT length while maintaining the same sample rate reduces the spacing between bins.

This provides finer frequency sampling, although it does not automatically guarantee that two nearby signals can be resolved. Actual resolution also depends on windowing, signal characteristics, noise, and the receiver's filtering.

### 9.5 FFT windowing

Before performing an FFT, a finite block of samples is selected.

Cutting a continuous signal into a finite block can introduce spectral leakage because the block boundaries may not join smoothly.

A window function reduces the abruptness of the boundaries.

Common window functions include:

- Rectangular window
- Hann window
- Hamming window
- Blackman window

A Hann window is defined as:

$$
w[n] = 0.5\left(1-\cos\left(\frac{2\pi n}{N-1}\right)\right)
$$

Windowing reduces spectral leakage, but it also changes the measured amplitude distribution and effective noise bandwidth.

The window must therefore be considered when interpreting spectral measurements.

### 9.6 Power spectrum

After transforming the signal into the frequency domain, a power-related quantity can be calculated for each frequency bin.

For a complex FFT result:

$$
P[k] \propto |X[k]|^2
$$

The exact scaling depends on the FFT normalization, window function, sample format, and measurement implementation.

A spectrum display typically represents frequency on the horizontal axis and power or relative level on the vertical axis.

The platform's `rtl_power` output provides frequency-dependent power measurements rather than a continuous waveform display.

---

## 10. Spectrum Scanning and Frequency Hopping

### 10.1 Why scanning is necessary

An SDR has a limited instantaneous observation bandwidth.

To examine a frequency range wider than that bandwidth, the receiver can tune to successive frequency segments.

The process is:

1. Select an initial centre frequency.
2. Acquire samples.
3. Calculate frequency-domain measurements.
4. Store the results.
5. Tune to the next frequency segment.
6. Repeat until the requested frequency range is covered.

This process is known as spectrum scanning.

### 10.2 Sequential measurements

The platform's initial FM-band experiment covered 88–108 MHz.

The receiver used eight sequential frequency hops to cover the selected range.

This means the frequency segments were observed at different times.

They should not be interpreted as perfectly simultaneous measurements.

If the RF environment changes during a sweep, measurements from different frequency segments may represent slightly different environmental conditions.

This is especially important during mobile surveys, where the receiver may also change geographical position while scanning.

### 10.3 Sweep duration

Sweep duration is the time required to complete the scanning process across the selected frequency range.

It depends on:

- Number of frequency hops
- Samples acquired per hop
- FFT processing
- Tuning and settling time
- USB data transfer
- Software processing overhead
- Reporting configuration

The initial timing experiment using the modified `rtl_power` scanner recorded 65 scanner passes over approximately 30 seconds.

The first pass took approximately 649 ms.

The steady-state mean scanner-pass duration was approximately 446.355 ms.

These measurements describe the scanner-pass timing observed in that particular test. They should not be confused with the CSV reporting interval or with a guaranteed duration for every future sweep.

### 10.4 Sweep duration versus reporting interval

These are related but different concepts.

| Term | Meaning |
|---|---|
| Sampling rate | Number of digital samples acquired per second |
| FFT duration | Time represented by a block of acquired samples |
| Hop duration | Time spent acquiring and processing a tuned frequency segment |
| Sweep duration | Time required to scan the requested frequency range |
| Reporting interval | Interval at which measurement results are reported or accumulated into output records |

In the initial experiment, `rtl_power` was configured with a reporting interval of approximately one second.

That does not mean the receiver completed exactly one full sweep per second.

The actual scanner behaviour and CSV reporting behaviour must be examined separately.

---

## 11. Understanding the Platform's RTL-Power Configuration

The initial FM-band experiment used the following configuration characteristics:

| Parameter | Experimental value |
|---|---:|
| Receiver | RTL-SDR Blog V3 |
| Tuner | R820T |
| Frequency range | 88–108 MHz |
| Total bandwidth | 20 MHz |
| Sample rate | Approximately 2.5 MS/s |
| FFT size used in the test configuration | 256 |
| Reported frequency-bin spacing | Approximately 78.125 kHz |
| Number of frequency hops | 8 |
| Reporting interval | 1 second |
| Tuner gain | Approximately 40.20 dB |
| Scanner duration test | 30 seconds |

These values describe the specific initial experiment, not universal RTL-SDR settings.

### 11.1 Understanding the CSV structure

The `rtl_power` output contains information about the frequency range and measurement values.

The platform's processing workflow interprets the frequency metadata and power-bin measurements to construct a structured RF dataset.

Important fields include:

- Local RF timestamp
- Lower frequency limit
- Upper frequency limit
- Frequency step
- Sample or accumulation count
- Frequency-dependent power measurements

The acquisition and alignment software can then associate these RF records with GNSS positioning records.

### 11.2 Measurement accumulation

Spectrum measurements can be accumulated or averaged over multiple observations.

Accumulation can make the resulting measurement more stable, but it also changes the temporal interpretation of the record.

A reported measurement may represent information gathered over an interval rather than an instantaneous observation.

The exact accumulation behaviour depends on the `rtl_power` implementation and its configuration.

The sample or accumulation counters in the CSV must therefore not automatically be interpreted as raw I/Q sample counts.

---

## 12. RF Measurements and Geographical Positioning

### 12.1 Why GNSS is integrated with RF measurements

A spectrum measurement describes RF activity at the receiver, but it does not inherently contain the geographical location where the measurement occurred.

The platform integrates GNSS positioning to associate RF observations with geographical coordinates.

The general data relationship is:

```text
RF Measurement
      |
      | RF timestamp
      |
      v
Time Alignment
      ^
      |
      | GNSS timestamp
      |
GNSS Position
      |
      v
Combined RF/GNSS Record
      |
      v
Geospatial Analysis
      |
      v
QGIS Visualization
```

A combined record can contain:

- RF timestamp
- GNSS timestamp
- Latitude
- Longitude
- Altitude
- Frequency range
- Frequency-bin values
- Timing difference
- Receiver-related metadata

### 12.2 RF power mapping

When the platform is moved through an area, RF measurements can be associated with geographical positions.

The resulting dataset can be visualized in a GIS environment.

Possible visualizations include:

- Geographical distribution of received power
- Frequency-specific measurement maps
- RF measurement tracks
- Spatial comparison of different frequency bands
- Areas with relatively strong or weak received signals

A stationary dataset is useful for baseline characterization, but it does not establish the spatial distribution of RF power across a wider area.

A mobile survey or measurements from multiple known locations are required for spatial mapping.

### 12.3 Spatial interpretation limitations

A measured power value depends on more than the receiver's geographical coordinates.

Important influencing factors include:

- Distance from the transmitter
- Transmitter power and antenna characteristics
- Receiver antenna characteristics
- Antenna orientation and polarization
- Buildings and other obstructions
- Terrain
- Multipath propagation
- Receiver gain
- Frequency-dependent propagation
- Measurement timing

Therefore, a geographical RF map represents observations made by the measurement system under particular conditions.

It should not automatically be interpreted as a complete representation of transmitter coverage or propagation characteristics.

---

## 13. Limitations of the RTL-SDR Measurement System

The RTL-SDR Blog V3 provides an accessible platform for RF experimentation, but it has limitations.

### 13.1 Receiver calibration

Without calibration against a known RF reference, absolute input power measurements cannot be assumed.

The current platform is primarily configured for relative RF observation.

### 13.2 Receiver bandwidth

The receiver has limited instantaneous bandwidth. Wider frequency ranges require sequential tuning and scanning.

### 13.3 Sequential scanning

Measurements from different frequency hops are not simultaneous.

This can introduce temporal differences into a complete spectrum sweep.

### 13.4 Receiver sensitivity and dynamic range

Weak signals may be difficult to distinguish from the noise floor.

Strong signals can overload the receiver and affect measurements across other frequencies.

### 13.5 Antenna dependence

The antenna influences which signals are received and how strongly they are observed.

Antenna frequency response, orientation, polarization, and placement should be considered when comparing measurements.

### 13.6 Environmental interference

Measurements can contain signals from multiple sources.

A strong measured frequency component cannot automatically be attributed to a particular transmitter without additional analysis.

### 13.7 Timing interpretation

The timestamp associated with an RF record does not necessarily represent the exact acquisition time of every frequency bin.

A scanned record may combine observations acquired over a period of time.

For mobile measurements, the relationship between sweep duration, receiver movement, and GNSS sampling interval must be considered.

---

## 14. Future RF Development

The RF subsystem can be extended through several engineering activities.

### 14.1 RF calibration

Use a known signal source and a controlled RF measurement setup to characterize the receiver's reported power values.

### 14.2 Antenna characterization

Investigate antenna response, frequency coverage, orientation, and polarization.

### 14.3 Gain optimization

Compare measurements at different receiver gain settings to identify suitable configurations for different RF environments.

### 14.4 Noise-floor characterization

Perform measurements in controlled conditions to establish the receiver's observed background noise behaviour.

### 14.5 Frequency-specific surveys

Develop acquisition configurations for selected frequency bands and investigate how their received power varies geographically.

### 14.6 Mobile RF mapping

Combine RF acquisition with continuous GNSS positioning during movement.

The relationship between measurement duration, GNSS update interval, and receiver movement should be evaluated before interpreting the resulting spatial measurements.

### 14.7 Improved acquisition timing

Investigate the time represented by each RF measurement and determine whether more detailed timing metadata can be recorded for individual frequency hops.

---

## 15. Conclusion

Radio-frequency measurement requires an understanding of electromagnetic waves, frequency, bandwidth, signal power, noise, sampling, and digital signal processing.

Software-defined radio makes it possible to perform many RF measurement and analysis operations using programmable digital systems.

In this platform, the RTL-SDR Blog V3 provides the RF observation capability, while the Raspberry Pi controls acquisition and records measurement data.

The `rtl_power` software performs frequency scanning and produces frequency-dependent power measurements. These records can be combined with GNSS positioning information to support geographical RF analysis.

The initial FM-band experiment demonstrated the practical use of sequential frequency scanning, FFT-based spectrum measurements, and structured RF data acquisition.

However, calibrated absolute power measurements, antenna characterization, and mobile spatial validation remain important future engineering tasks.

The RF subsystem therefore provides the foundation for a broader mobile RF and GNSS measurement platform capable of investigating the geographical distribution of radio-frequency observations.1~# 03 — RF and Software-Defined Radio Theory
