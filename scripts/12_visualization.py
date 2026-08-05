"""
=========================================================
NeuroTwin
Module 12 : Publication Figures
=========================================================
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PROJECT = Path.cwd()

RESULTS = PROJECT / "results"

FIG = RESULTS / "figures"

FIG.mkdir(parents=True, exist_ok=True)

# ---------------------------------------
# ODE Simulation
# ---------------------------------------

ode = pd.read_csv(
    RESULTS/"simulation"/"ode_simulation.csv"
)

plt.figure(figsize=(8,5))

for col in ode.columns[1:]:

    plt.plot(
        ode["Time"],
        ode[col],
        label=col
    )

plt.xlabel("Time")

plt.ylabel("Activity")

plt.title("NeuroTwin Disease Simulation")

plt.legend()

plt.tight_layout()

plt.savefig(
    FIG/"Figure5_ODE.png",
    dpi=300
)

plt.close()

# ---------------------------------------
# Drug Simulation
# ---------------------------------------

drug = pd.read_csv(
    RESULTS/"drug"/"drug_simulation.csv"
)

plt.figure(figsize=(8,5))

plt.plot(
    drug["Time"],
    drug["Neuron"],
    linewidth=2,
    label="Drug"
)

plt.xlabel("Time")

plt.ylabel("Neuron Survival")

plt.title("Drug Perturbation")

plt.legend()

plt.tight_layout()

plt.savefig(
    FIG/"Figure6_DrugSimulation.png",
    dpi=300
)

plt.close()

# ---------------------------------------
# Feature Importance
# ---------------------------------------

importance = pd.read_csv(
    RESULTS/"machine_learning"/"feature_importance.csv"
)

plt.figure(figsize=(6,4))

plt.bar(
    importance["Feature"],
    importance["Importance"]
)

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig(
    FIG/"Figure7_FeatureImportance.png",
    dpi=300
)

plt.close()

print("\nPublication figures generated.")
