
"""
EngineQ - Experiment Design Generator

Generates a 2-level full factorial experiment matrix
for the initial smart-irrigation demonstration.
"""

from itertools import product
import csv
import random
from pathlib import Path


# Factor levels
FACTORS = {
    "sampling_interval_min": [1, 15],
    "transmission_interval_min": [1, 15],
    "model_complexity": ["lightweight", "heavy"],
    "compression": ["off", "strong"],
}

# Settings held constant in this experiment
FIXED_SETTINGS = {
    "processing_location": "edge",
    "network_condition": "moderate",
}


def generate_experiment_matrix():
    """Generate every possible factor-level combination."""

    factor_names = list(FACTORS.keys())
    factor_levels = list(FACTORS.values())

    combinations = list(product(*factor_levels))

    matrix = []

    for run_id, combination in enumerate(combinations, start=1):
        experiment = {"design_run_id": run_id}

        for name, value in zip(factor_names, combination):
            experiment[name] = value

        experiment.update(FIXED_SETTINGS)

        matrix.append(experiment)

    return matrix


def save_matrix(matrix, output_path):
    """Save the experiment matrix as a CSV file."""

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Randomize execution order reproducibly.
    execution_order = list(range(len(matrix)))
    random.Random(42).shuffle(execution_order)

    for position, matrix_index in enumerate(execution_order, start=1):
        matrix[matrix_index]["execution_order"] = position

    fieldnames = list(matrix[0].keys())

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(matrix)


def main():
    matrix = generate_experiment_matrix()

    expected_runs = 2 ** len(FACTORS)

    if len(matrix) != expected_runs:
        raise ValueError("Experiment matrix has an incorrect number of runs.")

    output_path = "data/experiment_matrix.csv"

    save_matrix(matrix, output_path)

    print("EngineQ experiment matrix generated successfully.")
    print(f"Number of factors: {len(FACTORS)}")
    print(f"Number of configurations: {len(matrix)}")
    print(f"Output file: {output_path}")


if __name__ == "__main__":
    main()
