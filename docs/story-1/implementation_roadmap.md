# EngineQ – Story 1: Implementation Roadmap

## 1. Purpose

This document consolidates the architecture and technology research conducted for EngineQ and translates the findings into a practical implementation plan.

The objective is to move from research to a working proof of concept without introducing unnecessary complexity.

The first implementation will focus on a simulated smart-irrigation system. It will allow users to experiment with different IoT system configurations, evaluate their performance, build predictive models, and identify better configurations using optimization techniques.

The initial version is intended to run on a normal laptop. Physical IoT hardware, live sensor integration, and large-scale cloud deployment are not prerequisites.

## 2. Proposed MVP

The first version of EngineQ should demonstrate the following workflow:

1. Define the system parameters that can be changed.
2. Generate different experimental configurations using Design of Experiments (DoE).
3. Simulate how each configuration performs.
4. Calculate performance metrics for each experiment.
5. Analyse the relationship between system parameters and performance.
6. Train a machine-learning model to predict system performance.
7. Use classical optimization to identify a better configuration.
8. Conduct a small, separate quantum-assisted optimization experiment.
9. Display the results through an interactive dashboard.

The smart-irrigation system will act as the initial demonstration domain.

### 2.1 Experimental factors

The initial experiment will use six controllable factors identified in the IoT domain research:

| Factor | Example values |
|---|---|
| Sensor sampling interval | Frequent, moderate, infrequent |
| Data transmission interval | Frequent, moderate, infrequent |
| Processing location | Device, Edge, Cloud |
| Model complexity | Lightweight, Medium, Heavy |
| Data compression | Off, Lightweight, Strong |
| Network condition | Good, Moderate, Poor |

Environmental conditions will be treated separately from controllable system factors. Examples include initial soil moisture, weather conditions, crop water demand, sensor noise, and network availability.

### 2.2 Performance responses

Each experimental configuration will be evaluated using:

- Decision accuracy or quality
- Response latency
- Energy consumption proxy
- Data transmitted or bandwidth usage
- System reliability
- Water-use proxy

These responses will initially be calculated through simulation. They must not be presented as actual physical measurements.

## 3. Recommended Architecture

A modular monolith is recommended for the initial version.

This means that EngineQ will run as one application, but its internal responsibilities will be divided into separate modules. Each module will have a defined purpose and communicate with other modules through Python functions.

This approach is suitable because:

- It is easier to develop and debug as a student MVP.
- It can run locally without deploying multiple services.
- It keeps the code organised and maintainable.
- Individual modules can potentially be separated into services later.

### 3.1 Proposed architecture flow

Data sources → Data ingestion → Experiment design → Simulation engine → Statistical analysis → Prediction engine → Optimization engine → Dashboard and reports.

The classical and quantum optimization components will remain separate modules so that their results can be compared fairly.

### 3.2 Proposed technology mapping

| Component | Proposed technology | Purpose |
|---|---|---|
| Main programming language | Python | Core application and calculations |
| User interface | Streamlit | Interactive dashboard |
| Data processing | NumPy, Pandas | Data manipulation and calculations |
| Experimental design | PyDOE or another maintained DoE library | Generate experiment combinations |
| Statistical analysis | SciPy, Statsmodels | Analyse experimental results |
| Prediction | Scikit-learn | Train and evaluate predictive models |
| Classical optimization | SciPy Optimize | Establish optimization baseline |
| Quantum experimentation | Qiskit, Qiskit Aer | Small quantum-assisted experiment |
| Database | SQLite | Store experiment results locally |
| Visualization | Plotly, Matplotlib | Graphs and performance comparisons |
| IoT communication (future) | MQTT, Mosquitto | Simulate or integrate device communication |
| Physical devices (future) | ESP32 | Collect actual sensor readings |

FastAPI may be introduced later if EngineQ requires a separate API layer or external integrations. It is not necessary for the first local prototype.

## 4. Implementation Phases

### Phase 1: Project setup

**Objective:** Establish a clean Python development environment.

Tasks:

- Create a Python virtual environment.
- Create a requirements file containing the required dependencies.
- Configure Git to ignore the virtual environment and generated files.
- Create the initial application folder structure.
- Verify that the application can run locally.

