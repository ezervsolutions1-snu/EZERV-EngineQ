# EZERV EngineQ – High-Level Architecture Design

## 1. Objective

This document proposes the high-level architecture for EZERV EngineQ, an engineering intelligence platform intended to design, simulate, evaluate and optimize IoT and Edge AI system configurations.

The architecture is designed to support the initial smart-irrigation demonstration while allowing future integration with physical IoT devices, external datasets, satellite imagery and cloud-based computational resources.

The initial implementation follows a **modular monolith** approach to minimize deployment complexity while maintaining clear separation of responsibilities.

### 1.1 Current Implementation Status

The current prototype is a Python-based, script-driven workflow. It generates experimental configurations, simulates system responses, performs statistical analysis, trains predictive models and runs classical and QAOA-based optimization experiments.

At this stage:

- Synthetic assumptions are used to simulate system behaviour.
- CSV files are used for data exchange between modules.
- Statistical analysis and predictive modelling operate on simulation results.
- Classical and quantum optimization are implemented as separate modules.
- External dataset ingestion, live sensor communication, Streamlit integration and SQLite persistence remain planned extensions.

The architecture described in this document represents both the current prototype and its intended future development.

---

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

For the initial MVP, simulated devices generate readings. MQTT and ESP32 integration can be added as extensions.

### Layer 3: Experiment Design

Responsible for generating structured experiments using Design of Experiments (DoE).

Potential factors:

- Sensor sampling interval.
- Data transmission interval.
- Processing location.
- AI model complexity.
- Data compression level.
- Network conditions.

The experiment generator produces configurations that can be passed to the simulation engine.

### Layer 4: Simulation and Statistical Analysis

The simulation module evaluates each generated configuration.

Potential responses:

- Decision accuracy or quality.
- Processing latency.
- Energy consumption.
- Network bandwidth.
- System reliability.
- Water-use proxy.

Statistical analysis using ANOVA and regression helps identify influential factors and relationships between input parameters and system responses.

### Layer 5: Prediction and Optimization

This layer contains two major components.

**A. Predictive Modelling**

Scikit-learn models are trained using experimental results to estimate the performance of configurations that have not yet been simulated.

**B. Optimization**

The optimization layer is divided into:

1. Classical Optimization:
   - Grid or exhaustive search.
   - Evolutionary methods.
   - Multi-objective optimization approaches.
   - Pareto analysis.

2. Quantum Optimization:
   - Qiskit.
   - Qiskit Aer.
   - QAOA experimentation for suitably formulated small problems.

Both approaches should receive equivalent problem formulations wherever a direct comparison is intended.

### Layer 6: Presentation

Streamlit is proposed for the initial user interface.

It will display:

- Experiment configurations.
- Simulation results.
- Statistical analysis.
- Prediction results.
- Optimization recommendations.
- Performance trade-offs.

Plotly or Matplotlib can be used for visualization.

---

## 3. High-Level Architecture Diagram

The following diagram distinguishes the current script-based workflow from planned platform integrations.

