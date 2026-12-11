
"""
EngineQ - QAOA Optimization Experiment

Selects one of 16 simulated configurations using QAOA.
Compares the best feasible QAOA sample with classical
exhaustive search using the same normalized objective.

All input data is synthetic simulation output.
Equal objective weights are illustrative assumptions.
"""

from pathlib import Path
from itertools import combinations

import numpy as np
import pandas as pd

from qiskit.transpiler.preset_passmanagers import (
    generate_preset_pass_manager,
)
from qiskit_aer import AerSimulator
from qiskit_aer.primitives import SamplerV2

from qiskit_optimization import QuadraticProgram
from qiskit_optimization.algorithms import MinimumEigenOptimizer
from qiskit_optimization.minimum_eigensolvers import QAOA
from qiskit_optimization.optimizers import COBYLA


INPUT_FILE = Path("reports/optimization/configuration_summary.csv")
OUTPUT_DIR = Path("reports/qaoa")

# Four objectives, each with equal illustrative weight.
OBJECTIVES = {
    "decision_quality": "maximize",
    "decision_latency_ms": "minimize",
    "energy_proxy_units": "minimize",
    "bandwidth_kb_per_day": "minimize",
}

OBJECTIVE_WEIGHTS = {
    name: 0.25 for name in OBJECTIVES
}

PENALTY = 2.0
SHOTS = 2048
QAOA_REPS = 2
MAX_ITERATIONS = 100
SEED = 42


