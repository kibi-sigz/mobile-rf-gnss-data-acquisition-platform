# 06 — Geospatial Processing and QGIS

## 1. Introduction

Geospatial processing is the process of associating measurements and other information with geographical locations so that they can be analyzed and visualized in a spatial context.

The Mobile RF and GNSS Data Acquisition Platform combines radio-frequency (RF) measurements with Global Navigation Satellite System (GNSS) positioning data. This makes it possible to investigate how measured radio-frequency characteristics vary across geographical locations.

The Raspberry Pi collects the RF and GNSS observations. Python software processes and associates the records, while an Ubuntu workstation provides the environment for additional analysis and visualization.

The principal geospatial application used by the project is QGIS.

QGIS is an open-source Geographic Information System (GIS) that supports geographical data management, coordinate reference systems, spatial analysis, cartographic visualization, and map production.

The main objectives of this chapter are to explain:

- Geographical coordinates and coordinate reference systems.
- Conversion of measurement records into spatial data.
- Importing CSV datasets into QGIS.
- Displaying RF measurements geographically.
- Understanding spatial patterns and measurement limitations.
- Developing the platform toward mobile RF mapping.

## 2. Fundamentals of Geospatial Data

### 2.1 What is geospatial data?

Geospatial data is information associated with a location on the Earth's surface.

Examples include:

- GNSS receiver positions.
- Road networks.
- Buildings.
- Satellite imagery.
- Radio-frequency measurements.
- Environmental sensor observations.
- Mobile network measurements.

A geographical measurement usually contains both attribute information and spatial information.

For example, an RF observation may contain:

| Attribute | Example |
|---|---|
| Timestamp | 2026-12-05T19:08:50Z |
| Latitude | 53.2116 |
| Longitude | 50.1749 |
| Frequency | 95 MHz |
| Power measurement | Receiver-reported value |

The latitude and longitude describe where the measurement is geographically associated.

The frequency and power measurement describe what was observed at that location.

Combining these attributes creates a geographically referenced measurement record.

### 2.2 Spatial features

GIS software organizes geographical information into spatial features.

The three fundamental geometry types are:

| Geometry | Description | Example |
|---|---|---|
| Point | A single geographical location | GNSS observation |
| Line | A connected sequence of locations | Survey route |
| Polygon | A closed geographical area | Coverage region |

The platform primarily uses point features for individual RF/GNSS observations.

A sequence of point features can also be used to represent a mobile survey route.

Polygons may be generated later when suitable spatial analysis is performed.

### 2.3 Spatial attributes

A spatial feature can contain multiple descriptive attributes.

For the RF/GNSS platform, these may include:

- UTC timestamp.
- Latitude.
- Longitude.
- Altitude.
- RF frequency.
- RF power measurement.
- GNSS fix information.
- Receiver-reported uncertainty.
- Experiment identifier.

These attributes allow the user to investigate geographical relationships between radio-frequency measurements and receiver positions.

## 3. Geographical Coordinate Systems

### 3.1 Latitude and longitude

The platform uses geographical coordinates obtained from the ZED-F9P GNSS receiver.

Latitude describes the angular position north or south of the Equator.

Longitude describes the angular position east or west of the Greenwich meridian.

Latitude ranges from:

$$
-90^\circ \leq \phi \leq 90^\circ
$$

Longitude ranges from:

$$
-180^\circ \leq \lambda \leq 180^\circ
$$

Where:

- $\phi$ represents latitude.
- $\lambda$ represents longitude.

A geographical coordinate is therefore represented by a latitude-longitude pair.

### 3.2 WGS 84

The World Geodetic System 1984 (WGS 84) is a global reference system commonly used by GNSS receivers and geographical applications.

The platform uses WGS 84 geographical coordinates for its GNSS observations.

In QGIS, the corresponding geographical coordinate reference system is:

```text
EPSG:4326
```

EPSG:4326 uses angular coordinates expressed in degrees.

It is important to distinguish between geographical coordinates and projected coordinates.

