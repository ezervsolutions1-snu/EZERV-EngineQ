# EZERV EngineQ – IoT, Edge and Cloud Communication Research

## 1. Objective

This document examines the communication architecture required for EZERV EngineQ, an engineering intelligence platform designed to evaluate and optimize IoT and Edge AI system configurations.

The initial demonstration focuses on smart irrigation, where sensor readings and environmental conditions influence irrigation decisions.

The platform should eventually support different processing locations, communication methods and network conditions so that their effects on system performance can be evaluated.

The research focuses on:

- Understanding IoT device, gateway, edge and cloud components.
- Evaluating communication protocols.
- Exploring MQTT-based device communication.
- Understanding the differences between edge and cloud processing.
- Identifying network performance parameters relevant to EngineQ.
- Defining a communication architecture that can be integrated into the existing Python application.

The current prototype uses synthetic simulation inputs and CSV files. Physical IoT communication is a planned extension.

---

## 2. Understanding the IoT Communication Architecture

An IoT system consists of devices that collect information, communication components that transfer it and computing systems that process the information.

For a smart-irrigation system, the architecture may contain the following components.

### 2.1 IoT Devices

IoT devices are physical hardware components that interact with the environment.

Examples include:

- Soil moisture sensors.
- Temperature sensors.
- Humidity sensors.
- Water-level sensors.
- Microcontrollers such as ESP32.

In a smart-irrigation application, soil moisture sensors collect readings that help determine whether irrigation is required.

The readings can be transmitted to another computing component for processing.

### 2.2 Gateway

A gateway acts as an intermediate communication component between IoT devices and other systems.

Its responsibilities may include:

- Collecting readings from multiple devices.
- Converting communication protocols.
- Filtering or aggregating sensor data.
- Forwarding readings to edge or cloud systems.
- Managing communication between different networks.

A gateway is particularly useful when multiple devices use different communication technologies.

### 2.3 Edge Computing

Edge computing refers to processing data close to the source where it is generated.

Instead of sending every sensor reading to a remote cloud server, some computations can be performed locally.

For smart irrigation, an edge device could:

1. Receive soil moisture readings.
2. Process the readings locally.
3. Run a lightweight decision model.
4. Determine whether irrigation is required.
5. Send only the resulting decision or summarized data to the cloud.

**Advantages:**

- Lower communication latency in suitable deployments.
- Reduced dependence on continuous internet connectivity.
- Potential reduction in transmitted data.
- Better support for time-sensitive local decisions.

**Limitations:**

- Limited computing resources.
- Hardware and maintenance requirements.
- More difficult deployment and model updates across multiple devices.

### 2.4 Cloud Computing

Cloud computing provides remote computing and storage resources.

Instead of relying entirely on local hardware, data can be transmitted to cloud infrastructure for processing.

Potential responsibilities include:

- Storing historical sensor readings.
- Running computationally intensive models.
- Analysing data across multiple farms.
- Generating reports.
- Monitoring devices remotely.
- Supporting centralized optimization.

**Advantages:**

- Access to scalable computing resources.
- Centralized storage and monitoring.
- Easier integration of multiple data sources.
- Support for larger analytical workloads.

**Limitations:**

- Dependence on network connectivity.
- Communication latency.
- Data transmission costs.
- Potential privacy and security concerns.

---

## 3. Device, Edge and Cloud Processing Comparison

EngineQ should evaluate how different processing locations affect system performance.

| Processing Location | Description | Potential Advantages | Limitations |
|---|---|---|---|
| Device | Processing directly on the microcontroller | Local response, reduced communication | Limited computing resources |
| Edge | Processing on a nearby gateway or edge computer | Lower dependence on remote cloud | Requires additional hardware |
| Cloud | Processing on remote infrastructure | Greater computing and storage capacity | Network dependence and communication latency |

### Smart-Irrigation Example

Consider a soil moisture sensor that measures the moisture level of agricultural soil.

**Device processing:**

The microcontroller processes the sensor reading and makes a simple irrigation decision locally.

