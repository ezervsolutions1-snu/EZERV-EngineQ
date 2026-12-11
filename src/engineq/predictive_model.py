
"""
EngineQ - Predictive Modelling

Compares Linear Regression, Random Forest and Gradient
Boosting using configuration-grouped cross-validation.

The current dataset is synthetic. Results are exploratory
and are not evidence of real-world irrigation performance.
"""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor,
)
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


INPUT_FILE = Path("data/simulation_results.csv")
OUTPUT_DIR = Path("reports/predictive_model")
MODEL_DIR = OUTPUT_DIR / "models"

NUMERIC_FEATURES = [
    "sampling_interval_min",
    "transmission_interval_min",
]

CATEGORICAL_FEATURES = [
    "model_complexity",
    "compression",
]

FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES

RESPONSES = [
    "decision_quality",
    "decision_latency_ms",
    "energy_proxy_units",
    "bandwidth_kb_per_day",
    "reliability",
]

GROUP_COLUMN = "design_run_id"
N_SPLITS = 5


def load_data():
    """Load and validate the simulation dataset."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Simulation dataset not found: {INPUT_FILE}"
        )

    data = pd.read_csv(INPUT_FILE)

    required_columns = FEATURES + RESPONSES + [GROUP_COLUMN]

    missing = [
        column for column in required_columns
        if column not in data.columns
    ]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    if data.empty:
        raise ValueError("Dataset is empty.")

    if data[required_columns].isnull().any().any():
        raise ValueError("Dataset contains missing values.")

    unique_configurations = data[GROUP_COLUMN].nunique()

    if unique_configurations < N_SPLITS:
        raise ValueError(
            f"At least {N_SPLITS} unique configurations "
            "are required for cross-validation."
        )

    return data


def create_preprocessor():
    """Prepare numeric and categorical input features."""

    return ColumnTransformer(
        transformers=[
            (
                "numeric",
                StandardScaler(),
                NUMERIC_FEATURES,
            ),
            (
                "categorical",
                OneHotEncoder(handle_unknown="ignore"),
                CATEGORICAL_FEATURES,
            ),
        ]
    )


def create_models():
    """Define the three candidate regression models."""

    return {
        "Linear Regression": LinearRegression(),

        "Random Forest": RandomForestRegressor(
            n_estimators=300,
            min_samples_leaf=2,
            random_state=42,
        ),

        "Gradient Boosting": GradientBoostingRegressor(
            n_estimators=100,
            learning_rate=0.05,
            max_depth=2,
            random_state=42,
        ),
    }


def create_pipeline(model):
    """Combine preprocessing and regression into one pipeline."""

    return Pipeline([
        ("preprocessor", create_preprocessor()),
        ("regressor", clone(model)),
    ])


def evaluate_models(data):
    """Evaluate each model using grouped cross-validation."""

    X = data[FEATURES]
    groups = data[GROUP_COLUMN]

    cross_validator = GroupKFold(n_splits=N_SPLITS)

    models = create_models()

    metric_records = []
    prediction_records = []
    best_models = {}

    for response in RESPONSES:

        y = data[response]

        for model_name, model in models.items():

            out_of_fold_predictions = np.full(
                len(data),
                np.nan,
                dtype=float,
            )

            # Each configuration stays entirely in one fold.
            for train_indices, test_indices in cross_validator.split(
                X, y, groups
            ):

                pipeline = create_pipeline(model)

                pipeline.fit(
                    X.iloc[train_indices],
                    y.iloc[train_indices],
                )

                predictions = pipeline.predict(
                    X.iloc[test_indices]
                )

                out_of_fold_predictions[test_indices] = predictions

            if np.isnan(out_of_fold_predictions).any():
                raise RuntimeError(
                    f"Some predictions are missing for {response}."
                )

            mae = mean_absolute_error(
                y,
                out_of_fold_predictions,
            )

            rmse = np.sqrt(
                mean_squared_error(
                    y,
                    out_of_fold_predictions,
                )
            )

            r2 = r2_score(
                y,
                out_of_fold_predictions,
            )

            metric_records.append({
                "response": response,
                "model": model_name,
                "MAE": mae,
                "RMSE": rmse,
                "R2": r2,
            })

            for index, prediction in enumerate(
                out_of_fold_predictions
            ):
                prediction_records.append({
                    "design_run_id": data.iloc[index][GROUP_COLUMN],
                    "replicate": data.iloc[index].get(
                        "replicate", np.nan
                    ),
                    "response": response,
                    "model": model_name,
                    "actual": y.iloc[index],
                    "predicted": prediction,
                })

        # Select the model with the lowest grouped-CV MAE.
        response_metrics = [
            record for record in metric_records
            if record["response"] == response
        ]

        best_result = min(
            response_metrics,
            key=lambda record: record["MAE"],
        )

        best_model_name = best_result["model"]

        # Refit the selected model on the complete dataset.
        final_pipeline = create_pipeline(
            models[best_model_name]
        )

        final_pipeline.fit(X, y)

        best_models[response] = {
            "model_name": best_model_name,
            "pipeline": final_pipeline,
        }

    return (
        pd.DataFrame(metric_records),
        pd.DataFrame(prediction_records),
        best_models,
    )


def save_outputs(metrics, predictions, best_models):
    """Save metrics, predictions and fitted model files."""

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    metrics = metrics.sort_values(
        ["response", "MAE"]
    )

    metrics.to_csv(
        OUTPUT_DIR / "model_comparison.csv",
        index=False,
    )

    predictions.to_csv(
        OUTPUT_DIR / "cross_validation_predictions.csv",
        index=False,
    )

    best_records = []

    for response, result in best_models.items():

        model_name = result["model_name"]
        pipeline = result["pipeline"]

        model_filename = f"{response}_best_model.joblib"

        joblib.dump(
            pipeline,
            MODEL_DIR / model_filename,
        )

        best_records.append({
            "response": response,
            "best_model": model_name,
            "model_file": model_filename,
        })

    pd.DataFrame(best_records).to_csv(
        OUTPUT_DIR / "best_models.csv",
        index=False,
    )


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    data = load_data()

    metrics, predictions, best_models = evaluate_models(data)

    save_outputs(metrics, predictions, best_models)

    print("EngineQ predictive modelling completed.")
    print(f"Observations: {len(data)}")
    print(f"Unique configurations: {data[GROUP_COLUMN].nunique()}")
    print(f"Cross-validation folds: {N_SPLITS}")

    print("\nModel comparison:")
    print(
        metrics[
            ["response", "model", "MAE", "RMSE", "R2"]
        ].round(4).to_string(index=False)
    )

    print("\nSelected models:")
    for response, result in best_models.items():
        print(f"{response}: {result['model_name']}")

    print(f"\nReports saved in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
