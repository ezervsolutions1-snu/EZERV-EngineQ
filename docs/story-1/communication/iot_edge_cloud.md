# Story 1: IoT, Edge and Cloud Communication Research

## 1. Objective

This document studies how IoT devices communicate with gateways, edge computing systems and cloud platforms.

The purpose is to define how EngineQ can represent and evaluate different IoT communication and processing architectures.

The initial demonstration uses a smart-irrigation system. The system collects soil moisture and environmental information, processes the readings and determines whether irrigation is required.

EngineQ should be capable of comparing different approaches, such as:

- Processing sensor data directly on the device.
- Sending data to a nearby gateway for processing.
- Sending data to a cloud server for processing.
- Using a combination of edge and cloud processing.

The initial implementation will use simulated devices and data. Physical sensor integration can be considered later.

## 2. Understanding the IoT Communication Architecture

An IoT system generally contains several components that work together.

### 2.1 IoT Device

An IoT device is a physical device that interacts with the real world.

It may collect information using sensors or control physical equipment using actuators.

Examples:
- Soil moisture sensor.
- Temperature and humidity sensor.
- Water flow sensor.
- ESP32 microcontroller.
- Irrigation pump controller.

In the smart-irrigation example, a soil moisture sensor measures the moisture present in the soil.

The sensor produces a reading, which can be transmitted to another component for processing.

### 2.2 Gateway

A gateway acts as an intermediate point between IoT devices and other systems.

It can collect information from multiple devices, organize the readings and forward them to another processing system.

It may also:
- Convert between communication protocols.
- Filter unnecessary data.
- Combine readings from multiple sensors.
- Forward information to an edge system or cloud.
- Support communication between devices that cannot communicate directly with the cloud.

For example, several soil moisture sensors across a field may send readings to one gateway. The gateway forwards the readings to the processing system.

A gateway is not necessarily a powerful computer. It may be a dedicated device or a software service running on an existing computer.

### 2.3 Edge Computing

Edge computing means processing data close to where it is generated rather than sending every operation to a distant cloud server.

An edge system may be a gateway, a local computer or another capable device.

Example:

A soil moisture sensor reports that the soil is dry. An edge system processes the reading and decides whether irrigation should be activated.

**Advantages:**
- Can reduce communication delay.
- Can reduce the amount of data sent to the cloud.
- Can support local decisions when internet connectivity is unavailable, if the system is designed for it.
- Can reduce dependence on continuous cloud communication.

**Limitations:**
- Edge devices have limited computing resources compared with many cloud servers.
- Software must be deployed and maintained on local devices.
- Complex models may not be suitable for smaller hardware.

### 2.4 Cloud Computing

Cloud computing uses remote computing infrastructure accessed through a network, typically the internet.

The cloud can provide:
- Centralized data storage.
- Large-scale processing.
- Machine learning model training.
- Long-term analytics.
- Monitoring across multiple locations.
- Remote access to dashboards and services.

For example, irrigation data from multiple farms could be sent to a cloud platform for long-term analysis.

**Advantages:**
- Can provide greater computing and storage capacity.
- Allows centralized monitoring.
- Supports analysis across multiple devices and locations.
- Makes remote access easier.

**Limitations:**
- Communication depends on network availability.
- Data transmission introduces additional latency.
- Sending frequent readings can increase bandwidth usage.
- Cloud services may introduce recurring costs.

## 3. Comparing Device, Edge and Cloud Processing

The same task can be processed at different locations.

| Processing location | Where computation happens | Example |
|---|---|---|
| Device | On the IoT device itself | ESP32 checks whether soil moisture is below a threshold |
| Edge | On a nearby gateway or local computer | Gateway analyses readings from multiple sensors |
| Cloud | On a remote server | Cloud application analyses readings from multiple farms |

### Example: Smart Irrigation

Assume the soil moisture reading is 18%.

The system has a threshold of 25%. If the reading falls below the threshold, irrigation may be required.

**Device processing:**