```mermaid
flowchart TB

    subgraph INPUT["1. Data Acquisition"]
        PUBLIC["Public Datasets / Weather APIs"]
        SAT["Landsat Satellite Data"]
        SYNTH["Synthetic Environmental and Sensor Inputs"]
        ESP["ESP32 Sensors (Future Extension)"]
    end

    subgraph CORE["2. EngineQ Python Application"]
        DOE["experiment_design.py"]
        SIM["simulation.py"]
        ANALYSIS["statistical_analysis.py"]
        ML["predictive_model.py"]

        subgraph OPT["3. Optimization"]
            CLASSICAL["classical_optimization.py"]
            QUANTUM["qaoa_optimization.py"]
        end

        RESULTS["Experiment Results and Reports"]
    end

    subgraph STORAGE["4. Current File-Based Storage"]
        MATRIX[("experiment_matrix.csv")]
        SIMRESULTS[("simulation_results.csv")]
        REPORTS[("Analysis / Prediction / Optimization Reports")]
        MODELS[("Saved ML Models")]
    end

    subgraph FUTURE["5. Planned Platform Components"]
        UI["Streamlit Dashboard"]
        DB[("SQLite Database")]
        MQTT["MQTT Broker / Device Ingestion"]
    end

    PUBLIC -.-> SIM
    SAT -.-> SIM
    SYNTH --> SIM
    ESP -.-> MQTT
    MQTT -.-> SIM

    DOE --> MATRIX
    MATRIX --> SIM
    SIM --> SIMRESULTS
    SIMRESULTS --> ANALYSIS
    SIMRESULTS --> ML
    SIMRESULTS --> CLASSICAL

    ANALYSIS --> REPORTS
    ML --> MODELS
    ML --> CLASSICAL
    CLASSICAL --> REPORTS
    CLASSICAL --> QUANTUM
    QUANTUM --> REPORTS

    UI -.-> DOE
    UI -.-> SIM
    UI -.-> REPORTS
    DB -.-> SIMRESULTS
    DB -.-> REPORTS
```

**Note:** Solid arrows represent the current script-based workflow or file hand-offs. Dashed arrows represent planned integrations that are not yet demonstrated in the current implementation.

The quantum optimizer is an experimental component. Its final interface depends on the mathematical formulation and objective definitions selected.

---

## 4. Proposed Data Flow

The proposed workflow is:

1. Data is obtained from available public datasets, external APIs or simulated/physical devices.
2. The ingestion interface validates and organizes the input data.
3. Users define controllable factors, their levels, objectives and constraints.
4. The DoE module generates experiment configurations.
5. The simulation engine executes the configurations.
6. Experimental inputs and outputs are stored.
7. Statistical analysis identifies significant factors and relationships.
8. Predictive models estimate responses for untested configurations.
9. Classical and quantum optimization components investigate suitable optimization problems.
10. The results module presents comparisons and recommendations through the dashboard.

### 4.1 Current Script-Based Data Flow

The current Story 3 implementation follows this sequence:

1. `experiment_design.py` generates the experimental configuration matrix.
2. The experiment matrix is saved as `data/experiment_matrix.csv`.
3. `simulation.py` reads the matrix and generates synthetic simulation results.
4. The results are saved as `data/simulation_results.csv`.
5. `statistical_analysis.py` analyses the simulation results and generates statistical reports and plots.
6. `predictive_model.py` trains and evaluates predictive models using the simulation results.
7. `classical_optimization.py` aggregates configurations and identifies Pareto-optimal solutions.
8. `qaoa_optimization.py` reads the configuration summary and performs a small QAOA-based optimization experiment.
9. Reports and saved models are written to their respective output directories.

CSV files currently act as the integration interface between these independent scripts.

---

## 5. Proposed Technology Allocation

| Component | Technology | Responsibility / Status |
|---|---|---|
| Dashboard | Streamlit | Planned user interface |
| Application logic | Python | Core application functionality |
| Experiment design | Python `itertools` | Generates the current full-factorial experiment matrix |
| Data processing | NumPy, Pandas | Numerical operations and data processing |
| Simulation | Python | Generates synthetic system responses |
| Statistical analysis | Statsmodels, Matplotlib | ANOVA, factor effects and plots |
| Predictive modelling | Scikit-learn, Joblib | Model training, cross-validation and model saving |
| Classical optimization | NumPy, Pandas | Configuration comparison and Pareto analysis |
| Quantum optimization | Qiskit | Experimental QAOA implementation |
| Quantum simulation | Qiskit Aer | Quantum circuit simulation |
| Current data exchange | CSV files | Transfers data between scripts |
| Planned storage | SQLite | Persistent experiment and result storage |
| Visualization | Matplotlib, Plotly | Results visualization |
| IoT messaging | MQTT, Mosquitto | Future device communication |
| Physical devices | ESP32 | Future sensor integration |
| Optional API layer | FastAPI | Future external HTTP interfaces |

