k# NeuroTwin — Computational Digital Twin for Alzheimer's Disease

**An integrated computational framework combining transcriptomics, network biology, dynamical systems modeling, machine learning, and perturbation simulation to investigate Alzheimer's disease-associated molecular states.**

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![R](https://img.shields.io/badge/R-4.x-276DC3?logo=r)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Random%20Forest-orange)
![Systems Biology](https://img.shields.io/badge/Systems-Biology-green)
![RNA-seq](https://img.shields.io/badge/RNA--seq-Transcriptomics-purple)
![ODE Modeling](https://img.shields.io/badge/Modeling-ODEs-red)
![Network Biology](https://img.shields.io/badge/Network-Biology-teal)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Overview

**NeuroTwin** is a computational systems-biology project designed to integrate molecular data analysis with mechanistic and machine-learning approaches for Alzheimer's disease research.

The framework combines:

* RNA-seq differential expression analysis
* Functional and pathway enrichment
* Protein–protein interaction analysis
* Gene regulatory network construction
* Master-regulator identification
* Ordinary differential equation (ODE) modeling
* Drug perturbation simulation
* Machine-learning-based disease-state prediction
* Digital-twin-style computational state integration

The objective is to construct a reproducible computational representation of disease-associated molecular states and evaluate how hypothetical perturbations may influence the modeled system.

> **Note:** NeuroTwin is a computational research framework. The simulations and perturbation results are hypothetical model outputs and should not be interpreted as clinical predictions or therapeutic recommendations.

---

## Research Workflow

```text
RNA-seq Data
     │
     ▼
Quality Control & Preprocessing
     │
     ▼
Differential Expression Analysis
     │
     ├──────────────► Functional Enrichment
     │                 ├── GO
     │                 ├── KEGG
     │                 └── Reactome
     │
     ▼
Protein–Protein Interaction Network
     │
     ▼
Gene Regulatory Network
     │
     ▼
Master Regulator Identification
     │
     ▼
Mechanistic ODE Model
     │
     ├──────────────► Drug Perturbation
     │
     ▼
Machine Learning
     │
     ├── Disease-state prediction
     ├── Feature importance
     └── Model validation
     │
     ▼
Integrated NeuroTwin Computational State
```

---

## Computational Modules

### 1. Transcriptomic Analysis

RNA-seq data are processed to identify genes associated with the modeled Alzheimer's disease state.

**Methods include:**

* Differential expression analysis
* Normalized expression analysis
* PCA
* MA plots
* Volcano plots

### 2. Functional Enrichment

Significant genes are investigated using multiple pathway resources:

* Gene Ontology Biological Process
* KEGG
* Reactome

### 3. Network Biology

The project integrates molecular interaction and regulatory information to identify important genes and regulatory relationships.

**Outputs include:**

* PPI network
* Gene regulatory network
* Hub genes
* Master regulators
* Network edge tables

### 4. Dynamical Systems Modeling

An ODE-based model represents interactions between major disease-associated state variables:

* Amyloid
* Microglia
* IL-6
* NF-κB
* Glymphatic function
* Neuronal state

The model simulates the evolution of the computational disease state over time.

### 5. Perturbation Simulation

A hypothetical NF-κB-targeted perturbation is simulated to investigate how altering inflammatory signaling affects the modeled system.

The perturbation is computational only and is **not a prediction of clinical drug efficacy**.

### 6. Machine Learning

A Random Forest regression model is trained on simulated molecular-state variables to estimate the modeled neuronal disease-state proxy.

Current model evaluation:

| Metric               |              Result |
| -------------------- | ------------------: |
| Test R²              |            0.999896 |
| Test MAE             |            0.001348 |
| Test RMSE            |            0.002171 |
| Cross-validation R²  | 0.999867 ± 0.000048 |
| Cross-validation MAE | 0.001460 ± 0.000230 |

### 7. Digital Twin Integration

The final module integrates:

* ODE simulation
* Perturbation simulation
* Master regulators
* Machine-learning features
* Model-performance metrics

into a structured computational disease-state representation.

Outputs:

```text
results/digital_twin/digital_twin.json
results/digital_twin/digital_twin_summary.csv
```

---

## Key Computational Results

### Machine Learning

The current model identifies the following variables as the most influential predictors:

1. Glymphatic
2. Amyloid
3. Microglia
4. IL6
5. NFKB

The very high R² should be interpreted carefully because the machine-learning target is derived from the same simulated dynamical system. Therefore, these metrics demonstrate **model reconstruction of the simulated state**, rather than independent clinical prediction.

### Perturbation Simulation

The baseline simulation produced a final neuronal-state value of approximately:

```text
Baseline:   0.2805
Perturbed:  0.3117
Change:     +0.0311
```

This represents a **hypothetical computational response to the modeled perturbation**.

---

## Selected Figures

### NeuroTwin Computational Workflow

![NeuroTwin Workflow](results/figures/Figure30_NeuroTwin_Workflow.png)

### ODE Disease-State Simulation

![ODE Simulation](results/figures/Figure5_ODE.png)

### Drug Perturbation Simulation

![Drug Simulation](results/figures/Figure6_DrugSimulation.png)

### Machine-Learning Feature Importance

![Feature Importance](results/figures/Figure7_FeatureImportance.png)

### Actual vs Predicted

![Actual vs Predicted](results/figures/Figure13_Actual_vs_Predicted.png)

### Gene Regulatory Network

![Gene Regulatory Network](results/figures/Figure21_GRN.png)

### Master Regulators

![Master Regulators](results/figures/Figure22_MasterRegulators.png)

### Digital Twin Summary

![Digital Twin Summary](results/figures/Figure23_DigitalTwinSummary.png)

---

## Repository Structure

```text
Neurotwin/
│
├── data/
│   ├── metadata/
│   ├── raw/
│   └── reference/
│
├── scripts/
│   ├── python/
│   ├── R/
│   ├── 06_regularnet.py
│   ├── 08_ode_model.py
│   ├── 09_ds.py
│   ├── 10_ml.py
│   ├── 11_digital_twin.py
│   └── 12_visualization.py
│
├── R/
│   ├── figure_module1.R
│   ├── figure_module2.R
│   ├── figure_module3.R
│   ├── figure_module4.R
│   ├── module5.R
│   ├── module6.R
│   └── theme.R
│
├── results/
│   ├── deseq2/
│   ├── enrichment/
│   ├── ppi/
│   ├── grn/
│   ├── neuro_model/
│   ├── simulation/
│   ├── drug/
│   ├── machine_learning/
│   ├── digital_twin/
│   └── figures/
│
├── environment.yml
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Main Outputs

### Transcriptomics

```text
results/deseq2/
```

Contains differential-expression and normalized-expression results.

### Enrichment

```text
results/enrichment/
```

Contains:

* GO Biological Process
* KEGG
* Reactome
* Significant gene lists

### PPI Network

```text
results/ppi/
```

Contains:

* Hub genes
* Network edges
* GraphML network

### Gene Regulatory Network

```text
results/grn/
```

Contains:

* Regulatory edges
* GraphML network
* Master regulators

### Dynamical Modeling

```text
results/simulation/
results/drug/
```

Contains baseline and perturbation simulation outputs.

### Machine Learning

```text
results/machine_learning/
```

Contains:

* Disease-state predictions
* Feature importance
* Model metrics
* Trained Random Forest model

### Digital Twin

```text
results/digital_twin/
```

Contains the integrated computational disease-state summary.

---

## Reproducibility

### Environment

Create the project environment using:

```bash
conda env create -f environment.yml
conda activate neurotwin-r
```

Or install the Python dependencies:

```bash
pip install -r requirements.txt
```

### Run the core pipeline

```bash
python scripts/08_ode_model.py
python scripts/09_ds.py
python scripts/10_ml.py
python scripts/12_visualization.py
python scripts/11_digital_twin.py
```

Generated outputs are written automatically to the `results/` directory.

---

## Technologies

| Category           | Tools              |
| ------------------ | ------------------ |
| Programming        | Python, R, Bash    |
| Transcriptomics    | DESeq2             |
| Statistics         | R, Python          |
| Network Biology    | PPI / GRN analysis |
| Dynamical Modeling | SciPy ODE solver   |
| Machine Learning   | scikit-learn       |
| Data Processing    | pandas, NumPy      |
| Visualization      | Matplotlib, R      |
| Reproducibility    | Conda, Git         |

---

## Scientific Scope

NeuroTwin demonstrates how multiple computational approaches can be integrated into a single systems-biology workflow:

**Transcriptomics → Networks → Mechanistic Modeling → Perturbation → Machine Learning → Digital Twin**

The project is intended as a computational research and portfolio framework for exploring disease mechanisms and systems-level modeling.

---

## Limitations

This project should be interpreted as a **computational proof-of-concept**.

Important limitations include:

* ODE parameters are model assumptions rather than experimentally fitted patient parameters.
* The machine-learning target is derived from the simulated system.
* Perturbation simulations represent hypothetical interventions.
* The framework does not provide clinical diagnosis or treatment recommendations.
* Independent experimental or clinical validation is required before biological or therapeutic conclusions can be drawn.

---

## Future Development

Planned extensions include:

* Multi-omics integration
* Patient-specific molecular states
* Parameter estimation from experimental data
* Bayesian model calibration
* More biologically constrained regulatory networks
* External validation datasets
* Multi-tissue modeling
* Personalized perturbation analysis
* Interactive digital-twin visualization

---

## Author

**Abinaya**

Integrated MSc Bioinformatics

This repository documents an independent computational systems-biology project integrating transcriptomics, network biology, dynamical modeling, machine learning, and digital-twin concepts.

---

## License

This project is released under the **MIT License**.