The ESP32 receives the sensor value and performs the threshold comparison itself.

**Edge processing:**

The sensor sends the reading to a nearby gateway. The gateway compares the reading against the threshold and makes the decision.

**Cloud processing:**

The sensor sends the reading through a gateway or internet connection to a cloud application. The cloud application performs the comparison and returns a decision.

The result may be the same, but the communication path, delay, energy usage and network dependency can differ.

These differences are exactly what EngineQ should evaluate.

## 4. Communication Between IoT Components

Different communication technologies are used depending on the distance, power requirements, data rate and system design.

### 4.1 Wi-Fi

Wi-Fi allows devices to communicate over a wireless local area network.

It is commonly used when devices need to transmit data to a local network or internet-connected system.

Example:
- ESP32 sends sensor readings to a local computer.
- A gateway receives readings over Wi-Fi.

Advantages:
- Widely available.
- Supports relatively high data rates compared with many low-power IoT protocols.
- Easy to use in prototypes.

Limitations:
- Requires network infrastructure.
- Can consume more power than some low-power communication technologies.
- Coverage depends on access-point range and environmental conditions.

### 4.2 Bluetooth Low Energy (BLE)

BLE is a wireless communication technology designed for devices that need to exchange small amounts of data while conserving power.

It is suitable for short-range communication.

Example:
A battery-powered sensor sends readings to a nearby gateway using BLE.

Advantages:
- Designed for low-power communication.
- Useful for short-range sensor-to-gateway communication.

Limitations:
- Shorter practical range than many Wi-Fi deployments.
- May require a gateway or device with BLE support to forward readings elsewhere.

### 4.3 MQTT

MQTT stands for Message Queuing Telemetry Transport.

It is a lightweight messaging protocol commonly used in IoT systems.

It uses a publish/subscribe communication model.

Instead of one device directly sending information to another specific device, messages are sent through an MQTT broker.

The main components are:

**Publisher:** The device or application that sends a message.

**Subscriber:** The device or application that receives messages by subscribing to a topic.

**Broker:** The intermediary that receives published messages and distributes them to the appropriate subscribers.

Example:

1. A soil moisture sensor publishes a reading.
2. The message is sent to an MQTT broker.
3. An edge application subscribed to the relevant topic receives it.
4. The application processes the reading.
5. The result can be published to another topic.

Example MQTT topic:

`engineq/irrigation/field1/soil_moisture`

Example payload:

```json
{
  "device_id": "sensor_01",
  "soil_moisture": 18.0,
  "temperature": 32.5,
  "timestamp": "2026-12-11T10:30:00Z"
}
```

This is an illustrative message structure, not a measurement from an actual device.

### 4.4 HTTP

HTTP is a request-response communication protocol widely used by websites and web APIs.

A client sends a request to a server, and the server returns a response.

Example:
An IoT gateway sends a POST request containing sensor readings to a backend API.

HTTP is useful for:
- Communication between the dashboard and backend.
- Sending batches of readings to an API.
- Integrating external data services.

MQTT is often more suitable for continuous IoT messaging, while HTTP is useful for application-level requests and integrations. The choice depends on the communication requirements.

## 5. MQTT Broker and Mosquitto

An MQTT broker is the central component that manages message distribution between publishers and subscribers.

Mosquitto is an open-source MQTT broker that can be installed and run locally.

For EngineQ, Mosquitto could support a future prototype in which:

- Simulated sensors publish readings.
- A gateway or edge application subscribes to the readings.
- The backend processes the incoming data.
- Results are published for other components to consume.

This allows the communication workflow to be tested without requiring a physical sensor network.

The initial prototype does not need a cloud MQTT service. A locally running broker is sufficient for a basic communication demonstration.

## 6. Understanding Network Conditions

Real IoT systems do not always operate under ideal network conditions.

Network behaviour can affect the time required to transfer information and whether messages reach their destination.

EngineQ should consider the following conditions.

### 6.1 Latency