**Technology selection note:** The current experiment generator uses Python's `itertools.product` rather than PyDOE3. Additional DoE libraries can be evaluated if more advanced experimental designs are required.

---

## 6. Initial MVP Deployment

The first version is intended to run on a conventional laptop.

### Proposed deployment

- One Python application.
- Streamlit dashboard.
- Local SQLite database.
- Simulated IoT devices.
- Local simulation and analytical modules.
- Classical optimization.
- Small quantum-circuit simulations using Qiskit Aer.
- Local storage of experimental results and reports.

### Current prototype deployment

The current prototype primarily consists of independently executable Python scripts.

It uses:

- Local Python execution.
- CSV files for experiment and result exchange.
- Synthetic simulation data.
- Local report and model storage.
- Classical optimization.
- A small QAOA-based quantum simulation experiment.

FastAPI, MQTT, physical ESP32 integration and SQLite are optional extensions rather than mandatory dependencies of the current prototype.

---

## 7. Architectural Rationale

A modular monolith is recommended because:

- The MVP has a limited number of users and computational requirements.
- Independent microservice deployment is not currently necessary.
- Local execution reduces infrastructure requirements.
- Modular boundaries allow individual components to be tested independently.
- CSV-based interfaces allow the initial scripts to work independently.
- Future service extraction remains possible if computational or deployment requirements justify it.

The separation between experiment design, simulation, analysis, prediction and optimization also makes it easier to replace or improve individual modules without redesigning the entire platform.

For example, the simulation module can eventually be extended to accept real sensor readings without requiring the predictive modelling or optimization modules to be completely rewritten, provided the input/output structure remains consistent.

---

## 8. Limitations and Future Considerations

- Satellite imagery does not directly replace ground-level soil moisture measurements.
- Public datasets may not represent the target farm's actual conditions.
- Simulated device readings require validation against real hardware.
- The current simulation assumptions are illustrative and are not calibrated against physical devices or field measurements.
- Quantum simulation is computationally limited and does not demonstrate quantum advantage.
- Optimization results depend on the quality of the mathematical formulation and input data.
- Different optimization methods must use aligned objectives and constraints for a fair comparison.
- Actual physical pump control requires independent safety mechanisms.
- External API availability, usage restrictions and data coverage must be evaluated before integration.
- The current CSV-based workflow may need a more structured persistence layer as the platform grows.

---

## 9. Research Status

This architecture is a proposed design for the EngineQ MVP, with an initial script-based prototype already developed.

The current modules demonstrate the basic experimental workflow, but the complete platform architecture has not yet been integrated into a single dashboard-driven application.

The following areas require further validation:

- Integration of external agricultural and weather datasets.
- Selection and validation of environmental input parameters.
- Expansion of the experiment design to cover additional factors.
- Inclusion of the water-use proxy in simulation outputs.
- Alignment of classical and quantum optimization objectives.
- Integration of a common results and storage interface.
- Streamlit dashboard development.
- Optional MQTT and physical ESP32 integration.
- Feasibility of the proposed quantum optimization approach.

Detailed API selection, dataset feasibility and experimental parameter selection are documented in their respective research documents.

---

## 10. Integration with Story 2: IoT Domain Research

The architecture is based on the smart-irrigation domain and experimental requirements identified in Story 2.

### 10.1 Controllable Experimental Factors

The broader experiment design should support the following factors:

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

This separation is important because environmental conditions describe the scenario being simulated, whereas controllable factors describe the system configuration being evaluated.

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

---

## 11. Alignment with the Current Story 3 Implementation

The current prototype implements an initial subset of the experimental requirements defined in Story 2.

### 11.1 Experiment Design

The current `experiment_design.py` generates a full-factorial design using four factors:

| Factor | Current Levels |
|---|---|
| Sensor sampling interval | 1, 15 minutes |
| Data transmission interval | 1, 15 minutes |
| Model complexity | Lightweight, Heavy |
| Compression | Off, Strong |

