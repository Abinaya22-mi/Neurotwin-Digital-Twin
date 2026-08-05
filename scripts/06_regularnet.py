"""
=========================================================
NeuroTwin
Module 06 : Gene Regulatory Network (TRRUST)
=========================================================
"""

from pathlib import Path
import pandas as pd
import networkx as nx

# --------------------------------------------------
# Paths
# --------------------------------------------------

PROJECT = Path.cwd()

RESULTS = PROJECT / "results"
REFERENCE = PROJECT / "data" / "reference"

HUB = RESULTS / "ppi" / "hub_genes.csv"
TRRUST = REFERENCE / "trrust_human.tsv"

OUT = RESULTS / "grn"
OUT.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# Read data
# --------------------------------------------------

hub = pd.read_csv(HUB)

hub_genes = set(hub["Gene"].astype(str))

trrust = pd.read_csv(
    TRRUST,
    sep="\t",
    header=None,
    names=[
        "TF",
        "Target",
        "Regulation",
        "PMID"
    ]
)

print("Hub genes :", len(hub_genes))
print("TRRUST interactions :", len(trrust))

# --------------------------------------------------
# Keep interactions involving hub genes
# --------------------------------------------------

grn = trrust[
    trrust["TF"].isin(hub_genes) |
    trrust["Target"].isin(hub_genes)
].copy()

print("Filtered interactions :", len(grn))

# --------------------------------------------------
# Build network
# --------------------------------------------------

G = nx.from_pandas_edgelist(
    grn,
    source="TF",
    target="Target",
    create_using=nx.DiGraph()
)

# --------------------------------------------------
# Network statistics
# --------------------------------------------------

degree = nx.degree_centrality(G)
bet = nx.betweenness_centrality(G)

summary = pd.DataFrame({

    "Gene": list(G.nodes()),

    "Degree": [degree[g] for g in G.nodes()],

    "Betweenness": [bet[g] for g in G.nodes()]
})

summary = summary.sort_values(
    "Degree",
    ascending=False
)

# --------------------------------------------------
# Save
# --------------------------------------------------

grn.to_csv(
    OUT / "grn_edges.csv",
    index=False
)

summary.to_csv(
    OUT / "master_regulators.csv",
    index=False
)

nx.write_graphml(
    G,
    OUT / "grn.graphml"
)

print("\nFinished")
print("Nodes :", G.number_of_nodes())
print("Edges :", G.number_of_edges())
