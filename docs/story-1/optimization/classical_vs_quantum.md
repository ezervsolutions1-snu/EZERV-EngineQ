# Story 1: Classical and Quantum Optimization Research

## 1. Objective

This document investigates the optimization methods that can be incorporated into EZERV EngineQ.

The objective is to establish a reliable classical optimization baseline and investigate whether quantum-assisted optimization can be used for a small experimental problem.

The initial use case is smart irrigation, where several system configurations can affect performance.

EngineQ should investigate how to select suitable configurations while considering multiple objectives, including:

- Decision accuracy or quality.
- Latency.
- Energy consumption.
- Bandwidth usage.
- Reliability.
- Water-use proxy.

The platform should distinguish between classical optimization, quantum optimization and hybrid quantum-classical optimization.

Quantum computing is an experimental extension of the platform, not a replacement for the classical optimization engine.

## 2. What is Optimization?

Optimization is the process of finding the best possible solution from a set of available choices, according to a defined objective.

A system may have several configurable parameters, and each configuration may produce different results.

For example, a smart-irrigation system may allow the user to choose:

- Sensor sampling interval.
- Data transmission interval.
- Processing location.
- Model complexity.
- Compression level.
- Network condition.

Different combinations of these factors may result in different latency, energy consumption and decision quality.

The purpose of optimization is to identify a configuration that performs well according to the selected objectives and constraints.

### Example

Suppose a system has three possible configurations:

| Configuration | Latency | Energy consumption | Decision quality |
|---|---:|---:|---:|
| A | 100 ms | 8 units | 95% |
| B | 150 ms | 5 units | 94% |
| C | 80 ms | 12 units | 96% |

Which configuration is best?

There is no single answer without knowing the priorities.

- If latency is the priority, C may be preferred.
- If energy consumption is the priority, B may be preferred.
- If a balance is required, a weighted objective can be defined.

This is why EngineQ needs an optimization module rather than simply selecting the configuration with the highest accuracy.

## 3. Important Optimization Terminology

### 3.1 Decision Variables

Decision variables are the parameters whose values can be changed to find a better solution.

In EngineQ, examples include:

- Sampling interval.
- Transmission interval.
- Processing location.
- Model complexity.
- Compression level.

### 3.2 Objective Function

An objective function mathematically represents what the system is trying to minimize or maximize.

Examples:

- Minimize latency.
- Minimize energy consumption.
- Minimize bandwidth usage.
- Maximize decision quality.
- Maximize reliability.

### 3.3 Constraints

Constraints are conditions that a solution must satisfy.

For example:

- Decision accuracy must remain above 90%.
- Latency must remain below 200 ms.
- Energy consumption must not exceed a defined budget.
- Processing must be supported by the selected device.

A solution that violates a mandatory constraint should not be considered acceptable, even if it performs well on another metric.

### 3.4 Feasible Solution

A feasible solution is a configuration that satisfies all the defined constraints.

### 3.5 Optimal Solution

An optimal solution is the best feasible solution according to the selected objective function.

For difficult problems, an algorithm may find a good feasible solution without proving that it is globally optimal.

### 3.6 Search Space

The search space is the collection of all possible configurations.

If a system has six factors and each factor has three possible values, the total number of combinations is:

3 × 3 × 3 × 3 × 3 × 3 = 729

As the number of factors and possible values increases, the search space can grow rapidly.

Optimization algorithms help explore this space systematically.

## 4. Classical Optimization

Classical optimization uses algorithms that run on conventional computers.

These algorithms can search through possible configurations and identify solutions that satisfy the defined objectives and constraints.

Classical optimization should be the foundation of EngineQ because it is mature, accessible and can run locally.

### 4.1 Grid Search / Exhaustive Search

Grid search evaluates every combination of selected parameter values.

Example:

Suppose we have:

- Sampling interval: 1, 5, 10 minutes.
- Processing location: Device, Edge, Cloud.
- Compression: Off, Light.

The total number of configurations is:

3 × 3 × 2 = 18

Every configuration can be evaluated and compared.

**Advantages:**
- Simple to understand.
- Useful for small search spaces.
- Can find the best configuration among all tested combinations.

**Limitations:**
- Becomes expensive as the number of combinations increases.
- Requires evaluating every selected configuration.

**EngineQ relevance:** Useful as a baseline for small experiments and validating the results of other algorithms.

### 4.2 Genetic Algorithm (GA)

