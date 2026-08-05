"""
=========================================================
NeuroTwin
Module 07 : Neuroinflammation Network
=========================================================
"""

from pathlib import Path
import pandas as pd
import networkx as nx

# -------------------------------------------------------
# Paths
# -------------------------------------------------------

PROJECT = Path.cwd()

RESULTS = PROJECT / "results"

GRN = RESULTS / "grn" / "master_regulators.csv"

OUT = RESULTS / "neuro_model"

OUT.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------
# Read master regulators
# -------------------------------------------------------

master = pd.read_csv(GRN)

master_genes = set(master["Gene"])

# -------------------------------------------------------
# Curated disease mechanisms
# -------------------------------------------------------

edges = [

    ("Amyloid_beta","Microglia","activates"),

    ("Amyloid_beta","NLRP3","activates"),

    ("Microglia","IL1B","produces"),

    ("Microglia","TNF","produces"),

    ("Microglia","IL6","produces"),

    ("NLRP3","IL1B","activates"),

    ("IL1B","NFKB1","activates"),

    ("TNF","NFKB1","activates"),

    ("IL6","STAT3","activates"),

    ("NFKB1","Neuroinflammation","induces"),

    ("STAT3","Neuroinflammation","induces"),

    ("Neuroinflammation","Neuron","damages"),

    ("Neuron","Synapse","loses"),

    ("Astrocyte","Complement_C3","produces"),

    ("Complement_C3","Neuron","damages"),

    ("Glymphatic_Clearance","Amyloid_beta","removes"),

    ("BBB","Microglia","recruits"),

    ("Oxidative_Stress","Neuron","damages"),

    ("Mitochondria","Oxidative_Stress","increases")

]

# -------------------------------------------------------
# Add discovered master regulators
# -------------------------------------------------------

for gene in sorted(master_genes):

    edges.append(

        (gene,

         "Neuroinflammation",

         "regulates")

    )

# -------------------------------------------------------
# Build Network
# -------------------------------------------------------

G = nx.DiGraph()

for source,target,relation in edges:

    G.add_edge(

        source,

        target,

        relation=relation

    )

# -------------------------------------------------------
# Save edge list
# -------------------------------------------------------

edge_table = pd.DataFrame(

    edges,

    columns=[

        "Source",

        "Target",

        "Relation"

    ]

)

edge_table.to_csv(

    OUT / "neuro_edges.csv",

    index=False

)

# -------------------------------------------------------
# Node table
# -------------------------------------------------------

nodes = pd.DataFrame({

    "Node": list(G.nodes()),

    "Degree":

    [G.degree(n) for n in G.nodes()]

})

nodes.to_csv(

    OUT / "node_states.csv",

    index=False

)

# -------------------------------------------------------
# Export GraphML
# -------------------------------------------------------

nx.write_graphml(

    G,

    OUT / "neuro_network.graphml"

)

print("\n==========")

print("Nodes :", G.number_of_nodes())

print("Edges :", G.number_of_edges())

print("Master Regulators :", len(master_genes))

print("Output :", OUT)

print("==========")
