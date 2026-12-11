# Story 1: Technology Stack Research and Feasibility

## 1. Objective

This document evaluates the technologies required to develop EZERV EngineQ, a modular platform for designing, simulating, analysing and optimizing IoT and Edge AI systems.

The technology choices are evaluated based on:

- Compatibility with the proposed smart-irrigation demonstration.
- Ease of development and integration.
- Open-source availability and cost.
- Ability to run on a normal laptop.
- Support for future expansion.
- Suitability for classical and quantum-assisted optimization.

The initial implementation should prioritize a working, reproducible software prototype rather than introducing complex infrastructure prematurely.

## 2. Proposed Technology Stack

| Layer | Proposed technology | Purpose |
|---|---|---|
| Programming language | Python | Main development language |
| User interface | Streamlit | Dashboard and user interaction |
| API layer | FastAPI (optional) | Expose backend functionality through APIs |
| Numerical computation | NumPy | Mathematical and array operations |
| Data processing | Pandas | Organizing and analysing experimental data |
| Experimental design | PyDOE | Generating Design of Experiments (DoE) plans |
| Statistical analysis | SciPy, Statsmodels | Statistical analysis and response modelling |
| Machine learning | Scikit-learn | Predicting system responses |
| Classical optimization | SciPy Optimize | Finding suitable system configurations |
| Quantum experimentation | Qiskit | Constructing quantum circuits and optimization experiments |
| Quantum simulation | Qiskit Aer | Simulating quantum circuits locally |
| Database | SQLite | Storing experiments and results |
| Visualization | Plotly, Matplotlib | Interactive and static graphs |
| IoT communication | MQTT, Mosquitto (future integration) | Communication between simulated or physical devices |
| Device platform | Simulated devices initially; ESP32 later | Representing IoT sensor and device behaviour |

## 3. Programming Language

### Python

**What it is:** Python is a general-purpose programming language widely used in scientific computing, data analysis, machine learning and automation.

**Why it is suitable for EngineQ:**

- Most of the proposed scientific and optimization libraries are available in Python.
- It supports data processing, simulations, statistical analysis and machine learning.
- It integrates with Qiskit for quantum circuit development.
- It allows the team to develop the initial platform without maintaining multiple programming languages.

**Decision:** Use Python as the primary backend and simulation language.

## 4. User Interface and Backend Frameworks

### 4.1 Streamlit

**What it is:** Streamlit is a Python framework for building interactive web applications, particularly data applications and dashboards.

**How EngineQ can use it:**

A user should be able to:
- Select a system or use case.
- Configure sensor sampling and transmission intervals.
- Select device, edge or cloud processing.
- Configure model complexity and compression.
- Generate experimental runs.
- View simulation results and performance graphs.
- Compare classical and quantum-assisted optimization experiments.

**Advantages:**
- The application can be written primarily in Python.
- It provides interactive widgets and data visualization integration.
- It is suitable for quickly developing a research prototype.
- It avoids the need to build a separate frontend initially.

**Limitation:** Streamlit is suitable for the initial dashboard, but a highly customized multi-user product may eventually require a separate frontend.

**Decision:** Use Streamlit for the MVP.

### 4.2 FastAPI

**What it is:** FastAPI is a Python framework used to create web APIs. An API allows different software components to communicate through defined requests and responses.

**How EngineQ can use it:**

For example, the dashboard could send an experiment configuration to the backend. The backend could run the simulation and return the results.

**Advantages:**
- Supports structured request and response formats.
- Provides automatic API documentation.
- Supports asynchronous operations and background tasks.
- Can be used to expose simulation and optimization modules independently.

**Limitation:** A separate API layer introduces additional setup and integration work.

**Decision:** Keep FastAPI optional in the first MVP. Streamlit can directly call Python modules initially. Introduce FastAPI when independent clients, external integrations or a separate backend service become necessary.

## 5. Numerical Computation and Data Processing

### 5.1 NumPy

**What it is:** NumPy is a Python library for numerical computing. It provides arrays and mathematical operations.

**Example in EngineQ:**

If a simulation generates soil moisture values across multiple time intervals, NumPy can be used to calculate averages, differences and other numerical quantities.