A Genetic Algorithm is an optimization method inspired by natural selection.

It works with a population of candidate solutions.

Each candidate represents one possible system configuration.

The algorithm follows these steps:

1. Generate an initial population of configurations.
2. Evaluate the performance of each configuration.
3. Assign fitness scores based on the objective.
4. Select better-performing candidates.
5. Combine selected candidates through crossover.
6. Introduce small random changes through mutation.
7. Generate a new population.
8. Repeat until a stopping condition is reached.

**Example:**

A candidate configuration may be:

- Sampling: 5 minutes.
- Transmission: 10 minutes.
- Processing: Edge.
- Model: Lightweight.
- Compression: Light.

The algorithm evaluates the configuration and determines its fitness.

Better candidates are more likely to contribute to the next generation.

**Advantages:**
- Can search complex configuration spaces.
- Can work with discrete and mixed decision variables.
- Does not require gradient information.
- Can be adapted for multiple objectives.

**Limitations:**
- Does not guarantee the global optimum.
- Requires appropriate population and mutation settings.
- Can require many evaluations.
- Results can vary between runs.

**EngineQ relevance:** A possible approach for exploring combinations of IoT configuration parameters.

### 4.3 Particle Swarm Optimization (PSO)

Particle Swarm Optimization is inspired by the collective movement of groups such as birds or fish.

Each particle represents a candidate solution.

Particles move through the search space using information about:

- Their own best-known position.
- The best-known position found by the swarm.

The algorithm repeatedly updates particle positions and evaluates their performance.

**Advantages:**
- Conceptually simple.
- Useful for numerical optimization problems.
- Does not require gradient calculations.

**Limitations:**
- Requires careful parameter selection.
- Can converge prematurely.
- Discrete decision variables require additional representation or adaptation.

**EngineQ relevance:** Can be explored for numerical system configuration parameters and compared with other classical algorithms.

### 4.4 Differential Evolution

Differential Evolution is a population-based optimization algorithm that uses differences between candidate solutions to generate new candidates.

It is available through SciPy's optimization module.

**Advantages:**
- Useful for nonlinear numerical optimization.
- Does not require gradient information.
- Supports bounded search spaces.
- Provides a practical classical baseline for suitable continuous variables.

**Limitations:**
- Can require many objective-function evaluations.
- Is stochastic, so results may vary.
- Discrete parameters need suitable encoding or handling.

**EngineQ relevance:** A convenient classical algorithm for early optimization experiments.

### 4.5 Constraint Programming and Mixed-Integer Optimization

Some optimization problems involve both numerical and categorical decisions.

For example:

- Processing location: Device, Edge or Cloud.
- Compression: Off, Light or Strong.
- Sampling interval: selected from discrete values.
- Accuracy: must remain above a threshold.

Google OR-Tools provides CP-SAT and mixed-integer optimization tools for problems involving constraints and discrete variables.

**Advantages:**
- Explicitly represents constraints.
- Useful for scheduling and configuration problems.
- Can return meaningful solution statuses such as OPTIMAL and FEASIBLE.

**Limitations:**
- Requires the problem to be represented in an appropriate mathematical form.
- CP-SAT uses integer constraints, so non-integer quantities may need scaling.
- It is not a quantum algorithm.

**EngineQ relevance:** A strong candidate for solving discrete configuration problems and an additional classical benchmark.

## 5. Multi-Objective Optimization

EngineQ is not trying to optimize just one performance measure.

For example, reducing latency may increase energy consumption. Reducing data transmission may affect the freshness of information.

This creates trade-offs.

### 5.1 Weighted-Sum Optimization

A weighted objective combines several metrics into a single score.

For example:

Minimize:

J = w1 × Normalized Latency
  + w2 × Normalized Energy
  + w3 × Normalized Bandwidth
  + w4 × (1 - Normalized Decision Quality)

Here:

- J represents the overall objective.
- w1, w2, w3 and w4 represent the importance assigned to each metric.
- The weights determine which metrics matter more.

The weights should be selected based on the use case and stakeholder priorities.

Metrics should be normalized before combining them because they use different units.

### 5.2 Pareto Optimization

Pareto optimization is useful when multiple objectives conflict.

A solution is Pareto-optimal if another feasible solution cannot improve one objective without worsening at least one other objective.

Example:

- Configuration A: lower latency but higher energy.
- Configuration B: lower energy but higher latency.
- Configuration C: higher accuracy but greater bandwidth.

