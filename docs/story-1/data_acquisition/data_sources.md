# Story 1: Data Acquisition and Source Feasibility

## 1. Objective

This document evaluates the data sources that can support EZERV EngineQ, particularly its initial smart-irrigation demonstration.

The objective is to identify:

- What data is required for the proposed use case.
- Which datasets are available publicly.
- Which sources provide historical, current or forecast information.
- Whether the data can be accessed programmatically.
- Which information requires physical sensors or direct user input.
- What can realistically be demonstrated without access to a real farm or live sensor network.

The platform should prioritize accessible, reproducible data sources while clearly distinguishing actual measurements, public datasets, estimates and synthetic simulation outputs.

## 2. Data Requirements for the Smart-Irrigation Use Case

The smart-irrigation demonstration requires several categories of information.

### 2.1 Soil and Field Information

Examples:
- Soil moisture.
- Soil type.
- Soil characteristics.
- Field location and area.
- Crop type.
- Crop growth stage.

Purpose:

These inputs help describe the condition of the field and its irrigation requirements.

### 2.2 Weather and Environmental Information

Examples:
- Temperature.
- Relative humidity.
- Rainfall.
- Wind speed.
- Solar radiation.
- Weather forecasts.

Purpose:

Weather conditions influence how quickly soil loses moisture and how much water crops may require.

### 2.3 Crop Information

Examples:
- Crop type.
- Crop growth stage.
- Crop water requirements.
- Approximate growing period.

Purpose:

Different crops have different water requirements. The irrigation decision should not depend on soil moisture alone.

### 2.4 IoT System Information

Examples:
- Sensor sampling frequency.
- Data transmission interval.
- Network latency.
- Packet loss.
- Processing location.
- Model complexity.
- Compression level.

Purpose:

These are the system configuration parameters that EngineQ will vary to evaluate performance.

### 2.5 Performance Measurements

Examples:
- Decision accuracy or quality.
- Latency.
- Energy consumption.
- Bandwidth usage.
- Reliability.
- Water-use proxy.

Purpose:

These values allow EngineQ to compare different system configurations.

An important distinction is that environmental data describes the agricultural scenario, while system configuration factors describe the technology being evaluated.

## 3. Public Data Sources

### 3.1 Landsat Satellite Imagery – USGS

**Source:** https://www.usgs.gov/landsat-missions/landsat-data-access

Landsat is a satellite Earth observation programme that provides imagery of the Earth's surface.

The USGS provides Landsat Collection 2 data through platforms such as EarthExplorer.

**Availability:**
- Landsat data is available at no cost under the USGS open-data policy.
- Historical imagery is available across multiple decades.
- Data can be downloaded for a selected geographical area and date range.
- Surface reflectance and surface temperature products are available for supported missions.

**Potential use in EngineQ:**

Satellite imagery can help describe the broader agricultural environment.

For example:
- Vegetation monitoring.
- Changes in vegetation over time.
- Land-cover analysis.
- Surface temperature analysis.
- Identifying changes in field conditions.

A commonly used vegetation indicator is NDVI (Normalized Difference Vegetation Index).

NDVI is calculated using near-infrared and red reflectance:

NDVI = (NIR - Red) / (NIR + Red)

It provides an indicator of vegetation greenness and condition.

**Important limitations:**
- NDVI is not a direct measurement of root-zone soil moisture.
- Satellite imagery can be affected by clouds.
- The spatial and temporal resolution may not be suitable for every field-level decision.
- Processing satellite imagery requires geospatial knowledge and additional software.

**Feasibility decision:**

Landsat is a useful optional data source for environmental context and vegetation monitoring. It should not be treated as a replacement for actual soil moisture sensor readings.

### 3.2 Open-Meteo Weather API

**Source:** https://open-meteo.com/

Open-Meteo provides weather forecast and historical weather data through a JSON API.

**Available information includes:**
- Temperature.
- Relative humidity.
- Precipitation.
- Wind speed.
- Solar radiation.
- Historical weather information.

**Potential use in EngineQ:**

Weather information can be associated with a selected field location and used as an environmental input to the smart-irrigation scenario.