**Decision:** Use NumPy as the foundation for numerical operations and simulation calculations.

### 5.2 Pandas

**What it is:** Pandas is a Python library for handling structured data in tables called DataFrames.

A DataFrame is similar to a spreadsheet, containing rows and columns.

**Example in EngineQ:**

Each experiment can be represented as one row containing:

- Sensor sampling interval.
- Transmission interval.
- Processing location.
- Model complexity.
- Compression level.
- Network condition.
- Decision accuracy.
- Latency.
- Energy consumption proxy.
- Bandwidth usage.
- Reliability.
- Water-use proxy.

Pandas can filter, group, compare and analyse these experimental results.

**Decision:** Use Pandas as the primary data handling layer.

## 6. Design of Experiments and Statistical Analysis

### 6.1 Design of Experiments (DoE)

DoE is a systematic method for planning experiments.

Instead of randomly changing system settings, DoE selects combinations of input factors so that their effects on the output responses can be studied.

For EngineQ, the factors are based on the IoT domain research:

1. Sensor sampling interval.
2. Data transmission interval.
3. Processing location.
4. Model complexity.
5. Compression level.
6. Network condition.

The responses include decision accuracy, latency, energy consumption proxy, bandwidth usage, reliability and water-use proxy.

### 6.2 PyDOE

**What it is:** PyDOE is a Python package for generating experimental designs.

It supports factorial, fractional factorial and other experimental design methods.

**How EngineQ can use it:**

It can help generate structured combinations of the six controllable factors rather than manually creating every possible combination.

**Important dependency consideration:**

The PyDOE3 documentation states that PyDOE3 is no longer actively maintained and recommends migrating to the main PyDOE package.

**Decision:** Evaluate the current PyDOE package first. Do not make PyDOE3 a fixed dependency without checking whether a required feature is unavailable in PyDOE.

### 6.3 SciPy and Statsmodels

**SciPy:** A scientific computing library that includes statistical and optimization functionality.

**Statsmodels:** A Python package used for statistical modelling and analysis.

**How they can be used:**
- Analyse the relationship between input factors and responses.
- Fit regression models.
- Estimate the effect of changing individual factors.
- Study interactions between factors.
- Support response-surface analysis where appropriate.

**Decision:** Use SciPy and Statsmodels for statistical analysis and response modelling.

## 7. Machine Learning

### Scikit-learn

**What it is:** Scikit-learn is an open-source Python machine learning library.

**How EngineQ can use it:**

After generating simulation results, a predictive model can learn the relationship between system configurations and their responses.

For example:

Input:
- Sampling interval.
- Transmission interval.
- Processing location.
- Model complexity.
- Compression level.
- Network condition.

Predicted output:
- Expected latency.
- Expected bandwidth usage.
- Expected decision accuracy.
- Expected energy consumption proxy.

A model could estimate the likely performance of a configuration before running a more expensive simulation.

**Possible initial algorithms:**
- Linear Regression: a simple baseline for predicting numerical responses.
- Decision Tree: learns decision rules from data.
- Random Forest: combines multiple decision trees.
- Random Forest Regressor: suitable for predicting numerical performance measures.

**Evaluation requirement:**

The dataset must be divided into training and testing portions. The model should be evaluated on data it did not use during training.

The predictive model must also be compared with a simple baseline. A trained model should not be considered successful merely because it produces predictions.

**Decision:** Use Scikit-learn for the initial predictive modelling module.

## 8. Classical Optimization

### SciPy Optimize

**What it is:** SciPy Optimize provides algorithms for minimizing or maximizing objective functions subject to different conditions.

An objective function is a mathematical representation of what the system is trying to improve.

**Example in EngineQ:**

A system may attempt to:
- Reduce latency.
- Reduce energy consumption.
- Reduce bandwidth usage.
- Maintain acceptable decision accuracy.
- Maintain reliability.

These objectives may conflict. For example, increasing transmission frequency may improve responsiveness but increase bandwidth and energy consumption.

**Possible approaches:**
- Differential Evolution.
- Constrained optimization.
- Multi-objective optimization methods.
- Genetic Algorithm and Particle Swarm Optimization, if separately implemented or added through suitable libraries.

