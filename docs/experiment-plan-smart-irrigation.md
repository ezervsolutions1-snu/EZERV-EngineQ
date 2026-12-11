# EngineQ — Initial Smart-Irrigation Experiment Plan

**Status:** Proposed — pending team approval  
**Story:** Story 3 — Experimental Design and Optimization  
**Purpose:** Define the first experiment for evaluating smart-irrigation system configurations.

## 1. Experiment Objective

The objective is to investigate how different IoT system configurations affect the performance of a simulated smart-irrigation system.

The experiment will examine the trade-offs between decision quality, decision latency, energy consumption, bandwidth usage and system reliability.

The results will provide data for statistical analysis, predictive modelling and configuration optimization.

**Important:** This is a simulation-based experiment. The results will not represent measured performance from a physical irrigation installation.

## 2. Experimental Setup

The initial experiment will use four controllable factors, each with two levels.

| Factor | Low level | High level |
|---|---|---|
| Sensor sampling interval | 1 minute | 15 minutes |
| Data transmission interval | 1 minute | 15 minutes |
| Model complexity | Lightweight | Heavy |
| Data compression | Off | Strong |

The sampling and transmission intervals are independent. For example, the sensor may collect readings every minute but transmit accumulated readings every 15 minutes.

The processing location will initially remain fixed at **edge processing**. Network conditions will initially remain fixed at a **moderate** profile.

These fixed settings reduce the number of variables in the first experiment. Processing location and network conditions can be investigated in a later experiment.

## 3. Experimental Design

A two-level full factorial design will be used.

With four factors and two levels per factor:

\[
N = 2^k = 2^4 = 16
\]

Therefore, the initial design contains **16 unique configurations**.

This allows the team to investigate:

- Individual factor effects.
- Interactions between pairs of factors.
- Trade-offs between system responses.

### Proposed experiment matrix

| Run | Sampling | Transmission | Model | Compression |
|---:|---|---|---|---|
| 1 | 1 min | 1 min | Lightweight | Off |
| 2 | 1 min | 1 min | Lightweight | Strong |
| 3 | 1 min | 1 min | Heavy | Off |
| 4 | 1 min | 1 min | Heavy | Strong |
| 5 | 1 min | 15 min | Lightweight | Off |
| 6 | 1 min | 15 min | Lightweight | Strong |
| 7 | 1 min | 15 min | Heavy | Off |
| 8 | 1 min | 15 min | Heavy | Strong |
| 9 | 15 min | 1 min | Lightweight | Off |
| 10 | 15 min | 1 min | Lightweight | Strong |
| 11 | 15 min | 1 min | Heavy | Off |
| 12 | 15 min | 1 min | Heavy | Strong |
| 13 | 15 min | 15 min | Lightweight | Off |
| 14 | 15 min | 15 min | Lightweight | Strong |
| 15 | 15 min | 15 min | Heavy | Off |
| 16 | 15 min | 15 min | Heavy | Strong |

The matrix lists the configurations, not the final execution order. The execution order should be randomized where practical to reduce order-related bias.

## 4. Responses to Measure

Each configuration will produce the following responses.

| Response | Meaning | Desired direction |
|---|---|---|
| Decision quality | How accurately the system makes irrigation decisions | Higher |
| Decision latency | Time taken to produce a decision after the required input is available | Lower |
| Energy proxy | Estimated sensing, processing and communication cost | Lower |
| Bandwidth usage | Amount of data transmitted during the simulation | Lower |
| Reliability | Proportion of scheduled decisions successfully completed | Higher |

The exact calculation formulas must be finalized before implementation.

Energy must be reported as a simulated proxy unless it is calibrated against actual hardware measurements.

## 5. Environmental Inputs

Environmental inputs are not controllable factors in this initial experiment.

They may include:

- Initial soil moisture.
- Weather or dryness conditions.
- Crop water-demand profile.
- Sensor noise.
- Network availability and packet loss.

For the first experiment, the team should define and hold a consistent environmental scenario across configurations.

If the simulator includes randomness, each configuration should be evaluated using multiple recorded random seeds. The number of seeds must be agreed before execution.

If the simulator is deterministic, repeating an identical run does not create independent experimental replication.

## 6. Data Collection

Each execution should record:

- Run ID.
- Factor settings.
- Environmental scenario.
- Random seed, if applicable.
- Simulation settings and duration.
- Decision quality.
- Decision latency.
- Energy proxy.
- Bandwidth usage.
- Reliability.
- Execution status and any errors.

The resulting dataset should be stored in a structured format such as CSV or SQLite.

Every result must be traceable to its configuration and simulation settings.

## 7. Analysis Plan

The collected results will be used for:

**Main-effect analysis:** Determine how changing one factor affects a response on average.

**Interaction analysis:** Determine whether the effect of one factor changes depending on another factor's setting.

**ANOVA and regression:** Evaluate factor effects and interactions, subject to appropriate model assumptions and an adequate error estimate.

**Visualization:** Generate main-effect plots, interaction plots and response comparisons.

The analysis should report uncertainty where the simulation and experimental design support it. Statistical significance alone will not establish practical importance.

## 8. Predictive Modelling

The experimental dataset may be used to train a predictive model that estimates system responses from configuration settings.

Candidate models:

- Linear regression.
- Random forest regression.
- Gradient boosting regression.

Evaluation should use held-out data and appropriate metrics such as MAE, RMSE and \(R^2\).

A simple baseline must be included. Model complexity should be justified by measured predictive improvement.

A small dataset of 16 configurations alone may be insufficient for reliable generalization. Additional scenarios or runs may be required.

## 9. Optimization Plan

The first optimization baseline will use classical methods.

For the initial small discrete search space, exhaustive enumeration is a transparent option: evaluate all feasible configurations and identify those that satisfy the agreed constraints.

The system can then compare feasible configurations using:

- Decision quality.
- Latency.
- Energy proxy.
- Bandwidth.
- Reliability.

A Pareto analysis can show configurations that represent different trade-offs rather than assuming that one configuration is best in every metric.

A small QAOA experiment using Qiskit Aer may subsequently be formulated for comparison against a classical method using the same objective and constraints.

No quantum advantage will be assumed.

## 10. Decisions Required Before Implementation

The following items require team agreement:

1. Final approval of the four factors and their levels.
2. Confirmation of edge processing and moderate network conditions as fixed settings.
3. Simulation duration and time scale.
4. Environmental scenario and input values.
5. Exact response formulas.
6. Baseline configuration.
7. Whether the simulator is deterministic or stochastic.
8. Number of random seeds or independent replications, if applicable.
9. Acceptance thresholds and optimization constraints.
10. Dataset format and storage location.

## 11. Expected Deliverables

After approval and implementation, this experiment should produce:

- A reproducible 16-configuration experiment matrix.
- Simulation execution records.
- A structured experimental dataset.
- Statistical analysis and visualizations.
- Predictive model evaluation.
- Classical optimization results.
- A small quantum optimization comparison, if feasible.
- A report explaining findings, limitations and recommended configurations.

## 12. Scope and Limitations

This is an initial screening experiment, not a complete characterization of every possible irrigation-system configuration.

Only two levels per factor are included. Consequently, the experiment will not establish nonlinear response behaviour or identify an optimal intermediate setting.

Processing location and network conditions are fixed in this phase. Their effects cannot be inferred from these results.

The quality of all conclusions will depend on the accuracy and assumptions of the simulator.