For example, a forecast indicating rainfall may influence the simulated irrigation requirement.

**Advantages:**
- No API key is required for its free non-commercial API.
- Historical and forecast data are available.
- It supports geographical coordinates.
- Data can be retrieved programmatically.

**Limitations:**
- Weather information represents modelled or observed atmospheric conditions, depending on the selected product.
- It does not provide the actual soil moisture of an individual field.
- Free access has usage conditions and attribution requirements.
- Commercial use requires checking the applicable subscription and terms.

**Feasibility decision:**

Use Open-Meteo as a candidate weather source for the MVP, subject to checking the applicable licence and recording the source and retrieval date.

### 3.3 India Meteorological Department (IMD)

**Source:** https://api.imd.gov.in/public/

The India Meteorological Department provides official weather information through its data and API platforms.

Its API documentation lists services such as:
- City weather forecasts.
- Latitude and longitude-based forecasts.
- Current weather.
- District-wise rainfall.
- Weather warnings.
- Agrometeorological advisories.
- Cyclone information.

**Potential use in EngineQ:**

IMD information can provide India-specific weather context for the irrigation scenario.

It is particularly useful when the demonstration is intended to represent Indian agricultural conditions.

**Limitations:**
- Some data services may require registration.
- Access conditions and API availability should be checked.
- Historical datasets and real-time API access may have different procedures.
- The available spatial resolution may not match an individual farm.

**Feasibility decision:**

Evaluate IMD as an India-specific source, especially for rainfall and agrometeorological information.

### 3.4 Government of India Open Data Platform

**Source:** https://data.gov.in/

The Open Government Data Platform India provides access to datasets published by government departments.

Potentially useful catalogues include:

**Daily Data of Soil Moisture**

The National Water Informatics Centre catalogue contains district-level soil moisture-related information.

**Rainfall**

The rainfall catalogue includes station-wise and gridded rainfall datasets from different contributing agencies.

**Potential use:**
- Historical environmental analysis.
- Comparing rainfall conditions.
- Exploring available soil moisture information.
- Building location-based agricultural scenarios.

**Limitations:**
- A catalogue listing does not guarantee that every dataset has a convenient API.
- The spatial resolution and update frequency vary.
- Some records may be historical rather than current.
- The meaning and units of each field must be checked before using the dataset.

**Feasibility decision:**

Use data.gov.in as a discovery platform for Indian government datasets. Verify the actual resource, date range, units and download/API access before selecting a dataset for implementation.

### 3.5 ISRO Bhuvan and VEDAS

**Bhuvan:** https://bhuvan.nrsc.gov.in/

**VEDAS:** https://vedas.sac.gov.in/

These platforms provide access to Indian Earth observation and geospatial information.

Relevant categories include:
- Soil moisture.
- Vegetation monitoring.
- Rainfall.
- Land-cover information.
- Agricultural and water-related datasets.

ISRO's VEDAS services provide free access to several visualization and analysis services, including vegetation and environmental monitoring.

**Potential use:**

These sources can help represent Indian agricultural and environmental conditions without requiring physical sensors.

**Limitations:**
- A visual map layer is not necessarily available as a downloadable machine-readable dataset.
- Data availability and historical coverage differ between products.
- Some services may require additional processing or geospatial tools.
- Product-specific documentation must be checked.

**Feasibility decision:**

Investigate Bhuvan and VEDAS for Indian agricultural context and spatial data. Confirm the availability of downloadable data before integrating any layer into the application.

### 3.6 FAO WaPOR

**Source:** https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data/en

FAO WaPOR stands for Water Productivity through Open access of Remotely sensed derived data.

It provides information related to:
- Evapotranspiration.
- Land and water productivity.
- Agricultural water consumption.
- Vegetation and crop-related indicators.

**Potential use:**

WaPOR is relevant to the broader agricultural water-use problem and may provide useful reference information for understanding water productivity.

**Important geographical limitation:**

The documented WaPOR coverage focuses on Africa and the Near East. It should not automatically be assumed to provide suitable coverage for a selected Indian farm.

**Feasibility decision:**

Use WaPOR as a research reference and investigate its coverage before considering it as an input dataset for the Indian smart-irrigation MVP.