Geographical coordinates describe locations using angular values, while projected coordinate systems represent locations using planar coordinates, typically in metres.

### 3.3 Coordinate order

A common source of errors when importing geographical data is confusing latitude and longitude order.

For QGIS point creation from a CSV file:

| Coordinate field | QGIS role |
|---|---|
| Longitude | X |
| Latitude | Y |

The coordinate order is therefore:

```text
X = Longitude
Y = Latitude
```

For example:

```text
longitude,latitude
50.174920041,53.211550647
```

This represents a geographical location in the expected X/Y order for the QGIS CSV import workflow.

The source CSV may store latitude before longitude, but the correct fields must still be assigned to their appropriate coordinate roles during import.

### 3.4 Coordinate reference systems

A Coordinate Reference System (CRS) defines how geographical positions are represented in relation to the Earth.

A CRS includes information about the reference datum, coordinate system, and units.

Different CRS definitions are designed for different purposes.

For example:

| CRS | Description |
|---|---|
| EPSG:4326 | WGS 84 geographical coordinates |
| EPSG:3857 | WGS 84 / Pseudo-Mercator |
| Local projected CRS | A regional system suitable for local distance and area calculations |

EPSG:4326 is suitable for storing and exchanging the platform's GNSS latitude-longitude observations.

However, geographical degrees are not uniform linear distance units.

For accurate local distance calculations, a suitable projected CRS should be selected.

### 3.5 Coordinate transformation

Coordinate transformation converts geographical coordinates from one CRS into another.

A GNSS position may initially be stored in EPSG:4326 and then displayed in a projected CRS.

QGIS can perform on-the-fly transformations when displaying layers with different coordinate reference systems.

However, displaying a layer in a different CRS does not automatically change the original source coordinates.

The source data and the display CRS should therefore be understood separately.

## 4. From CSV Measurements to Spatial Features

### 4.1 CSV as a source of spatial data

The platform stores acquisition records in CSV files.

A CSV file does not automatically become a geographical layer merely because it contains latitude and longitude columns.

The software importing the file must identify the coordinate fields and interpret them using the appropriate CRS.

For the RF/GNSS platform, the combined dataset contains measurement attributes associated with geographical coordinates.

### 4.2 Point creation

A point feature can be created from each valid RF/GNSS record.

The geographical point is defined by:

$$
P_i = (\lambda_i,\phi_i)
$$

Where:

- $P_i$ represents the geographical point.
- $\lambda_i$ represents longitude.
- $\phi_i$ represents latitude.
- $i$ identifies the measurement record.

Each point can then carry the associated RF measurement and timestamp as attribute data.

The resulting layer allows the user to select individual observations and inspect their properties.

### 4.3 One point per measurement record

If every RF record is converted into a point, the number of spatial features may be greater than the number of unique GNSS positions.

This is particularly relevant to the initial integrated experiment.

The RF receiver generated eight sequential frequency-segment records per reporting event.

Consequently, multiple RF records may share the same recorded GNSS timestamp and associated position.

The resulting point layer can contain multiple features at identical coordinates.

This does not necessarily mean that multiple independent geographical observations were made.

It may instead represent multiple RF frequency measurements associated with one GNSS position record.

### 4.4 Unique positions and frequency-specific layers

For certain analyses, it is useful to isolate one frequency segment or measurement category.

For example, selecting the first RF segment from each reporting event can produce a smaller set of spatial features.

This makes it easier to inspect the geographical distribution without displaying multiple overlapping points.

However, filtering to one frequency segment should be treated as a deliberate analytical choice.

Different frequency segments may have different measured power values and may have been collected at different times.

For a mobile survey, the individual segment timestamps should be preserved rather than assuming that every segment corresponds to the same position.

## 5. QGIS Software Environment

### 5.1 Role of QGIS

QGIS provides the geographical visualization and spatial analysis environment for the project.

Its responsibilities include:

- Importing spatial measurement datasets.
- Displaying GNSS positions.
- Inspecting measurement attributes.
- Applying coordinate reference systems.
- Filtering features.
- Styling RF measurements.
- Creating geographical visualizations.
- Exporting map products.

The Raspberry Pi does not need to run QGIS during acquisition.

The Ubuntu workstation provides the main environment for this stage of the workflow.

### 5.2 QGIS project organization

A QGIS project stores the configuration of a geographical analysis session.

It can preserve:

- Loaded data layers.
- Layer order.
- Layer styling.
- CRS settings.
- Map extent.
- Labels.
- Layouts.
- Processing configurations.

The project should be saved within the experiment's analysis directory or another documented project location.

Source CSV files should remain available at stable paths so that the QGIS project can reopen its layers.

### 5.3 Layer organization

A useful layer structure for the platform may include:

| Layer | Content |
|---|---|
| GNSS positions | Navigation observations |
| RF measurements | Individual RF measurement records |
| Selected frequency | Filtered RF records for a selected frequency range |
| Survey route | Connected mobile GNSS trajectory |
| Background map | Geographical context |
| RF visualization | Styled representation of RF measurement values |

Not all layers need to exist in every experiment.

The layer organization should reflect the actual data available.

## 6. Importing CSV Data into QGIS

### 6.1 Preparing the dataset

Before importing a CSV file, verify that:

- The file contains a header row.
- Latitude and longitude fields are present.
- Coordinate values are numeric.
- Missing coordinate values have been identified.
- The coordinate reference system is known.
- The file uses a consistent delimiter.
- The timestamp and measurement fields are retained.

A simplified example is:

```csv
timestamp,longitude,latitude,frequency_hz,power
2026-12-05T19:08:50Z,50.174920,53.211550,88000000,-65.4
2026-12-05T19:08:50Z,50.174920,53.211550,90000000,-67.1
```

The example illustrates the structure of a geographically referenced RF dataset. Its numerical power values are illustrative rather than calibrated platform measurements.

### 6.2 Loading the CSV

In QGIS, a CSV containing coordinate fields can be loaded through the delimited text data source workflow.

The general procedure is:

1. Open QGIS.
2. Select the Data Source Manager.
3. Choose Delimited Text.
4. Browse to the CSV file.
5. Select the correct delimiter.
6. Identify the X field as longitude.
7. Identify the Y field as latitude.
8. Select EPSG:4326 as the source CRS when the coordinates are WGS 84.
9. Add the layer.

QGIS then interprets the records as spatial features.

### 6.3 Verifying the imported layer

After importing the data, verify:

- The layer appears on the map.
- The points are located in the expected geographical region.
- The attribute table contains the expected fields.
- The number of features is consistent with the source records.
- Coordinates are not reversed.
- The CRS is correctly assigned.

A layer that appears in the wrong geographical region may have incorrect coordinate assignments or an incorrect source CRS.

A correctly assigned source CRS is essential for meaningful spatial analysis.

### 6.4 Attribute table inspection

The attribute table provides access to the non-spatial information associated with each point.

For the platform, this may include:

- RF timestamp.
- GNSS timestamp.
- Frequency.
- Power value.
- Latitude.
- Longitude.
- Altitude.
- GNSS quality information.

The attribute table is useful for checking whether the spatial features correspond to the expected measurement records.

It also allows users to select and filter observations based on their attributes.

## 7. Visualizing GNSS Position Data

### 7.1 Stationary GNSS visualization

A stationary GNSS experiment produces a sequence of position estimates while the antenna remains at a fixed physical location.

The receiver's reported coordinates may vary because of measurement uncertainty and changing satellite and environmental conditions.

Plotting these coordinates in QGIS produces a spatial distribution of GNSS position estimates.

The resulting point cloud describes the observed variation in the receiver's position solution.

It should not be interpreted as the antenna physically moving around the map.

### 7.2 Ten-minute stationary experiment

The platform completed a ten-minute stationary GNSS characterization experiment.