Expected structure:

    EZERV-EngineQ/
    ├── app.py
    ├── requirements.txt
    ├── README.md
    ├── data/
    │   ├── raw/
    │   └── processed/
    ├── src/
    │   ├── data_acquisition/
    │   ├── experiment_design/
    │   ├── simulation/
    │   ├── analysis/
    │   ├── prediction/
    │   ├── optimization/
    │   │   ├── classical/
    │   │   └── quantum/
    │   └── database/
    ├── tests/
    └── docs/

The existing research documents will remain under `docs/story-1/`.

**Expected outcome:** A working local Python project with its basic folder structure and dependencies installed.

### Phase 2: Data acquisition and preparation

**Objective:** Establish a reproducible input dataset for smart-irrigation experiments.

Since physical sensor readings are not currently available, the first prototype will use simulated sensor readings.

Potential external data sources to investigate include:

- Landsat imagery from USGS for land and vegetation-related information.
- Open-Meteo for weather information.
- India Meteorological Department (IMD) for Indian weather data.
- ISRO Bhuvan and VEDAS for relevant geospatial datasets.
- FAO WaPOR for agricultural water-productivity information.

Google Maps Platform may be investigated for geographical visualization, subject to API terms, billing requirements, and usage limits.

Important distinction:

External environmental datasets and simulated sensor readings are not interchangeable. The source and nature of every data field must be recorded.

Tasks:

- Identify the input variables needed for the irrigation simulation.
- Identify which variables can be obtained from public datasets.
- Generate synthetic sensor readings for unavailable variables.
- Define a consistent dataset format.
- Record data source, units, collection date, assumptions, and missing values.
- Keep raw data separate from processed data.

**Expected outcome:** A structured dataset that can be reused across experiments.

### Phase 3: Design of Experiments

**Objective:** Generate systematic combinations of input factors rather than testing random configurations.

The DoE module will:

- Accept the selected factors and their levels.
- Generate experiment combinations.
- Assign a unique ID to each experiment.
- Export the experiment plan as a CSV file.
- Check that all generated configurations are valid.

For example, one experiment might use:

- Moderate sensor sampling interval
- Frequent data transmission
- Edge processing
- Lightweight model
- Lightweight compression
- Moderate network condition

Each combination will be evaluated by the simulation engine.

**Expected outcome:** A reproducible experiment plan containing multiple system configurations.

### Phase 4: Simulation engine

**Objective:** Estimate how each configuration performs under the selected environmental and network conditions.

The simulation engine will take an experiment configuration and environmental inputs and calculate the expected responses.

Examples:

- Frequent sampling may improve the availability of sensor information but increase energy consumption.
- Cloud processing may provide access to greater computational resources but introduce communication latency.
- Strong compression may reduce transmitted data volume but introduce additional processing overhead.
- Poor network conditions may affect reliability and response time.

These relationships will initially be represented through transparent mathematical assumptions and simulation rules.

The simulation should not claim to reproduce real-world hardware behaviour perfectly.

Tasks:

- Define the simulation inputs.
- Define calculation rules for each response.
- Implement the response calculations.
- Run the simulation for every generated experiment.
- Save the input configuration and output metrics together.

**Expected outcome:** A dataset containing experimental configurations and their simulated performance responses.

### Phase 5: Statistical analysis

**Objective:** Understand how different factors influence system performance.

The analysis module will:

- Calculate descriptive statistics.
- Compare different experimental configurations.
- Identify factors that influence individual responses.
- Generate correlation plots and relevant visualizations.
- Examine interactions between factors where the experimental design supports them.

For example, the analysis may help investigate whether changing the processing location affects latency differently under good and poor network conditions.

**Expected outcome:** Statistical summaries and visualizations that explain the relationship between configuration choices and performance.

### Phase 6: Predictive modelling

**Objective:** Predict system performance for configurations that have not yet been evaluated by the simulation engine.

The prediction module will initially use Scikit-learn.

Possible models include:

- Linear Regression as a simple baseline.
- Decision Tree Regression.
- Random Forest Regression.

Tasks:

- Separate the dataset into training and testing sets.
- Train a simple baseline model.
- Train and evaluate additional models.
- Compare prediction errors using appropriate metrics.
- Keep the test dataset separate from model training.
- Document model assumptions and limitations.

The model should be evaluated against a baseline rather than assuming that a more complex model is automatically better.

