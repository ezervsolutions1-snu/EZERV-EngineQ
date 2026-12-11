# EngineQ — Experimental Design Workflow

## 1. Purpose and Scope

This document defines the proposed Design and Analysis of Computer Experiments (DoCE) workflow for the EZERV EngineQ platform.

EngineQ aims to help users systematically evaluate configurable engineering systems, understand the effects of design choices, predict system performance and identify configurations that satisfy practical constraints.

The initial demonstration uses a simulated smart-irrigation system. The experiment workflow will investigate how configurable IoT parameters influence measurable system responses, including decision quality, latency, energy consumption proxy, bandwidth and reliability.

The proposed workflow consists of:

1. Defining the engineering problem and optimization objectives.
2. Identifying controllable factors, factor levels and environmental inputs.
3. Selecting an appropriate experimental design.
4. Generating and executing simulation runs.
5. Analyzing factor effects, interactions and uncertainty.
6. Developing and validating predictive models.
7. Using optimization methods to identify suitable configurations.

The initial implementation is simulation-based. Energy and water-use values will be treated as estimates or proxies unless calibrated against real hardware or field measurements. The workflow does not claim physical irrigation validation or autonomous safety-critical control.

This document describes the proposed methodology and design decisions. It does not imply that the simulator, statistical analysis or optimization components have already been implemented.

## 2. Experimental Problem Definition

The initial experimental problem is to investigate how IoT system configuration choices affect the performance of a simulated smart-irrigation system.

The system should evaluate configurations under a defined environmental scenario and produce measurable responses.

The experiment must distinguish between:

- **Controllable factors:** System settings deliberately varied by the experiment.
- **Environmental scenario inputs:** Conditions supplied to the simulator that influence its behaviour but are not varied as design factors in the initial experiment.
- **Responses:** Outputs measured after a simulation run.

This separation helps identify whether an observed performance change is associated with a system configuration or a change in environmental conditions.

### 2.1 Controllable factors

The following factors and levels are provisional starting values adopted from the Story 2 domain research.

| Factor | Example levels | Description |
|---|---|---|
| Sensor sampling interval | 1, 5, 15 minutes | Time between simulated sensor readings |
| Data transmission interval | 1, 5, 15 minutes | Time between data transmissions |
| Processing location | Device, edge, cloud | Location where processing or inference occurs |
| Model complexity | Lightweight, medium, heavy | Relative computational burden |
| Compression | Off, lightweight, strong | Compression effort and expected payload reduction |
| Network condition | Good, moderate, poor | Simulated bandwidth, delay, packet loss and availability profile |

These levels are illustrative simulation defaults. They are not agronomic standards, measured hardware characteristics or finalized engineering requirements.

Sampling and transmission intervals are independent factors. A system may collect readings frequently but transmit them less frequently.

### 2.2 Environmental scenario inputs

The initial simulator may include:

- Initial soil moisture.
- Weather and dryness profile.
- Crop water-demand profile.
- Sensor noise and calibration error.
- Network availability and packet loss.

These inputs should be held constant when comparing configurations in a controlled experiment, unless the experiment specifically studies environmental sensitivity.

### 2.3 Responses

The simulator should record measurable responses for each configuration.

| Response | Proposed operational definition | Desired direction |
|---|---|---|
| Decision quality | Correct irrigation decisions divided by evaluated decisions, using a defined reference decision | Maximize |
| Decision latency | Time from the last required input reading to generation of the decision | Minimize |
| Energy proxy | Estimated sensing, processing and communication energy or cost | Minimize |
| Bandwidth | Total transmitted bytes over a defined simulated period | Minimize |
| Reliability | Successful delivery or completed decision operations divided by attempted operations | Maximize |

The exact formulas, evaluation period and reference decision must be defined before implementation.

Energy must be labelled as a proxy unless the model is calibrated against hardware measurements. Similarly, simulated water-use estimates must not be presented as actual field water savings.

## 3. Experimental Design Selection

The experimental design determines which combinations of factor levels should be evaluated.

The choice depends on:

- Number of factors.
- Number and type of levels.
- Expected interactions.
- Simulation cost.
- Required accuracy of the analysis.
- Available experiment budget.

The initial EngineQ study will use a manageable factorial experiment. More advanced designs can be introduced when the simulator and response definitions are established.

### 3.1 Full factorial design

A full factorial design evaluates every possible combination of the selected factor levels.

For a design with \(k\) factors, each having two levels, the number of runs is:

\[
N=2^k
\]

For the proposed initial experiment, four factors will each have two levels:

| Factor | Low level | High level |
|---|---|---|
| Sensor sampling interval | 1 minute | 15 minutes |
| Data transmission interval | 1 minute | 15 minutes |
| Model complexity | Lightweight | Heavy |
| Compression | Off | Strong |

The total number of configurations is:

\[
N=2^4=16
\]

Processing location and network condition will initially be held fixed at agreed scenario settings. The omitted intermediate factor levels can be investigated in a later experiment.

**Why use this design?**

A 16-run full factorial design allows the team to examine all combinations of the four selected factors. It can estimate main effects and interactions, provided the analysis model and available error information support those estimates.