Latency is the time taken for information to travel from its source to its destination.

For example, if a sensor sends a reading and the backend receives it after 200 milliseconds, the communication delay is 200 milliseconds.

Latency matters when the system needs to make time-sensitive decisions.

### 6.2 Bandwidth

Bandwidth refers to the capacity of a communication connection to transfer data.

A system transmitting large amounts of sensor data may require more bandwidth.

Increasing the transmission frequency can also increase the total amount of data transferred.

### 6.3 Packet Loss

Data transmitted across a network is carried in units called packets.

Packet loss occurs when some packets fail to reach their destination.

This can result in missing sensor readings or incomplete information.

### 6.4 Network Availability

Network availability describes whether a communication connection is accessible when required.

A poor or unavailable network may prevent sensor readings from reaching a cloud service.

An edge system may still be able to process data locally if the system supports offline operation.

### 6.5 Jitter

Jitter is the variation in packet delivery delay.

For example, readings may arrive after 100 milliseconds, 150 milliseconds and 400 milliseconds instead of arriving at consistent intervals.

This can affect systems that depend on predictable communication timing.

### Relevance to EngineQ

The network condition factor in the IoT domain research should be translated into measurable simulation parameters.

Instead of treating Good, Moderate and Poor as vague labels, each condition should eventually have defined assumptions such as:

- Network latency.
- Packet loss probability.
- Available bandwidth.
- Connection availability.
- Delay variation.

The actual numerical values should be selected from relevant research or explicitly documented assumptions. They should not be presented as measurements from a real farm unless measured data is available.

## 7. Communication Architecture Options for EngineQ

### Architecture A: Device-to-Cloud

Flow:

Sensor → Network → Cloud Application → Result

The device sends readings to a cloud application, where processing takes place.

Advantages:
- Centralized processing.
- Easier long-term storage and monitoring.
- Suitable when devices have limited processing capability.

Limitations:
- Depends on network connectivity.
- Communication delay may affect decisions.
- Frequent data transmission may increase bandwidth consumption.

### Architecture B: Device-to-Edge

Flow:

Sensor → Local Gateway/Edge System → Result

The device sends readings to a nearby processing system.

Advantages:
- Local decisions can be made with lower communication dependency.
- Less data needs to be transmitted to a remote server.
- Useful when connectivity is unreliable.

Limitations:
- Edge hardware has limited resources.
- Local software deployment and maintenance are required.
- Long-term centralized analysis may need another data transfer path.

### Architecture C: Device-to-Edge-to-Cloud

Flow:

Sensor → Edge Gateway → Cloud Application → Dashboard

The edge system performs immediate processing, while selected data is forwarded to the cloud for storage and broader analysis.

Advantages:
- Combines local processing with centralized analytics.
- Can reduce unnecessary cloud transmission.
- Supports local decisions and long-term monitoring.

Limitations:
- More components must be managed.
- Data synchronization and communication need to be handled.
- The system requires clear decisions about which operations happen locally and which happen remotely.

### Proposed direction

EngineQ should support comparing all three architecture patterns conceptually and through simulation.

The initial MVP does not need to deploy three separate physical systems. It can model their differences using configurable processing and communication assumptions.

## 8. How This Fits into EngineQ

EngineQ is intended to evaluate how different system configurations affect performance.

The communication and processing architecture can be represented through the following configurable factors:

| Factor | Possible values or parameters | Effect to investigate |
|---|---|---|
| Processing location | Device, Edge, Cloud | Processing delay and resource usage |
| Sensor sampling interval | Configurable time interval | Reading frequency and data volume |
| Transmission interval | Configurable time interval | Communication frequency and bandwidth |
| Network condition | Good, Moderate, Poor, with defined parameters | Latency, packet loss and reliability |
| Compression level | Off, Light, Strong | Data volume and processing overhead |
| Model complexity | Lightweight, Medium, Heavy | Processing time and resource requirements |

These factors should be evaluated against the responses defined in the IoT domain research:

- Decision accuracy or quality.
- Latency.
- Energy consumption proxy.
- Bandwidth or data volume.
- Reliability.
- Water-use proxy.

The architecture document should preserve the distinction between controllable factors and environmental inputs.

For example, weather and crop water demand influence the irrigation scenario, but they are not communication architecture choices.

## 9. Proposed EngineQ Data Flow

The following describes the planned software workflow.

1. **Data generation or acquisition:** Readings are obtained from simulated devices or suitable datasets.
2. **Device layer:** Sensor readings are represented as messages with device identifiers and timestamps.
3. **Communication layer:** Messages are transferred through a simulated communication path or MQTT.
4. **Processing layer:** The configured device, edge or cloud processing model processes the readings.
5. **Simulation layer:** EngineQ calculates the expected communication and processing behaviour under the selected assumptions.
6. **Analysis layer:** Results are evaluated using statistical and predictive models.
7. **Optimization layer:** Classical and experimental quantum-assisted methods explore suitable configurations.
8. **Presentation layer:** The dashboard displays comparisons and recommendations.

## 10. Security and Reliability Considerations

Communication between IoT devices and backend systems must consider security.

Important considerations include:

- Authentication: verifying the identity of devices and applications.
- Authorization: deciding which devices can publish or receive specific messages.
- Encryption: protecting information while it is transmitted.
- Secure credentials: avoiding hardcoded passwords and secret keys.
- Message validation: checking that incoming data has the expected format and valid values.
- Device identification: associating messages with the correct device.
- Reliability: handling missing, delayed or duplicate messages.

For an initial local prototype, the team should still use clear device identifiers and validate message formats.

A production system would additionally require properly configured transport encryption, device credentials and access controls.

## 11. Implementation Plan

### Phase 1: Simulation without hardware

- Generate sample soil moisture and environmental readings.
- Represent devices through Python classes or simple data structures.
- Simulate device, edge and cloud processing paths.
- Add configurable latency and packet-loss assumptions.
- Compare the resulting performance measures.

### Phase 2: Communication prototype

- Install a local MQTT broker such as Mosquitto.
- Create a simulated sensor publisher.
- Create an MQTT subscriber representing the gateway or backend.
- Send readings in JSON format.
- Record received messages and timestamps.
- Test different transmission intervals.

### Phase 3: Physical device integration

- Explore ESP32-based sensor acquisition.
- Connect an actual soil moisture sensor.
- Publish readings through MQTT.
- Compare physical readings with the simulated data.
- Document hardware limitations and measurement differences.

### Phase 4: Extended architecture

- Evaluate edge deployment on a local computer or gateway.
- Introduce a cloud endpoint if required.
- Study synchronization between local and cloud storage.
- Evaluate security and scalability requirements.

## 12. Research Conclusions

The communication architecture of EngineQ should be modular enough to represent device, edge and cloud processing without requiring all three to be physically deployed in the first version.

MQTT is a suitable protocol to investigate for IoT messaging because its publish/subscribe model separates message producers from consumers.

A local MQTT broker such as Mosquitto can support early communication experiments without requiring paid cloud infrastructure.

The most practical implementation sequence is to begin with simulated readings, introduce simulated network behaviour, demonstrate MQTT communication locally and then consider physical ESP32 integration.

The platform should clearly distinguish actual measurements, public dataset values, synthetic simulation outputs and estimated performance values.

## 13. References

1. OASIS MQTT Version 5.0 Standard: https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html
2. AWS IoT Core - MQTT: https://docs.aws.amazon.com/iot/latest/developerguide/mqtt.html
3. AWS IoT Lens - Edge Computing: https://docs.aws.amazon.com/wellarchitected/latest/iot-lens/iot-edge-computing.html
4. AWS IoT Core - How It Works: https://docs.aws.amazon.com/iot/latest/developerguide/aws-iot-how-it-works.html
5. Eclipse Mosquitto: https://mosquitto.org/