**Expected outcome:** A validated predictive model that estimates selected performance responses from system configuration inputs.

### Phase 7: Classical optimization

**Objective:** Identify system configurations that provide better performance according to defined objectives.

The classical optimization module will initially use SciPy Optimize.

Potential objectives include:

- Minimize latency.
- Minimize energy consumption.
- Minimize bandwidth usage.
- Maximize reliability.
- Maintain acceptable decision accuracy.

Some objectives may conflict. For example, reducing energy consumption may require less frequent sensing, which could affect decision quality.

A weighted objective can be used for an initial demonstration. A Pareto-front approach can be investigated for multi-objective optimization.

Tasks:

- Define decision variables.
- Define the objective function.
- Define constraints.
- Implement a classical optimization method.
- Compare the optimized configuration with a baseline configuration.
- Record the objective value and feasibility of the result.

**Expected outcome:** A classical optimization baseline that identifies a better configuration under clearly stated assumptions.

### Phase 8: Quantum-assisted optimization experiment

**Objective:** Explore whether a small optimization problem can be represented and evaluated using quantum optimization techniques.

This will be a separate experimental module, not a replacement for the classical optimization engine.

The initial experiment may use a small binary configuration-selection problem represented as a QUBO (Quadratic Unconstrained Binary Optimization) problem.

QAOA (Quantum Approximate Optimization Algorithm) can be investigated using Qiskit and Qiskit Aer.

Tasks:

- Select a small optimization problem.
- Convert the problem into a suitable mathematical formulation.
- Implement a classical reference solution.
- Implement a small quantum-assisted experiment.
- Compare feasibility, solution quality, runtime, and repeatability.
- Record limitations arising from simulator overhead and problem size.

**Important:** This experiment is intended for learning and comparison. It must not be presented as proof of quantum advantage. The current tooling and maintenance status of the Qiskit ecosystem must also be checked before implementation.

**Expected outcome:** A small, reproducible comparison between classical optimization and a quantum-assisted approach.

### Phase 9: Dashboard and result storage

**Objective:** Provide a simple interface through which users can interact with EngineQ and understand the results.

Streamlit will be used for the first dashboard.

Proposed dashboard sections:

1. **System configuration:** Select factor values and environmental conditions.
2. **Experiment design:** Generate and view experiment combinations.
3. **Simulation:** Run experiments and display calculated responses.
4. **Analysis:** View charts, statistics, and factor comparisons.
5. **Prediction:** Enter a configuration and view predicted performance.
6. **Optimization:** Compare baseline and optimized configurations.
7. **Quantum experiment:** View the small quantum-assisted comparison.
8. **Reports:** Export experiment results and summaries.

SQLite will be used to store experiment configurations, results, and relevant metadata.

Plotly and Matplotlib can be used for charts.

**Expected outcome:** A local interactive application that demonstrates the complete EngineQ workflow.

### Phase 10: Validation and demonstration

**Objective:** Verify that the prototype works reliably and that its results are presented honestly.

Validation checklist:

- The application runs on a normal laptop.
- Experiment combinations are generated correctly.
- The simulation produces valid outputs.
- Results can be saved and retrieved.
- Statistical analysis can be reproduced.
- Predictive models are evaluated on held-out data.
- Classical optimization results are compared against a baseline.
- The quantum experiment is kept separate and its limitations are documented.
- The dashboard displays the results correctly.
- Synthetic, external, estimated, and measured data are clearly distinguished.

**Expected outcome:** A demonstrable local proof of concept with reproducible results.

## 5. Data Acquisition: What EngineQ Can and Cannot Solve

EngineQ is intended to optimize the technical configuration and performance of IoT and Edge AI systems.

It may help evaluate:

- Sensor sampling strategies.
- Data transmission strategies.
- Edge versus cloud processing.
- Model complexity.
- Compression levels.
- Network conditions.
- System reliability and energy-related trade-offs.

However, agricultural challenges are broader than technical system optimization.

The following problems are outside the initial EngineQ scope:

- Farmers receiving lower prices due to intermediaries.
- Supply-chain inefficiencies.
- Crop perishability and storage limitations.
- Access to credit and financial support.
- Labour availability and market access.

These issues may provide important customer context, but they should not be represented as problems solved by the initial EngineQ prototype.