**Edge processing:**

The sensor sends readings to a nearby gateway. The gateway processes the data using a lightweight model and determines whether irrigation is required.

**Cloud processing:**

The readings are transmitted to a remote server. The cloud application processes the data and generates an irrigation recommendation.

The same sensor input can therefore produce different system performance depending on where the processing takes place.

This makes processing location an important experimental factor in EngineQ.

---

## 4. Communication Protocols

Communication protocols define how devices exchange information.

Different protocols are suitable for different IoT requirements.

### 4.1 Wi-Fi

Wi-Fi provides wireless network connectivity.

Potential applications:

- ESP32 sensor communication.
- Sending readings to a local gateway.
- Connecting devices to an internet-enabled network.

**Advantages:**

- Widely available.
- Supports relatively high data rates.
- Convenient for local network communication.

**Limitations:**

- Higher power requirements than some low-power alternatives.
- Network coverage limitations.
- Dependence on Wi-Fi infrastructure.

### 4.2 Bluetooth Low Energy (BLE)

BLE is a wireless communication technology designed for low-power devices.

Potential applications:

- Short-range sensor communication.
- Communication between nearby devices.
- Battery-powered IoT applications.

**Advantages:**

- Designed for low-energy communication.
- Suitable for short-range applications.

**Limitations:**

- Limited communication range compared with many Wi-Fi deployments.
- May require a gateway for internet connectivity.

### 4.3 HTTP

HTTP is a request-response communication protocol commonly used by web applications and APIs.

For example, an IoT device may send a sensor reading to a server using an HTTP POST request.

**Advantages:**

- Widely supported.
- Easy integration with web services.
- Suitable for REST API communication.

**Limitations:**

- Request-response communication may introduce additional overhead for frequent sensor updates.
- Not inherently designed around lightweight publish/subscribe messaging.

### 4.4 MQTT

MQTT is a lightweight publish/subscribe messaging protocol designed for communication between devices and applications.

It is particularly relevant to IoT environments where devices may have limited resources or unreliable network connections.

MQTT uses a broker to manage message distribution.

Its main components are:

**Publisher:** A device or application that sends a message.

**Subscriber:** A device or application that receives messages from a topic.

**Broker:** The component that receives published messages and forwards them to relevant subscribers.

For example:

1. An ESP32 collects a soil moisture reading.
2. The ESP32 publishes the reading to an MQTT topic.
3. An MQTT broker receives the message.
4. An EngineQ application subscribed to that topic receives the reading.
5. The application validates and processes the data.

**Advantages:**

- Lightweight messaging.
- Publish/subscribe communication.
- Suitable for device-to-application communication.
- Supports different Quality of Service levels.

**Limitations:**

- Requires a broker.
- Requires suitable security configuration.
- Message delivery depends on network and broker availability.

MQTT is a suitable candidate for future EngineQ device integration.

---

## 5. MQTT Architecture for EngineQ

A possible MQTT-based architecture is:

```mermaid
flowchart LR

    SENSOR["Soil Moisture Sensor"]
    ESP["ESP32 Microcontroller"]
    BROKER["MQTT Broker"]
    ENGINEQ["EngineQ Data Ingestion"]
    SIM["Simulation / Analysis"]
    STORAGE["Results Storage"]

    SENSOR --> ESP
    ESP -->|"Publish sensor readings"| BROKER
    BROKER -->|"Subscribe to sensor topic"| ENGINEQ
    ENGINEQ --> SIM
    SIM --> STORAGE
```

### Example MQTT Topic Structure

Topics can be organized according to device type and location.

For example:

```text
engineq/farm1/field1/soil_moisture
engineq/farm1/field1/temperature
engineq/farm1/field1/humidity
engineq/farm1/device1/status
```

This structure helps separate readings from different devices and locations.

### Example Sensor Payload

A device could publish a JSON message such as:

```json
{
  "device_id": "sensor_01",
  "timestamp": "2026-12-12T10:30:00Z",
  "soil_moisture": 32.5,
  "temperature": 29.4,
  "humidity": 65.2
}
```

