# EZERV EngineQ – Classical and Quantum Optimization Research

## 1. Objective

Optimization is an important component of EZERV EngineQ. The platform aims to identify suitable IoT and Edge AI configurations by evaluating different combinations of system parameters and their resulting performance.

In the initial smart-irrigation use case, different configurations can produce different trade-offs in decision quality, processing latency, energy consumption, network bandwidth and system reliability.

The purpose of this document is to examine classical and quantum optimization approaches, identify suitable technologies and explain how both approaches can be incorporated into the EngineQ architecture.

The initial implementation uses classical Pareto analysis and a small Quantum Approximate Optimization Algorithm (QAOA) experiment.

---

## 2. Understanding the Optimization Problem

An optimization problem involves selecting the best possible solution from a set of available alternatives while satisfying specified requirements.

Every optimization problem generally consists of three elements:

### 2.1 Decision Variables

These are the parameters whose values can be changed to produce different configurations.

For EngineQ, examples include:

- Sensor sampling interval.
- Data transmission interval.
- Processing location.
- AI model complexity.
- Data compression level.
- Network conditions, where treated as an experimental scenario.

For example, a system may be configured to sample sensor readings every 1 minute or every 15 minutes.

### 2.2 Objective Functions

An objective function describes what the system is trying to improve or minimize.

For smart irrigation, possible objectives include:

| Objective | Desired Direction |
|---|---|
| Decision quality | Maximize |
| Decision latency | Minimize |
| Energy consumption | Minimize |
| Network bandwidth | Minimize |
| System reliability | Maximize |
| Water usage | Minimize |

These objectives may conflict.

For example, transmitting sensor readings more frequently may improve decision responsiveness but increase communication energy and bandwidth consumption.

Therefore, a configuration that performs best in one metric may not be the best overall configuration.

### 2.3 Constraints

Constraints define the conditions that a valid solution must satisfy.

Examples:

- Decision latency must remain below an acceptable limit.
- Decision quality must meet a minimum threshold.
- The selected processing configuration must be supported by the available hardware.
- The system must satisfy a specified reliability requirement.

The optimization process should identify solutions that satisfy the relevant constraints while improving the chosen objectives.

---

## 3. Classical Optimization Approaches

Classical optimization uses conventional computational algorithms to search for suitable solutions.

These algorithms can evaluate configurations, compare their performance and identify solutions that satisfy the optimization requirements.

### 3.1 Grid Search / Exhaustive Search

Grid search evaluates every configuration in a predefined search space.

For example, consider:

- Sampling interval: 1 or 15 minutes.
- Transmission interval: 1 or 15 minutes.
- Model complexity: Lightweight or Heavy.
- Compression: Off or Strong.

The total number of configurations is:

2 × 2 × 2 × 2 = 16.

Every configuration can be simulated and compared.

**Advantages:**
- Simple to implement.
- Every configuration in the defined search space is evaluated.
- Useful for small experimental problems.

**Limitations:**
- Computational cost increases as the number of factors and levels increases.
- Becomes inefficient for large search spaces.

The current EngineQ prototype uses a full-factorial experiment matrix to generate these 16 configurations.

### 3.2 Evolutionary Algorithms

Evolutionary algorithms are optimization techniques inspired by natural selection.

Instead of evaluating every possible configuration, they iteratively improve a population of candidate solutions.

A Genetic Algorithm (GA) generally follows these steps:

1. Generate an initial population of candidate solutions.
2. Evaluate the fitness of each candidate.
3. Select better-performing candidates.
4. Apply crossover to combine candidate solutions.
5. Apply mutation to introduce variations.
6. Repeat until a stopping condition is reached.

For example, one candidate irrigation configuration might use:

- Sampling interval: 1 minute.
- Transmission interval: 15 minutes.
- Lightweight model.
- Strong compression.

Another candidate may use a different combination.

The algorithm evaluates these configurations and gradually searches for better-performing alternatives.

**Advantages:**
- Can explore large search spaces.
- Does not require every configuration to be evaluated.
- Can be adapted to multi-objective problems.

**Limitations:**
- Results may vary between runs.
- Requires suitable parameter selection.
- Does not always guarantee the global optimum.

### 3.3 Particle Swarm Optimization

Particle Swarm Optimization (PSO) is inspired by the collective movement of groups of organisms.

