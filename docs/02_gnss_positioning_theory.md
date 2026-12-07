# 02 — GNSS Positioning Theory

## 1. Introduction

Global Navigation Satellite Systems (GNSS) are satellite-based systems that provide positioning, navigation and timing information to receivers on Earth.

GNSS technology enables a receiver to estimate its geographical position, velocity and time by processing signals transmitted from navigation satellites.

Examples of GNSS constellations include:

- GPS — United States.
- GLONASS — Russia.
- Galileo — European Union.
- BeiDou — China.

A GNSS receiver can use signals from multiple satellite constellations to improve satellite availability and positioning performance.

In the Mobile RF and GNSS Data Acquisition Platform, the u-blox ZED-F9P receiver provides geographical positioning and timing information. These observations are used to associate RF measurements with geographical locations and measurement times.

Understanding GNSS positioning theory is essential for interpreting the geographical data collected by the platform.

## 2. Fundamentals of Satellite Navigation

### 2.1 GNSS Satellites

GNSS satellites continuously transmit radio signals containing navigation information.

These signals travel through space at approximately the speed of light.

The transmitted information includes satellite identification, timing information and navigation data describing the satellite's orbit and clock behaviour.

A GNSS receiver captures signals from multiple satellites and processes them to estimate its position.

Each satellite provides information that helps the receiver determine its distance from that satellite.

By combining distance measurements from multiple satellites, the receiver can calculate its geographical position.

### 2.2 Satellite Geometry

The geographical distribution of visible satellites affects positioning performance.

Satellites distributed across different directions generally provide better positioning geometry than satellites concentrated in a small region of the sky.

This is because the receiver obtains more useful geometrical information when satellite observations come from different directions.

Satellite geometry is an important factor in determining the uncertainty of a GNSS position solution.

The relationship between satellite geometry and positioning uncertainty is commonly described using Dilution of Precision (DOP).

## 3. GNSS Signal Propagation and Pseudorange

### 3.1 Signal Travel Time

GNSS positioning is fundamentally based on measuring the travel time of signals transmitted by satellites.

If a signal travels from a satellite to a receiver, the distance can be estimated using:

$$
d = c\Delta t
$$

Where:

- $d$ = estimated distance.
- $c$ = speed of light.
- $\Delta t$ = signal travel time.

The speed of light in vacuum is approximately:

$$
c = 299792458\ \text{m/s}
$$

For example, a timing error of one microsecond corresponds to approximately 300 metres of signal travel distance.

This illustrates why accurate timing is fundamental to satellite navigation.

### 3.2 Pseudorange Measurements

The distance calculated from GNSS signal travel time is called pseudorange.

It is called pseudorange because the measurement contains errors and biases rather than representing an exact geometrical distance.

These errors can include:

- Satellite clock errors.
- Receiver clock errors.
- Atmospheric delays.
- Multipath propagation.
- Signal tracking noise.
- Satellite orbit errors.

A simplified pseudorange equation is:

$$
\rho_i = \sqrt{(x-x_i)^2+(y-y_i)^2+(z-z_i)^2}+c\delta t+\epsilon_i
$$

Where:

- $\rho_i$ = measured pseudorange to satellite $i$.
- $(x,y,z)$ = receiver position in Earth-centred coordinates.
- $(x_i,y_i,z_i)$ = satellite position.
- $c$ = speed of light.
- $\delta t$ = receiver clock bias relative to GNSS system time.
- $\epsilon_i$ = combined measurement errors and unmodelled effects.

The receiver must estimate its position and clock bias using measurements from multiple satellites.

### 3.3 Why Four Satellites Are Normally Required

The basic GNSS positioning solution contains four unknowns:

1. Receiver X coordinate.
2. Receiver Y coordinate.
3. Receiver Z coordinate.
4. Receiver clock bias.

At least four independent satellite pseudorange measurements are therefore normally required to solve for these four unknowns.

In practice, receivers generally track more than four satellites.

Additional observations can improve solution reliability, provide redundancy and help reduce measurement uncertainty.

