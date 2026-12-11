
# EZERV EngineQ – High-Level Architecture Design

## 1. Objective

This document proposes the high-level architecture for EZERV EngineQ, an engineering intelligence platform intended to design, simulate, evaluate and optimize IoT and Edge AI system configurations.

The architecture is designed to support the initial smart-irrigation demonstration while allowing future integration with physical IoT devices, external datasets, satellite imagery and cloud-based computational resources.

The initial implementation follows a modular monolith approach to minimize deployment complexity while maintaining clear separation of responsibilities.

## 2. Proposed Architecture Layers

### Layer 1: Data Acquisition

Responsible for obtaining the input data required by the platform.

Potential sources:

- Public agricultural datasets.
- Landsat satellite imagery.
- Weather data APIs.
- Simulated IoT sensor readings.
- Optional ESP32-based sensor readings.

The platform should distinguish between measured, simulated and externally estimated data.

### Layer 2: Device and Communication

Responsible for representing IoT devices and managing communication.

Potential technologies:

- ESP32 microcontrollers.
- MQTT messaging protocol.
- Mosquitto MQTT broker.
- Python-based simulated devices.

For the initial MVP, simulated devices will generate readings. MQTT and ESP32 integration can be added as an extension.

### Layer 3: Experiment Design

Responsible for generating structured experiments using Design of Experiments (DoE).

Potential factors:

- Sensor sampling interval.
- Data transmission interval.
- Processing location.
- AI model complexity.
- Data compression level.
- Network conditions.

The experiment generator will produce configurations that can be passed to the simulation engine.

### Layer 4: Simulation and Statistical Analysis

The simulation module evaluates each generated configuration.

Potential responses:

- Decision accuracy.
- Processing latency.
- Energy consumption.
- Network bandwidth.
- System reliability.
- Water-use proxy.

Statistical analysis using ANOVA and regression will help identify influential factors and relationships between input parameters and system responses.

### Layer 5: Prediction and Optimization

This layer contains two major components.

**A. Predictive Modelling**

Scikit-learn models can be trained using experimental results to estimate the performance of configurations that have not yet been simulated.

**B. Optimization**

The optimization layer is divided into:

1. Classical Optimization:
   - SciPy Optimize.
   - Suitable evolutionary methods.
   - Multi-objective optimization approaches.

2. Quantum Optimization:
   - Qiskit.
   - Qiskit Aer.
   - QAOA experimentation for suitably formulated small problems.

Both approaches should receive equivalent problem formulations where comparison is intended.

### Layer 6: Presentation

Streamlit will provide the initial user interface.

It will display:

- Experiment configurations.
- Simulation results.
- Statistical analysis.
- Prediction results.
- Optimization recommendations.
- Performance trade-offs.

Plotly or Matplotlib can be used for visualization.

## 3. High-Level Architecture Diagram

```mermaid
flowchart TB

    subgraph INPUT["1. Data Acquisition"]
        SAT["Landsat Satellite Data"]
        WEATHER["Weather APIs"]
        DATA["Public Agricultural Datasets"]
        SENSOR["Simulated / ESP32 Sensors"]
    end

    subgraph COMM["2. Device and Communication"]
        MQTT["MQTT Broker (Future Extension)"]
        ADAPTER["Common Data Ingestion Interface"]
    end

    subgraph CORE["3. EngineQ Modular Application"]
        UI["Streamlit Dashboard"]

        DOE["Experiment Design Module"]
        SIM["Simulation Engine"]
        ANALYSIS["Statistical Analysis (ANOVA / Regression)"]
        ML["Predictive Modelling"]

        subgraph OPT["Optimization Layer"]
            CLASSICAL["Classical Optimizer"]
            QUANTUM["Quantum Optimizer (Qiskit / QAOA)"]
        end

        RESULTS["Results and Recommendation Module"]
    end

    DB[("SQLite Database")]

    SAT --> ADAPTER
    WEATHER --> ADAPTER
    DATA --> ADAPTER
    SENSOR --> MQTT
    MQTT --> ADAPTER

    ADAPTER --> SIM
    UI --> DOE
    DOE --> SIM
    SIM --> ANALYSIS
    SIM --> DB
    ANALYSIS --> ML
    ANALYSIS --> CLASSICAL
    ML --> CLASSICAL
    ML --> QUANTUM
    CLASSICAL --> RESULTS
    QUANTUM --> RESULTS
    RESULTS --> UI
    DB <--> UI
    ANALYSIS --> DB
    RESULTS --> DB
```

Note: This diagram represents the proposed logical architecture. The quantum optimizer is an experimental component, and its final interface will depend on the mathematical formulation selected.

## 4. Proposed Data Flow

1. Data is obtained from available public datasets, external APIs or simulated/physical devices.
2. The ingestion interface validates and organizes the input data.
3. Users define controllable factors, their levels, objectives and constraints.
4. The DoE module generates experiment configurations.
5. The simulation engine executes the configurations.
6. Experimental inputs and outputs are stored in the database.
7. Statistical analysis identifies significant factors and relationships.
8. Predictive models estimate responses for untested configurations.
9. Classical and quantum optimization components investigate suitable optimization problems.
10. The results module presents comparisons and recommendations through the dashboard.