Each particle represents a candidate solution.

Particles move through the search space based on:

- Their own best-known solution.
- The best-known solution found by the population.

The process continues until a stopping condition is reached.

PSO can be useful for continuous optimization problems, such as determining suitable numerical sampling or transmission intervals.

**Advantages:**
- Relatively simple optimization approach.
- Can explore nonlinear search spaces.
- Suitable for certain continuous optimization problems.

**Limitations:**
- Requires careful parameter tuning.
- May converge prematurely.
- Discrete and categorical variables require suitable representations.

### 3.4 SciPy Optimization

SciPy provides classical optimization algorithms through `scipy.optimize`.

Potential methods include:

- Differential Evolution.
- Minimize.
- Dual Annealing.

Differential Evolution is particularly relevant for optimization problems involving continuous variables and bounded search spaces.

It can be evaluated as a future extension if the EngineQ search space expands beyond the current discrete configuration matrix.

### 3.5 Multi-Objective Optimization

EngineQ involves multiple objectives that may conflict with one another.

For example:

- One configuration may minimize energy consumption.
- Another may provide lower latency.
- Another may provide higher decision quality.

A single configuration may not optimize all objectives simultaneously.

Multi-objective optimization addresses this by identifying solutions that offer different trade-offs.

One important concept is the **Pareto frontier**.

A solution is Pareto-optimal if no other solution is at least as good in every objective and strictly better in at least one objective.

The set of such solutions forms the Pareto frontier.

This allows users to choose configurations according to their priorities rather than relying on one universal best configuration.

The current EngineQ classical optimization module uses Pareto dominance to identify these configurations.

---

## 4. Quantum Optimization

Quantum optimization explores whether quantum computing techniques can help solve certain optimization problems.

Unlike conventional computers, quantum computers use quantum bits (qubits), which can be represented using quantum states.

Quantum algorithms manipulate these states using quantum gates and measurement operations.

However, quantum optimization is still an experimental area for many practical applications. Small simulations do not establish that a quantum method is faster or better than classical optimization.

### 4.1 QUBO: Quadratic Unconstrained Binary Optimization

QUBO is a mathematical formulation used to represent certain optimization problems using binary variables.

Each variable can take one of two values:

- 0: Not selected.
- 1: Selected.

The general objective is to minimize:

E(x) = xᵀQx

where:

- x is a vector of binary decision variables.
- Q is a matrix containing linear and quadratic coefficients.
- E(x) is the objective function being minimized.

Constraints can be incorporated into the objective using penalty terms.

### 4.2 Example: Selecting an Irrigation Configuration

Suppose EngineQ has 16 candidate configurations generated by the experiment design module.

We introduce 16 binary variables:

x₁, x₂, ..., x₁₆.

Each variable represents whether a particular configuration is selected.

To select exactly one configuration, the constraint is:

x₁ + x₂ + ... + x₁₆ = 1.

This constraint can be incorporated into a QUBO objective using a penalty:

P(x₁ + x₂ + ... + x₁₆ - 1)².

Here, P is a sufficiently large penalty value that discourages solutions selecting zero or multiple configurations.

The remaining objective represents the normalized cost associated with each candidate configuration.

The resulting QUBO can be used as input for a quantum optimization experiment.

### 4.3 Quantum Approximate Optimization Algorithm (QAOA)

QAOA is a hybrid quantum-classical algorithm designed to approximate solutions to combinatorial optimization problems.

It combines:

- Quantum circuits.
- Classical optimization.
- Repeated circuit execution and measurement.

The general process is:

1. Formulate the optimization problem as a QUBO or equivalent cost Hamiltonian.
2. Encode the problem into a quantum cost Hamiltonian.
3. Prepare an initial quantum state.
4. Apply alternating cost and mixing operations.
5. Measure the resulting quantum state.
6. Evaluate the measured solution using the objective function.
7. Use a classical optimizer to update circuit parameters.
8. Repeat until a stopping condition is reached.

QAOA is a hybrid algorithm because both quantum and classical computation are involved.

### 4.4 Qiskit and Qiskit Aer

**Qiskit** is an open-source framework for working with quantum circuits and quantum computing algorithms.

**Qiskit Aer** provides quantum circuit simulation capabilities.

For EngineQ:

- Qiskit can be used to construct quantum circuits and formulate optimization experiments.
- Qiskit Aer can simulate quantum circuits locally.
- A classical optimizer can tune QAOA parameters.

The initial implementation uses a local quantum simulator rather than a physical quantum computer.

This makes small experiments possible on a conventional laptop, although simulation cost increases significantly with the number of qubits.

---

## 5. Classical and Quantum Optimization: Comparison

| Aspect | Classical Optimization | Quantum Optimization |
|---|---|---|
| Computing model | Conventional computation | Quantum circuits with classical processing |
| Problem representation | Variables, objectives and constraints | QUBO, Ising or cost Hamiltonian formulations |
| Search approach | Search, heuristics or mathematical optimization | Quantum state preparation, circuit execution and measurement |
| Typical algorithms | Grid search, GA, PSO, Differential Evolution | QAOA and other quantum algorithms |
| Hardware | Conventional CPU | Quantum hardware or a quantum simulator |
| Current EngineQ role | Main optimization approach | Experimental comparison |
| Main limitation | Search cost can grow with problem size | Hardware and simulation limitations, formulation overhead |

Classical optimization is the primary approach for the initial EngineQ MVP because it is easier to implement, validate and execute locally.

Quantum optimization is maintained as a separate experimental component to investigate whether quantum approaches can provide useful results for suitably formulated problems.

---

## 6. Proposed Optimization Architecture

The EngineQ optimization layer should maintain separate classical and quantum modules.

### Classical Optimization Module

Responsibilities:

- Read simulation results.
- Aggregate results by experimental configuration.
- Evaluate objective functions.
- Identify Pareto-optimal configurations.
- Generate configuration summaries and optimization reports.

### Quantum Optimization Module

Responsibilities:

- Read the configuration summary.
- Convert the optimization problem into a suitable mathematical formulation.
- Construct a QUBO or cost Hamiltonian.
- Execute a QAOA experiment.
- Evaluate sampled solutions.
- Compare the resulting candidate with a classical reference solution.

### Shared Interface

Both modules should use a common definition of:

- Candidate configurations.
- Objective directions.
- Objective weights, where applicable.
- Normalization methods.
- Constraints.
- Evaluation metrics.

This is important for making meaningful comparisons.

---

## 7. Current EngineQ Implementation

The Story 3 prototype implements separate classical and quantum optimization scripts.

### 7.1 Classical Optimization

File: `classical_optimization.py`

The current implementation:

1. Reads `data/simulation_results.csv`.
2. Groups simulation replicates by configuration.
3. Calculates average performance for each configuration.
4. Evaluates multiple objectives.
5. Identifies Pareto-optimal configurations using pairwise dominance.
6. Saves configuration summaries and Pareto results under `reports/optimization`.

The current classical optimization considers five objectives:

| Metric | Direction |
|---|---|
| Decision quality | Maximize |
| Decision latency | Minimize |
| Energy proxy | Minimize |
| Bandwidth | Minimize |
| Reliability | Maximize |

This approach does not force all objectives into a single weighted score. Instead, it identifies configurations representing different performance trade-offs.

### 7.2 Quantum Optimization

File: `qaoa_optimization.py`

The current implementation:

1. Reads `reports/optimization/configuration_summary.csv`.
2. Expects 16 candidate configurations.
3. Normalizes the selected objective values.
4. Creates a combined objective cost using equal weights.
5. Constructs a one-hot QUBO formulation.
6. Uses Qiskit and Qiskit Aer to execute a QAOA-based optimization experiment.
7. Uses a classical optimizer to tune QAOA parameters.
8. Evaluates sampled solutions.
9. Compares the best feasible QAOA result with a classical exhaustive reference.
10. Saves candidate objectives, sampled solutions and comparison results.

The current quantum optimization considers four objectives:

| Metric | Direction |
|---|---|
| Decision quality | Maximize |
| Decision latency | Minimize |
| Energy proxy | Minimize |
| Bandwidth | Minimize |

Reliability is not currently included in the quantum objective formulation.

### 7.3 Current Implementation Gap

The classical and quantum modules currently use different objective sets.

The classical module considers five objectives, while the QAOA module considers four.

Consequently, their outputs should not yet be interpreted as a direct comparison of two algorithms solving exactly the same optimization problem.

Before making a fair comparison, the following should be aligned:

- Objective definitions.
- Objective directions.
- Normalization ranges.
- Objective weights.
- Constraints.
- Candidate configuration set.

The QAOA implementation also uses a weighted single-objective formulation, whereas the classical module produces a multi-objective Pareto frontier.

These approaches produce different types of results.

A more meaningful comparison would use an equivalent single-objective formulation for both methods or compare their solutions against a shared evaluation framework.

---

## 8. Evaluation Metrics

The performance of classical and quantum optimization approaches should be evaluated using consistent criteria.

| Metric | Purpose |
|---|---|
| Objective value | Measures the quality of the selected solution |
| Runtime | Measures the time required to obtain a solution |
| Feasibility | Checks whether the solution satisfies constraints |
| Optimality gap | Measures the difference between the obtained solution and a known reference optimum |
| Solution stability | Examines whether repeated runs produce similar results |
| Number of evaluations | Measures how many candidate solutions or objective evaluations are performed |

For small problems, exhaustive classical search can provide a reference optimum.

This reference can be used to calculate the optimality gap of other approaches.

The comparison should also distinguish between:

- Classical optimization execution time.
- Quantum circuit simulation time.
- Classical parameter optimization time within QAOA.
- Total end-to-end QAOA execution time.

This avoids presenting only the quantum circuit execution time while ignoring the computational overhead of the hybrid algorithm.

---

## 9. Feasibility on a Conventional Laptop

The initial optimization experiments are designed to run on a standard laptop.

### Classical optimization

The current experiment contains only 16 configurations, making exhaustive evaluation and Pareto analysis computationally manageable.

### Quantum optimization

The current QAOA experiment uses a one-hot formulation with 16 binary decision variables.

This is a small problem suitable for initial circuit simulation and experimentation.

However:

- Quantum circuit simulation can become computationally expensive as qubit count increases.
- Simulation results do not demonstrate quantum hardware performance.
- The QAOA result may depend on circuit depth, initialization, optimizer settings and sampling.
- Small problems may be solved more efficiently using classical approaches.

Therefore, quantum optimization should remain an experimental extension rather than a required dependency for the initial MVP.

---

## 10. Technology Selection and Limitations

| Technology | Purpose | Consideration |
|---|---|---|
| NumPy | Numerical operations | Suitable for objective calculations |
| Pandas | Data aggregation | Used for configuration summaries |
| SciPy Optimize | Classical optimization | Useful for additional algorithms |
| Scikit-learn | Predictive modelling | Can estimate performance before optimization |
| Qiskit | Quantum circuit construction | Used for QAOA experiments |
| Qiskit Aer | Quantum circuit simulation | Supports local simulation |
| OR-Tools | Classical mathematical optimization | Potential extension for constrained optimization |

Qiskit and Qiskit Aer versions should be checked for compatibility before installation.

The Qiskit Optimization package and Aer have had changes in their maintenance and support status. The implementation should therefore avoid treating a particular quantum optimization library as a permanent architectural dependency.

The mathematical problem formulation should remain independent of the selected quantum software package wherever possible.

---

## 11. Future Improvements

Potential improvements to the current EngineQ optimization implementation include:

1. Expand the experiment matrix to include processing location and network condition.
2. Add the water-use proxy to the simulation responses.
3. Align the classical and quantum objective definitions.
4. Introduce configurable objective weights.
5. Add explicit constraints for latency, reliability and decision quality.
6. Evaluate Genetic Algorithms and Particle Swarm Optimization.
7. Explore multi-objective evolutionary algorithms.
8. Record runtime and optimality gap for every optimization method.
9. Repeat QAOA experiments with different initial parameters and random seeds.
10. Investigate whether quantum optimization offers meaningful benefits for larger or differently structured problems.

These improvements should be introduced incrementally and validated against the existing classical reference.

---

## 12. Conclusion

Classical optimization provides a practical foundation for the initial EngineQ platform. It supports configuration evaluation, objective comparison and Pareto analysis using conventional computing resources.

Quantum optimization provides an additional experimental direction through QUBO formulation and QAOA-based circuit simulation.

The current prototype demonstrates both approaches as separate modules. However, their objective definitions and output formats require alignment before their performance can be compared fairly.

The recommended approach is to retain classical optimization as the primary MVP method while continuing small-scale quantum optimization experiments as an independent research component.