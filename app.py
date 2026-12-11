
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="EngineQ | Engineering Intelligence",
    page_icon="⚙️",
    layout="wide",
)

ROOT = Path(__file__).resolve().parent

FILES = {
    "experiment_matrix": ROOT / "data/experiment_matrix.csv",
    "simulation_results": ROOT / "data/simulation_results.csv",
    "factor_effects": ROOT / "reports/analysis/factor_effects.csv",
    "anova": ROOT / "reports/analysis/anova_results.csv",
    "model_comparison": ROOT / "reports/predictive_model/model_comparison.csv",
    "best_models": ROOT / "reports/predictive_model/best_models.csv",
    "optimization": ROOT / "reports/optimization/optimization_results.csv",
    "pareto": ROOT / "reports/optimization/pareto_frontier.csv",
    "qaoa_comparison": ROOT / "reports/qaoa/classical_qaoa_comparison.csv",
    "qaoa_samples": ROOT / "reports/qaoa/qaoa_sampled_solutions.csv",
    "qaoa_candidates": ROOT / "reports/qaoa/candidate_objectives.csv",
}


@st.cache_data
def load_csv(path):
    if path.exists():
        return pd.read_csv(path)
    return None


def get_data(name):
    return load_csv(FILES[name])


def show_missing_file(name):
    st.warning(
        f"Data file not found: {FILES[name].relative_to(ROOT)}"
    )


def show_table(data, message="No data available."):
    if data is None:
        st.info(message)
    elif data.empty:
        st.info(message)
    else:
        st.dataframe(data, use_container_width=True)


# --------------------------------------------------
# 2. SIDEBAR
# --------------------------------------------------

st.sidebar.title("⚙️ EngineQ")

st.sidebar.caption(
    "Design. Experiment. Predict. Optimize."
)

page = st.sidebar.radio(
    "Navigate",
    [
        "Overview",
        "Experiment Design",
        "Simulation Results",
        "Statistical Analysis",
        "Predictive Modelling",
        "Classical Optimization",
        "Quantum Optimization",
    ],
)

st.sidebar.divider()

st.sidebar.caption(
    "Initial demonstration: Simulated Smart Irrigation"
)

st.sidebar.caption(
    "All current experiment results are synthetic."
)


# --------------------------------------------------
# 3. HEADER
# --------------------------------------------------

st.title("EngineQ")
st.subheader("Engineering Intelligence Platform")

st.markdown(
    "An experimental and optimization platform for "
    "designing, evaluating and improving engineering systems."
)

st.divider()


# --------------------------------------------------
# 4. OVERVIEW
# --------------------------------------------------

if page == "Overview":

    st.header("Project Overview")

    matrix = get_data("experiment_matrix")
    simulation = get_data("simulation_results")
    pareto = get_data("pareto")
    qaoa = get_data("qaoa_comparison")

    total_configs = (
        len(matrix) if matrix is not None else 0
    )

    total_observations = (
        len(simulation) if simulation is not None else 0
    )

    pareto_count = (
        int(pareto["pareto_optimal"].sum())
        if pareto is not None
        and "pareto_optimal" in pareto.columns
        else 0
    )

    classical_cost = None
    qaoa_cost = None

    if qaoa is not None and not qaoa.empty:
        classical_cost = qaoa.iloc[0].get(
            "classical_best_cost"
        )
        qaoa_cost = qaoa.iloc[0].get(
            "qaoa_best_feasible_cost"
        )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Configurations", total_configs)
    col2.metric("Simulation observations", total_observations)
    col3.metric("Pareto configurations", pareto_count)

    if pd.notna(classical_cost):
        col4.metric(
            "Classical best cost",
            f"{float(classical_cost):.4f}",
        )
    else:
        col4.metric("Classical best cost", "N/A")

    st.divider()

    st.subheader("EngineQ Workflow")

    workflow = [
        ("1. Design", "Generate an experimental design."),
        ("2. Simulate", "Evaluate system configurations."),
        ("3. Analyze", "Study factor effects and interactions."),
        ("4. Predict", "Train and evaluate predictive models."),
        ("5. Optimize", "Identify promising configurations."),
        ("6. Compare", "Evaluate classical and quantum approaches."),
    ]

    for title, description in workflow:
        st.markdown(f"**{title}** — {description}")

    st.divider()

    st.subheader("Quantum Optimization Snapshot")

    if qaoa is not None and not qaoa.empty:

        row = qaoa.iloc[0]

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Classical best configuration",
            str(int(row["classical_best_run_id"])),
        )

        c2.metric(
            "QAOA best feasible configuration",
            str(int(row["qaoa_best_feasible_run_id"]))
            if pd.notna(row["qaoa_best_feasible_run_id"])
            else "None",
        )

        c3.metric(
            "QAOA cost gap",
            f"{float(row['cost_gap']):.5f}"
            if pd.notna(row.get("cost_gap"))
            else "N/A",
        )

        st.caption(
            "Lower cost is better. The QAOA result is a "
            "simulated quantum-algorithm experiment, not "
            "evidence of quantum advantage."
        )

    else:
        show_missing_file("qaoa_comparison")

    st.info(
        "Research limitation: Current results are based on "
        "a synthetic smart-irrigation simulation. They are "
        "not measured field or hardware performance."
    )