**Decision:** Establish a classical optimization baseline before introducing quantum-assisted approaches.

## 9. Quantum Optimization

### 9.1 Qiskit

**What it is:** Qiskit is an open-source software development kit for working with quantum computers and quantum circuits.

A quantum circuit is a sequence of operations performed on quantum bits (qubits).

**Possible role in EngineQ:**

A small optimization problem can be represented in a form suitable for a quantum optimization experiment.

For example, a simplified configuration-selection problem could be formulated as a binary optimization problem and explored using a quantum optimization workflow.

### 9.2 Qiskit Aer

**What it is:** Qiskit Aer is a simulator for quantum circuits. It allows quantum circuits to be executed on a classical computer without requiring access to a physical quantum computer.

**Why it is relevant:**
- The team can experiment locally.
- It avoids dependence on quantum hardware access.
- It allows the quantum workflow to be tested using simulated circuits.

**Limitations:**
- Simulation is still performed on classical hardware.
- Larger quantum circuits can become computationally expensive.
- A quantum simulation result does not establish a practical quantum advantage.
- Qiskit Aer is currently in reduced maintenance mode, according to its project documentation.

**Decision:** Keep the quantum module separate from the classical optimization module. Use Qiskit and Qiskit Aer for a small experimental comparison, subject to installation and compatibility testing.

The quantum experiment must be compared against a classical method solving the same problem under comparable conditions.

No quantum advantage should be claimed unless supported by measured evidence.

## 10. Database

### SQLite

**What it is:** SQLite is a relational database that stores information in a local database file. Unlike many database systems, it does not require a separate database server.

**How EngineQ can use it:**

It can store:
- Experiment configurations.
- Generated DoE plans.
- Simulation results.
- Model evaluation metrics.
- Optimization recommendations.
- Experiment metadata and timestamps.

**Advantages:**
- No separate database server is required.
- Suitable for local development.
- Easy to back up and transfer.
- Appropriate for a small prototype.

**Limitation:** A server-based database may be more suitable if the platform later needs concurrent users, centralized storage or larger-scale deployment.

**Decision:** Use SQLite for the initial laptop-based MVP. Evaluate PostgreSQL if the project grows into a multi-user application.

## 11. Data Visualization

### 11.1 Plotly

**What it is:** Plotly is a Python visualization library for interactive charts.

**Possible EngineQ visualizations:**
- Factor versus response plots.
- Latency comparison across configurations.
- Energy versus accuracy trade-offs.
- Correlation heatmaps.
- Predicted versus actual response plots.
- Optimization result comparisons.

**Decision:** Use Plotly for interactive dashboard visualizations.

### 11.2 Matplotlib

Matplotlib is a Python library for producing static graphs.

It can be used for:
- Research plots.
- Statistical charts.
- Exportable figures.
- Comparisons that do not require interactive dashboard controls.

**Decision:** Keep Matplotlib as a supporting visualization library rather than the primary dashboard charting tool.

## 12. IoT Communication and Device Integration

### 12.1 MQTT

**What it is:** MQTT is a lightweight messaging protocol commonly used in IoT systems.

It allows devices to publish messages to a broker, while other devices or applications subscribe to receive those messages.

**Example:**

A soil moisture sensor publishes a reading to a topic such as:

`irrigation/sensor/soil_moisture`

A gateway or backend application subscribes to that topic and receives the reading.

### 12.2 Mosquitto

Mosquitto is an open-source MQTT broker.

It can be used to route messages between simulated devices, gateways and the EngineQ backend.

### 12.3 ESP32

ESP32 is a microcontroller platform that can be used in IoT applications.

It can later be used to collect sensor readings and transmit them to the platform through MQTT.

**Initial approach:**

- Start with simulated sensor readings.
- Use generated or publicly available datasets where appropriate.
- Introduce MQTT-based simulated devices after the simulation workflow is working.
- Consider physical ESP32 integration only after the software architecture is stable.

This avoids making the first prototype dependent on hardware availability.

## 13. Proposed MVP Technology Decisions

