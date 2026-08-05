"""
=========================================================
Project : NeuroTwin
Module  : 05 Protein-Protein Interaction Network
Purpose : Build PPI Network using STRING API
Author  : ABI SHEK
=========================================================
"""

from pathlib import Path
import pandas as pd
import networkx as nx
import requests

# -------------------------------------------------------
# Paths
# -------------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]

INPUT = PROJECT / "results" / "enrichment" / "significant_genes.csv"

OUTDIR = PROJECT / "results" / "ppi"

OUTDIR.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------
# Read genes
# -------------------------------------------------------

deg = pd.read_csv(INPUT)

genes = deg["Gene"].dropna().astype(str).tolist()

print(f"Genes : {len(genes)}")

# -------------------------------------------------------
# STRING API
# -------------------------------------------------------

url = "https://string-db.org/api/tsv/network"

params = {
    "identifiers": "\r".join(genes),
    "species": 9606,
    "required_score": 700
}

print("Downloading interactions...")

response = requests.post(url, data=params)

response.raise_for_status()

# -------------------------------------------------------
# Save raw interactions
# -------------------------------------------------------

network_file = OUTDIR / "network_edges.tsv"

with open(network_file, "w") as f:
    f.write(response.text)

edges = pd.read_csv(network_file, sep="\t")

print(f"Interactions : {len(edges)}")

# -------------------------------------------------------
# Build graph
# -------------------------------------------------------

G = nx.Graph()

for _, row in edges.iterrows():

    G.add_edge(
        row["preferredName_A"],
        row["preferredName_B"],
        weight=row["score"]
    )

print(f"Nodes : {G.number_of_nodes()}")
print(f"Edges : {G.number_of_edges()}")

# -------------------------------------------------------
# Centrality
# -------------------------------------------------------

degree = nx.degree_centrality(G)
betweenness = nx.betweenness_centrality(G)
closeness = nx.closeness_centrality(G)

hub = pd.DataFrame({

    "Gene": list(G.nodes()),

    "Degree": [degree[g] for g in G.nodes()],

    "Betweenness": [betweenness[g] for g in G.nodes()],

    "Closeness": [closeness[g] for g in G.nodes()]
})

hub = hub.sort_values(
    "Degree",
    ascending=False
)

hub.to_csv(
    OUTDIR / "hub_genes.csv",
    index=False
)

# -------------------------------------------------------
# Export GraphML
# -------------------------------------------------------

nx.write_graphml(
    G,
    OUTDIR / "ppi_network.graphml"
)

print("\nFinished.")
print("Hub genes saved.")
