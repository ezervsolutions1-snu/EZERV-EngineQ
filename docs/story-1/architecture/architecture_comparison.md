# Architecture Comparison: Modular Monolith vs Microservices

## 1. Objective

This document evaluates suitable software architecture approaches for EZERV EngineQ.

EngineQ is intended to be a modular engineering-intelligence platform for designing, simulating, evaluating, and optimizing IoT and Edge AI configurations.

The architecture should support the initial smart-irrigation demonstration while allowing future integration of physical IoT devices, external datasets, predictive models, and optimization techniques.

The two approaches considered are:

1. Modular monolithic architecture.
2. Microservices architecture.

## 2. Understanding the Two Approaches

### 2.1 Modular Monolithic Architecture

A modular monolith is an application built and deployed as one unit, but internally organized into separate modules.

Each module is responsible for a specific functionality and communicates with other modules through defined interfaces.

For EngineQ, the modules could include:

- Data acquisition
- Experiment design
- Simulation
- Statistical analysis
- Predictive modelling
- Classical optimization
- Quantum optimization
- Visualization and reporting

Although these modules belong to one application, their responsibilities remain separate.

**Advantages**

- Simpler development and deployment.
- Easier debugging and testing.
- Lower infrastructure requirements.
- Modules can share data structures and common utilities.
- Suitable for a small development team.
- Allows the application to run on a normal laptop.

**Limitations**

- Modules are deployed together.
- A failure in a shared application process may affect multiple modules.
- Scaling individual modules independently is difficult.
- Poorly defined module boundaries can lead to tightly coupled code.

### 2.2 Microservices Architecture

Microservices architecture divides an application into independently deployable services.

Each service handles a specific business or technical responsibility and communicates with other services through APIs, messaging systems, or other network protocols.

For EngineQ, possible services could include:

- Data acquisition service
- Experiment management service
- Simulation service
- Predictive modelling service
- Optimization service
- Dashboard/API service

**Advantages**

- Services can be developed and deployed independently.
- Individual services can be scaled separately.
- Different technologies can be used for different services.
- Failures can be isolated with suitable service boundaries and resilience mechanisms.
- Useful for large systems with multiple development teams.

**Limitations**

- Requires additional infrastructure and deployment configuration.
- Network communication introduces complexity and latency.
- Service discovery, authentication, monitoring, and API management must be handled.
- Debugging across multiple services is more difficult.
- Data consistency and communication failures need to be considered.
- Greater operational overhead for a small team.

## 3. Comparison

| Evaluation factor | Modular monolith | Microservices |
|---|---|---|
| Development complexity | Lower | Higher |
| Deployment | Single application | Multiple services |
| Infrastructure | Minimal | More extensive |
| Communication | Internal module interfaces | APIs or messaging |
| Independent scaling | Limited | Supported |
| Independent deployment | No | Yes |
| Debugging | Generally simpler | More complex |
| Fault isolation | More limited | Can be stronger with proper design |
| Team suitability | Small development team | Larger teams |
| Initial laptop execution | Straightforward | Requires additional setup |

## 4. Recommended Architecture for EngineQ

A **modular monolithic architecture** is recommended for the initial implementation.

EngineQ is currently a research and development platform with a limited initial demonstration. Its primary requirement is to integrate several computational stages into a reproducible workflow rather than operate multiple independently scaled services.

A modular monolith provides the necessary separation of responsibilities without introducing unnecessary deployment and communication overhead.

The proposed modules are:

| Module | Responsibility |
|---|---|
| Data acquisition | Load synthetic, uploaded, or external data |
| Experiment design | Generate combinations of experimental factors |
| Simulation | Evaluate configurations under specified conditions |
| Statistical analysis | Calculate factor effects and statistical relationships |
| Predictive modelling | Train and evaluate prediction models |
| Classical optimization | Identify suitable configurations and Pareto-optimal solutions |
| Quantum optimization | Experiment with QAOA-based optimization |
| Visualization | Display experiment results and comparisons |

Each module should expose clearly defined functions or interfaces so that other modules can use its functionality without depending on its internal implementation.

## 5. Proposed Project Structure

A possible project structure is:

```text
EZERV-EngineQ/
│
├── app.py
│
├── src/
│   ├── data_acquisition/
│   ├── experiment_design/
│   ├── simulation/
│   ├── analysis/
│   ├── prediction/
│   ├── optimization/
│   │   ├── classical/
│   │   └── quantum/
│   └── visualization/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│
├── reports/
│
├── docs/
│
├── tests/
│
└── requirements.txt
```

This is a proposed logical organization. Existing scripts can be moved into these modules gradually rather than requiring an immediate restructuring of the current implementation.

## 6. How the Architecture Supports the Workflow

The modules follow a sequential workflow:

1. Data acquisition provides the input data.
2. Experiment design generates the configurations to be evaluated.
3. Simulation evaluates each configuration.
4. Statistical analysis identifies relationships between factors and responses.
5. Predictive modelling estimates system performance for configurations.
6. Classical optimization identifies suitable configurations and Pareto trade-offs.
7. Quantum optimization experiments with QAOA for a selected optimization formulation.
8. Visualization presents the results.

The experiment results should be exchanged through clearly defined data structures or files. In the current implementation, CSV files provide this integration.

The classical and quantum optimization components remain separate modules because they use different algorithms and have different computational requirements.

## 7. Future Evolution

The modular monolith does not prevent EngineQ from adopting microservices in the future.

If the platform expands, selected modules may be extracted into independent services.

For example:

- A computationally intensive simulation module could become a separate service.
- Physical IoT devices could communicate through an MQTT broker.
- A prediction service could be deployed independently.
- Quantum optimization could run on an external quantum computing service when appropriate.
- A central API could coordinate requests from different components.

Such changes should be driven by actual requirements such as independent scaling, deployment needs, computational load, or team size.

A migration to microservices should not be undertaken merely to make the architecture appear more advanced.

## 8. Feasibility on a Normal Laptop

The proposed modular monolith is feasible for the initial demonstration on a standard development laptop.

The current workflow primarily uses Python scripts, CSV files, and commonly available scientific computing libraries.

The initial implementation includes:

- Experiment generation using Python.
- Synthetic simulation.
- Statistical analysis using Python libraries.
- Predictive modelling using Scikit-learn.
- Classical Pareto analysis.
- An experimental QAOA implementation using Qiskit and Qiskit Aer.

The quantum component uses a simulator rather than requiring access to physical quantum hardware. Its execution time and scalability will depend on the optimization formulation and simulation settings.

A lightweight dashboard can be added using Streamlit to present the workflow and its outputs.

The initial architecture therefore avoids the need for multiple servers, container orchestration, or distributed infrastructure.

## 9. Conclusion

A modular monolithic architecture is the most appropriate starting point for EZERV EngineQ.

It provides clear separation between data acquisition, experiment design, simulation, analysis, prediction, and optimization while keeping development and deployment manageable.

The architecture can evolve towards microservices if future requirements justify independent deployment or scaling.

This approach supports the immediate smart-irrigation demonstration while preserving flexibility for future IoT and Edge AI integrations.