The initial target is to demonstrate how better technical system configurations can support more efficient and reliable agricultural IoT applications.

## 6. Open Research Questions and Risks

The following items require further investigation before they can be treated as settled implementation decisions.

| Area | Open question or risk | Next action |
|---|---|---|
| Agricultural data | Which public datasets provide useful field-level information? | Evaluate dataset coverage, resolution, access, and licensing. |
| Landsat | Can the available spatial and temporal resolution support the intended use case? | Identify suitable products and limitations. |
| Weather data | Which source provides reliable data for the selected demonstration location? | Verify Open-Meteo and IMD access and terms. |
| Geospatial data | Are the required Bhuvan/VEDAS datasets accessible for this use case? | Test availability and download procedures. |
| Google Maps | Which API features are actually free or chargeable? | Check current pricing, billing, and terms. |
| Sensor data | How realistic are the synthetic readings? | Document assumptions and compare against available reference data. |
| Pivot machine | What exactly is the device or process referred to in the research discussion? | Obtain and examine the referenced research paper before making an architectural decision. |
| DoE library | Which package is actively maintained and suitable? | Verify package maintenance and test a small experiment. |
| Quantum tooling | Which Qiskit components are suitable for a small experiment? | Verify current support and maintenance before implementation. |
| Customer relevance | Which technical metrics matter most to the intended end users? | Validate the problem and metrics through domain research. |

## 7. Acceptance Criteria Mapping

| Story 1 acceptance criterion | Supporting document or deliverable |
|---|---|
| High-level architecture diagram | `architecture/architecture_design.md` |
| Architecture approach justified | `architecture/architecture_comparison.md` |
| Technology stack and rationale documented | `technology_research/technology_stack.md` |
| IoT, edge, and cloud communication researched | `communication/iot_edge_cloud.md` |
| Data acquisition feasibility researched | `data_acquisition/data_sources.md` |
| Classical and quantum components distinguished | `optimization/classical_vs_quantum.md` |
| Implementation plan defined | `implementation_roadmap.md` |
| Feasibility on a normal laptop demonstrated | To be completed through the working prototype and demonstration evidence |

The research documents provide the basis for the design decisions. The laptop-feasibility criterion should only be marked complete after the prototype has actually been implemented and tested.

## 8. Recommended Development Priority

The development order should prioritize a working end-to-end flow over implementing every technology at once.

| Priority | Deliverable | Why it comes here |
|---|---|---|
| 1 | Python project setup | Establish the development environment. |
| 2 | Synthetic smart-irrigation dataset | Provide consistent inputs without hardware dependency. |
| 3 | DoE generation | Create structured experiment configurations. |
| 4 | Simulation engine | Generate performance responses. |
| 5 | Statistical analysis | Understand the generated results. |
| 6 | Predictive model | Predict performance from experiment data. |
| 7 | Classical optimization | Establish the main optimization baseline. |
| 8 | Streamlit dashboard and SQLite | Make the workflow usable and demonstrable. |
| 9 | Quantum-assisted experiment | Add a small, isolated comparison. |
| 10 | External data and MQTT integration | Extend the prototype after the core workflow works. |

This order allows the team to demonstrate a meaningful prototype early, instead of spending too much time integrating technologies before the core workflow exists.

## 9. Final Expected Deliverables

At the end of the initial implementation, the team should have:

1. A documented modular architecture.
2. A Python-based local application.
3. A reproducible smart-irrigation experiment dataset.
4. A DoE generation module.
5. A simulation engine with documented assumptions.
6. A statistical analysis module.
7. A predictive model with held-out evaluation.
8. A classical optimization baseline.
9. A small quantum-assisted optimization experiment.
10. An interactive Streamlit dashboard.
11. Experiment result storage and export.
12. A demonstration showing the complete workflow on a normal laptop.

## 10. Conclusion

The recommended approach is to develop EngineQ incrementally, beginning with a modular Python application and a simulated smart-irrigation use case.

The initial focus should be on building a reliable experimental workflow: generate configurations, simulate system behaviour, analyse performance, predict outcomes, and optimize configurations.

External datasets, physical IoT devices, MQTT communication, and quantum-assisted experimentation can then be integrated as separate extensions.

This keeps the first implementation achievable while preserving a clear path towards a more comprehensive IoT and Edge AI optimization platform.