The receiver uses mathematical estimation techniques to calculate a suitable position and clock solution from the available satellite observations.

## 4. Position Calculation and Coordinate Systems

### 4.1 Earth-Centred, Earth-Fixed Coordinates

GNSS calculations commonly use an Earth-Centred, Earth-Fixed (ECEF) coordinate system.

ECEF represents a position using three Cartesian coordinates:

- X.
- Y.
- Z.

The origin is located at the Earth's centre of mass.

The coordinate axes rotate with the Earth.

ECEF coordinates provide a convenient mathematical reference for satellite positions and receiver positioning calculations.

### 4.2 Geographical Coordinates

For practical applications, ECEF coordinates are commonly converted into geographical coordinates.

These include:

- Latitude.
- Longitude.
- Height.

Latitude describes the angular position north or south of the equator.

Longitude describes the angular position east or west of the reference meridian.

Height describes the vertical position relative to a specified reference surface.

The geographical coordinates used by the platform are suitable for storing GNSS observations and displaying measurement locations in QGIS.

### 4.3 WGS 84 Reference System

The World Geodetic System 1984 (WGS 84) is a commonly used geographical reference system for GNSS positioning.

It defines a reference ellipsoid and coordinate framework used to describe positions on Earth.

The platform uses geographical latitude and longitude for its GNSS datasets.

When importing these coordinates into QGIS, the corresponding geographical coordinate reference system is:

**EPSG:4326 — WGS 84.**

In a GIS point layer:

- X coordinate = longitude.
- Y coordinate = latitude.

This coordinate ordering is important because reversing the values produces incorrect geographical locations.

### 4.4 Ellipsoidal Height and Mean Sea Level Height

GNSS receivers may provide different altitude representations.

Two important height references are:

**Ellipsoidal height (HAE)**

This is the height measured relative to the reference ellipsoid.

**Orthometric height (approximately mean sea level height)**

This is the height measured relative to a geoid-based vertical reference.

The relationship is:

$$
h = H + N
$$

Where:

- $h$ = ellipsoidal height.
- $H$ = orthometric height.
- $N$ = geoid undulation.

These two altitude values are not interchangeable.

When processing GNSS data, the vertical reference must be identified before comparing altitude measurements with maps, terrain models or surveyed elevations.

## 5. GNSS Fix Types and Positioning Methods

### 5.1 Standalone Positioning

Standalone positioning calculates a receiver position using satellite observations without relying on external correction data.

Its accuracy depends on satellite geometry, signal conditions, receiver characteristics and measurement errors.

This is the basic positioning approach used for ordinary GNSS navigation.

### 5.2 Differential GNSS

Differential GNSS (DGNSS) uses correction information generated from a reference station with a known position.

The correction information helps reduce certain common GNSS errors.

The receiver applies the corrections to improve its position estimate.

### 5.3 Real-Time Kinematic Positioning

Real-Time Kinematic (RTK) positioning uses carrier-phase measurements and correction information from a reference station or network.

RTK can provide centimetre-level positioning under suitable conditions.

The u-blox ZED-F9P supports RTK positioning.

However, using an RTK-capable receiver does not automatically mean that every position is an RTK solution.

Correction data, suitable satellite observations, carrier-phase processing and an appropriate solution status are required.

The experiments described in this project should therefore be interpreted according to the actual fix mode recorded during acquisition.

### 5.4 Fix Quality

GNSS receivers provide information describing the status of their positioning solution.

Depending on the receiver interface and software, this information can include:

- No fix.
- 2D fix.
- 3D fix.
- Differential solution.
- RTK float solution.
- RTK fixed solution.

A 3D fix means the receiver has calculated a position with horizontal and vertical components.

It does not automatically guarantee a particular positioning accuracy.

The fix status must be considered together with satellite geometry, signal conditions and receiver-reported uncertainty.

## 6. Satellite Geometry and Dilution of Precision

### 6.1 Dilution of Precision

Dilution of Precision (DOP) describes how satellite geometry affects the uncertainty of a GNSS positioning solution.

DOP is a dimensionless quantity.

Lower DOP values generally indicate more favourable satellite geometry, while higher values indicate less favourable geometry.