This produces 16 experimental configurations.

Processing location is currently fixed to Edge, and network condition is fixed to Moderate. These two factors are not varied in the current experiment matrix.

The six-factor design described in Section 10 remains the broader domain requirement and can be introduced in a later iteration.

### 11.2 Simulation

The current `simulation.py` reads the experiment matrix and generates synthetic results for five replicates per configuration.

The current simulation produces:

- Decision quality.
- Decision latency.
- Energy proxy.
- Bandwidth per day.
- Reliability.

Water-use proxy is identified as a domain response in Story 2 but is not currently generated by the simulation.

With 16 configurations and five replicates per configuration, the current experiment produces **80 simulation observations**.

The simulation assumptions are illustrative and are not calibrated against physical devices or real farm measurements.

### 11.3 Statistical Analysis

The `statistical_analysis.py` module calculates factor-level effects, performs ANOVA where appropriate and generates main-effect plots.

It uses the simulation results as its input.

The current implementation considers the main effects and two-factor interactions in its ANOVA formula.

### 11.4 Predictive Modelling

The `predictive_model.py` module evaluates:

- Linear Regression.
- Random Forest.
- Gradient Boosting.

It uses GroupKFold cross-validation based on design run IDs so that replicates belonging to the same configuration are kept together during validation.

The evaluated responses are:

- Decision quality.
- Decision latency.
- Energy proxy.
- Bandwidth.
- Reliability.

The module compares models using MAE, RMSE and R² and saves selected models and evaluation results.

### 11.5 Classical Optimization

The `classical_optimization.py` module aggregates replicate results by configuration and identifies Pareto-optimal configurations.

It considers five objectives:

- Maximize decision quality.
- Maximize reliability.
- Minimize latency.
- Minimize energy proxy.
- Minimize bandwidth.

The Pareto frontier represents configurations for which no other evaluated configuration is at least as good in all objectives and strictly better in at least one.

### 11.6 Quantum Optimization

The `qaoa_optimization.py` module formulates a small configuration selection problem using a one-hot QUBO representation.

It currently considers four objectives:

- Decision quality.
- Latency.
- Energy proxy.
- Bandwidth.

Reliability is not currently included in its objective formulation.

The quantum module uses Qiskit and Qiskit Aer to perform a QAOA-based experiment on the configuration selection problem.

The classical and quantum optimization outputs do not yet use exactly the same objective set. A fair comparison requires the objective definitions, weights, normalization and constraints to be aligned before comparing results.

The QAOA experiment is a small quantum-simulation study. It does not demonstrate quantum advantage over classical optimization.

### 11.7 Current Integration Boundaries

The current prototype exchanges data through CSV files:

1. `experiment_design.py` generates `data/experiment_matrix.csv`.
2. `simulation.py` reads the experiment matrix and generates `data/simulation_results.csv`.
3. Statistical analysis, predictive modelling and classical optimization consume the simulation results.
4. The quantum optimization module consumes the configuration summary generated by classical optimization.
5. Reports and model files are saved in their respective output directories.

The Streamlit dashboard, SQLite database, external data ingestion and physical IoT communication are not yet demonstrated in the provided implementation.

These are identified as future integration tasks rather than completed features.

---

## 12. Conclusion

The proposed EngineQ architecture uses a modular monolith to support the development of an engineering-intelligence platform for IoT and Edge AI system optimization.

The current Python prototype establishes the initial experimental workflow through experiment generation, simulation, statistical analysis, predictive modelling and classical and quantum optimization.

The architecture retains flexibility for future extensions, including external agricultural data, real sensor integration, persistent database storage and an interactive dashboard.

The next development stage should focus on validating the current simulation assumptions, expanding experimental coverage, aligning optimization objectives and integrating the individual modules into a unified platform.

The architecture will evolve based on implementation results and the feasibility of the proposed technologies.