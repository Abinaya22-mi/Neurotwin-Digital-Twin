"""
=========================================================
Project : NeuroTwin
Module  : 04 Functional Enrichment
Purpose : GO, KEGG and Reactome Enrichment
Author  : ABI
=========================================================
"""

from pathlib import Path
import pandas as pd
import gseapy as gp

# -------------------------------------------------------
# Paths
# -------------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]

DEG_FILE = PROJECT / "results" / "deseq2" / "AD_vs_Old.csv"

OUTDIR = PROJECT / "results" / "enrichment"

OUTDIR.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------
# Read DESeq2 Results
# -------------------------------------------------------

deg = pd.read_csv(DEG_FILE)

# Rename first column to Gene
first_col = deg.columns[0]
deg = deg.rename(columns={first_col: "Gene"})

# Remove missing values
deg = deg.dropna(subset=["padj"])

# Significant DEGs
sig = deg[
    (deg["padj"] < 0.05) &
    (deg["log2FoldChange"].abs() > 1)
].copy()

sig.to_csv(
    OUTDIR / "significant_genes.csv",
    index=False
)

genes = sig["Gene"].astype(str).tolist()

print("=" * 50)
print("NeuroTwin Enrichment")
print("=" * 50)
print(f"Total genes       : {len(deg)}")
print(f"Significant genes : {len(genes)}")
print()

if len(genes) == 0:
    raise ValueError("No significant genes detected.")

print("First 10 genes")
print(genes[:10])
print()

# -------------------------------------------------------
# Available libraries
# -------------------------------------------------------

libraries = {
    "GO_BP": "GO_Biological_Process_2023",
    "KEGG": "KEGG_2021_Human",
    "Reactome": "Reactome_2022"
}

available = gp.get_library_name(organism="human")

# -------------------------------------------------------
# Run enrichment
# -------------------------------------------------------

for name, lib in libraries.items():

    print(f"\nRunning {name}")

    if lib not in available:
        print(f"Library not available : {lib}")
        continue

    try:

        enr = gp.enrichr(
            gene_list=genes,
            gene_sets=lib,
            organism="human",
            outdir=None
        )

        if enr.results.empty:
            print(f"No enrichment found for {name}")
            continue

        outfile = OUTDIR / f"{name}.csv"

        enr.results.to_csv(
            outfile,
            index=False
        )

        print(f"Saved -> {outfile}")

    except Exception as e:

        print(f"{name} failed")
        print(e)

print("\nFinished.")
