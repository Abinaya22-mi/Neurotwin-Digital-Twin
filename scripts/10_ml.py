"""
=========================================================
NeuroTwin
Module 10 : Disease State Prediction
=========================================================
"""

from pathlib import Path
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

PROJECT = Path.cwd()

SIM = PROJECT / "results" / "simulation" / "ode_simulation.csv"

OUT = PROJECT / "results" / "machine_learning"

OUT.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# Load simulation
# --------------------------------------------------

df = pd.read_csv(SIM)

# --------------------------------------------------
# Features
# --------------------------------------------------

X = df[[
    "Amyloid",
    "Microglia",
    "IL6",
    "NFKB",
    "Glymphatic"
]]

# Disease severity (proxy)
y = 1 - df["Neuron"]

# --------------------------------------------------
# Train model
# --------------------------------------------------

model = RandomForestRegressor(

    n_estimators=200,

    random_state=42

)

model.fit(X, y)

# --------------------------------------------------
# Prediction
# --------------------------------------------------

pred = model.predict(X)

results = X.copy()

results["Actual"] = y

results["Predicted"] = pred

results.to_csv(

    OUT / "disease_prediction.csv",

    index=False

)

# --------------------------------------------------
# Feature importance
# --------------------------------------------------

importance = pd.DataFrame({

    "Feature": X.columns,

    "Importance": model.feature_importances_

})

importance.sort_values(

    "Importance",

    ascending=False,

    inplace=True

)

importance.to_csv(

    OUT / "feature_importance.csv",

    index=False

)

# --------------------------------------------------
# Save model
# --------------------------------------------------

joblib.dump(

    model,

    OUT / "disease_model.pkl"

)

print("\nMachine Learning Complete")
print(importance)