## 5. Proposed Technology Allocation

| Component | Technology | Responsibility |
|---|---|---|
| Dashboard | Streamlit | User interaction |
| Application logic | Python | Core functionality |
| API (optional) | FastAPI | External HTTP interfaces |
| Data computation | NumPy, Pandas | Numerical operations and data processing |
| Experiment design | SciPy, pyDOE3 | Experiment generation |
| Statistical analysis | Statsmodels | ANOVA and regression |
| Prediction | Scikit-learn | Predictive models |
| Classical optimization | SciPy Optimize | Classical optimization |
| Quantum optimization | Qiskit | Quantum algorithm implementation |
| Quantum simulation | Qiskit Aer | Quantum circuit simulation |
| Storage | SQLite | Experiment and result persistence |
| Visualization | Plotly, Matplotlib | Results visualization |
| IoT messaging (future) | MQTT, Mosquitto | Device communication |

## 6. Initial MVP Deployment

The first version is intended to run on a conventional laptop.

Proposed deployment:

- One Python application.
- Streamlit dashboard.
- Local SQLite database.
- Simulated IoT devices.
- Local simulation and analytical modules.
- Classical optimization.
- Small quantum-circuit simulations using Qiskit Aer.

FastAPI, MQTT and physical ESP32 integration are optional extensions rather than mandatory MVP dependencies.

## 7. Architectural Rationale

A modular monolith is recommended because:

- The MVP has a limited number of users and computational requirements.
- Independent microservice deployment is not currently necessary.
- Local execution reduces infrastructure requirements.
- Modular boundaries allow individual components to be tested independently.
- Future service extraction remains possible if computational or deployment requirements justify it.

## 8. Limitations and Future Considerations

- Satellite imagery does not directly replace ground-level soil moisture measurements.
- Public datasets may not represent the target farm's actual conditions.
- Simulated device readings require validation against real hardware.
- Quantum simulation is computationally limited and does not demonstrate quantum advantage.
- Optimization results depend on the quality of the mathematical formulation and input data.
- Actual physical pump control requires independent safety mechanisms.

## 9. Research Status

This architecture is a proposed design for the EngineQ MVP. Its components and integration assumptions must be validated through implementation and testing.

Detailed API selection, dataset feasibility and experimental parameter selection will be documented in their respective research documents.


## 10. Integration with Story 2: IoT Domain Research

The architecture is based on the smart-irrigation domain and experimental requirements identified in Story 2.

### 10.1 Controllable Experimental Factors

The Experiment Design Module should support the following factors:

| Factor | Example Levels |
|---|---|
| Sensor sampling interval | 1, 5, 15 minutes |
| Data transmission interval | 1, 5, 15 minutes |
| Processing location | Device, Edge, Cloud |
| Model complexity | Lightweight, Medium, Heavy |
| Compression level | Off, Lightweight, Strong |
| Network condition | Good, Moderate, Poor |

These factors are provisional and must be validated against the simulator's assumptions.

### 10.2 Environmental Inputs

The simulation module should accept environmental scenario inputs separately from controllable factors.

Examples:

- Initial soil moisture.
- Weather and dryness profile.
- Crop water demand.
- Sensor noise and calibration error.
- Network availability and packet loss.

### 10.3 Simulation Responses

Each experiment should produce measurable outputs:

| Response | Measurement |
|---|---|
| Decision quality | Accuracy or other agreed classification metric |
| Decision latency | Time required to generate a decision |
| Energy proxy | Estimated sensing, processing and communication cost |
| Bandwidth | Data transmitted per simulation period |
| Reliability | Successful delivery/decision ratio |
| Water-use proxy | Simulated irrigation volume or pump-on duration |

### 10.4 Optimization Integration

The optimization layer should support multiple objectives rather than assuming that one configuration is best in every situation.

Potential objectives:

- Minimize energy consumption.
- Minimize decision latency.
- Minimize water-use proxy.
- Maximize decision quality.
- Maximize reliability.

Candidate classical methods include grid search, evolutionary algorithms and multi-objective optimization.

Quantum optimization will be explored separately using a suitably formulated small problem.

### 10.5 Data Acquisition Integration

The ingestion layer should support multiple data sources:

- Public agricultural datasets.
- Weather APIs.
- Landsat satellite imagery where relevant.
- Synthetic sensor data.
- Optional ESP32 sensor readings.

Each dataset should retain its source, timestamp, units, geographical coverage and data provenance.

The platform should distinguish measured data, externally derived estimates and synthetic simulation inputs.

### 10.6 Research Dependency

Story 2 defines the domain parameters, responses and optimization objectives.

Story 1 translates these requirements into software modules, interfaces, storage mechanisms and technology choices.

The simulation and optimization components should therefore use a common, documented input/output structure.
