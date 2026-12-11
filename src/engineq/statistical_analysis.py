
"""
EngineQ - Statistical Analysis

Analyzes the synthetic smart-irrigation experiment results.

Note:
This is an initial analysis pipeline for synthetic data.
Results must not be interpreted as real-world irrigation findings.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm


INPUT_FILE = Path("data/simulation_results.csv")
OUTPUT_DIR = Path("reports/analysis")

FACTORS = [
    "sampling_interval_min",
    "transmission_interval_min",
    "model_complexity",
    "compression",
]

RESPONSES = [
    "decision_quality",
    "decision_latency_ms",
    "energy_proxy_units",
    "bandwidth_kb_per_day",
    "reliability",
]


def load_results():
    """Load and validate the simulation results."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Simulation results not found: {INPUT_FILE}"
        )

    data = pd.read_csv(INPUT_FILE)

    required_columns = FACTORS + RESPONSES

    missing = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if data.empty:
        raise ValueError("Simulation results file is empty.")

    return data


def generate_factor_effects(data):
    """Calculate mean and standard deviation at each factor level."""

    records = []

    for response in RESPONSES:
        for factor in FACTORS:

            grouped = data.groupby(
                factor, sort=False
            )[response].agg(["mean", "std", "count"])

            for level, values in grouped.iterrows():
                records.append({
                    "response": response,
                    "factor": factor,
                    "level": level,
                    "mean": values["mean"],
                    "std": values["std"],
                    "count": values["count"],
                })

    effects = pd.DataFrame(records)

    effects.to_csv(
        OUTPUT_DIR / "factor_effects.csv",
        index=False
    )

    return effects


def perform_anova(data):
    """
    Fit a model containing all main effects and
    two-factor interactions.

    Skip inferential ANOVA when residual variation
    is effectively zero.
    """

    terms = " + ".join(
        f"C({factor})" for factor in FACTORS
    )

    formula = f"{RESPONSES[0]} ~ ({terms}) ** 2"

    records = []

    for response in RESPONSES:

        formula = f"{response} ~ ({terms}) ** 2"

        model = smf.ols(
            formula=formula,
            data=data
        ).fit()

        residual_variance = np.var(model.resid)

        if np.isclose(residual_variance, 0.0, atol=1e-12):
            records.append({
                "response": response,
                "term": "ANOVA not reported",
                "sum_sq": np.nan,
                "df": np.nan,
                "F": np.nan,
                "p_value": np.nan,
                "status": (
                    "Residual variation is effectively zero. "
                    "Inferential ANOVA is not meaningful."
                ),
            })
            continue

        table = anova_lm(model, typ=2)

        for term, values in table.iterrows():

            records.append({
                "response": response,
                "term": term,
                "sum_sq": values.get("sum_sq", np.nan),
                "df": values.get("df", np.nan),
                "F": values.get("F", np.nan),
                "p_value": values.get("PR(>F)", np.nan),
                "status": "Calculated",
            })

    results = pd.DataFrame(records)

    results.to_csv(
        OUTPUT_DIR / "anova_results.csv",
        index=False
    )

    return results


def generate_main_effect_plots(effects):
    """Create one main-effect plot for each response."""

    for response in RESPONSES:

        response_data = effects[
            effects["response"] == response
        ]

        fig, axes = plt.subplots(2, 2, figsize=(11, 7))

        for ax, factor in zip(axes.flat, FACTORS):

            factor_data = response_data[
                response_data["factor"] == factor
            ]

            ax.errorbar(
                factor_data["level"].astype(str),
                factor_data["mean"],
                yerr=factor_data["std"].fillna(0),
                marker="o",
                capsize=4,
            )

            ax.set_title(factor.replace("_", " ").title())
            ax.set_xlabel("Factor level")
            ax.set_ylabel(response.replace("_", " ").title())
            ax.grid(True)

        fig.suptitle(f"Main Effects: {response}")
        fig.tight_layout()

        fig.savefig(
            OUTPUT_DIR / f"main_effects_{response}.png",
            dpi=150
        )

        plt.close(fig)


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    data = load_results()

    effects = generate_factor_effects(data)

    anova_results = perform_anova(data)

    generate_main_effect_plots(effects)

    print("EngineQ statistical analysis completed.")
    print(f"Observations analyzed: {len(data)}")
    print(f"Responses analyzed: {len(RESPONSES)}")
    print(f"Factor summaries: {OUTPUT_DIR / 'factor_effects.csv'}")
    print(f"ANOVA results: {OUTPUT_DIR / 'anova_results.csv'}")
    print(f"Main-effect plots saved in: {OUTPUT_DIR}")

    print("\nANOVA status:")
    print(
        anova_results[
            ["response", "status"]
        ].drop_duplicates().to_string(index=False)
    )


if __name__ == "__main__":
    main()