Common DOP measurements include:

| DOP type | Meaning |
|---|---|
| GDOP | Geometric dilution of precision |
| PDOP | Position dilution of precision |
| HDOP | Horizontal dilution of precision |
| VDOP | Vertical dilution of precision |
| TDOP | Time dilution of precision |

### 6.2 Horizontal Dilution of Precision

HDOP describes the effect of satellite geometry on horizontal positioning.

It considers the geometry of the satellites used in the position solution.

HDOP does not directly represent an error measured in metres.

For example, an HDOP value of 0.8 does not mean that the receiver has an error of 0.8 metres.

Actual positioning uncertainty also depends on measurement quality and other error sources.

HDOP should therefore be interpreted as a geometrical indicator rather than a direct accuracy measurement.

## 7. GNSS Positioning Errors and Uncertainty

GNSS positioning is affected by several error sources.

Understanding these sources is necessary when evaluating the quality and repeatability of collected positions.

### 7.1 Satellite Clock Errors

Satellite clocks are not perfectly synchronized with GNSS system time.

Small timing errors can produce significant pseudorange errors because GNSS signals travel at the speed of light.

GNSS systems transmit clock correction information to help receivers compensate for these errors.

### 7.2 Satellite Orbit Errors

The receiver calculates satellite positions using orbital information.

Errors in the estimated satellite orbit affect the calculated receiver position.

### 7.3 Ionospheric Delay

The ionosphere contains charged particles that affect the propagation of GNSS radio signals.

The resulting delay depends on signal frequency, atmospheric conditions and the path through the ionosphere.

Dual-frequency GNSS receivers can use measurements from different frequencies to estimate and reduce ionospheric effects.

### 7.4 Tropospheric Delay

The troposphere also affects GNSS signal propagation.

Temperature, pressure and water vapour contribute to signal delays.

These effects must be modelled or estimated to improve positioning performance.

### 7.5 Multipath

Multipath occurs when GNSS signals reach the receiver through reflected paths in addition to the direct satellite-to-receiver path.

Reflections can occur from:

- Buildings.
- Walls.
- Metal structures.
- Vehicles.
- Ground surfaces.
- Other nearby objects.

The reflected signals can distort the receiver's measurements and introduce position errors.

Multipath is particularly relevant to stationary GNSS experiments because a receiver can remain physically fixed while its calculated position continues to vary.

### 7.6 Receiver Noise

Electronic components and signal-processing circuits introduce noise into GNSS measurements.

The receiver's antenna, RF front end, signal tracking algorithms and operating environment all influence measurement quality.

### 7.7 Satellite Visibility and Obstruction

Buildings, trees and other obstructions can block or weaken satellite signals.

Reduced satellite visibility can affect positioning geometry and the reliability of the calculated solution.

## 8. Receiver-Reported Position Uncertainty

GNSS receivers and software interfaces can provide estimates of positioning uncertainty.

These values are useful for assessing the receiver's reported confidence in its position solution.

Common measurements include:

**EPH**

An estimate of horizontal position uncertainty.

**EPV**

An estimate of vertical position uncertainty.

**EPX and EPY**

Software interfaces such as GPSD may provide separate estimated uncertainty values for horizontal coordinate components.

The exact definitions and statistical interpretation depend on the receiver and software interface.

These values should not automatically be treated as measured errors or formal confidence intervals.

To determine actual positioning error, the receiver's calculated position must be compared with a reference position whose accuracy is independently known.

## 9. GNSS Positioning and UTC Time

GNSS systems provide highly accurate time information.

GNSS time is maintained by satellite navigation systems and is closely related to UTC.

However, GNSS system time and UTC are not always identical because GNSS time systems account for leap-second differences.

Receivers can provide UTC time through navigation messages and interfaces such as NMEA.

In this platform, UTC timestamps are important because RF and GNSS datasets must be associated using a common time reference.

The GNSS receiver provides time information, while the PPS output provides a physical timing event.

These two sources serve complementary roles in the system's timing architecture.