## 4. Google Maps Platform

**Source:** https://developers.google.com/maps/documentation

Google Maps can be useful for displaying geographical information.

Potential uses:
- Displaying the selected farm location.
- Showing the geographical area of interest.
- Representing nearby locations.
- Providing a location-selection interface.

However, Google Maps should not be treated as an agricultural sensor or a source of soil moisture and crop water requirements.

### Pricing consideration

Google Maps Platform has different pricing models depending on the API.

The Maps Embed API is available at no charge, but requires an API key and a billing-enabled Google Cloud project.

Other services, such as dynamic maps, geocoding and Places, have separate free usage caps and usage-based pricing.

**Feasibility decision:**

Google Maps is optional for the MVP.

A simple location input using latitude and longitude is sufficient for the initial simulation. If an interactive map is needed, evaluate Maps Embed or an open-source mapping alternative before introducing paid APIs.

## 5. Data Availability and Limitations

The availability of different data types must be evaluated separately.

| Data requirement | Potential source | Availability | Important limitation |
|---|---|---|---|
| Historical satellite imagery | USGS Landsat | Public, no-cost access | Not direct soil moisture |
| Vegetation indicators | Landsat / VEDAS | Public products available | Requires interpretation |
| Weather forecasts | Open-Meteo / IMD | API access available | Not field-specific sensor readings |
| Historical rainfall | IMD / data.gov.in | Public datasets available | Resolution and access vary |
| Soil moisture | Bhuvan / data.gov.in / research datasets | Selected products available | Not necessarily live or field-specific |
| Crop information | Government and research sources | Dataset-dependent | Crop stage and local conditions may be missing |
| Actual sensor readings | Physical sensors / farm data | Not guaranteed | Requires hardware or an external data provider |
| Network performance | Controlled simulation / network measurements | Can be generated or measured | Simulated values must be labelled |
| Energy consumption | Device power measurements | Requires hardware measurements | Simulation requires an explicit energy model |
| Farmer income and market prices | Market and survey datasets | Separate data sources required | Does not follow directly from sensor data |

## 6. What If Live Sensor Readings Are Not Available?

The initial EngineQ demonstration should not depend on live sensor readings.

A simulated sensor dataset can be used to represent a smart-irrigation system.

For example, each record could contain:

| Timestamp | Soil moisture | Temperature | Humidity | Rainfall |
|---|---:|---:|---:|---:|
| 09:00 | 31% | 29°C | 65% | 0 mm |
| 10:00 | 28% | 30°C | 62% | 0 mm |
| 11:00 | 25% | 32°C | 58% | 0 mm |
| 12:00 | 21% | 34°C | 54% | 0 mm |
| 13:00 | 18% | 35°C | 50% | 0 mm |

These are illustrative synthetic readings, not actual field measurements.

### Proposed data-generation approach

1. Select a crop and a hypothetical field scenario.
2. Define initial soil moisture.
3. Use historical or forecast weather information where available.
4. Define crop water demand as an input or documented assumption.
5. Generate soil moisture changes over time using a simplified water-balance model.
6. Introduce sensor noise to represent imperfect readings.
7. Generate network conditions such as delay and packet loss.
8. Store the generated data with its assumptions and source information.

### Why this is acceptable for the MVP

The main purpose of the initial demonstration is to evaluate the effect of changing IoT system configurations.

It does not require EngineQ to make a verified real-world irrigation recommendation.

However, synthetic data must not be presented as actual farmer data or actual sensor measurements.

The simulation should clearly identify:
- Generated values.
- Public dataset values.
- Actual measured values.
- Model-estimated values.

## 7. Data Acquisition Strategy

A hybrid approach is recommended.

### Layer 1: Public environmental data

Use suitable public sources for:
- Weather.
- Rainfall.
- Satellite-derived vegetation indicators.
- Regional soil information, where available.

### Layer 2: Simulated sensor data

Generate:
- Soil moisture readings.
- Sensor noise.
- Sampling intervals.
- Sensor failures or missing readings, if required.

### Layer 3: Simulated communication data

Generate:
- Network latency.
- Packet loss.
- Transmission delays.
- Bandwidth limitations.
- Connection availability.

