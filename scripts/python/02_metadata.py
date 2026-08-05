"""
Project : NeuroTwin
Module  : 02 - Create Sample Metadata
Purpose : Generate metadata from RNA-seq count matrix
Author  : ABI SHEK
"""

from pathlib import Path
import pandas as pd

# --------------------------------------------------
# Paths
# --------------------------------------------------
PROJECT = Path(__file__).resolve().parents[2]

COUNT_FILE = PROJECT / "data" / "raw" / "GSE159699_summary_count.star.txt.gz"
OUT_FILE = PROJECT / "data" / "metadata" / "sample_metadata.csv"


def get_condition(sample):
    """Extract biological condition from sample name."""

    if sample.endswith("-AD"):
        return "AD"

    if sample.endswith("-Old"):
        return "Old"

    if sample.endswith("-Young"):
        return "Young"

    return "Unknown"


def main():

    # Read only the header
    columns = pd.read_csv(COUNT_FILE, sep="\t", nrows=0).columns.tolist()

    # First column is gene name
    samples = columns[1:]

    metadata = pd.DataFrame({
        "Sample": samples,
        "Condition": [get_condition(s) for s in samples]
    })

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    metadata.to_csv(OUT_FILE, index=False)

    print(metadata)
    print(f"\nSaved: {OUT_FILE}")


if __name__ == "__main__":
    main()
