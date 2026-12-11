# Story 3 Progress Update — Experimental Design and Optimization

## 1. Overview

Story 3 focuses on implementing the experimental design, simulation, statistical analysis, predictive modelling, and optimization components of EZERV EngineQ.

The initial demonstration uses a simulated smart-irrigation system. The implementation provides an end-to-end workflow for generating experimental configurations, evaluating simulated responses, analysing results, and comparing classical and quantum optimization approaches.

**Implementation status:** Core experimental and optimization workflow implemented. Dashboard integrated.

## 2. Completed Work

### 2.1 Experimental Design

- Created an experimental design workflow.
- Defined four controllable factors with two levels each:
  - Sensor sampling interval: 1 and 15 minutes.
  - Data transmission interval: 1 and 15 minutes.
  - Model complexity: lightweight and heavy.
  - Compression: off and strong.
- Generated a 2⁴ full factorial design containing 16 configurations.
- Fixed processing location to edge and network condition to moderate for the initial experiment.
- Randomized execution order using a reproducible seed.

### 2.2 Synthetic Simulation

- Implemented a simulation module to evaluate the 16 configurations.
- Executed five replicates per configuration, producing 80 observations.
- Recorded five responses:
  - Decision quality.
  - Decision latency.
  - Energy consumption proxy.
  - Bandwidth usage.
  - Reliability.
- Exported the experiment matrix and simulation results as CSV files.

### 2.3 Statistical Analysis

- Implemented factor-effect summaries.
- Performed ANOVA with main effects and two-factor interactions where residual variation permitted.
- Generated main-effect plots for the five responses.
- Identified that energy and bandwidth are deterministic under the current simulation assumptions. Inferential ANOVA was therefore not meaningful for these responses.

### 2.4 Predictive Modelling

- Implemented and compared:
  - Linear Regression.
  - Random Forest Regression.
  - Gradient Boosting Regression.
- Used five-fold GroupKFold cross-validation, grouping observations by experimental configuration to prevent replicate leakage across folds.
- Evaluated models using MAE, RMSE and R².
- Saved model comparisons, cross-validation predictions and selected fitted models.

Reliability prediction was weak across the tested models. The reported scores are exploratory cross-validation results, not independent final-test performance.

### 2.5 Classical Optimization

- Implemented exhaustive evaluation of all 16 configurations.
- Evaluated five competing objectives:
  - Maximize decision quality.
  - Minimize decision latency.
  - Minimize energy proxy.
  - Minimize bandwidth.
  - Maximize reliability.
- Implemented Pareto-frontier identification.
- All 16 configurations were non-dominated under the five-objective comparison.

### 2.6 Quantum Optimization

- Implemented a small QAOA experiment using Qiskit and Qiskit Aer.
- Encoded the 16 candidate configurations as a one-hot selection problem.
- Normalized four performance objectives and combined them using illustrative equal weights.
- Compared the best feasible QAOA sample against classical exhaustive search using the same objective.

**Observed results:**

| Measurement | Classical | QAOA |
|---|---:|---:|
| Best configuration ID | 11 | 12 |
| Combined cost | 0.39083 | 0.39893 |

The QAOA result was approximately 2.07% higher in cost than the classical optimum. Seven feasible one-hot samples were observed among the 916 returned sample entries.

No quantum advantage was demonstrated.

### 2.7 Dashboard

- Developed a Streamlit dashboard with sections for:
  - Project overview.
  - Experimental design.
  - Simulation results.
  - Statistical analysis.
  - Predictive modelling.
  - Classical optimization.
  - Quantum optimization.
- Used Plotly for interactive visualizations.
- Connected the dashboard to the generated CSV reports.

## 3. Project Structure

```text
EZERV-EngineQ/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── experiment_matrix.csv
│   └── simulation_results.csv
│
├── docs/
│   ├── experimental-design-workflow.md
│   ├── experiment-plan-smart-irrigation.md
│   └── story3_progress_update.md
│
├── reports/
│   ├── analysis/
│   ├── predictive_model/
│   ├── optimization/
│   └── qaoa/
│
└── src/
    └── engineq/
        ├── experiment_design.py
        ├── simulation.py
        ├── statistical_analysis.py
        ├── predictive_model.py
        ├── classical_optimization.py
        └── qaoa_optimization.py
```

## 4. Limitations

- The current smart-irrigation system is simulated. Results are not measured field or hardware performance.
- Simulation assumptions and response equations are illustrative and require calibration against real system measurements.
- The initial experiment uses only four factors and two levels per factor.
- Energy and bandwidth are deterministic under the current simulation model.
- Reliability is influenced by random packet loss and was poorly predicted by the tested models.
- Predictive model selection used grouped cross-validation. An independent test set or nested cross-validation is still required for unbiased final performance evaluation.
- The equal-weight quantum optimization objective is illustrative and requires stakeholder-approved priorities.
- QAOA was executed using a classical simulator. No quantum hardware advantage was established.
- The current 16-configuration search space is small enough for exact classical exhaustive search.

## 5. Remaining Work

- Review the implementation and assumptions with the project team.
- Validate the simulation equations and response definitions.
- Agree on acceptance thresholds and objective priorities.
- Improve independent predictive-model validation.
- Review the QAOA formulation and compare repeated runs or parameter settings.
- Integrate feedback from other project stories.
- Complete final documentation and repository integration.

## 6. Conclusion

Story 3 has implemented the core experimental and optimization workflow for the EZERV EngineQ MVP. The current implementation demonstrates how experimental design, simulation, statistical analysis, predictive modelling, Pareto optimization and QAOA comparison can be connected through a unified dashboard.

The current results establish a working synthetic demonstration, not a validated real-world irrigation optimization system.
