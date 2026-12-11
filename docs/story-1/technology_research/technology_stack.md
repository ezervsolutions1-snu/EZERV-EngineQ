# EZERV EngineQ – Technology Stack Research and Feasibility

## 1. Objective

This document evaluates the technologies required to develop EZERV EngineQ, an engineering intelligence platform for designing, simulating, evaluating and optimizing IoT and Edge AI system configurations.

The technology stack is selected based on the following requirements:

- Ability to run the initial prototype on a conventional laptop.
- Support for experimental design and simulation.
- Statistical analysis of experimental results.
- Predictive modelling using machine learning.
- Classical and quantum optimization.
- Future integration with IoT devices and external datasets.
- Modular development and maintainability.

The initial implementation prioritizes Python-based open-source technologies to reduce development complexity and infrastructure requirements.

---

## 2. Programming Language

### Python

Python is selected as the primary programming language for EngineQ.

**Reasons for selection:**

- Extensive libraries for numerical computation and data analysis.
- Strong support for machine learning and optimization.
- Availability of quantum computing frameworks such as Qiskit.
- Compatibility with IoT communication libraries.
- Easy integration with visualization and dashboard frameworks.
- Suitable for rapid prototyping and experimentation.

Python is used across the current Story 3 implementation for experiment generation, simulation, statistical analysis, predictive modelling and optimization.

---

## 3. Application and Dashboard Framework

### 3.1 Streamlit

Streamlit is proposed as the primary dashboard framework.

It allows Python applications to be converted into interactive web-based interfaces without requiring a separate frontend development stack.

**Potential responsibilities:**

- Accepting experimental parameters.
- Displaying generated experiment configurations.
- Running simulation workflows.
- Presenting statistical analysis.
- Displaying predictive model performance.
- Comparing optimization results.
- Visualizing performance trade-offs.

**Advantages:**

- Simple Python-based development.
- Minimal frontend complexity.
- Suitable for data-oriented applications.
- Can run locally on a conventional laptop.

**Status:** Planned. The current Story 3 scripts are not yet integrated into a Streamlit dashboard.

### 3.2 FastAPI

FastAPI is a Python framework for developing HTTP APIs.

It may be useful if EngineQ eventually needs to expose its simulation or optimization functionality to external applications.

Potential applications:

- Receiving experiment configurations.
- Triggering simulation jobs.
- Returning optimization results.
- Integrating with external IoT platforms.

**Status:** Optional future extension. A separate API layer is not necessary for the initial local MVP.

---

## 4. Data Processing and Numerical Computation

### 4.1 NumPy

NumPy provides numerical arrays and mathematical operations.

Potential uses:

- Numerical simulation.
- Objective function calculations.
- Statistical calculations.
- Optimization-related computations.

**Status:** Used in the current simulation and optimization implementation.

### 4.2 Pandas

Pandas provides tools for working with structured tabular data.

Potential uses:

- Reading and writing CSV files.
- Processing experiment matrices.
- Aggregating simulation replicates.
- Preparing datasets for machine learning.
- Comparing configuration performance.

**Status:** Used extensively in the current implementation.

### 4.3 CSV

CSV files provide a simple format for exchanging structured data between independent Python modules.

Current usage:

- `data/experiment_matrix.csv`
- `data/simulation_results.csv`
- Configuration summaries.
- Statistical and optimization reports.

CSV is suitable for the current prototype because the experiment size is small and the scripts can operate independently.

However, a more structured storage mechanism may be required as the platform grows.

**Status:** Current data exchange mechanism.

---

## 5. Experiment Design

### Python itertools

The current experiment generator uses Python's `itertools.product` to generate full-factorial combinations of experimental factors.

For the current four-factor experiment:

| Factor | Levels |
|---|---|
| Sampling interval | 1, 15 minutes |
| Transmission interval | 1, 15 minutes |
| Model complexity | Lightweight, Heavy |
| Compression | Off, Strong |

The total number of configurations is:

2 × 2 × 2 × 2 = 16.

The module also randomizes execution order using a fixed seed for reproducibility.

**Status:** Used in `experiment_design.py`.

### Additional DoE Libraries

Libraries such as SciPy and PyDOE can be evaluated if EngineQ requires more advanced experimental designs.

