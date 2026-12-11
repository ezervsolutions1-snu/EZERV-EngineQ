# Data Sources and Acquisition Strategy

## 1. Objective

This document identifies the data required by EZERV EngineQ, evaluates potential data sources, and defines how data can be acquired for the initial smart-irrigation demonstration.

EngineQ needs data to represent agricultural conditions, simulate IoT system behaviour, evaluate system configurations, and support prediction and optimization.

The initial implementation uses synthetic data to demonstrate the workflow. External datasets and physical sensor readings are potential future integrations, not existing features.

## 2. Data Requirements

The platform requires several categories of data.

| Data category | Examples | Purpose |
|---|---|---|
| Soil and field conditions | Soil moisture, soil type, field characteristics | Represent agricultural conditions |
| Weather | Temperature, rainfall, humidity, wind, forecast | Estimate environmental water demand |
| Crop information | Crop type, growth stage, water requirements | Represent crop-specific requirements |
| IoT configuration | Sampling interval, transmission interval, processing location | Define experimental configurations |
| Network conditions | Packet loss, availability, latency | Simulate communication behaviour |
| System performance | Decision quality, latency, energy proxy, bandwidth, reliability | Evaluate configurations |

The six controllable experimental factors and response metrics are defined in the IoT domain research. They form the basis for EngineQ's experiment and optimization workflow.

## 3. Potential External Data Sources

The following sources may help provide real-world context or datasets for future versions.

### 3.1 Weather Data

**Open-Meteo**

- Provides weather observations and forecasts through an API.
- Can supply variables such as temperature, humidity, precipitation, and wind.
- Useful for creating weather-related inputs for irrigation simulations.
- Some access is available without an API key, subject to the provider's usage terms and applicable licensing conditions.
- Commercial or production use must be checked against the current terms.

**India Meteorological Department (IMD)**

- Provides weather-related observations, forecasts, and warnings for India.
- Can provide more locally relevant meteorological information.
- Data access and API availability may involve registration, approval, or specific access conditions.

### 3.2 Satellite and Remote-Sensing Data

**Landsat / USGS EarthExplorer**

- Provides satellite imagery and Earth-observation datasets.
- Can help study land cover, vegetation, and changes in agricultural areas.
- Landsat imagery is generally available without a purchase fee.
- It does not directly provide live, field-level soil-moisture readings.
- Spatial resolution, revisit frequency, cloud cover, and processing requirements must be considered before using it for irrigation decisions.

**ISRO Bhuvan and VEDAS**

- Potential sources for Indian geospatial and Earth-observation information.
- May support agricultural and environmental analysis.
- Available datasets and services differ, so suitability and access conditions must be checked for each dataset.

**FAO WaPOR**

- Provides water productivity and related agricultural information.
- May help with regional water-use and agricultural analysis.
- It should not be treated as a replacement for live field-level sensor readings.

Satellite and remote-sensing data can provide useful environmental context, but they should not be assumed to have the same accuracy or granularity as sensors installed directly in a field.

### 3.3 Government Agricultural Data

**data.gov.in**

- Provides access to datasets published by Indian government departments.
- Potentially useful for agricultural statistics, crop information, rainfall, and related public datasets.
- API access may require registration and an API key.
- Dataset coverage, update frequency, units, and completeness must be checked before integration.

### 3.4 Geographical and Mapping Data

**Google Maps Platform**

- Can support geographical visualization and location-related features.
- Useful if EngineQ later needs to display field locations or map-based information.
- Pricing and access depend on the specific API.
- Some services have usage-based billing, and API key or billing setup may be required.
- The Maps Embed API has different pricing conditions from other Maps Platform APIs.

Mapping services are optional for the initial smart-irrigation simulation. They are not required to demonstrate the core experiment and optimization workflow.

## 4. Data Source Comparison

| Source | Potential use | Important limitation |
|---|---|---|
| Open-Meteo | Weather observations and forecasts | Usage terms and coverage must be checked |
| IMD | India-specific weather information | Access conditions may apply |
| Landsat / USGS | Satellite and land-cover information | Not direct live soil-moisture data |
| Bhuvan / VEDAS | Indian geospatial datasets | Dataset availability varies |
| FAO WaPOR | Water productivity information | Not a live field sensor feed |
| data.gov.in | Government agricultural datasets | Dataset quality and API access vary |
| Google Maps Platform | Location and map visualization | Some APIs require billing |

Before integrating any external source, the development team should verify:

1. Whether the dataset is publicly accessible.
2. Whether an API key or registration is required.
3. Whether commercial or research use is permitted.
4. The update frequency and geographical coverage.
5. The units, format, and completeness of the data.
6. Whether the data is appropriate for the intended simulation or prediction task.

## 5. Synthetic Data for the Initial Implementation

Since the initial EngineQ demonstration does not depend on physical sensors or live agricultural datasets, synthetic data is used to test the engineering workflow.

Synthetic inputs allow the team to generate repeatable experiments without depending on hardware availability, network connectivity, or external API access.

The current implementation includes:

- Experimental configurations generated using Python's `itertools.product`.
- Sensor sampling and transmission intervals.
- Model complexity and compression settings.
- Fixed processing location and network condition.
- Simulated sensor readings and network behaviour.
- Simulated decision quality, latency, bandwidth, energy proxy, and reliability.

The current experiment generator creates 16 configurations from four varying factors and uses five simulation replicates per configuration, producing 80 simulation observations.

These values are illustrative. They are not measurements collected from a real irrigation system.