Instead of forcing one configuration to be the winner, EngineQ can display a set of trade-off solutions.

This set is called the Pareto front.

**EngineQ relevance:** Particularly important because an irrigation system may need to balance accuracy, responsiveness, energy and communication costs.

## 6. Quantum Computing and Optimization

Quantum computing uses quantum-mechanical principles to process information.

Classical computers represent information using bits, which take values of 0 or 1.

Quantum computers use quantum bits, called qubits.

Qubits can be represented using quantum states and can exhibit properties such as superposition and entanglement.

Quantum algorithms use quantum operations to manipulate these states.

However, quantum computing does not automatically solve every optimization problem faster than a classical computer.

Its practical usefulness depends on the problem, algorithm, hardware, circuit depth, noise and implementation overhead.

## 7. Quantum Optimization Approaches

### 7.1 QAOA – Quantum Approximate Optimization Algorithm

QAOA is a hybrid quantum-classical algorithm designed for combinatorial optimization problems.

It combines:

- A quantum circuit that generates candidate bitstring solutions.
- A classical optimizer that updates circuit parameters.
- Repeated evaluation of the circuit to improve the objective.

The general process is:

1. Convert the optimization problem into a mathematical cost function.
2. Express the cost function as a Hamiltonian.
3. Prepare an initial quantum state.
4. Apply parameterized quantum operations.
5. Measure the qubits to obtain candidate bitstrings.
6. Evaluate the candidate solutions.
7. Use a classical optimizer to update circuit parameters.
8. Repeat the process.

QAOA is relevant to problems that can be represented using binary decision variables and an appropriate cost function.

**Advantages:**
- Provides a practical way to investigate hybrid quantum-classical optimization.
- Can be tested using quantum circuit simulators.
- Supports research into combinatorial optimization.

**Limitations:**
- Requires conversion of the original problem into a suitable mathematical representation.
- Circuit depth and number of measurements affect computational cost.
- Results depend on parameter selection and circuit execution.
- No general practical speedup over classical methods should be assumed.

**EngineQ relevance:** A small binary configuration-selection problem can be used as an experimental QAOA demonstration.

### 7.2 QUBO – Quadratic Unconstrained Binary Optimization

QUBO is a mathematical formulation for optimization problems involving binary variables.

Each decision variable can take either:

- 0 = Not selected.
- 1 = Selected.

A QUBO objective generally has the form:

Minimize:

xᵀQx

Where:
- x is a vector of binary decision variables.
- Q is a matrix containing linear and quadratic coefficients.

Constraints can be incorporated into the objective using penalty terms.

For example, if a solution must select exactly one configuration, a penalty can be added for selecting zero or multiple configurations.

QUBO is important because it provides a mathematical representation that can be used by certain quantum optimization approaches, including QAOA.

### 7.3 Ising Model

The Ising model is another mathematical representation used in quantum optimization.

Its variables are often represented as:

-1 or +1

Binary variables can be transformed into Ising variables using a mathematical mapping.

QUBO and Ising formulations are closely related and can be converted into one another.

**EngineQ relevance:** The small optimization problem can be represented in QUBO form and mapped into a quantum cost Hamiltonian for QAOA.

## 8. Qiskit and Qiskit Aer

### 8.1 Qiskit

Qiskit is an open-source software framework for building and executing quantum circuits.

It allows developers to:
- Create quantum circuits.
- Apply quantum gates.
- Measure qubits.
- Execute circuits through supported backends.
- Explore quantum algorithms.

### 8.2 Qiskit Aer

Qiskit Aer is a quantum circuit simulator.

It allows quantum circuits to be executed on conventional computing hardware without needing a physical quantum computer.

This is useful for EngineQ because the team can test small quantum experiments locally.

**Important maintenance consideration:**

The Qiskit Aer project currently identifies itself as being in reduced maintenance mode. The maintainers are focusing on critical bug fixes rather than general feature development.

The Qiskit Optimization package is also no longer officially supported by IBM and is provided as-is.

Therefore, EngineQ should avoid making either package a mandatory dependency for its main classical optimization engine.

A small quantum experiment can instead use Qiskit circuit functionality directly, with the required cost Hamiltonian and classical optimization loop implemented separately.

Before implementation, package versions and API compatibility must be verified in a clean Python environment.

## 9. Classical vs Quantum vs Hybrid Optimization