Potential designs include:

- Fractional factorial designs.
- Latin Hypercube Sampling.
- Response Surface Methodology.
- Central Composite Designs.

These may become useful when the number of experimental factors and levels increases.

**Status:** Potential future extension. The current implementation does not depend on PyDOE3.

---

## 6. Simulation

### Python-based Simulation

The initial simulation engine is implemented using Python.

It evaluates different experimental configurations and generates synthetic performance responses.

Current simulation outputs include:

- Decision quality.
- Decision latency.
- Energy proxy.
- Bandwidth per day.
- Reliability.

The current setup uses:

- 16 configurations.
- Five replicates per configuration.
- 80 simulation observations.

The simulator uses illustrative assumptions such as sensor reading size, packet overhead and network packet loss.

These assumptions are not calibrated against real devices or field measurements.

**Status:** Implemented as a Python simulation module.

### Future Simulation Extensions

Future improvements may include:

- Environmental scenario variation.
- More realistic sensor models.
- Weather-dependent irrigation conditions.
- Network delay and packet-loss models.
- Processing-location comparisons.
- Physical sensor validation.

---

## 7. Statistical Analysis

### Statsmodels

Statsmodels provides statistical modelling and hypothesis-testing capabilities.

Potential uses:

- Analysis of Variance (ANOVA).
- Regression analysis.
- Statistical significance testing.
- Estimation of factor effects.

The current implementation uses ANOVA to examine main effects and two-factor interactions.

It also evaluates factor-level effects across simulation responses.

**Status:** Used in `statistical_analysis.py`.

### Matplotlib

Matplotlib is used for generating statistical plots.

Potential visualizations:

- Main-effect plots.
- Response comparisons.
- Model evaluation plots.
- Optimization result plots.

**Status:** Used in the current statistical analysis workflow.

---

## 8. Predictive Modelling

### Scikit-learn

Scikit-learn is selected for machine learning and predictive modelling.

The current implementation evaluates three algorithms:

**1. Linear Regression**

A basic regression model that estimates relationships between input factors and output responses.

**2. Random Forest**

An ensemble learning method that combines multiple decision trees to improve prediction performance.

**3. Gradient Boosting**

An ensemble technique that builds models sequentially to improve prediction accuracy.

The models estimate responses such as:

- Decision quality.
- Decision latency.
- Energy proxy.
- Bandwidth.
- Reliability.

### Model Evaluation

The current implementation uses GroupKFold cross-validation based on design run IDs.

This keeps replicates belonging to the same configuration within the same validation group.

Evaluation metrics include:

- Mean Absolute Error (MAE).
- Root Mean Squared Error (RMSE).
- R² score.

### Joblib

Joblib is used to save trained machine learning models for later use.

**Status:** Scikit-learn and Joblib are used in `predictive_model.py`.

---

## 9. Classical Optimization

### 9.1 NumPy and Pandas

These libraries support configuration aggregation, objective calculations and Pareto analysis.

The current classical optimization module:

- Reads simulation results.
- Groups results by configuration.
- Calculates average responses.
- Evaluates multiple objectives.
- Identifies Pareto-optimal configurations.

The current objectives are:

- Maximize decision quality.
- Maximize reliability.
- Minimize decision latency.
- Minimize energy proxy.
- Minimize bandwidth.

**Status:** Implemented in `classical_optimization.py`.

### 9.2 SciPy Optimize

SciPy provides additional classical optimization algorithms.

Potential future methods include:

- Differential Evolution.
- Local minimization methods.
- Dual Annealing.

These can be explored when the optimization problem requires searching beyond the current predefined configuration matrix.

**Status:** Proposed extension, not the primary method used by the current Pareto analysis module.

### 9.3 OR-Tools

Google OR-Tools is an open-source optimization suite.

It supports:

- Constraint programming.
- Mixed-integer optimization.
- Routing and scheduling problems.

It may be useful if EngineQ develops more complex constrained optimization problems.

**Status:** Optional future technology.

---

## 10. Quantum Optimization

### 10.1 Qiskit

Qiskit is an open-source framework for developing quantum computing applications.

Potential uses:

- Constructing quantum circuits.
- Representing optimization problems.
- Implementing QAOA experiments.
- Evaluating quantum algorithm behaviour.