### Layer 4: User-defined scenario inputs

Allow users to specify:
- Crop type.
- Initial soil moisture.
- Field characteristics.
- Irrigation threshold.
- Crop water demand assumptions.

This approach allows the MVP to operate without physical devices while retaining the possibility of integrating real data later.

## 8. Data Acquisition and Prompt Engineering

Prompt engineering can help the team discover, inspect and organize relevant agricultural datasets.

However, an LLM-generated answer must not be treated as a verified measurement or a replacement for an authoritative data source.

### Possible workflow

1. Identify the exact variable required, such as soil moisture or rainfall.
2. Specify the geographical region and required date range.
3. Search for official or research datasets.
4. Use an LLM to summarize dataset documentation and identify candidate fields.
5. Verify the dataset against the original source.
6. Download or retrieve the data through an approved API.
7. Validate units, timestamps, missing values and geographical coverage.
8. Store the original source and retrieval metadata.

### Example research prompt

"Find publicly accessible datasets for smart irrigation research in Tamil Nadu, India. Identify sources that provide soil moisture, rainfall, temperature, humidity, crop information and satellite-derived vegetation indicators. For each dataset, report the official source, geographical coverage, date range, spatial resolution, temporal frequency, file format, API availability, access conditions and limitations. Do not invent dataset values. Clearly distinguish direct measurements from satellite-derived estimates and modelled data."

The resulting information should always be checked against the original dataset documentation.

## 9. Agricultural Problems and EngineQ's Scope

An important requirement is to understand the actual problems faced by agricultural stakeholders rather than designing a platform around technology alone.

### 9.1 Problems EngineQ Can Potentially Address

| Problem | Potential EngineQ contribution |
|---|---|
| Inefficient sensor sampling | Evaluate suitable sampling intervals |
| Unnecessary data transmission | Evaluate transmission frequency and compression |
| Limited network connectivity | Compare communication and processing strategies |
| High edge processing demand | Compare processing locations and model complexity |
| Poor configuration choices | Recommend configurations based on defined objectives |
| Difficulty comparing IoT architectures | Provide experimental comparisons |
| Irrigation decisions based on incomplete information | Explore decision quality under different input and sensor conditions |

These are areas where EngineQ can provide system-level analysis. It does not automatically guarantee better agricultural outcomes.

### 9.2 Problems Outside the Initial Scope

| Agricultural problem | Why it is outside the initial scope |
|---|---|
| Farmers receiving low prices due to intermediaries | Requires market access, policy and supply-chain interventions |
| Farmers being underpaid by middlemen | Requires commercial and institutional changes |
| Perishable produce going to waste | Requires storage, transportation and supply-chain solutions |
| Lack of access to agricultural credit | Requires financial services and institutional support |
| Labour shortages | Requires workforce or mechanization solutions |
| Lack of market demand | Requires market analysis and buyer connections |
| Land ownership and water-access disputes | Requires administrative and policy intervention |

EngineQ may eventually integrate with other agricultural platforms, but these problems should not be claimed as solved by an IoT optimization system.

### 9.3 Why This Distinction Matters

The platform should solve a clearly defined technical problem.

For the first demonstration, the focus is:

**How can an IoT-based smart-irrigation system be configured to balance decision quality, latency, energy consumption, bandwidth usage and reliability under different environmental and network conditions?**

This is a much more measurable objective than claiming to solve the entire agricultural ecosystem.

## 10. The Pivot Machine Research Requirement

A device or process referred to as the "pivot machine" was mentioned during the project discussion.

The exact equipment and its role must be confirmed from the research paper referred to by the team.

Possible interpretations should not be assumed without evidence.

The team should establish:
- The exact technical name of the equipment.
- What physical operation it performs.
- Which sensors are involved.
- What data is collected.
- Whether readings are transmitted to another system.
- What decisions or actions are taken using the collected data.
- Whether the device is relevant to irrigation, agricultural machinery or another process.

Once the paper is identified, its sensor-to-device data flow should be documented separately.

This requirement remains open until the original paper or device reference is available.

## 11. Recommended Data Strategy for the MVP