| Component | MVP decision | Future consideration |
|---|---|---|
| Language | Python | Retain |
| Interface | Streamlit | Separate frontend if required |
| Backend | Direct Python modules | FastAPI |
| Numerical operations | NumPy | Retain |
| Data processing | Pandas | Retain |
| DoE | PyDOE | Evaluate additional design methods |
| Statistical analysis | SciPy, Statsmodels | Retain |
| Machine learning | Scikit-learn | Evaluate advanced models only if needed |
| Classical optimization | SciPy Optimize | Add GA/PSO or multi-objective libraries if justified |
| Quantum | Qiskit and Qiskit Aer | Explore hardware access only if justified |
| Database | SQLite | PostgreSQL |
| Visualization | Plotly | Retain; Matplotlib for static figures |
| IoT communication | Simulated input initially | MQTT and Mosquitto |
| Device integration | Simulated devices | ESP32 and sensors |

## 14. Laptop Feasibility

The first version of EngineQ is intended to run on a normal development laptop.

The initial architecture avoids requiring:
- A cloud server.
- A physical IoT sensor network.
- A dedicated GPU.
- A physical quantum computer.
- A distributed microservices deployment.

### Proposed execution flow

1. The user opens the Streamlit application locally.
2. The user configures the irrigation system factors.
3. The DoE module generates experiment combinations.
4. The simulation module generates system responses.
5. Pandas and statistical modules analyse the results.
6. Scikit-learn trains and evaluates predictive models.
7. Classical optimization recommends suitable configurations.
8. A small quantum experiment is executed separately using Qiskit Aer.
9. SQLite stores the results.
10. Streamlit displays the comparisons and recommendations.

### Feasibility assessment

The proposed software stack is suitable for a laptop-based prototype, provided that the team controls the experiment size and complexity.

The main potential resource constraint is quantum circuit simulation, particularly as circuit size increases. Therefore, the quantum experiment should remain small.

Actual performance must be verified through a local proof of concept. This document establishes architectural feasibility, not measured execution performance.

## 15. Key Risks and Considerations

| Risk | Consideration |
|---|---|
| Large experiment count | Use an appropriate fractional or space-filling DoE approach instead of testing every possible combination |
| Poor-quality input data | Record data source, units, timestamps and missing values |
| Synthetic data mistaken for real data | Label simulated, measured and estimated values separately |
| Predictive model overfitting | Evaluate using held-out data and a baseline |
| Conflicting optimization objectives | Report trade-offs instead of hiding them in a single score |
| Quantum simulation overhead | Limit circuit size and compare against a classical baseline |
| Dependency compatibility | Maintain a requirements file and test installations in a clean virtual environment |
| Future integration complexity | Keep modules separated even within the modular monolith |

## 16. Conclusion

A Python-based modular monolith using Streamlit, NumPy, Pandas, PyDOE, SciPy, Statsmodels, Scikit-learn, SQLite and Plotly is a practical starting point for EZERV EngineQ.

The initial system can operate entirely through local simulations and generated datasets. FastAPI and MQTT-based device communication can be introduced as the architecture matures.

Qiskit and Qiskit Aer can support a small quantum optimization experiment, while classical optimization remains the primary baseline.

The proposed stack prioritizes low cost, modularity, reproducibility and laptop feasibility without claiming capabilities that have not yet been demonstrated.

## 17. References

1. Streamlit Documentation: https://docs.streamlit.io/
2. FastAPI Documentation: https://fastapi.tiangolo.com/
3. NumPy Documentation: https://numpy.org/doc/
4. Pandas Documentation: https://pandas.pydata.org/docs/
5. PyDOE Documentation: https://pydoe.github.io/pydoe/
6. PyDOE3 Documentation and maintenance notice: https://pydoe3.readthedocs.io/
7. SciPy Optimization Documentation: https://docs.scipy.org/doc/scipy/reference/optimize.html
8. Scikit-learn Documentation: https://scikit-learn.org/stable/
9. Qiskit Aer Documentation: https://qiskit.github.io/qiskit-aer/
10. SQLite Documentation: https://www.sqlite.org/docs.html
11. Plotly Python Documentation: https://plotly.com/python/