The current implementation uses Qiskit for a QAOA-based configuration selection experiment.

### 10.2 Qiskit Aer

Qiskit Aer provides quantum circuit simulation capabilities.

It allows quantum circuits to be executed locally without requiring access to physical quantum hardware.

The current implementation uses AerSimulator for local quantum circuit simulation.

### 10.3 QAOA

The Quantum Approximate Optimization Algorithm is a hybrid quantum-classical algorithm.

The current implementation:

1. Reads the configuration summary.
2. Normalizes selected objective values.
3. Constructs a weighted objective.
4. Creates a one-hot QUBO formulation.
5. Runs QAOA using a quantum simulator.
6. Uses a classical optimizer to tune circuit parameters.
7. Evaluates sampled configurations.

The current formulation considers decision quality, latency, energy proxy and bandwidth.

Reliability is not currently included in the QAOA objective.

### 10.4 Feasibility and Limitations

The current QAOA experiment is intended for small-scale research and feasibility testing.

Important limitations:

- Quantum circuit simulation becomes expensive as qubit count increases.
- QAOA performance depends on circuit depth and parameter optimization.
- The hybrid algorithm includes classical computational overhead.
- Simulation does not demonstrate quantum advantage.
- The current classical and quantum implementations do not yet use identical objective formulations.

Qiskit and Qiskit Aer package versions must be checked for compatibility.

The Qiskit Optimization package has had changes in its official support status, while Qiskit Aer has been placed in reduced maintenance mode. Therefore, the platform should avoid depending entirely on a specific quantum optimization package.

**Status:** Experimental implementation. Not a mandatory dependency for the core MVP.

---

## 11. IoT Communication and Device Integration

### 11.1 MQTT

MQTT is a lightweight publish/subscribe messaging protocol commonly used in IoT systems.

It allows devices to publish sensor readings to a broker, while other applications subscribe to receive the readings.

Potential EngineQ applications:

- Receiving soil moisture readings.
- Receiving temperature and humidity measurements.
- Monitoring device communication.
- Simulating different network conditions.

**Status:** Future integration.

### 11.2 Mosquitto

Eclipse Mosquitto is an open-source MQTT broker.

It can be deployed locally to support communication between simulated or physical IoT devices and EngineQ.

**Status:** Proposed for future integration.

### 11.3 ESP32

ESP32 is a microcontroller platform with integrated wireless connectivity.

It can be used to collect readings from sensors and transmit them to EngineQ.

Potential applications:

- Soil moisture sensing.
- Temperature and humidity sensing.
- Wireless sensor communication.
- Testing simulated assumptions against physical measurements.

**Status:** Future hardware extension. The current prototype primarily uses synthetic sensor and simulation data.

---

## 12. External Data Acquisition Technologies

EngineQ may require external datasets to create realistic environmental scenarios for smart irrigation.

Potential sources include:

| Source | Potential Use |
|---|---|
| Landsat / USGS | Satellite-based land and vegetation observations |
| Open-Meteo | Weather information |
| India Meteorological Department | Weather and climate information |
| data.gov.in | Public Indian datasets |
| ISRO Bhuvan / VEDAS | Geospatial and Earth observation resources |
| FAO WaPOR | Agricultural water productivity information |
| Google Maps Platform | Geographic and location-related services |

These sources must be evaluated based on:

- Data availability.
- Geographic coverage.
- Temporal resolution.
- Usage restrictions.
- API access requirements.
- Relevance to the selected agricultural scenario.

Satellite imagery and external datasets should not automatically be treated as direct soil moisture measurements.

**Status:** Research and future data integration.

---

## 13. Storage

### 13.1 CSV

CSV files are currently used to exchange experimental data between scripts.

Advantages:

- Simple implementation.
- Easy to inspect.
- Supported by Python and spreadsheet applications.
- Suitable for small experimental datasets.

Limitations:

- Limited support for concurrent access.
- No built-in relational structure.
- Requires additional management as datasets grow.

### 13.2 SQLite

SQLite is proposed as a lightweight relational database for future EngineQ development.

Potential storage requirements:

- Experiment configurations.
- Simulation results.
- Environmental inputs.
- Predictive model evaluations.
- Optimization recommendations.
- Experiment metadata.