| Data category | Initial approach | Priority |
|---|---|---|
| Soil moisture | Synthetic readings, supported by suitable public reference data | High |
| Weather | Open-Meteo or suitable IMD data | High |
| Rainfall | Open-Meteo / IMD / government datasets | High |
| Crop water demand | Documented crop assumptions or suitable research data | High |
| Vegetation indicators | Landsat / VEDAS | Optional |
| Field location | Latitude and longitude input | Medium |
| Satellite imagery | Landsat, if useful to the chosen scenario | Optional |
| Sensor noise | Synthetic simulation | High |
| Network latency and packet loss | Synthetic simulation initially | High |
| Energy consumption | Explicitly defined energy model initially | High |
| Actual farmer data | Interviews, field studies or authorized datasets | Future validation |

## 12. Data Validation and Reproducibility

Each dataset used in EngineQ should have metadata recorded.

Recommended fields:

- Dataset name.
- Source organization.
- Original URL or API endpoint.
- Retrieval date.
- Geographical coverage.
- Time period.
- Units.
- Spatial resolution, if applicable.
- Temporal frequency.
- Licence or usage conditions.
- Missing-value handling.
- Whether values are measured, satellite-derived, estimated or synthetic.

The system should also retain experiment configuration details so that the same experiment can be reproduced.

## 13. Proposed Implementation Phases

### Phase 1: Dataset discovery

- Identify relevant public datasets.
- Verify access and usage conditions.
- Record geographical and temporal coverage.
- Select a small number of suitable sources.

### Phase 2: Initial data preparation

- Retrieve historical weather information.
- Prepare a sample irrigation scenario.
- Generate synthetic sensor readings.
- Validate units and missing values.
- Store source metadata.

### Phase 3: Simulation integration

- Feed environmental inputs into the simulation.
- Generate readings at configurable sampling intervals.
- Simulate transmission behaviour.
- Evaluate processing-location choices.

### Phase 4: Data-source expansion

- Explore Landsat and other satellite-derived indicators.
- Investigate India-specific soil moisture datasets.
- Explore direct agricultural research datasets.
- Add physical sensor data if hardware becomes available.

### Phase 5: Real-world validation

- Identify a suitable agricultural stakeholder or research partner.
- Validate assumptions against actual field conditions.
- Compare simulation results with real sensor observations.
- Document where the model differs from real-world behaviour.

## 14. Conclusion

A fully hardware-dependent approach is not necessary for the first EngineQ demonstration.

Public environmental datasets, satellite-derived information and synthetic sensor readings can be combined to create a reproducible smart-irrigation scenario.

Landsat can provide useful vegetation and land-surface context, while weather APIs and Indian government sources can provide environmental information.

Google Maps can be considered for geographical visualization, but it is not a source of agricultural measurements.

Actual field-level soil moisture, crop requirements and farmer-specific conditions must be treated carefully. Where verified data is unavailable, assumptions and simulated values must be explicitly labelled.

The initial platform should focus on optimizing the IoT system itself rather than claiming to solve broader agricultural problems such as supply-chain inefficiencies, market access or farmer income.

## 15. References

1. USGS Landsat Data Access: https://www.usgs.gov/landsat-missions/landsat-data-access
2. USGS Landsat Collection 2: https://www.usgs.gov/landsat-missions/landsat-collection-2
3. Open-Meteo: https://open-meteo.com/
4. India Meteorological Department API: https://api.imd.gov.in/public/
5. IMD API Reference: https://api.imd.gov.in/public/api_reference.html
6. Government of India Open Data Platform: https://data.gov.in/
7. Daily Data of Soil Moisture: https://data.gov.in/catalog/daily-data-soil-moisture
8. Rainfall Catalogue: https://data.gov.in/catalog/rainfall
9. ISRO Bhuvan: https://bhuvan.nrsc.gov.in/
10. ISRO VEDAS: https://vedas.sac.gov.in/
11. FAO WaPOR Data: https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data/en
12. Google Maps Platform Pricing: https://developers.google.com/maps/billing-and-pricing/overview
13. Google Maps Embed API Billing: https://developers.google.com/maps/documentation/embed/usage-and-billing