Detailed timing and synchronization principles are covered in Chapter 04.

## 10. Stationary GNSS Characterization

A stationary GNSS experiment is performed by keeping the antenna in a fixed physical location while collecting position observations over time.

The objective is to examine how the receiver's estimated coordinates behave under approximately constant physical conditions.

A stationary experiment can be used to investigate:

- Position dispersion.
- Coordinate variation.
- Repeatability.
- Receiver-reported uncertainty.
- Temporal correlation.
- Low-frequency position variation.

The experiment does not directly establish absolute positioning accuracy unless the true antenna position is independently known.

### 10.1 Mean Position

For a dataset containing $N$ observations, the mean latitude can be estimated using:

$$
\bar{\phi} = \frac{1}{N}\sum_{i=1}^{N}\phi_i
$$

The mean longitude can be estimated using:

$$
\bar{\lambda} = \frac{1}{N}\sum_{i=1}^{N}\lambda_i
$$

Where:

- $\bar{\phi}$ = mean latitude.
- $\bar{\lambda}$ = mean longitude.
- $\phi_i$ = latitude of observation $i$.
- $\lambda_i$ = longitude of observation $i$.
- $N$ = total number of observations.

For small geographical areas, these mean coordinates can provide a useful reference point for analysing local position variation.

For more rigorous analysis, coordinates can first be transformed into a suitable local metric coordinate system.

### 10.2 Position Dispersion

Position dispersion describes how far the estimated positions vary from a selected reference position.

For a local horizontal coordinate system, the distance from the mean position can be approximated as:

$$
r_i = \sqrt{E_i^2+N_i^2}
$$

Where:

- $r_i$ = horizontal distance from the reference position.
- $E_i$ = eastward displacement.
- $N_i$ = northward displacement.

The average distance from the reference position is:

$$
\bar{r} = \frac{1}{N}\sum_{i=1}^{N}r_i
$$

The maximum distance describes the largest observed displacement within the dataset.

These measurements help characterize the spatial variation of the receiver's position estimates.

### 10.3 Standard Deviation

Standard deviation describes the spread of observations around their mean.

For a set of northward displacement measurements:

$$
\sigma_N = \sqrt{\frac{1}{N-1}\sum_{i=1}^{N}(N_i-\bar{N})^2}
$$

A similar calculation can be performed for eastward displacement.

Larger standard deviation indicates greater variation in the observed coordinate component.

Standard deviation is a statistical description of the dataset, not a direct measurement of absolute positioning error.

### 10.4 Temporal Correlation

GNSS position observations collected at consecutive time intervals are not necessarily statistically independent.

Position errors can remain correlated across multiple observations.

Autocorrelation measures the relationship between a time series and a delayed version of itself.

For a time series $x_t$, the autocorrelation at lag $k$ can be expressed as:

$$
\rho(k) = \frac{\sum_t(x_t-\bar{x})(x_{t-k}-\bar{x})}{\sum_t(x_t-\bar{x})^2}
$$

A strong positive autocorrelation indicates that nearby observations tend to vary in a similar way.

This is important because collecting more samples does not necessarily mean obtaining the same number of statistically independent observations.

Temporal correlation should therefore be considered when analysing long-duration GNSS datasets.

## 11. Practical GNSS Results from Experiment 02

The platform includes a ten-minute stationary GNSS characterization experiment.

The receiver remained stationary while positioning observations were collected at approximately one-second intervals.

The experiment produced 600 valid 3D GNSS fixes.

The following results were obtained:

| Parameter | Result |
|---|---:|
| Observation duration | 600 seconds |
| Valid GNSS fixes | 600 |
| Sampling interval | 1 second |
| Mean latitude | 53.211550647° |
| Mean longitude | 50.174920041° |
| Average distance from mean | 0.877 m |
| Maximum distance from mean | 2.061 m |
| Minimum distance from mean | 0.202 m |
| North-south range | 2.987 m |
| East-west range | 2.389 m |
| North displacement standard deviation | 0.755 m |
| East displacement standard deviation | 0.658 m |
| First-to-last horizontal displacement | 1.530 m |