It is a manageable first experiment and gives us a transparent baseline for later comparisons.

### 3.2 Fractional factorial design

A fractional factorial design evaluates only a selected fraction of all possible combinations.

For four two-level factors, a half-fraction design requires:

\[
N=2^{4-1}=8
\]

This reduces the number of runs from 16 to 8.

However, reducing the number of runs introduces aliasing: some effects become statistically confounded with other effects.

For example, a resolution IV half-fraction design can estimate main effects without confounding them with two-factor interactions, assuming higher-order interactions are negligible. However, two-factor interactions are aliased with other two-factor interactions.

**When is it useful?**

Fractional factorial designs are useful when:

- Many factors need initial screening.
- Simulation runs are expensive.
- The main goal is to identify potentially important factors.
- The team accepts that some effects cannot be separated in the initial design.

For the first EngineQ experiment, the 16-run full factorial design is preferred because the run count is still manageable and interaction information is valuable.

### 3.3 Response Surface Methodology (RSM)

Response Surface Methodology is used to model and investigate relationships between quantitative input factors and measured responses, particularly when nonlinear behaviour or curvature is expected.

Factorial screening designs can help identify important factors. RSM can then investigate those factors in more detail.

Common RSM designs include:

- Central Composite Design (CCD).
- Box-Behnken Design (BBD).

For example, after screening, sampling interval and transmission interval could be studied at several quantitative values to investigate whether the relationship with latency or energy proxy is nonlinear.

RSM is most appropriate for quantitative factors. Qualitative settings such as processing location or model category require different treatment or must be held fixed during a conventional response-surface study.

The proposed EngineQ workflow will consider RSM as a later-stage method, not as a requirement for the first 16-run experiment.

## 4. Simulation Execution and Data Collection

Each experiment run represents one selected configuration evaluated under a defined environmental scenario.

The experiment runner should:

1. Read a configuration generated by the experiment design.
2. Apply the selected factor levels.
3. Apply the agreed environmental scenario.
4. Execute the simulator.
5. Collect the defined responses.
6. Store the configuration and results together.

Each recorded run should include:

- Unique run identifier.
- Factor values.
- Environmental scenario identifier.
- Response values.
- Simulation version.
- Random seed, if applicable.
- Execution status and relevant error information.

The experiment matrix and corresponding results should be retained so that the analysis can be reproduced.

### 4.1 Replication and uncertainty

If the simulator is stochastic, repeated runs using different random seeds can help estimate variability in its outputs.

If the simulator is deterministic, repeating an identical run with identical inputs does not provide an independent estimate of experimental error.

The experiment plan must therefore identify whether the simulator is deterministic or stochastic before selecting its replication and uncertainty-analysis strategy.

Sixteen unique configurations alone do not automatically provide an independent estimate of pure experimental error. This limitation must be considered when interpreting statistical tests.

## 5. Statistical Analysis

The collected experiment results will be analyzed to understand how controllable factors influence the measured responses.

The initial statistical methods are:

- Analysis of Variance (ANOVA).
- Regression analysis.
- Main-effect analysis.
- Interaction-effect analysis.

### 5.1 Main effects

A main effect describes how changing one factor affects a response, averaged over the levels of the other factors in the design.

For example, the main effect of sampling interval examines how the response changes between the low and high sampling settings.

### 5.2 Interaction effects

An interaction occurs when the effect of one factor depends on the level of another factor.

For example, compression may reduce bandwidth, but its effect on energy consumption could depend on model complexity because compression introduces additional processing work.

Interactions matter because evaluating each factor independently may not explain the behaviour of the complete system.

### 5.3 Analysis of Variance (ANOVA)

ANOVA helps assess whether observed differences in responses are associated with the experimental factors and the fitted statistical model.

It can be used to investigate:

- Main effects.
- Selected interaction effects.
- The relative contribution of factors to response variation.

ANOVA results must be interpreted with the design structure and model assumptions in mind. Residual behaviour, independence, variance consistency and the source of experimental error must be considered.

### 5.4 Regression Analysis

Regression models describe the relationship between the input factors and a response variable.

A two-level factorial experiment can be represented using a regression model containing main effects and selected interaction terms:

\[
Y = \beta_0 + \sum_i \beta_i X_i
+ \sum_{i<j} \beta_{ij}X_iX_j + \epsilon
\]

Where:

- \(Y\) is the response being studied.
- \(X_i\) represents an experimental factor.
- \(\beta_0\) is the intercept.
- \(\beta_i\) represents the main-effect coefficient of factor \(i\).
- \(\beta_{ij}\) represents the interaction coefficient between factors \(i\) and \(j\).
- \(\epsilon\) represents unexplained variation or model error.

Separate regression models may be fitted for each response, including decision latency, decision quality, energy proxy and bandwidth.

The final model should be selected based on the experimental design, response behaviour, diagnostic checks and intended use.

## 6. Predictive Modelling

After collecting and analyzing experiment results, EngineQ may develop predictive models to estimate responses for configurations that have not yet been simulated.

Candidate methods include:

- Linear regression.
- Random forest regression.
- Gradient boosting regression.

The model should be evaluated against an appropriate baseline using held-out data.

