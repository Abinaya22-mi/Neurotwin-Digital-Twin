# NeuroTwin: An AI-Driven Digital Twin Framework for Alzheimer's Disease Using Transcriptomics, Network Biology, and Machine Learning
![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![R](https://img.shields.io/badge/R-4.4-blue?logo=r)
![RNA-seq](https://img.shields.io/badge/RNA--seq-DESeq2-success)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-orange)
![Digital Twin](https://img.shields.io/badge/Digital-Twin-red)
![License](https://img.shields.io/badge/License-MIT-green)

# Table of Contents

- Overview
- Objectives
- Workflow
- Repository Structure
- Dataset
- Methods
- Results
- Figures
- Installation
- Usage
- Future Work
- Author

## Overview

NeuroTwin is an integrated bioinformatics framework for Alzheimer's disease that combines transcriptomics, pathway enrichment, protein interaction networks, gene regulatory network analysis, machine learning, and digital twin simulation for systems-level disease modeling and therapeutic exploration.

---

## Objectives

- Identify differentially expressed genes
- Perform GO, KEGG and Reactome enrichment
- Construct Protein-Protein Interaction networks
- Infer Gene Regulatory Networks
- Predict disease using Machine Learning
- Simulate disease progression using a Digital Twin
- Evaluate drug-response simulations

---

## Workflow

```
GEO Dataset
     │
RNA-seq Processing
     │
DESeq2
     │
GO / KEGG / Reactome
     │
PPI Network
     │
Gene Regulatory Network
     │
Machine Learning
     │
Digital Twin
     │
Drug Simulation
```

---
# Dataset

| Item | Description |
|------|-------------|
| Disease | Alzheimer's Disease |
| Platform | RNA-seq |
| Source | GEO |
| Samples | AD, Old and Young |
| Species | Homo sapiens |

# Methods

- RNA-seq preprocessing
- Differential expression analysis (DESeq2)
- GO enrichment analysis
- KEGG pathway analysis
- Reactome pathway analysis
- Protein-protein interaction network
- Gene regulatory network inference
- Machine learning prediction
- Digital twin simulation
- Drug response simulation
## Repository Structure

```
NeuroTwin
│
├── data
├── R
├── scripts
├── results
│   ├── deseq2
│   ├── enrichment
│   ├── ppi
│   ├── grn
│   ├── machine_learning
│   ├── digital_twin
│   ├── drug
│   ├── simulation
│   └── figures
├── docs
└── README.md
```
---

## Technologies

- Python
- R
- DESeq2
- gseapy
- STRING
- NetworkX
- Scikit-learn
- ggplot2

---

# Results

✔ Differentially expressed genes identified

✔ Biological pathway enrichment

✔ Protein interaction network

✔ Gene regulatory network

✔ Disease prediction model

✔ Digital twin simulation

✔ Drug-response prediction

✔ 30 publication-quality figures

## Differential Expression

![Volcano Plot](docs/figures/Figure1_Volcano.png)

---

## GO Enrichment

![GO](docs/figures/Figure2_GO_BP.png)

---

## KEGG Pathway

![KEGG](docs/figures/Figure3_KEGG.png)

---

## Protein Interaction Network

![PPI](docs/figures/Figure5_PPI.png)

---

## Gene Regulatory Network

![GRN](docs/figures/Figure21_GRN.png)

---

## Digital Twin Simulation

![Digital Twin](docs/figures/Figure23_DigitalTwinSummary.png)

---

## Drug Simulation

![Drug](docs/figures/Figure24_DrugSimulation.png)

---

## Workflow

![Workflow](docs/figures/Figure30_NeuroTwin_Workflow.png)
---

## Future Work

- Multi-omics integration
- Single-cell RNA-seq
- Graph Neural Networks
- Clinical validation
- Explainable AI
- Clinical validation
- Personalized digital twin models
---

## Author

Abinaya M

Integrated MSc Bioinformatics

Bharathidasan University

# Citation

If you use this repository, please cite it as:

Abinaya M. NeuroTwin: An AI-Driven Digital Twin Framework for Alzheimer's Disease Using Transcriptomics, Network Biology, and Machine Learning. GitHub Repository.
