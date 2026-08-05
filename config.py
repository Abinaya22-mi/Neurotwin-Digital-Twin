"""
===========================================
NeuroTwin Configuration
===========================================
"""

from pathlib import Path

# Project Root
PROJECT = Path(__file__).resolve().parent

# Directories
DATA = PROJECT / "data"
RESULTS = PROJECT / "results"
SCRIPTS = PROJECT / "scripts"

# Create results folder
RESULTS.mkdir(exist_ok=True)