SQLite is suitable for local laptop deployment because it does not require a separate database server.

**Status:** Proposed extension. Current Story 3 scripts use CSV-based storage.

---

## 14. Visualization

### Matplotlib

Used for static statistical plots and analysis reports.

### Plotly

Proposed for interactive visualizations in the future dashboard.

Potential visualizations include:

- Factor effects.
- Response comparisons.
- Pareto frontiers.
- Prediction performance.
- Optimization trade-offs.
- Experiment configuration summaries.

**Status:** Matplotlib is used in the current analysis workflow. Plotly is a proposed extension.

---

## 15. Technology Stack Summary

| Component | Selected Technology | Current Status |
|---|---|---|
| Programming language | Python | Implemented |
| Dashboard | Streamlit | Planned |
| API | FastAPI | Optional future extension |
| Numerical computation | NumPy | Implemented |
| Data processing | Pandas | Implemented |
| Experiment generation | Python itertools | Implemented |
| Simulation | Python | Implemented |
| Statistical analysis | Statsmodels | Implemented |
| Static visualization | Matplotlib | Implemented |
| Predictive modelling | Scikit-learn | Implemented |
| Model persistence | Joblib | Implemented |
| Classical optimization | NumPy, Pandas | Implemented |
| Additional optimization | SciPy Optimize | Proposed |
| Constraint optimization | OR-Tools | Optional |
| Quantum algorithms | Qiskit | Experimental |
| Quantum simulation | Qiskit Aer | Experimental |
| Current data exchange | CSV | Implemented |
| Database | SQLite | Planned |
| IoT messaging | MQTT, Mosquitto | Planned |
| Physical devices | ESP32 | Planned |
| External data | Public datasets and APIs | Under research |
| Interactive visualization | Plotly | Planned |

---

## 16. Laptop Feasibility

The initial EngineQ prototype is designed to run on a conventional laptop.

### Current requirements

- Python environment.
- NumPy and Pandas.
- Statsmodels and Matplotlib.
- Scikit-learn and Joblib.
- Qiskit and Qiskit Aer.
- Local CSV storage.

### Expected feasibility

| Component | Laptop Feasibility |
|---|---|
| Experiment generation | High |
| Small synthetic simulations | High |
| Statistical analysis | High |
| Predictive modelling on small datasets | High |
| Classical Pareto analysis | High |
| Small QAOA circuit simulation | Feasible, depending on circuit size |
| Large quantum circuit simulation | Potentially resource-intensive |
| Streamlit dashboard | High |
| Local SQLite storage | High |
| MQTT and ESP32 integration | Feasible with suitable local setup and hardware |

The current experiment contains only 80 simulation observations, making the initial statistical and predictive modelling tasks manageable on a standard laptop.

Quantum simulation requires additional attention because memory and computation requirements grow with circuit size.

---

## 17. Risks and Technology Considerations

| Risk | Impact | Mitigation |
|---|---|---|
| Synthetic data may not represent real farm conditions | Limited real-world validity | Validate against suitable datasets and physical measurements |
| External APIs may have access restrictions | Data acquisition delays | Evaluate free access, licensing and usage limits |
| Increasing experiment size | Higher simulation cost | Use efficient experimental designs |
| Quantum simulator resource requirements | Limited problem size | Restrict initial QAOA experiments to small formulations |
| Package version incompatibility | Installation or execution failures | Maintain a tested requirements file |
| CSV-based storage limitations | Difficulties as data grows | Introduce SQLite when required |
| Different optimization objectives | Invalid algorithm comparison | Align objective definitions and constraints |

---

## 18. Conclusion

The proposed EngineQ technology stack prioritizes open-source Python technologies that support rapid prototyping, experimentation and local execution.

The current implementation establishes a working foundation through experiment generation, synthetic simulation, statistical analysis, predictive modelling, classical Pareto optimization and experimental QAOA optimization.

Streamlit, SQLite, MQTT, ESP32 and external dataset ingestion remain future integration areas.

The recommended development approach is to retain Python as the common application foundation, maintain clear module boundaries and introduce additional infrastructure only when the requirements justify it.

This allows EngineQ to evolve from a laptop-based experimental prototype into a more integrated IoT and Edge AI engineering intelligence platform.