# --------------------------------------------------
# 5. EXPERIMENT DESIGN
# --------------------------------------------------

elif page == "Experiment Design":

    st.header("Experimental Design")

    st.write(
        "The initial experiment uses four controllable factors "
        "with two levels each, producing a 2⁴ full factorial design."
    )

    matrix = get_data("experiment_matrix")

    if matrix is not None:

        st.metric(
            "Total experimental configurations",
            len(matrix),
        )

        st.subheader("Experiment Matrix")

        show_table(matrix)

        st.download_button(
            "Download experiment matrix",
            matrix.to_csv(index=False),
            file_name="experiment_matrix.csv",
            mime="text/csv",
        )

    else:
        show_missing_file("experiment_matrix")

    st.subheader("Experimental Factors")

    factors = pd.DataFrame({
        "Factor": [
            "Sampling interval",
            "Transmission interval",
            "Model complexity",
            "Compression",
        ],
        "Level 1": [
            "1 minute",
            "1 minute",
            "Lightweight",
            "Off",
        ],
        "Level 2": [
            "15 minutes",
            "15 minutes",
            "Heavy",
            "Strong",
        ],
    })

    show_table(factors)

    st.caption(
        "Processing location is fixed at edge and network "
        "condition is fixed at moderate for this initial experiment."
    )


# --------------------------------------------------
# 6. SIMULATION RESULTS
# --------------------------------------------------

elif page == "Simulation Results":

    st.header("Simulation Results")

    simulation = get_data("simulation_results")

    if simulation is None:
        show_missing_file("simulation_results")

    else:

        st.metric(
            "Total simulation observations",
            len(simulation),
        )

        st.subheader("Simulation Dataset")

        show_table(simulation)

        response_columns = [
            "decision_quality",
            "decision_latency_ms",
            "energy_proxy_units",
            "bandwidth_kb_per_day",
            "reliability",
        ]

        available_responses = [
            column for column in response_columns
            if column in simulation.columns
        ]

        selected_response = st.selectbox(
            "Select response variable",
            available_responses,
        )

        grouped = (
            simulation.groupby("design_run_id")[
                selected_response
            ]
            .mean()
            .reset_index()
        )

        fig = px.bar(
            grouped,
            x="design_run_id",
            y=selected_response,
            title=f"Average {selected_response} by configuration",
            labels={
                "design_run_id": "Configuration ID",
                selected_response: selected_response,
            },
        )

        st.plotly_chart(fig, use_container_width=True)

        st.download_button(
            "Download simulation results",
            simulation.to_csv(index=False),
            file_name="simulation_results.csv",
            mime="text/csv",
        )

        st.caption(
            "Each configuration has five simulated replicates. "
            "Energy and bandwidth are deterministic under the "
            "current simulator assumptions."
        )


# --------------------------------------------------
# 7. STATISTICAL ANALYSIS
# --------------------------------------------------

elif page == "Statistical Analysis":

    st.header("Statistical Analysis")

    st.subheader("Factor Effects")

    effects = get_data("factor_effects")

    if effects is not None:
        show_table(effects)
    else:
        show_missing_file("factor_effects")

    st.divider()

    st.subheader("ANOVA Results")

    anova = get_data("anova")

    if anova is not None:
        show_table(anova)
    else:
        show_missing_file("anova")

    st.info(
        "ANOVA is not meaningful for responses with effectively "
        "zero residual variation. Do not interpret those results "
        "as statistically significant."
    )


# --------------------------------------------------
# 8. PREDICTIVE MODELLING
# --------------------------------------------------

