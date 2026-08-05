"""
==========================================================
Project : NeuroTwin
Module  : 04 - Functional Enrichment
Purpose : GO & KEGG Enrichment using Enrichr
Author  : ABI SHEK
==========================================================
"""

from pathlib import Path
import pandas as pd
import gseapy as gp

# -------------------------------------------------------
# Paths
# -------------------------------------------------------

PROJECT = Path(__file__).resolve().parents[2]

INPUT = PROJECT / "results" / "deseq2" / "AD_vs_Old.csv"

OUTDIR = PROJECT / "results" / "enrichment"

OUTDIR.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------
# Read DEGs
# -------------------------------------------------------

deg = pd.read_csv(INPUT)

# First column contains gene symbols
gene_col = deg.columns[0]

# Remove missing values
deg = deg.dropna(subset=["padj"])

# Significant genes
sig = deg[
    (deg["padj"] < 0.05) &
    (deg["log2FoldChange"].abs() > 1)
]

genes = sig[gene_col].astype(str).tolist()

print(f"Total genes       : {len(deg)}")
print(f"Significant genes : {len(genes)}")

if len(genes) == 0:
    raise ValueError("No significant genes found.")

# Save significant genes
pd.DataFrame({"Gene": genes}).to_csv(
    OUTDIR / "significant_genes.csv",
    index=False
)

# -------------------------------------------------------
# GO Biological Process
# -------------------------------------------------------

print("\nRunning GO Biological Process...")

go = gp.enrichr(
    gene_list=genes,
    gene_sets="GO_Biological_Process_2023",
    organism="Human",
    outdir=None
)

go.results.to_csv(
    OUTDIR / "GO_BP.csv",
    index=False
)

# -------------------------------------------------------
# KEGG
# -------------------------------------------------------

print("Running KEGG...")

kegg = gp.enrichr(
    gene_list=genes,
    gene_sets="KEGG_2021_Human",
    organism="Human",
    outdir=None
)

kegg.results.to_csv(
    OUTDIR / "KEGG.csv",
    index=False
)

print("\n================================")
print("Enrichment Analysis Finished")
print("================================")
print(f"Results saved to: {OUTDIR}")
