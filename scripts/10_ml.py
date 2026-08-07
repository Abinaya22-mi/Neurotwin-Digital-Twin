from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import KFold, cross_val_score, train_test_split


# ============================================================
# NeuroTwin - Machine Learning Disease-State Modelling
# ============================================================

PROJECT = Path.cwd()

SIM = PROJECT / "results" / "simulation" / "ode_simulation.csv"
OUT = PROJECT / "results" / "machine_learning"

OUT.mkdir(parents=True, exist_ok=True)


# ============================================================
# 1. Load ODE simulation
# ============================================================

if not SIM.exists():
    raise FileNotFoundError(
        f"ODE simulation file not found:\n{SIM}\n"
        "Run the ODE model before running machine learning."
    )

df = pd.read_csv(SIM)

print("\n==============================================")
print(" NeuroTwin Machine Learning")
print("==============================================")
print(f"Input: {SIM}")
print(f"Rows: {len(df)}")


# ============================================================
# 2. Define features
# ============================================================

required_columns = [
    "Amyloid",
    "Microglia",
    "IL6",
    "NFKB",
    "Glymphatic",
    "Neuron",
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    raise ValueError(
        f"Missing required columns in ODE simulation: {missing}"
    )


X = df[
    [
        "Amyloid",
        "Microglia",
        "IL6",
        "NFKB",
        "Glymphatic",
    ]
].copy()

# Disease severity proxy
#
# Higher Neuron state = healthier neuronal state.
# Therefore:
#
# Disease severity = 1 - Neuron
#
y = 1.0 - df["Neuron"]


# ============================================================
# 3. Remove invalid observations
# ============================================================

valid = X.notna().all(axis=1) & y.notna()

X = X.loc[valid].reset_index(drop=True)
y = y.loc[valid].reset_index(drop=True)

print(f"Valid observations: {len(X)}")


# ============================================================
# 4. Train / test split
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
)


print("\n----------------------------------------------")
print("Train/Test Split")
print("----------------------------------------------")
print(f"Training samples: {len(X_train)}")
print(f"Testing samples : {len(X_test)}")


# ============================================================
# 5. Random Forest Regression
# ============================================================

model = RandomForestRegressor(
    n_estimators=300,
    random_state=42,
    n_jobs=-1,
)

model.fit(X_train, y_train)


# ============================================================
# 6. Test-set prediction
# ============================================================

pred_test = model.predict(X_test)


# ============================================================
# 7. Evaluation metrics
# ============================================================

mae = mean_absolute_error(y_test, pred_test)

rmse = np.sqrt(
    mean_squared_error(y_test, pred_test)
)

r2 = r2_score(
    y_test,
    pred_test
)


# ============================================================
# 8. Cross-validation
# ============================================================

n_splits = min(5, len(X_train))

if n_splits >= 2:

    kfold = KFold(
        n_splits=n_splits,
        shuffle=True,
        random_state=42,
    )

    cv_r2 = cross_val_score(
        model,
        X_train,
        y_train,
        cv=kfold,
        scoring="r2",
        n_jobs=-1,
    )

    cv_mae = -cross_val_score(
        model,
        X_train,
        y_train,
        cv=kfold,
        scoring="neg_mean_absolute_error",
        n_jobs=-1,
    )

    cv_r2_mean = cv_r2.mean()
    cv_r2_std = cv_r2.std()

    cv_mae_mean = cv_mae.mean()
    cv_mae_std = cv_mae.std()

else:

    cv_r2_mean = np.nan
    cv_r2_std = np.nan
    cv_mae_mean = np.nan
    cv_mae_std = np.nan


# ============================================================
# 9. Save evaluation metrics
# ============================================================

metrics = pd.DataFrame(
    {
        "Metric": [
            "Test_R2",
            "Test_MAE",
            "Test_RMSE",
            "CV_R2_Mean",
            "CV_R2_SD",
            "CV_MAE_Mean",
            "CV_MAE_SD",
        ],
        "Value": [
            r2,
            mae,
            rmse,
            cv_r2_mean,
            cv_r2_std,
            cv_mae_mean,
            cv_mae_std,
        ],
    }
)

metrics.to_csv(
    OUT / "model_metrics.csv",
    index=False,
)


# ============================================================
# 10. Save test predictions
# ============================================================

prediction_results = X_test.copy()

prediction_results["Actual"] = y_test.values
prediction_results["Predicted"] = pred_test
prediction_results["Residual"] = (
    prediction_results["Actual"]
    - prediction_results["Predicted"]
)

prediction_results.to_csv(
    OUT / "disease_prediction.csv",
    index=False,
)


# ============================================================
# 11. Feature importance
# ============================================================

importance = pd.DataFrame(
    {
        "Feature": X.columns,
        "Importance": model.feature_importances_,
    }
)

importance = importance.sort_values(
    "Importance",
    ascending=False,
).reset_index(drop=True)

importance.to_csv(
    OUT / "feature_importance.csv",
    index=False,
)


# ============================================================
# 12. Save model
# ============================================================

joblib.dump(
    model,
    OUT / "disease_model.pkl",
)


# ============================================================
# 13. Print results
# ============================================================

print("\n==============================================")
print(" Machine Learning Results")
print("==============================================")

print(f"Test R²   : {r2:.4f}")
print(f"Test MAE  : {mae:.4f}")
print(f"Test RMSE : {rmse:.4f}")

if not np.isnan(cv_r2_mean):

    print("\nCross-validation:")
    print(f"CV R²     : {cv_r2_mean:.4f} ± {cv_r2_std:.4f}")
    print(f"CV MAE    : {cv_mae_mean:.4f} ± {cv_mae_std:.4f}")

print("\nFeature Importance:")
print(importance.to_string(index=False))

print("\nOutputs:")
print(f"  {OUT / 'disease_prediction.csv'}")
print(f"  {OUT / 'feature_importance.csv'}")
print(f"  {OUT / 'model_metrics.csv'}")
print(f"  {OUT / 'disease_model.pkl'}")

print("\nMachine Learning Complete.")
