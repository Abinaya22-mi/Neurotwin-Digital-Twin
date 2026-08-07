from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp


# ============================================================
# NeuroTwin - Drug Perturbation Simulation
# ============================================================

PROJECT = Path.cwd()

OUT = PROJECT / "results" / "drug"

OUT.mkdir(
    parents=True,
    exist_ok=True,
)


# ============================================================
# Drug-perturbed ODE system
# ============================================================

def drug_model(t, y):

    Amyloid, Microglia, IL6, NFKB, Glymphatic, Neuron = y

    # --------------------------------------------------------
    # Amyloid accumulation
    # --------------------------------------------------------

    dAmyloid = (
        0.08 * (1.0 - Amyloid)
        - 0.025 * Amyloid * Glymphatic
    )

    # --------------------------------------------------------
    # Microglial activation
    # --------------------------------------------------------

    dMicroglia = (
        0.10 * Amyloid * (1.0 - Microglia)
        - 0.06 * Microglia
    )

    # --------------------------------------------------------
    # IL-6 signalling
    # --------------------------------------------------------

    dIL6 = (
        0.10 * Microglia * (1.0 - IL6)
        - 0.08 * IL6
    )

    # --------------------------------------------------------
    # NF-kB signalling
    #
    # Drug perturbation:
    # 60% inhibition of NF-kB activation
    # --------------------------------------------------------

    drug_strength = 0.60

    dNFKB = (
        0.10 * IL6 * (1.0 - NFKB)
        - 0.08 * NFKB
        - drug_strength * NFKB
    )

    # --------------------------------------------------------
    # Glymphatic clearance
    #
    # Reduced amyloid burden improves clearance.
    # --------------------------------------------------------

    dGlymphatic = (
        -0.03 * Amyloid * Glymphatic
        + 0.015 * (1.0 - Glymphatic)
        + 0.02 * drug_strength * (1.0 - Glymphatic)
    )

    # --------------------------------------------------------
    # Neuronal state
    # --------------------------------------------------------

    inflammatory_burden = (
        0.45 * Amyloid
        + 0.30 * Microglia
        + 0.25 * NFKB
    )

    dNeuron = (
        0.015 * (1.0 - Neuron)
        - 0.06 * inflammatory_burden * Neuron
    )

    return [
        dAmyloid,
        dMicroglia,
        dIL6,
        dNFKB,
        dGlymphatic,
        dNeuron,
    ]


# ============================================================
# Initial state
# ============================================================

y0 = [
    0.20,  # Amyloid
    0.20,  # Microglia
    0.10,  # IL6
    0.10,  # NFKB
    0.90,  # Glymphatic
    1.00,  # Neuron
]


# ============================================================
# Simulation
# ============================================================

time = np.linspace(
    0,
    100,
    300,
)

sol = solve_ivp(
    drug_model,
    (0, 100),
    y0,
    t_eval=time,
    method="RK45",
    rtol=1e-7,
    atol=1e-9,
)


if not sol.success:

    raise RuntimeError(
        f"Drug simulation failed: {sol.message}"
    )


# ============================================================
# Save results
# ============================================================

results = pd.DataFrame(
    {
        "Time": sol.t,
        "Amyloid": sol.y[0],
        "Microglia": sol.y[1],
        "IL6": sol.y[2],
        "NFKB": sol.y[3],
        "Glymphatic": sol.y[4],
        "Neuron": sol.y[5],
    }
)


results.to_csv(
    OUT / "drug_simulation.csv",
    index=False,
)


# ============================================================
# Quality checks
# ============================================================

state_columns = [
    "Amyloid",
    "Microglia",
    "IL6",
    "NFKB",
    "Glymphatic",
    "Neuron",
]

print("\n==============================================")
print(" NeuroTwin Drug Perturbation Simulation")
print("==============================================")

print(
    f"Simulation time: "
    f"{results['Time'].min():.2f} - "
    f"{results['Time'].max():.2f}"
)

print("\nFinal perturbed state:")

print(
    results[state_columns]
    .iloc[-1]
    .round(4)
)

print("\nState ranges:")

for column in state_columns:

    print(
        f"{column:12s}: "
        f"{results[column].min():.4f} "
        f"to "
        f"{results[column].max():.4f}"
    )

print("\nDrug simulation completed.")

print(
    f"Saved: {OUT / 'drug_simulation.csv'}"
)
