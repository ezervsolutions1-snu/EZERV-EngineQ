
"""
EngineQ - Synthetic Smart-Irrigation Simulator

IMPORTANT:
This is a preliminary synthetic model for testing the
experimental pipeline. It is not calibrated against real
irrigation hardware or field measurements.
"""

import csv
import math
import random
from pathlib import Path


INPUT_FILE = Path("data/experiment_matrix.csv")
OUTPUT_FILE = Path("data/simulation_results.csv")

SIMULATION_DURATION_MIN = 1440
NUMBER_OF_REPLICATES = 5

# Illustrative assumptions, not measured hardware values.
BYTES_PER_SENSOR_READING = 24
PACKET_OVERHEAD_BYTES = 12
MODERATE_NETWORK_PACKET_LOSS = 0.03


def simulate_configuration(configuration, replicate_seed):
    """Generate synthetic responses for one configuration."""

    rng = random.Random(replicate_seed)

    sampling = int(configuration["sampling_interval_min"])
    transmission = int(configuration["transmission_interval_min"])

    model = configuration["model_complexity"]
    compression = configuration["compression"]

    # Number of sensor readings and transmissions per simulated day.
    sensor_readings = math.ceil(SIMULATION_DURATION_MIN / sampling)
    transmissions = math.ceil(SIMULATION_DURATION_MIN / transmission)

    # Synthetic decision-quality model.
    accuracy = (
        0.98
        - (sampling / 15) * 0.12
        - (transmission / 15) * 0.08
    )

    if model == "lightweight":
        accuracy -= 0.03

    if compression == "strong":
        accuracy -= 0.01

    accuracy += rng.gauss(0, 0.005)
    accuracy = max(0.0, min(1.0, accuracy))

    # Synthetic average decision latency.
    # Assumes decisions wait, on average, half a transmission interval.
    transmission_wait_ms = (transmission * 60_000) / 2

    processing_latency_ms = (
        8 if model == "lightweight" else 30
    )

    latency_ms = transmission_wait_ms + processing_latency_ms
    latency_ms += rng.gauss(0, 2)
    latency_ms = max(0.0, latency_ms)

    # Synthetic bandwidth calculation.
    compression_ratio = {
        "off": 1.0,
        "strong": 0.35,
    }[compression]

    payload_bytes = (
        sensor_readings
        * BYTES_PER_SENSOR_READING
        * compression_ratio
    )

    overhead_bytes = transmissions * PACKET_OVERHEAD_BYTES

    bandwidth_kb = (payload_bytes + overhead_bytes) / 1024

    # Synthetic energy proxy in arbitrary energy units.
    sensing_cost = sensor_readings * 1.0
    communication_cost = transmissions * 5.0

    processing_cost_per_reading = (
        0.3 if model == "lightweight" else 0.8
    )

    processing_cost = sensor_readings * processing_cost_per_reading

    compression_cost = (
        sensor_readings * 0.1 if compression == "strong" else 0
    )

    energy_proxy = (
        sensing_cost
        + communication_cost
        + processing_cost
        + compression_cost
    )

    # Simulate successful transmission ratio.
    successful_transmissions = sum(
        1
        for _ in range(transmissions)
        if rng.random() > MODERATE_NETWORK_PACKET_LOSS
    )

    reliability = successful_transmissions / transmissions

    return {
        "decision_quality": round(accuracy, 4),
        "decision_latency_ms": round(latency_ms, 2),
        "energy_proxy_units": round(energy_proxy, 2),
        "bandwidth_kb_per_day": round(bandwidth_kb, 2),
        "reliability": round(reliability, 4),
        "sensor_readings": sensor_readings,
        "transmissions": transmissions,
    }


def run_simulation():
    """Run all configurations across multiple replicates."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Experiment matrix not found: {INPUT_FILE}"
        )

    results = []

    with INPUT_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for configuration in reader:
            run_id = int(configuration["design_run_id"])

            for replicate in range(1, NUMBER_OF_REPLICATES + 1):

                # Same seed scheme gives reproducible results.
                seed = run_id * 1000 + replicate

                responses = simulate_configuration(
                    configuration,
                    seed
                )

                result = {
                    **configuration,
                    "replicate": replicate,
                    **responses,
                }

                results.append(result)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", newline="", encoding="utf-8") as file:
        fieldnames = list(results[0].keys())

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print("EngineQ synthetic simulation completed.")
    print(f"Configurations: {16}")
    print(f"Replicates per configuration: {NUMBER_OF_REPLICATES}")
    print(f"Total observations: {len(results)}")
    print(f"Output file: {OUTPUT_FILE}")


if __name__ == "__main__":
    run_simulation()