### 5.1 Environmental Inputs

The simulation can be extended with configurable environmental inputs such as:

- Initial soil moisture.
- Weather or dryness profile.
- Crop water demand.
- Sensor noise.
- Network availability and packet loss.

These inputs should be kept separate from controllable engineering factors. This helps distinguish environmental conditions from decisions made by the system designer.

### 5.2 Synthetic Data Limitations

Synthetic data is useful for testing software functionality, experimental design, statistical analysis, and optimization logic.

However:

- It does not establish real-world agricultural accuracy.
- Simulated energy values are not equivalent to measured device power consumption.
- Simulated latency may differ from actual device-to-cloud communication latency.
- Simulated water-use values are proxies, not verified water savings.
- Optimization results depend on the assumptions and equations used in the simulation.

Real sensor measurements and field validation would be required before making practical irrigation-performance claims.

## 6. Data Acquisition and Processing Workflow

The proposed data flow is:

1. **Acquire data:** Read synthetic inputs, uploaded datasets, external APIs, or physical IoT sensors.
2. **Validate data:** Check missing values, invalid readings, units, timestamps, and data types.
3. **Preprocess data:** Clean, normalize, transform, or aggregate the inputs as required.
4. **Create experimental configurations:** Generate combinations of the selected engineering factors.
5. **Run simulations:** Evaluate each configuration under the selected environmental and network conditions.
6. **Store results:** Save experiment configurations and simulation outputs in structured CSV files.
7. **Analyze results:** Perform statistical analysis and build predictive models.
8. **Optimize configurations:** Use classical optimization and experimental quantum optimization methods to compare candidate configurations.

The current implementation uses CSV files to connect the experiment-design, simulation, analysis, prediction, and optimization modules.

A database or external data pipeline may be introduced when the volume and complexity of the data increase.

## 7. Data Provenance and Reproducibility

Every dataset used by EngineQ should have enough information to identify its origin and understand how it was processed.

Recommended metadata includes:

| Metadata | Description |
|---|---|
| Dataset name | Name of the dataset or input source |
| Source | API, public repository, sensor, or synthetic generator |
| Collection date | When the data was collected or retrieved |
| Location | Geographical coverage, where applicable |
| Units | Units used for each variable |
| License | Usage and redistribution conditions |
| Processing steps | Cleaning, transformation, or normalization performed |
| Version | Dataset or generator version |

For synthetic experiments, the random seed and simulation assumptions should also be recorded.

This makes it easier to reproduce experiments and compare results across different configurations.

## 8. Using Prompt Engineering for Dataset Discovery

Large language models can assist the research process by identifying potential datasets, APIs, and documentation.

A suggested workflow is:

1. Identify the variable needed, such as soil moisture, rainfall, or crop water demand.
2. Specify the geographical region and required time period.
3. Ask for open datasets or APIs that provide the variable.
4. Request documentation, access requirements, update frequency, units, and licensing information.
5. Verify the information using the original provider's documentation before using the dataset.

Example research prompt:

> Identify publicly accessible datasets and APIs that provide agricultural soil moisture, rainfall, temperature, and crop water-demand information for India. For each source, provide the official provider, available variables, geographical and temporal coverage, access method, API requirements, licensing conditions, and limitations. Prioritize sources suitable for a student research project and distinguish measured data from satellite-derived or modelled estimates.

LLM-generated suggestions are only a starting point. Dataset availability, API behaviour, licensing, and technical suitability must be independently verified.

## 9. Agricultural Problem Scope and Limitations

EngineQ focuses on engineering decisions involved in IoT and Edge AI system design.

It aims to evaluate questions such as:

- How frequently should a sensor collect data?
- How often should readings be transmitted?
- Should processing happen on the device, edge, or cloud?
- How does model complexity affect system performance?
- Does compression reduce communication overhead?
- How do network conditions influence reliability and latency?

However, agricultural challenges extend beyond IoT system optimization.

Examples include:

- Low farm-gate prices and dependence on intermediaries.
- Supply-chain inefficiencies and produce perishability.
- Access to agricultural credit.
- Labour availability and costs.
- Market access and price uncertainty.

These are important farmer challenges, but they are not directly solved by the current EngineQ architecture. They would require separate market, financial, logistical, or agricultural interventions.

EngineQ's initial scope is to investigate the engineering performance of IoT and Edge AI configurations that may support better-informed agricultural decisions.

## 10. Open Research Questions

The following items require further investigation before implementation:

1. Which publicly accessible Indian agricultural datasets are sufficiently detailed for field-level irrigation simulations?
2. Can reliable soil-moisture measurements be obtained from an external source, or should physical soil-moisture sensors be used for validation?
3. Which weather source offers the most suitable geographical coverage and access conditions?
4. What is the feasibility of integrating satellite-derived information into the initial simulation?
5. What is the most appropriate method to calibrate synthetic energy and latency estimates against real devices?
6. What is meant by the term "pivot machine" in the referenced agricultural research? The exact paper or reference is needed before defining its role in the architecture.

## 11. Conclusion

The initial EngineQ demonstration can operate using synthetic data and CSV-based data exchange. This is sufficient to demonstrate experiment generation, simulation, statistical analysis, predictive modelling, and optimization on a normal development laptop.

External weather, agricultural, satellite, and geographical datasets can improve the realism of future demonstrations. Physical IoT sensors can later provide measurements for validating the simulation assumptions.

The data-acquisition layer should therefore remain modular, allowing new sources to be introduced without changing the core experiment, analysis, and optimization workflow.