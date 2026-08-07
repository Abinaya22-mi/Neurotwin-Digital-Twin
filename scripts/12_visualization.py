from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# ============================================================
# NeuroTwin - Visualization
# ============================================================

PROJECT = Path.cwd()

RESULTS = PROJECT / "results"
FIG = RESULTS / "figures"

FIG.mkdir(parents=True, exist_ok=True)


# ============================================================
# 1. ODE Simulation
# ============================================================

ode_file = RESULTS / "simulation" / "ode_simulation.csv"

if ode_file.exists():

    ode = pd.read_csv(ode_file)

    plt.figure(figsize=(8, 5))

    for col in ode.columns:

        if col != "Time":

            plt.plot(
                ode["Time"],
                ode[col],
                label=col,
            )

    plt.xlabel("Time")
    plt.ylabel("State")
    plt.title("NeuroTwin Disease-State Simulation")
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        FIG / "Figure5_ODE.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    print("Created Figure5_ODE.png")


# ============================================================
# 2. Perturbation Simulation
# ============================================================

drug_file = RESULTS / "drug" / "drug_simulation.csv"

if drug_file.exists():

    perturbation = pd.read_csv(drug_file)

    plt.figure(figsize=(8, 5))

    if "Neuron" in perturbation.columns:

        plt.plot(
            perturbation["Time"],
            perturbation["Neuron"],
            linewidth=2,
            label="Perturbed",
        )

    plt.xlabel("Time")
    plt.ylabel("Neuron State")
    plt.title("Hypothetical Disease-State Perturbation")
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        FIG / "Figure6_DrugSimulation.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    print("Created Figure6_DrugSimulation.png")


# ============================================================
# 3. Feature Importance
# ============================================================

importance_file = (
    RESULTS
    / "machine_learning"
    / "feature_importance.csv"
)

if importance_file.exists():

    importance = pd.read_csv(importance_file)

    plt.figure(figsize=(7, 5))

    plt.barh(
        importance["Feature"],
        importance["Importance"],
    )

    plt.xlabel("Importance")
    plt.ylabel("Feature")
    plt.title("Random Forest Feature Importance")

    plt.gca().invert_yaxis()

    plt.tight_layout()

    plt.savefig(
        FIG / "Figure7_FeatureImportance.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    print("Created Figure7_FeatureImportance.png")


# ============================================================
# 4. Actual vs Predicted
# ============================================================

prediction_file = (
    RESULTS
    / "machine_learning"
    / "disease_prediction.csv"
)

if prediction_file.exists():

    prediction = pd.read_csv(prediction_file)

    if {
        "Actual",
        "Predicted",
    }.issubset(prediction.columns):

        plt.figure(figsize=(6, 6))

        plt.scatter(
            prediction["Actual"],
            prediction["Predicted"],
            alpha=0.8,
        )

        minimum = min(
            prediction["Actual"].min(),
            prediction["Predicted"].min(),
        )

        maximum = max(
            prediction["Actual"].max(),
            prediction["Predicted"].max(),
        )

        plt.plot(
            [minimum, maximum],
            [minimum, maximum],
            linestyle="--",
        )

        plt.xlabel("Actual Disease Severity")
        plt.ylabel("Predicted Disease Severity")
        plt.title("Random Forest: Actual vs Predicted")

        plt.tight_layout()

        plt.savefig(
            FIG / "Figure13_Actual_vs_Predicted.png",
            dpi=300,
            bbox_inches="tight",
        )

        plt.close()

        print(
            "Created Figure13_Actual_vs_Predicted.png"
        )


print("\nVisualization complete.")