The experiment produced:

- 600 valid GNSS fixes.
- One-second timestamp intervals.
- A mean latitude of approximately 53.211550647 degrees.
- A mean longitude of approximately 50.174920041 degrees.
- An average horizontal distance from the mean position of approximately 0.877 metres.
- A maximum horizontal distance from the mean position of approximately 2.061 metres.

These results describe the variation in the receiver's estimated horizontal position during the stationary experiment.

They do not independently establish absolute positioning accuracy.

A surveyed reference coordinate would be required to evaluate the difference between the receiver's estimated position and a known reference position.

### 7.3 Point dispersion

The geographical distribution of stationary observations can be used to visualize horizontal position dispersion.

The horizontal distance between two nearby positions can be approximated locally using a suitable projected coordinate system.

For a small geographical area, the displacement between two points can be represented as:

$$
d = \sqrt{(\Delta E)^2 + (\Delta N)^2}
$$

Where:

- $d$ is horizontal distance.
- $\Delta E$ is the east-west displacement.
- $\Delta N$ is the north-south displacement.

The expression assumes that the coordinates have been represented in a suitable local metric coordinate system.

It should not be applied directly to latitude and longitude differences expressed in degrees.

### 7.4 Interpreting a stationary point cloud

A stationary point cloud can help investigate:

- Horizontal position dispersion.
- Directional displacement.
- Clustering.
- Outlying observations.
- Temporal changes in the estimated position.

However, a point cloud alone does not explain the cause of the variation.

Further investigation may be required to evaluate satellite geometry, multipath, receiver filtering, signal conditions, and other contributing factors.

## 8. Visualizing RF Measurements

### 8.1 Geographical representation of RF power

Once RF records have been associated with geographical coordinates, the RF measurement values can be represented on a map.

A point can represent an RF observation, while its symbol color or size can represent the associated measurement value.

For example:

- Higher receiver-reported power values may be displayed using one color.
- Lower receiver-reported power values may be displayed using another color.

The exact color scale should be selected according to the measurement range and analytical purpose.

### 8.2 Attribute-based styling

QGIS supports styling features using their attribute values.

For the platform, a power-related RF field can be selected as the attribute used for graduated or rule-based symbology.

A graduated renderer can divide the measurement values into classes.

For example, a measurement range may be divided into several intervals for visual comparison.

However, the class boundaries should be selected based on the observed data distribution and the intended interpretation.

They should not be treated as universal radio-coverage thresholds.

### 8.3 Frequency-specific visualization

RF measurements depend on frequency.

Measurements collected at different frequencies should not automatically be combined into one undifferentiated power layer.

A useful approach is to filter the dataset by:

- Exact frequency.
- Frequency interval.
- Frequency segment.
- Acquisition session.

This makes it possible to compare the spatial distribution of measurements within a defined frequency range.

### 8.4 Relative and absolute RF power

The initial RTL-SDR measurements have not been established as traceable absolute power measurements through a complete calibration process.

Consequently, their geographical visualization should be described as a representation of receiver-reported RF measurement values.

Before interpreting the map as an absolute received-power map, the RF measurement chain would require appropriate calibration.

Relevant factors include antenna response, cable losses, receiver gain, tuner response, and reference signal levels.

### 8.5 Point maps versus continuous surfaces

A point map displays individual observations at their recorded geographical locations.

A continuous surface estimates values between measurement locations.

These are different representations.

Point maps are appropriate for displaying the actual measurement records.

Continuous surfaces may be generated through spatial interpolation, but the resulting values are estimated rather than directly measured at every location.

Interpolation should therefore be justified by sufficient spatial coverage, appropriate assumptions, and an understanding of measurement uncertainty.

A stationary dataset is not sufficient to produce a meaningful geographical RF coverage surface.

## 9. Mobile RF Mapping

### 9.1 Concept

Mobile RF mapping involves collecting RF measurements while the receiving platform moves through a geographical area.

The GNSS receiver provides the changing geographical position, while the SDR records RF measurements.

