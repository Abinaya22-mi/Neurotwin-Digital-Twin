"""
=========================================================
NeuroTwin
Module 11 : Digital Twin Integration
=========================================================
"""

from pathlib import Path
import pandas as pd
import json

# --------------------------------------------------------
# Paths
# --------------------------------------------------------

PROJECT = Path.cwd()

RESULTS = PROJECT / "results"

ML = RESULTS / "machine_learning" / "disease_prediction.csv"
IMPORTANCE = RESULTS / "machine_learning" / "feature_importance.csv"
ODE = RESULTS / "simulation" / "ode_simulation.csv"
DRUG = RESULTS / "drug" / "drug_simulation.csv"
GRN = RESULTS / "grn" / "master_regulators.csv"

OUT = RESULTS / "digital_twin"

OUT.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------------
# Read data
# --------------------------------------------------------

ml = pd.read_csv(ML)
importance = pd.read_csv(IMPORTANCE)
ode = pd.read_csv(ODE)
drug = pd.read_csv(DRUG)
grn = pd.read_csv(GRN)

# --------------------------------------------------------
# Final disease state
# --------------------------------------------------------

baseline = ode.iloc[-1]
treated = drug.iloc[-1]

# --------------------------------------------------------
# Improvement
# --------------------------------------------------------

baseline_score = float(baseline["Neuron"])
treated_score = float(treated["Neuron"])

improvement = treated_score - baseline_score

# --------------------------------------------------------
# Summary
# --------------------------------------------------------

summary = {

    "Disease" : "Alzheimer's Disease",

    "Simulation_Time" : int(ode["Time"].max()),

    "Baseline_Neuron" : round(baseline_score,4),

    "Drug_Neuron" : round(treated_score,4),

    "Improvement" : round(improvement,4),

    "Top_Master_Regulators" :
    grn["Gene"].head(10).tolist(),

    "Top_Features" :
    importance["Feature"].head(5).tolist()

}

# --------------------------------------------------------
# Save JSON
# --------------------------------------------------------

with open(

    OUT / "digital_twin.json",

    "w"

) as f:

    json.dump(

        summary,

        f,

        indent=4

)

# --------------------------------------------------------
# Save CSV
# --------------------------------------------------------

pd.DataFrame(

    [summary]

).to_csv(

    OUT / "digital_twin_summary.csv",

    index=False

)

print("\n========== DIGITAL TWIN ==========")

for k,v in summary.items():

    print(k,":",v)

print("==================================")
