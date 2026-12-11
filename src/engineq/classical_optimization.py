
"""
EngineQ - Classical Optimization Baseline

Exhaustively evaluates the 16 simulated configurations
and identifies the Pareto-optimal configurations.

All results are based on synthetic simulation data.
No real-world performance claims are made.
"""

from pathlib import Path

import numpy as np
import pandas as pd


INPUT_FILE = Path("data/simulation_results.csv")
OUTPUT_DIR = Path("reports/optimization")

FACTORS = [
    "sampling_interval_min",
    "transmission_interval_min",
    "model_complexity",
    "compression",
]

FIXED_SETTINGS = [
    "processing_location",
    "network_condition",
]

# True means maximize; False means minimize.
OBJECTIVES = {
    "decision_quality": True,
    "decision_latency_ms": False,
    "energy_proxy_units": False,
    "bandwidth_kb_per_day": False,
    "reliability": True,
}


def load_and_aggregate_results():
    """Calculate average responses for each configuration."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Simulation results not found: {INPUT_FILE}"
        )

    data = pd.read_csv(INPUT_FILE)

    required_columns = (
        ["design_run_id"]
        + FACTORS
        + FIXED_SETTINGS
        + list(OBJECTIVES.keys())
    )

    missing = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if data.empty:
        raise ValueError("Simulation dataset is empty.")

    if data[required_columns].isnull().any().any():
        raise ValueError("Required optimization data contains missing values.")

    grouping_columns = (
        ["design_run_id"]
        + FACTORS
        + FIXED_SETTINGS
    )

    summary = (
        data.groupby(grouping_columns, as_index=False)
        [list(OBJECTIVES.keys())]
        .mean()
    )

    if summary["design_run_id"].duplicated().any():
        raise ValueError("Duplicate configuration IDs found.")

    return summary


def convert_to_minimization_values(summary):
    """
    Convert all objectives into minimization objectives.

    Maximization objectives are multiplied by -1.
    This makes Pareto comparisons consistent.
    """

    values = summary[list(OBJECTIVES.keys())].to_numpy(
        dtype=float,
        copy=True
    )

    for column_index, maximize in enumerate(OBJECTIVES.values()):
        if maximize:
            values[:, column_index] *= -1

    return values


def find_pareto_frontier(summary):
    """
    Identify non-dominated configurations.

    A configuration is dominated if another configuration
    is no worse in every objective and strictly better
    in at least one objective.
    """

    objective_values = convert_to_minimization_values(summary)

    number_of_configurations = len(summary)

    pareto_mask = np.ones(
        number_of_configurations,
        dtype=bool,
    )

    for i in range(number_of_configurations):

        for j in range(number_of_configurations):

            if i == j:
                continue

            no_worse = np.all(
                objective_values[j] <= objective_values[i]
            )

            strictly_better = np.any(
                objective_values[j] < objective_values[i]
            )

            if no_worse and strictly_better:
                pareto_mask[i] = False
                break

    result = summary.copy()
    result["pareto_optimal"] = pareto_mask

    return result


def save_results(summary, results):
    """Save configuration summaries and Pareto results."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    summary.to_csv(
        OUTPUT_DIR / "configuration_summary.csv",
        index=False,
    )

    results.to_csv(
        OUTPUT_DIR / "optimization_results.csv",
        index=False,
    )

    frontier = results[
        results["pareto_optimal"]
    ].copy()

    frontier.to_csv(
        OUTPUT_DIR / "pareto_frontier.csv",
        index=False,
    )

    return frontier


def main():
    summary = load_and_aggregate_results()

    results = find_pareto_frontier(summary)

    frontier = save_results(summary, results)

    print("EngineQ classical optimization completed.")

    print(f"Configurations evaluated: {len(summary)}")
    print(f"Pareto-optimal configurations: {len(frontier)}")

    print("\nPareto-optimal configuration IDs:")

    print(
        frontier["design_run_id"]
        .sort_values()
        .tolist()
    )

    print("\nPareto frontier:")
    print(
        frontier[
            ["design_run_id"]
            + FACTORS
            + list(OBJECTIVES.keys())
        ].round(4).to_string(index=False)
    )

    print(f"\nResults saved in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