The combined dataset can then be used to investigate how the measured radio-frequency environment varies along the survey route.

Possible applications include:

- Radio-frequency environment surveys.
- Frequency-band monitoring.
- Comparative signal measurements.
- Mobile spectrum characterization.
- Geographical investigation of interference.
- Radio propagation studies.

### 9.2 Mobile measurement workflow

A typical mobile RF survey follows this process:

1. Configure the GNSS receiver.
2. Configure the SDR frequency range and measurement settings.
3. Verify time synchronization and timestamp behavior.
4. Start GNSS and RF acquisition.
5. Move along a documented survey route.
6. Record measurements and acquisition metadata.
7. Align RF measurements with GNSS positions.
8. Validate the combined dataset.
9. Import the dataset into QGIS.
10. Analyze and visualize the geographical distribution.

The survey route should be documented so that measurements can be interpreted in relation to the path travelled.

### 9.3 Relationship between receiver speed and spatial sampling

The distance between successive geographical observations depends on receiver speed and the time interval between observations.

A simple approximation is:

$$
\Delta s = v \Delta t
$$

Where:

- $\Delta s$ is the distance travelled.
- $v$ is receiver speed.
- $\Delta t$ is the elapsed time between observations.

For example, if the platform travels at 5 m/s and receives one GNSS position per second:

$$
\Delta s = 5 \times 1 = 5 \text{ m}
$$

The nominal distance between successive GNSS observations is approximately five metres under constant-speed movement.

This is a sampling-density estimate, not a guarantee of geographical accuracy.

The RF measurement interval and frequency-hop sequence must also be considered.

### 9.4 Spatial association during movement

During mobile acquisition, an RF measurement may represent an accumulation over a period rather than an instantaneous observation.

If the platform moves during that period, the RF measurement can represent the received signal over a path segment.

Associating that measurement with one GNSS coordinate simplifies the representation but may hide the spatial extent of the measurement.

A more advanced implementation could retain:

- Measurement start time.
- Measurement end time.
- Measurement midpoint time.
- GNSS position at the associated time.
- Receiver speed.
- Measurement duration.
- Estimated spatial displacement during acquisition.

This would improve the interpretation of measurements collected while moving.

### 9.5 Survey route design

A mobile survey should use a documented route and reasonably consistent measurement conditions.

Important considerations include:

- Survey route.
- Receiver speed.
- Antenna position.
- Antenna orientation.
- Antenna height.
- RF receiver gain.
- Frequency range.
- Acquisition duration.
- GNSS visibility.
- Environmental conditions.

If multiple surveys are compared, their configurations should be sufficiently consistent to support meaningful comparison.

## 10. Spatial Analysis Methods

### 10.1 Filtering

Filtering allows the user to isolate a subset of measurement records.

Examples include:

- Selecting one frequency segment.
- Selecting a specific measurement interval.
- Removing invalid GNSS records.
- Isolating a particular survey route.
- Selecting a defined geographical region.

Filtering should preserve the original dataset so that the analysis can be repeated using different conditions.

### 10.2 Spatial clustering

Spatial clustering groups observations according to geographical proximity or other selected criteria.

It can help identify areas where measurements are concentrated.

However, the interpretation depends on the survey design.

A dense cluster of points may simply reflect a slow-moving or stationary receiver rather than an area with a particularly strong radio signal.

Point density and RF measurement strength should therefore be analyzed separately.

### 10.3 Distance analysis

Distance analysis can investigate how measurements vary with geographical separation.

For two points in a suitable local projected CRS:

$$
d = \sqrt{(E_2-E_1)^2+(N_2-N_1)^2}
$$

Where:

- $(E_1,N_1)$ are the projected coordinates of the first point.
- $(E_2,N_2)$ are the projected coordinates of the second point.
- $d$ is their horizontal separation.

This can support investigation of geographical variation in RF measurements.

However, distance alone does not explain propagation behavior.