The values are illustrative and do not represent actual sensor measurements.

EngineQ should validate incoming messages before using them in simulations or analytical workflows.

Validation may include:

- Checking whether required fields exist.
- Checking data types.
- Validating measurement units.
- Checking timestamps.
- Detecting missing or out-of-range readings.
- Recording device identifiers and data provenance.

---

## 6. Network Performance Parameters

EngineQ needs to evaluate how communication conditions influence IoT and Edge AI performance.

Important network parameters include:

### 6.1 Latency

Latency is the time taken for data to travel from its source to its destination.

For example, it may represent the time between an ESP32 transmitting a sensor reading and EngineQ receiving it.

Lower latency is generally preferable for time-sensitive applications.

### 6.2 Bandwidth

Bandwidth represents the amount of data that can be transmitted over a communication channel within a given time.

Frequent sensor transmissions and larger payloads can increase bandwidth requirements.

### 6.3 Packet Loss

Packet loss occurs when transmitted packets fail to reach their destination.

It can affect the availability and completeness of sensor readings.

### 6.4 Jitter

Jitter refers to variation in packet delivery delay.

For example, sensor messages may arrive at irregular intervals even when the device publishes them at a fixed interval.

### 6.5 Availability

Availability describes whether a device or communication service is accessible when required.

A network with frequent disconnections may affect the reliability of cloud-dependent processing.

### Relevance to EngineQ

| Parameter | Potential Effect |
|---|---|
| Latency | Decision response time |
| Bandwidth | Communication resource consumption |
| Packet loss | Reliability and missing readings |
| Jitter | Consistency of message delivery |
| Availability | Continuity of system operation |

The simulator should eventually allow network conditions to be varied independently so that their impact can be evaluated.

---

## 7. Relationship with EngineQ Experimental Factors

The communication architecture directly influences several experimental factors identified in the smart-irrigation domain research.

| Experimental Factor | Relevance |
|---|---|
| Sensor sampling interval | Determines how frequently sensors collect readings |
| Data transmission interval | Determines how frequently readings are transmitted |
| Processing location | Determines where computations are performed |
| Model complexity | Influences processing requirements |
| Compression level | Influences transmitted data size |
| Network condition | Influences communication performance |

These factors interact with one another.

For example:

- Increasing the sampling frequency may increase the number of sensor readings.
- Increasing the transmission frequency may increase communication overhead.
- Stronger compression may reduce transmitted data volume but require additional processing.
- Cloud processing may increase dependence on network availability.
- Edge processing may reduce remote communication requirements but consume local computing resources.

EngineQ should investigate these trade-offs through controlled experiments.

---

## 8. Proposed EngineQ Communication Architecture

The intended architecture can support three processing configurations.

### 8.1 Device-to-Cloud

Sensor readings are transmitted directly from IoT devices to a cloud application.

Potential use:

- Centralized data processing.
- Historical data storage.
- Remote analytics.

### 8.2 Device-to-Edge

Sensor readings are transmitted to a nearby edge device for local processing.

Potential use:

- Faster local decisions.
- Reduced dependence on remote connectivity.
- Local control and monitoring.

### 8.3 Device-to-Edge-to-Cloud

The edge device processes incoming sensor readings and forwards selected information to cloud infrastructure.

Potential use:

- Local decision-making.
- Centralized historical analysis.
- Reduced transmission of unnecessary raw readings.

These configurations provide a basis for evaluating different processing locations.

---

## 9. Current Implementation and Future Integration

The current Story 3 implementation is primarily a software simulation workflow.

It does not yet demonstrate physical sensor communication or MQTT-based ingestion.

### Current Implementation

- Synthetic simulation inputs are used.
- Experiment configurations are generated using Python.
- Simulation outputs are stored in CSV files.
- Statistical analysis and predictive modelling consume the generated results.
- Classical and quantum optimization modules operate on the resulting datasets.

### Planned Extensions