def load_configurations():
    """Load the 16 configurations from classical optimization."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Configuration summary not found: {INPUT_FILE}"
        )

    data = pd.read_csv(INPUT_FILE)

    required = [
        "design_run_id",
        *OBJECTIVES.keys(),
    ]

    missing = [
        column for column in required
        if column not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if data.empty:
        raise ValueError("Configuration data is empty.")

    if data[required].isnull().any().any():
        raise ValueError("Required data contains missing values.")

    if data["design_run_id"].duplicated().any():
        raise ValueError("Configuration IDs must be unique.")

    if len(data) != 16:
        raise ValueError(
            f"Expected 16 configurations, found {len(data)}."
        )

    return data.sort_values("design_run_id").reset_index(drop=True)


def calculate_normalized_costs(data):
    """
    Normalize every objective to a cost between 0 and 1.

    Lower cost is always better.
    """

    result = data.copy()

    normalized_columns = []

    for objective, direction in OBJECTIVES.items():

        minimum = result[objective].min()
        maximum = result[objective].max()

        if maximum == minimum:
            normalized = pd.Series(
                0.0,
                index=result.index,
            )
        else:
            normalized = (
                (result[objective] - minimum)
                / (maximum - minimum)
            )

        if direction == "maximize":
            normalized = 1.0 - normalized

        cost_column = f"normalized_{objective}"

        result[cost_column] = normalized
        normalized_columns.append(cost_column)

    result["combined_cost"] = sum(
        result[column] * OBJECTIVE_WEIGHTS[objective]
        for objective, column in zip(
            OBJECTIVES.keys(),
            normalized_columns,
        )
    )

    return result


def build_qubo(data):
    """
    Build a one-hot QUBO.

    Exactly one of the 16 configuration variables
    must be selected.

    The penalty term enforces the one-hot condition.
    """

    problem = QuadraticProgram()

    number_of_configurations = len(data)

    variable_names = [
        f"config_{i + 1}"
        for i in range(number_of_configurations)
    ]

    for name in variable_names:
        problem.binary_var(name=name)

    linear = {}

    for index, name in enumerate(variable_names):
        cost = float(data.iloc[index]["combined_cost"])

        # One-hot penalty contributes -P to each linear term.
        linear[name] = cost - PENALTY

    quadratic = {}

    # Pairwise penalty discourages selecting multiple configurations.
    for name_a, name_b in combinations(variable_names, 2):
        quadratic[(name_a, name_b)] = 2.0 * PENALTY

    problem.minimize(
        linear=linear,
        quadratic=quadratic,
    )

    return problem, variable_names


def run_qaoa(problem):
    """Run QAOA using Qiskit Optimization 0.7 and Aer."""

    backend = AerSimulator()

    pass_manager = generate_preset_pass_manager(
        optimization_level=1,
        backend=backend,
    )

    sampler = SamplerV2(
        seed=SEED,
        default_shots=SHOTS,
    )

    qaoa = QAOA(
        sampler=sampler,
        optimizer=COBYLA(maxiter=MAX_ITERATIONS),
        reps=QAOA_REPS,
        pass_manager=pass_manager,
    )

    optimizer = MinimumEigenOptimizer(qaoa)

    return optimizer.solve(problem)


def analyze_qaoa_samples(result, data, variable_names):
    """
    Extract feasible one-hot solutions from QAOA samples.

    A sample is feasible only when exactly one configuration
    variable is selected.
    """

    if not result.samples:
        raise RuntimeError("QAOA returned no samples.")

    sample_records = []
    feasible_records = []

    for sample in result.samples:

        bits = np.rint(sample.x).astype(int)
        selected_count = int(bits.sum())

        selected_indices = np.where(bits == 1)[0]

        selected_run_id = None
        original_cost = None

        if selected_count == 1:
            selected_index = int(selected_indices[0])

            selected_run_id = int(
                data.iloc[selected_index]["design_run_id"]
            )

            original_cost = float(
                data.iloc[selected_index]["combined_cost"]
            )

            feasible_records.append({
                "design_run_id": selected_run_id,
                "combined_cost": original_cost,
                "probability": float(sample.probability),
            })

        sample_records.append({
            "bitstring": "".join(str(bit) for bit in bits),
            "number_selected": selected_count,
            "feasible_one_hot": selected_count == 1,
            "selected_run_id": selected_run_id,
            "combined_cost": original_cost,
            "qaoa_probability": float(sample.probability),
        })

    samples_df = pd.DataFrame(sample_records)

    if not feasible_records:
        return samples_df, None

    feasible_df = pd.DataFrame(feasible_records)

    # Best feasible candidate observed in QAOA's samples.
    best = feasible_df.sort_values(
        "combined_cost"
    ).iloc[0]

    return samples_df, best


def save_outputs(data, samples, best_qaoa):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Save all candidate scores.
    data.to_csv(
        OUTPUT_DIR / "candidate_objectives.csv",
        index=False,
    )

    # Save QAOA's sampled solutions.
    samples.to_csv(
        OUTPUT_DIR / "qaoa_sampled_solutions.csv",
        index=False,
    )

    # Classical exhaustive search is the exact reference.
    classical_best = data.loc[
        data["combined_cost"].idxmin()
    ]

    comparison = {
        "classical_best_run_id": int(
            classical_best["design_run_id"]
        ),
        "classical_best_cost": float(
            classical_best["combined_cost"]
        ),
        "qaoa_best_feasible_run_id": (
            int(best_qaoa["design_run_id"])
            if best_qaoa is not None else None
        ),
        "qaoa_best_feasible_cost": (
            float(best_qaoa["combined_cost"])
            if best_qaoa is not None else None
        ),
        "qaoa_probability": (
            float(best_qaoa["probability"])
            if best_qaoa is not None else None
        ),
    }

    if best_qaoa is not None:
        comparison["cost_gap"] = (
            comparison["qaoa_best_feasible_cost"]
            - comparison["classical_best_cost"]
        )

    pd.DataFrame([comparison]).to_csv(
        OUTPUT_DIR / "classical_qaoa_comparison.csv",
        index=False,
    )

    return comparison


def main():
    print("Loading EngineQ configuration data...")

    data = load_configurations()
    data = calculate_normalized_costs(data)

    print(f"Configurations loaded: {len(data)}")
    print("Building one-hot QUBO...")

    problem, variable_names = build_qubo(data)

    print("Running QAOA on Qiskit Aer...")
    result = run_qaoa(problem)

    samples, best_qaoa = analyze_qaoa_samples(
        result,
        data,
        variable_names,
    )

    comparison = save_outputs(
        data,
        samples,
        best_qaoa,
    )

    print("\nEngineQ QAOA experiment completed.")
    print(f"QAOA samples analyzed: {len(samples)}")
    print(
        "Feasible one-hot samples:",
        int(samples["feasible_one_hot"].sum()),
    )

    print("\nClassical vs QAOA:")

    for key, value in comparison.items():
        print(f"{key}: {value}")

    if best_qaoa is None:
        print(
            "\nWARNING: QAOA did not return a feasible "
            "one-hot sample. Do not report a QAOA solution."
        )

    print(f"\nResults saved in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
