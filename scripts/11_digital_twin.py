from pathlib import Path

import json
import pandas as pd


# ============================================================
# NeuroTwin - Integrated Digital-Twin Summary
# ============================================================

PROJECT = Path.cwd()

RESULTS = PROJECT / "results"

ML = (
    RESULTS
    / "machine_learning"
    / "disease_prediction.csv"
)

IMPORTANCE = (
    RESULTS
    / "machine_learning"
    / "feature_importance.csv"
)

METRICS = (
    RESULTS
    / "machine_learning"
    / "model_metrics.csv"
)

ODE = (
    RESULTS
    / "simulation"
    / "ode_simulation.csv"
)

PERTURBATION = (
    RESULTS
    / "drug"
    / "drug_simulation.csv"
)

GRN = (
    RESULTS
    / "grn"
    / "master_regulators.csv"
)

OUT = RESULTS / "digital_twin"

OUT.mkdir(
    parents=True,
    exist_ok=True,
)


# ============================================================
# 1. Validate required files
# ============================================================

required = [
    ODE,
    PERTURBATION,
    IMPORTANCE,
    GRN,
]

for file in required:

    if not file.exists():

        raise FileNotFoundError(
            f"Required file not found:\n{file}"
        )


# ============================================================
# 2. Read data
# ============================================================

ode = pd.read_csv(ODE)

perturbation = pd.read_csv(PERTURBATION)

importance = pd.read_csv(IMPORTANCE)

grn = pd.read_csv(GRN)


# ============================================================
# 3. Final baseline and perturbed states
# ============================================================

baseline = ode.iloc[-1]

perturbed = perturbation.iloc[-1]


baseline_neuron = float(
    baseline["Neuron"]
)

perturbed_neuron = float(
    perturbed["Neuron"]
)


# ============================================================
# 4. Simulated change
# ============================================================

simulated_change = (
    perturbed_neuron
    - baseline_neuron
)


# ============================================================
# 5. Machine-learning metrics
# ============================================================

ml_metrics = {}

if METRICS.exists():

    metrics_df = pd.read_csv(METRICS)

    for _, row in metrics_df.iterrows():

        metric = row["Metric"]

        value = row["Value"]

        ml_metrics[metric] = (
            round(float(value), 6)
            if pd.notna(value)
            else None
        )


# ============================================================
# 6. Top master regulators
# ============================================================

top_regulators = []

if "Gene" in grn.columns:

    top_regulators = (
        grn["Gene"]
        .dropna()
        .head(10)
        .tolist()
    )


# ============================================================
# 7. Top ML features
# ============================================================

top_features = (
    importance["Feature"]
    .dropna()
    .head(5)
    .tolist()
)


# ============================================================
# 8. Integrated summary
# ============================================================

summary = {

    "Project": "NeuroTwin",

    "Disease":
        "Alzheimer's Disease",

    "Simulation_Time":
        float(ode["Time"].max()),

    "Baseline_Neuron":
        round(baseline_neuron, 6),

    "Perturbed_Neuron":
        round(perturbed_neuron, 6),

    "Simulated_Neuron_Change":
        round(simulated_change, 6),

    "Top_Master_Regulators":
        top_regulators,

    "Top_ML_Features":
        top_features,

    "Machine_Learning_Metrics":
        ml_metrics,

    "Interpretation":
        "Computational disease-state "
        "simulation and hypothetical "
        "perturbation analysis."
}


# ============================================================
# 9. Save JSON
# ============================================================

with open(
    OUT / "digital_twin.json",
    "w",
) as f:

    json.dump(
        summary,
        f,
        indent=4,
    )


# ============================================================
# 10. Save CSV summary
# ============================================================

flat_summary = {

    "Project":
        summary["Project"],

    "Disease":
        summary["Disease"],

    "Simulation_Time":
        summary["Simulation_Time"],

    "Baseline_Neuron":
        summary["Baseline_Neuron"],

    "Perturbed_Neuron":
        summary["Perturbed_Neuron"],

    "Simulated_Neuron_Change":
        summary["Simulated_Neuron_Change"],

    "Top_Master_Regulators":
        ";".join(
            summary["Top_Master_Regulators"]
        ),

    "Top_ML_Features":
        ";".join(
            summary["Top_ML_Features"]
        ),
}


for metric, value in ml_metrics.items():

    flat_summary[
        metric
    ] = value


pd.DataFrame(
    [flat_summary]
).to_csv(
    OUT / "digital_twin_summary.csv",
    index=False,
)


# ============================================================
# 11. Print summary
# ============================================================

print("\n==============================================")
print(" NEUROTWIN INTEGRATED SUMMARY")
print("==============================================")

for key, value in summary.items():

    print(
        f"{key}: {value}"
    )

print("\nOutputs:")

print(
    OUT / "digital_twin.json"
)

print(
    OUT / "digital_twin_summary.csv"
)

print("\nDigital-twin integration complete.")