| Aspect | Classical optimization | Quantum optimization | Hybrid optimization |
|---|---|---|---|
| Computing hardware | Conventional CPU/GPU | Quantum processor or simulator | Classical and quantum resources |
| Main information unit | Bits | Qubits | Both |
| Algorithms | GA, PSO, Differential Evolution, CP-SAT | QAOA and other quantum approaches | Quantum circuit + classical optimizer |
| Development maturity | Established | Research and development dependent | Research and development dependent |
| Laptop feasibility | High for small and medium problems | Small simulator experiments possible | Possible for small experiments |
| Hardware requirement | Normal computer | Simulator or quantum hardware | Both classical and quantum execution |
| Main use in EngineQ | Primary optimization engine | Experimental comparison | Quantum research extension |

## 10. Proposed Smart-Irrigation Optimization Problem

The initial EngineQ optimization experiment should be small enough to understand, test and reproduce.

Instead of immediately optimizing all six factors across numerous possible levels, begin with a simplified configuration-selection problem.

### Example decision variables

Suppose we have three candidate configurations:

| Configuration | Processing | Sampling interval | Compression |
|---|---|---|---|
| A | Device | 5 minutes | Off |
| B | Edge | 10 minutes | Light |
| C | Cloud | 5 minutes | Strong |

Define three binary variables:

xA = 1 if configuration A is selected, otherwise 0.

xB = 1 if configuration B is selected, otherwise 0.

xC = 1 if configuration C is selected, otherwise 0.

The system must select exactly one configuration:

xA + xB + xC = 1

Suppose the configurations have illustrative normalized cost values:

| Configuration | Cost |
|---|---:|
| A | 0.45 |
| B | 0.30 |
| C | 0.55 |

The objective is to minimize:

0.45xA + 0.30xB + 0.55xC

Subject to:

xA + xB + xC = 1

The values are illustrative and must eventually be calculated from actual simulation outputs or clearly documented assumptions.

In this example, configuration B has the lowest cost.

### Converting the constraint to QUBO

The equality constraint can be incorporated using a penalty:

Minimize:

0.45xA + 0.30xB + 0.55xC
+ P(xA + xB + xC - 1)²

Where P is a sufficiently large positive penalty.

The penalty discourages solutions that select zero or multiple configurations.

This produces a binary quadratic objective that can be used as the starting point for a QAOA experiment.

### Important limitation

This is a deliberately simplified selection problem.

It does not yet represent the full complexity of smart irrigation.

A later version can include:
- Multiple fields.
- Multiple sensor configurations.
- Hard latency constraints.
- Energy budgets.
- Decision-quality requirements.
- Multiple objectives.

The initial example is intended to verify the mathematical and software workflow.

## 11. Proposed EngineQ Optimization Architecture

The optimization module should be independent of the rest of the platform.

Its input should include:

- Candidate system configurations.
- Simulation results.
- Performance metrics.
- Constraints.
- User-selected objectives.

Its output should include:

- Recommended configuration.
- Objective value.
- Constraint satisfaction status.
- Comparison with baseline configurations.
- Algorithm used.
- Runtime and evaluation count.
- Reproducibility information.

### Proposed workflow

1. The DoE module generates candidate configurations.
2. The simulation engine evaluates each configuration.
3. The results are stored in the experiment database.
4. The optimization module reads the results.
5. A classical optimizer identifies a suitable configuration.
6. A simplified QUBO problem is created for the quantum experiment.
7. QAOA explores candidate solutions using Qiskit and a simulator.
8. Both results are evaluated against the same objective.
9. The dashboard presents the comparison.

The classical and quantum modules should not depend on one another. If the quantum experiment fails or is unavailable, classical optimization must continue to work.

## 12. Fair Comparison Methodology

A meaningful comparison requires both methods to solve the same problem.

The team should keep the following consistent:

- Same decision variables.
- Same objective function.
- Same constraints.
- Same candidate configuration data.
- Same input dataset.
- Same evaluation criteria.

Record the following for each experiment:

| Metric | Purpose |
|---|---|
| Best objective value | Quality of the returned solution |
| Constraint satisfaction | Whether the solution is feasible |
| Runtime | Execution time |
| Number of evaluations | Computational work performed |
| Solution stability | Variation across repeated runs |
| Approximation gap | Difference from a known optimum, when available |

For a small problem, exhaustive search can establish the known optimum.

This allows the team to measure how close the classical and quantum-assisted methods come to that result.

A simulator-based quantum experiment must be described as a quantum circuit simulation running on classical hardware, not as execution on a physical quantum computer.