Obstacles, antenna orientation, transmitter characteristics, terrain, and interference may also influence the observed measurements.

### 10.4 Spatial interpolation

Spatial interpolation estimates values at locations where no direct measurements are available.

Common methods include:

- Inverse Distance Weighting (IDW).
- Kriging.
- Other spatial statistical approaches.

These methods make different assumptions about how measured values vary geographically.

For RF mapping, interpolation should be applied only when the measurement distribution and data quality support it.

The interpolated result should be identified as an estimated surface, not a direct measurement.

### 10.5 Spatial density and coverage

A geographical map may contain many observations but still have insufficient spatial coverage.

For example, hundreds of measurements collected at one stationary location do not provide broad geographical coverage.

The spatial distribution of the survey locations must therefore be evaluated before generating coverage maps.

A useful survey should contain observations distributed across the geographical area of interest.

## 11. Geospatial Data Quality and Uncertainty

### 11.1 GNSS positional uncertainty

Each RF measurement is geographically associated with a GNSS position estimate.

The GNSS position is not necessarily the exact physical location of the antenna.

Its uncertainty depends on receiver performance and environmental and satellite conditions.

The stationary GNSS experiment demonstrated that position estimates varied even while the antenna remained physically stationary.

This variation must be considered when interpreting spatial RF measurements.

### 11.2 Timing-related spatial uncertainty

Timestamp uncertainty can become spatial uncertainty during movement.

A simplified relationship is:

$$
e_t = v \delta t
$$

Where:

- $e_t$ is the distance associated with timing uncertainty.
- $v$ is receiver speed.
- $\delta t$ is timing uncertainty.

For example, at a speed of 5 m/s, a timing uncertainty of 0.2 seconds corresponds to approximately one metre of travel.

This relationship assumes approximately constant velocity over the relevant interval.

### 11.3 RF measurement uncertainty

RF measurement uncertainty includes more than the geographical uncertainty of the GNSS receiver.

Relevant contributors include:

- SDR receiver noise.
- Antenna response.
- Receiver gain.
- Frequency response.
- Cable losses.
- Environmental interference.
- Measurement accumulation time.
- Frequency-hop timing.
- Calibration uncertainty.

These factors influence the interpretation of the geographical RF dataset.

### 11.4 Spatial resolution versus measurement accuracy

Spatial resolution describes the density or spacing of geographical observations.

Spatial accuracy describes how closely the reported positions represent the actual locations.

These concepts are not interchangeable.

A dataset can contain closely spaced observations without having high absolute positional accuracy.

Likewise, a dataset with accurate individual positions may have sparse geographical coverage.

Both properties should be considered when evaluating an RF survey.

## 12. Mapping Workflow for the Current Platform

### 12.1 Initial stationary RF/GNSS visualization

The initial integrated acquisition session was used to demonstrate the relationship between RF measurements and GNSS positions.

The combined dataset contained 240 RF records associated with GNSS timestamps.

The dataset was imported into QGIS as a point layer using:

- X coordinate: longitude.
- Y coordinate: latitude.
- CRS: EPSG:4326.

The resulting points represented the geographically associated measurement records.

### 12.2 Frequency filtering

Because the RF acquisition used eight sequential frequency segments, filtering was used to isolate the first segment.

The corresponding frequency selection was:

```text
frequency_low_hz = 88000000
```

This reduced the displayed observations to the first frequency segment for each reporting event.

The purpose was to simplify visualization and avoid displaying multiple overlapping RF records at the same recorded position.

### 12.3 Interpretation

The resulting geographical point distribution showed variations in the GNSS-reported positions during a stationary experiment.

The observed pattern should not be interpreted as a physical survey route.

It reflects the distribution of receiver position estimates during the stationary acquisition.

The experiment demonstrated that the platform could import and display geographically associated measurement records.

It did not demonstrate mobile RF coverage mapping.

### 12.4 Limitations of the initial visualization

The initial visualization had several limitations:

1. The receiver was stationary.
2. The geographical positions represented GNSS solution variation.
3. The RF measurements were not calibrated to traceable absolute power.
4. RF segments were collected sequentially.
5. Timestamp matching was performed at whole-second precision.
6. Sub-second spatial association accuracy was not established.
7. The dataset did not provide broad geographical coverage.

These limitations must be considered when interpreting the first QGIS results.

## 13. Map Design and Visualization Principles

### 13.1 Purpose of map styling

Map styling should communicate the information contained in the dataset without exaggerating its meaning.

The selected symbols, colors, labels, and scale should help the user understand the geographical distribution of measurements.

### 13.2 Graduated symbology

Graduated symbology divides numerical values into classes.

For example, RF measurements may be divided into several intervals.

The selected classification method may include:

- Equal interval.
- Quantile.
- Natural breaks.
- User-defined ranges.

The classification method should match the purpose of the analysis.

The legend should identify the measurement field and units or clearly state when values are relative receiver-reported measurements.

### 13.3 Scale and map extent

Map scale influences how spatial patterns appear.

A map showing a small survey area should use an appropriate local extent.

Excessive zooming out can make closely spaced points appear indistinguishable.

Excessive zooming in can hide the broader spatial distribution.

The map extent should be selected according to the survey area and analytical objective.

### 13.4 Map legends and metadata

A useful map should communicate:

- Map title.
- Measurement type.
- Frequency range.
- Measurement units or relative-value description.
- Survey date.
- Coordinate reference system.
- Data source.
- Relevant limitations.

A map should not imply that measurements are calibrated, continuous, or spatially exhaustive when they are not.

## 14. Future Geospatial Development

### 14.1 Mobile RF survey maps

The next major geospatial development objective is to collect RF measurements while moving through a geographical area.

The resulting dataset should represent the changing RF environment along a survey route.

### 14.2 Frequency-specific geographical analysis

Separate geographical layers could be created for selected frequency ranges.

This would allow comparisons of RF measurement patterns between different frequency bands.

The analysis should preserve the timing and acquisition configuration associated with each frequency segment.

### 14.3 Spatial interpolation and visualization

Once sufficiently distributed mobile measurements are available, spatial interpolation can be evaluated.

Different interpolation approaches can be compared using suitable validation methods.

The resulting maps should distinguish direct observations from estimated values.

### 14.4 Improved time-aware spatial data

Future processing could use the measurement start and end times rather than assigning a single timestamp to an entire measurement operation.

This could improve geographical association when the platform is moving.

A more advanced dataset could also include estimated spatial displacement during each RF measurement interval.

### 14.5 Reproducible GIS analysis

Future experiments should preserve:

- Original acquisition files.
- Processed combined datasets.
- CRS definitions.
- QGIS project files.
- Layer styling.
- Analysis parameters.
- Map exports.
- Validation results.

This would allow another user to reproduce the geographical analysis from the original measurement data.

## 15. Conclusion

Geospatial processing transforms the platform's RF and GNSS measurements into geographically interpretable information.

The ZED-F9P provides geographical position estimates, while the RTL-SDR provides RF measurements. Timestamp association allows these two data sources to be combined into a spatially referenced dataset.

QGIS provides the environment for importing, inspecting, filtering, styling, and analyzing the resulting measurements.

The initial integrated experiment demonstrated that the combined RF/GNSS dataset could be displayed as geographical point features using WGS 84 coordinates and EPSG:4326.

The stationary GNSS experiment also demonstrated how QGIS can be used to visualize position dispersion.

However, stationary GNSS dispersion should not be confused with physical movement or geographical RF coverage. Similarly, a dense point layer does not necessarily represent broad spatial coverage, and an interpolated surface does not represent direct measurements at every location.

Future development will focus on mobile RF surveys, improved time-aware spatial association, frequency-specific mapping, and spatial validation.

These developments will extend the platform from an experimental RF/GNSS acquisition system toward a more capable geographical radio-frequency measurement and analysis platform.