Potential evaluation metrics include:

- Mean Absolute Error (MAE).
- Root Mean Squared Error (RMSE).
- Coefficient of determination (\(R^2\)).

The selected model should be justified by its predictive performance and limitations. A more complex model should not automatically be considered better.

The validation strategy must avoid leakage between training and test data. If multiple runs share environmental scenarios or random seeds, the split should account for that structure where appropriate.

## 7. Optimization

Once response models and constraints are defined, EngineQ can search for configurations that offer suitable performance trade-offs.

The initial optimization problem is multi-objective:

- Minimize decision latency.
- Minimize energy proxy.
- Minimize bandwidth.
- Maximize decision quality.
- Maximize reliability.

These objectives may conflict. For example, more frequent transmission may improve responsiveness but increase communication cost.

The platform should therefore display trade-offs rather than presenting one configuration as universally optimal.

### 7.1 Classical baseline

For the initial small discrete configuration space, exhaustive enumeration is a suitable classical baseline.

It evaluates all feasible configurations and identifies the best result under the selected objective and constraints.

This method is transparent and useful for checking the correctness of later optimization methods.

More advanced approaches, including evolutionary multi-objective methods, may be evaluated as the configuration space grows.

### 7.2 Quantum optimization exploration

A small combinatorial optimization problem may be formulated for experimentation with the Quantum Approximate Optimization Algorithm (QAOA) using Qiskit and Qiskit Aer.

The quantum experiment should use the same objective and constraints as the corresponding classical problem.

Evaluation should consider:

- Objective value.
- Feasibility and constraint satisfaction.
- Solution quality relative to the classical baseline.
- Runtime and computational overhead.
- Circuit depth and number of measurement shots.

The experiment is exploratory. Simulation-based QAOA results must not be presented as evidence of quantum advantage.

## 8. Results Presentation

The proposed EngineQ interface should allow users to:

- Select factors and levels.
- Configure the experiment method.
- Generate and inspect the experiment matrix.
- Execute simulation runs.
- Review response measurements.
- Examine main and interaction effects.
- Compare predictive model performance.
- View feasible configurations and trade-offs.
- Compare classical and quantum optimization results.

The dashboard should identify the recommended configuration, its predicted responses, relevant constraints and the assumptions behind the recommendation.

The technical report should retain experiment settings, response definitions, analysis results and limitations.

## 9. Assumptions and Limitations

The initial workflow has the following limitations:

1. Factor levels are provisional and require team agreement.
2. The simulator's time scale and network profiles must be defined.
3. Response formulas and acceptance thresholds remain to be agreed.
4. Energy and water-use values are proxies or estimates unless calibrated.
5. Simulation results do not establish real-world irrigation performance.
6. Statistical conclusions depend on the experiment design, simulator behaviour and model assumptions.
7. QAOA experimentation does not imply quantum advantage.

These limitations must remain visible in the implementation and project reporting.

## 10. References

The following Story 2 references provide domain context and motivate selected experimental factors:

- Nsoh et al. (2024), *Internet of Things-Based Automated Solutions Utilizing Machine Learning for Smart and Real-Time Irrigation Management: A Review*. Sensors, 24(23), 7480. https://doi.org/10.3390/s24237480
- Lozoya et al. (2021), *Energy-Efficient Wireless Communication Strategy for Precision Agriculture Irrigation Control*. Sensors, 21(16), 5541. https://doi.org/10.3390/s21165541
- Togneri et al. (2023), *Data-driven water need estimation for IoT-based smart irrigation: A survey*. Expert Systems with Applications, 225, 120194. https://doi.org/10.1016/j.eswa.2023.120194
- Datta and Taghvaeian (2023), *Soil water sensors for irrigation scheduling in the United States: A systematic review of literature*. Agricultural Water Management, 278, 108148. https://doi.org/10.1016/j.agwat.2023.108148
- Lee et al. (2014), *CPAC: Energy-Efficient Data Collection through Adaptive Selection of Compression Algorithms for Sensor Networks*. Sensors, 14(4), 6419–6442. https://doi.org/10.3390/s140406419
- Piątkowski et al. (2024), *Study of the Impact of Data Compression on the Energy Consumption Required for Data Transmission in a Microcontroller-Based System*. Sensors, 24(1), 224. https://doi.org/10.3390/s24010224
- Caiazza et al. (2022), *Edge computing vs centralized cloud: Impact of communication latency on the energy consumption of LTE terminal nodes*. Computer Communications, 190, 213–225. https://doi.org/10.1016/j.comcom.2022.07.026
- Allen et al. (1998), *Crop Evapotranspiration: Guidelines for Computing Crop Water Requirements*. FAO Irrigation and Drainage Paper 56. https://www.fao.org/4/X0490E/x0490e00.htm

The Story 2 reference list also contains additional sources on irrigation optimization, fuzzy control and communication protocols. Those sources should be cited when the corresponding methods or extensions are discussed in greater detail.

The domain references motivate the system factors and application context. They are not substitutes for methodological references on factorial design, ANOVA, regression, response surface methodology or QAOA. Appropriate methods references should be added before formal academic submission.