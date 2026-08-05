"""
=========================================================
NeuroTwin
Module 09 : Drug Perturbation Simulation
=========================================================
"""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp

PROJECT = Path.cwd()

OUT = PROJECT / "results" / "drug"

OUT.mkdir(parents=True, exist_ok=True)

# ----------------------------------------------------
# Drug parameters
# ----------------------------------------------------

drug_strength = 0.60      # NF-kB inhibition
glymphatic_boost = 0.30   # clearance improvement

# ----------------------------------------------------
# ODE
# ----------------------------------------------------

def model(t, y):

    A, M, I, N, G, S = y

    dA = 0.50 - 0.10*A*G

    dM = 0.40*A - 0.20*M

    dI = 0.50*M - 0.20*I

    dN = 0.40*I - 0.20*N

    # Drug inhibits NF-kB
    dN -= drug_strength*N

    # Drug improves glymphatic function
    dG = -0.02*A + glymphatic_boost

    dS = -0.30*N

    return [dA,dM,dI,dN,dG,dS]

# ----------------------------------------------------
# Initial state
# ----------------------------------------------------

y0 = [1,0.5,0.2,0.2,1,1]

time = np.linspace(0,100,300)

sol = solve_ivp(
    model,
    (0,100),
    y0,
    t_eval=time
)

# ----------------------------------------------------
# Save
# ----------------------------------------------------

df = pd.DataFrame({

    "Time":sol.t,

    "Amyloid":sol.y[0],

    "Microglia":sol.y[1],

    "IL6":sol.y[2],

    "NFKB":sol.y[3],

    "Glymphatic":sol.y[4],

    "Neuron":sol.y[5]

})

df.to_csv(
    OUT/"drug_simulation.csv",
    index=False
)

print("\nDrug simulation completed")
print(df.head())
