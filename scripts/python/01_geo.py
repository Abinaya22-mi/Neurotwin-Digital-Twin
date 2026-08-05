"""
Project : NeuroTwin
Module  : Download GEO Supplementary Files
Purpose : Download Alzheimer's count matrix
"""

from pathlib import Path
import requests

# -----------------------------
# Configuration
# -----------------------------
BASE_URL = (
    "https://ftp.ncbi.nlm.nih.gov/geo/series/"
    "GSE159nnn/GSE159699/suppl/"
)

FILES = [
    "GSE159699_summary_count.star.txt.gz",
]

PROJECT = Path(__file__).resolve().parents[2]
RAW_DIR = PROJECT / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)


def download_file(filename):
    """Download one file from GEO."""
    url = BASE_URL + filename
    outfile = RAW_DIR / filename

    if outfile.exists():
        print(f"✓ {filename} already exists")
        return

    print(f"Downloading {filename}...")

    response = requests.get(url, stream=True)
    response.raise_for_status()

    with open(outfile, "wb") as f:
        for chunk in response.iter_content(8192):
            if chunk:
                f.write(chunk)

    print(f"Saved -> {outfile}")


def main():
    for file in FILES:
        download_file(file)

    print("\nDownload complete.")


if __name__ == "__main__":
    main()