The comparison should not claim quantum speedup or quantum advantage unless supported by appropriate evidence.

## 13. Recommended Technology Choices

| Purpose | Recommended technology | Reason |
|---|---|---|
| Simple exhaustive search | Python | Easy to implement and verify |
| Numerical optimization | SciPy Optimize | Available in the proposed stack |
| Genetic Algorithm | Python implementation or suitable maintained library | Supports mixed configuration exploration |
| Particle Swarm Optimization | Suitable maintained Python implementation | Alternative population-based method |
| Constraint optimization | Google OR-Tools | Handles discrete variables and constraints |
| Multi-objective analysis | Pareto analysis using Python | Displays trade-offs |
| Quantum circuits | Qiskit | Quantum circuit development |
| Quantum simulation | Qiskit Aer, subject to compatibility | Local circuit simulation |
| QUBO formulation | Python implementation initially | Avoid unnecessary package dependencies |

The team should not implement every algorithm in the first prototype.

Start with exhaustive search for a small problem and one classical optimizer. Add the quantum experiment after the classical objective and constraints have been validated.

## 14. Implementation Phases

### Phase 1: Classical baseline

- Define a small configuration search space.
- Generate candidate configurations.
- Calculate objective values.
- Evaluate all configurations.
- Identify the best feasible solution.
- Save the result.

### Phase 2: Classical optimization

- Implement a suitable classical optimizer.
- Compare its result with exhaustive search.
- Record runtime and number of evaluations.
- Test repeatability.

### Phase 3: Multi-objective analysis

- Evaluate trade-offs between latency, energy and decision quality.
- Generate a Pareto front.
- Allow the user to explore alternative configurations.

### Phase 4: Quantum formulation

- Convert the simplified configuration-selection problem into QUBO form.
- Verify the mathematical formulation using exhaustive enumeration.
- Construct a quantum cost Hamiltonian.

### Phase 5: Quantum experiment

- Implement a small QAOA circuit.
- Run it using a compatible simulator.
- Measure candidate bitstrings.
- Decode and evaluate the resulting solutions.
- Compare with the classical baseline.

### Phase 6: Integration

- Integrate the optimization modules with the experiment results.
- Store optimization metadata.
- Display comparisons in the dashboard.

## 15. Risks and Considerations

| Risk | Mitigation |
|---|---|
| Quantum methods do not outperform classical methods | Treat quantum optimization as an experiment, not a guaranteed improvement |
| QUBO formulation becomes too complex | Start with a small binary configuration-selection problem |
| Penalty coefficients are poorly selected | Test feasibility and penalty sensitivity |
| Quantum circuit simulation becomes expensive | Keep the number of qubits and circuit depth small |
| Package compatibility problems | Pin and test dependencies in a virtual environment |
| Inconsistent comparisons | Use the same objective, constraints and dataset |
| Multi-objective trade-offs are hidden | Report Pareto solutions and objective weights |
| Optimizer finds an infeasible solution | Validate all returned configurations against constraints |

## 16. Conclusion

Classical optimization should form the foundation of EngineQ.

Methods such as exhaustive search, Differential Evolution, Genetic Algorithms, Particle Swarm Optimization and constraint programming provide different approaches to exploring system configurations.

Multi-objective optimization is especially relevant because IoT system performance involves trade-offs between latency, energy, bandwidth, reliability and decision quality.

Quantum optimization can be explored through a small binary optimization problem represented using QUBO and investigated using QAOA.

Qiskit can support circuit development, while a simulator can allow the experiment to run without physical quantum hardware.

The recommended implementation is a modular classical optimization engine with a separate quantum experimentation module.

The platform should compare the approaches using the same problem and evaluation criteria, and should not claim quantum advantage without evidence.

## 17. References

1. SciPy Differential Evolution: https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.differential_evolution.html
2. Google OR-Tools Constraint Optimization: https://developers.google.com/optimization/cp
3. Google OR-Tools CP-SAT: https://developers.google.com/optimization/cp/cp_solver
4. Google OR-Tools Mixed Integer Optimization: https://developers.google.com/optimization/mip
5. IBM Qiskit QAOA Tutorial: https://qiskit.qotlabs.org/docs/tutorials/quantum-approximate-optimization-algorithm
6. Qiskit Aer GitHub: https://github.com/Qiskit/qiskit-aer
7. Qiskit Optimization GitHub: https://github.com/qiskit-community/qiskit-optimization