- ESP32-based sensor integration.
- MQTT broker deployment using Mosquitto.
- Live sensor data ingestion.
- Device and field identification.
- Validation of incoming sensor payloads.
- Edge processing experiments.
- Cloud-based data storage and analysis.

The communication interface should be designed so that future sensor data can be introduced without requiring major changes to the statistical and optimization modules.

---

## 10. Security and Reliability Considerations

IoT communication systems should account for security and reliability from the beginning.

Important considerations include:

### Authentication

Devices should be authenticated before being allowed to publish or receive messages.

### Encryption

Communication should use suitable encryption mechanisms, such as TLS where supported.

### Access Control

Devices should only access the topics and resources required for their functionality.

### Data Validation

Incoming sensor readings should be checked for valid formats, ranges and timestamps.

### Failure Handling

The application should account for:

- Temporary network disconnections.
- Missing sensor readings.
- Duplicate messages.
- Invalid payloads.
- Broker unavailability.

### Safe Physical Control

Any future integration with irrigation pumps or valves must include independent safety mechanisms.

Optimization recommendations should not directly control physical equipment without suitable validation and safety checks.

---

## 11. Recommended Development Approach

The communication architecture should be developed incrementally.

### Phase 1: Software Simulation

- Generate synthetic sensor readings.
- Simulate network conditions.
- Evaluate sampling and transmission intervals.
- Measure latency, bandwidth and reliability proxies.

### Phase 2: Local MQTT Integration

- Set up a local Mosquitto broker.
- Create a simulated MQTT publisher.
- Subscribe to sensor topics using Python.
- Validate and store incoming messages.

### Phase 3: Physical IoT Integration

- Connect an ESP32 to suitable sensors.
- Publish real sensor readings.
- Compare physical readings with synthetic assumptions.
- Evaluate communication performance.

### Phase 4: Edge and Cloud Extensions

- Introduce local edge processing.
- Compare device, edge and cloud processing.
- Explore remote storage and analytics.
- Evaluate system performance under different network conditions.

This phased approach allows EngineQ to develop without requiring physical hardware or cloud infrastructure for the initial prototype.

---

## 12. Technology Selection

| Component | Technology | Purpose | Status |
|---|---|---|---|
| Microcontroller | ESP32 | Sensor acquisition and wireless communication | Planned |
| Wireless connectivity | Wi-Fi | Device network communication | Planned |
| Short-range connectivity | BLE | Low-power device communication | Optional |
| Messaging protocol | MQTT | Device-to-application messaging | Planned |
| MQTT broker | Mosquitto | Message distribution | Planned |
| Data format | JSON | Structured sensor messages | Proposed |
| Application language | Python | Data ingestion and processing | Current platform language |
| API communication | HTTP / FastAPI | External application interfaces | Optional |
| Edge processing | Python-based edge application | Local data processing | Future extension |
| Cloud processing | Cloud infrastructure | Remote storage and analytics | Future extension |

---

## 13. Limitations and Future Considerations

- The current prototype does not include live sensor readings.
- Simulated network behaviour must be validated against real communication conditions.
- MQTT integration requires broker configuration and appropriate security.
- Edge processing requires suitable hardware and resource evaluation.
- Cloud processing introduces network and infrastructure dependencies.
- Sensor calibration and measurement accuracy influence the quality of collected data.
- Communication performance may vary depending on distance, interference and network conditions.
- Real-time physical irrigation control requires independent safety validation.

---

## 14. Conclusion

IoT communication and processing location are important factors in evaluating the performance of smart-irrigation systems.

Device, edge and cloud architectures offer different trade-offs in latency, energy consumption, bandwidth, reliability and computational capability.

MQTT is a suitable candidate for future device communication because of its lightweight publish/subscribe architecture.

The current EngineQ prototype focuses on synthetic simulation and local data exchange. MQTT, Mosquitto, ESP32 and physical sensor integration are planned extensions.

A phased development approach will allow the platform to progress from software simulation to physical IoT experimentation while maintaining a consistent modular architecture.