elif page == "Predictive Modelling":

    st.header("Predictive Modelling")

    comparison = get_data("model_comparison")
    best_models = get_data("best_models")

    if comparison is not None:

        st.subheader("Model Performance Comparison")

        show_table(comparison)

        if {"response", "model", "MAE"}.issubset(
            comparison.columns
        ):

            fig = px.bar(
                comparison,
                x="response",
                y="MAE",
                color="model",
                barmode="group",
                title="Model comparison using MAE",
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
            )

    else:
        show_missing_file("model_comparison")

    st.divider()

    st.subheader("Selected Models")

    if best_models is not None:
        show_table(best_models)
    else:
        show_missing_file("best_models")

    st.warning(
        "These scores come from grouped cross-validation on "
        "synthetic data. They are not independent real-world "
        "validation results. Reliability prediction was weak."
    )


# --------------------------------------------------
# 9. CLASSICAL OPTIMIZATION
# --------------------------------------------------

elif page == "Classical Optimization":

    st.header("Classical Optimization")

    optimization = get_data("optimization")
    pareto = get_data("pareto")

    st.subheader("Optimization Results")

    if optimization is not None:
        show_table(optimization)
    else:
        show_missing_file("optimization")

    st.divider()

    st.subheader("Pareto Frontier")

    if pareto is not None:

        show_table(pareto)

        numeric_columns = [
            column for column in [
                "decision_quality",
                "decision_latency_ms",
                "energy_proxy_units",
                "bandwidth_kb_per_day",
                "reliability",
            ]
            if column in pareto.columns
        ]

        if len(numeric_columns) >= 2:

            c1, c2 = st.columns(2)

            x_axis = c1.selectbox(
                "X-axis",
                numeric_columns,
                index=0,
            )

            y_axis = c2.selectbox(
                "Y-axis",
                numeric_columns,
                index=1,
            )

            fig = px.scatter(
                pareto,
                x=x_axis,
                y=y_axis,
                color="design_run_id",
                hover_data=[
                    "sampling_interval_min",
                    "transmission_interval_min",
                    "model_complexity",
                    "compression",
                ],
                title="Configuration trade-offs",
            )

            st.plotly_chart(
                fig,
                use_container_width=True,
            )

    else:
        show_missing_file("pareto")

    st.caption(
        "A Pareto-optimal configuration is not necessarily "
        "the single best configuration. All five responses "
        "are considered in the current Pareto calculation."
    )


# --------------------------------------------------
# 10. QUANTUM OPTIMIZATION
# --------------------------------------------------

elif page == "Quantum Optimization":

    st.header("Quantum Optimization")

    st.write(
        "QAOA (Quantum Approximate Optimization Algorithm) "
        "is evaluated using Qiskit Aer simulation."
    )

    comparison = get_data("qaoa_comparison")
    samples = get_data("qaoa_samples")
    candidates = get_data("qaoa_candidates")

    st.subheader("Classical vs QAOA")

    if comparison is not None and not comparison.empty:

        show_table(comparison)

        row = comparison.iloc[0]

        c1, c2 = st.columns(2)

        c1.metric(
            "Classical best cost",
            f"{float(row['classical_best_cost']):.5f}",
        )

        if pd.notna(row["qaoa_best_feasible_cost"]):

            c2.metric(
                "QAOA best feasible cost",
                f"{float(row['qaoa_best_feasible_cost']):.5f}",
            )

        else:
            c2.metric("QAOA best feasible cost", "No feasible result")

    else:
        show_missing_file("qaoa_comparison")

    st.divider()

    st.subheader("Candidate Objective Scores")

    if candidates is not None:
        show_table(candidates)

    else:
        show_missing_file("qaoa_candidates")

    st.divider()

    st.subheader("QAOA Sampled Solutions")

    if samples is not None:

        if "feasible_one_hot" in samples.columns:

            feasible_count = int(
                samples["feasible_one_hot"].sum()
            )

            st.metric(
                "Feasible sampled solutions",
                feasible_count,
            )

        show_table(samples)

    else:
        show_missing_file("qaoa_samples")

    st.warning(
        "The QAOA experiment uses a classical simulator. "
        "Its result was slightly worse than the exact "
        "classical optimum in this run. No quantum advantage "
        "is demonstrated."
    )


# --------------------------------------------------
# 11. FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "EngineQ | Experimental and Optimization Platform | "
    "Student MVP | Synthetic demonstration"
)