The experiment demonstrates that the calculated GNSS position varied even though the receiver was stationary.

### 11.1 Interpretation of Position Variation

The average distance from the calculated mean position was 0.877 metres.

The maximum observed distance was 2.061 metres.

This indicates that the receiver's estimated horizontal position varied over the observation period.

The variation does not mean that the antenna physically moved by these distances.

Possible contributors include satellite geometry, multipath, receiver measurement noise and other GNSS error sources.

The experiment characterizes the observed position variation under the specific test conditions.

It does not independently establish absolute positioning accuracy because a surveyed reference position was not available.

### 11.2 Position Trend

The experiment also showed a first-to-last horizontal displacement of approximately 1.530 metres.

A linear trend analysis produced:

- Northward trend: approximately +0.112 m/min.
- Eastward trend: approximately -0.040 m/min.
- Combined horizontal trend rate: approximately 0.119 m/min.

These values describe the observed coordinate trend over the experiment.

They should not be interpreted as actual antenna movement or as proof of a particular physical error source.

### 11.3 Receiver-Reported Uncertainty

The experiment recorded receiver-reported uncertainty estimates.

The mean horizontal uncertainty estimate (EPH) was approximately 18.759 metres.

The mean vertical uncertainty estimate (EPV) was approximately 27.101 metres.

These are receiver-reported estimates and should not be confused with the measured position dispersion calculated from the stationary dataset.

The difference between these quantities demonstrates why receiver-reported uncertainty and empirical position variation must be analysed separately.

### 11.4 Temporal Dependence

The experiment also demonstrated strong positive temporal autocorrelation in the northward and eastward position series.

This means that consecutive position observations were not independent.

Even after removing a linear trend, substantial autocorrelation remained.

This behaviour is important when interpreting the statistical characteristics of stationary GNSS observations.

## 12. Practical Considerations for the Mobile RF and GNSS Platform

GNSS positioning is not only used to determine where a measurement takes place. It also provides the geographical reference required for interpreting RF measurements.

During a mobile survey, the GNSS receiver continuously estimates the geographical position of the platform.

RF measurements can then be associated with these positions using timestamps.

Several factors become important:

1. The GNSS update interval determines how frequently new position observations are available.
2. The RF acquisition process determines when spectrum measurements are collected.
3. The timing relationship between RF and GNSS determines how accurately a measurement can be associated with a position.
4. The speed of the platform affects the geographical distance travelled between observations.
5. GNSS positioning uncertainty affects the reliability of the geographical location assigned to each RF observation.

These factors must be considered when producing geographical RF maps.

A stationary experiment provides a useful baseline before moving to mobile acquisition.

## 13. Limitations and Further Validation

The current stationary experiment provides useful information about GNSS position variation, but additional validation is required.

Future work should include:

- Comparison against a surveyed reference position.
- Testing under different satellite visibility conditions.
- Investigation of multipath effects.
- Comparison of stationary and moving GNSS observations.
- Evaluation of positioning behaviour under different antenna placements.
- Analysis of GNSS update intervals and timing consistency.
- Investigation of RTK positioning when correction data is available.

A surveyed reference position would allow the calculation of actual positioning errors rather than relying only on position dispersion.


Further experiments will help distinguish repeatability, precision and absolute accuracy.

## 14. Conclusion

GNSS technology provides the geographical positioning and timing foundation of the Mobile RF and GNSS Data Acquisition Platform.

The positioning process relies on satellite signal travel-time measurements, pseudorange calculations, satellite geometry and mathematical estimation.

The quality of a GNSS solution depends on multiple factors, including satellite visibility, atmospheric effects, multipath, receiver noise and timing errors.

The ten-minute stationary experiment demonstrates that GNSS coordinates can vary over time even when the receiver remains physically stationary.

The experiment provides an initial characterization of receiver behaviour and establishes a baseline for future mobile measurements.

Understanding GNSS positioning, coordinate systems, uncertainty and temporal behaviour is essential for correctly associating RF measurements with geographical locations.

This foundation supports the development of a reliable mobile RF and GNSS data acquisition system.

