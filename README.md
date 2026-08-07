# NeuroTwin: Transcriptomics-Driven Disease-State Modelling

An integrated computational framework combining transcriptomics, network biology, machine learning, and ODE-based dynamic modelling to investigate molecular alterations associated with Alzheimer's disease and simulate hypothetical disease-state perturbations.

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![R](https://img.shields.io/badge/R-4.x-276DC3?logo=r)
![DESeq2](https://img.shields.io/badge/DESeq2-RNA--seq-276DC3)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn)
![SciPy](https://img.shields.io/badge/SciPy-Scientific%20Computing-8CAAE6?logo=scipy)
![License](https://img.shields.io/badge/License-MIT-green)
---

## Overview

NeuroTwin integrates multiple computational biology approaches into a single computational workflow:

```text
GEO Transcriptomic Data
          ↓
RNA-seq Data Processing
          ↓
Differential Expression Analysis
          ↓
GO / KEGG / Reactome Enrichment
          ↓
Protein–Protein Interaction Network
          ↓
Gene Regulatory Network
          ↓
Disease-Associated Molecular Features
          ↓
ODE-Based Disease-State Model
          ↓
Machine-Learning State Modelling
          ↓
In-Silico Perturbation Simulation
          ↓
Integrated Digital-Twin Summary
```

The project is designed as a **computational disease-state modelling framework** rather than a clinically validated patient-specific digital twin.

---

## Research Question

Can transcriptomic and network-level molecular information be integrated with dynamic mathematical modelling and machine learning to characterize disease-associated molecular states and explore hypothetical perturbations in Alzheimer's disease?

---

## Objectives

The main objectives are to:

1. Analyze transcriptomic data associated with Alzheimer's disease.
2. Identify differentially expressed genes.
3. Characterize enriched biological processes and pathways.
4. Construct protein–protein interaction networks.
5. Identify important regulatory genes and network features.
6. Integrate molecular features into a dynamic ODE-based disease-state model.
7. Apply machine learning to model relationships between simulated molecular states.
8. Explore hypothetical perturbations using the dynamic model.
9. Integrate the computational outputs into a consolidated disease-state summary.

---

# Dataset

The project uses publicly available transcriptomic data obtained from the **NCBI Gene Expression Omnibus (GEO)**.

The analysis is based on the GEO dataset used by the project pipeline and compares disease-associated transcriptomic states with the corresponding reference group.

### Data flow

```text
Public GEO Dataset
       ↓
Expression Matrix
       ↓
Data Processing
       ↓
Differential Expression
       ↓
Downstream Systems-Level Analysis
```

---

# Computational Workflow

## 1. Transcriptomic Analysis

The transcriptomic component identifies genes whose expression differs between the analyzed conditions.

### Methods

* Expression matrix processing
* Differential expression analysis
* DESeq2
* Principal component analysis (PCA)
* MA plot
* Volcano plot

### PCA

Principal component analysis was used to visualize the overall structure and separation of the analyzed transcriptomic samples.

![PCA of transcriptomic samples](figures/Figure1_PCA.png)

### MA Plot

The MA plot summarizes the relationship between average gene expression and differential expression between the analyzed conditions.

![MA plot of differential expression](figures/Figure2_MA.png)

### Volcano Plot

The volcano plot visualizes the statistical significance and magnitude of differential expression across analyzed genes.

![Volcano plot of differentially expressed genes](figures/Figure3_Volcano.png)

---

# 2. Functional Enrichment Analysis

Differentially expressed genes are investigated using functional enrichment analysis.

The workflow examines biological interpretation through:

* Gene Ontology (GO)
* KEGG pathways
* Reactome pathways

The purpose is to identify biological processes and molecular pathways associated with the transcriptomic alterations.

Enrichment results are stored under:

```text
results/
└── enrichment/
```

---

# 3. Protein–Protein Interaction Network

Protein interaction information is incorporated to investigate relationships between disease-associated genes and proteins.

The network analysis is used to investigate:

* highly connected genes
* network structure
* potential hub genes
* relationships between molecular components

Network outputs are stored under:

```text
results/
└── ppi/
```

---

# 4. Gene Regulatory Network

A gene regulatory network is constructed to investigate relationships between regulatory genes and downstream molecular components.

The GRN analysis is used to identify important regulators and network-level features that can be considered when interpreting the disease-associated molecular state.

Regulatory network outputs are incorporated into the downstream systems-level modelling workflow.

---

# 5. ODE-Based Disease-State Model

A central component of NeuroTwin is an ordinary differential equation (ODE) model representing interacting disease-associated biological states.

The current model contains six state variables representing:

```text
Amyloid
Microglia
IL-6
NF-κB
Glymphatic function
Neuron state
```

The model is numerically integrated using:

```text
scipy.integrate.solve_ivp
```

The purpose of the model is to explore the **dynamic behavior of interacting biological states** under defined model parameters and initial conditions.

### Model workflow

```text
Biological State Variables
          ↓
Interaction Equations
          ↓
ODE Numerical Integration
          ↓
Time-Dependent State Trajectories
          ↓
Disease-State Interpretation
```

### ODE Simulation

![ODE-based disease-state simulation](results/figures/Figure5_ODE.png)

### Important limitation

The current ODE parameters and initial conditions are defined computationally within the model. They are **not estimated from individual patient measurements**.

Therefore, this implementation should be interpreted as a:

> **mechanistic disease-state simulation framework**

rather than a clinically validated or patient-specific digital twin.

---

# 6. Machine-Learning Disease-State Modelling

Machine learning is used to examine relationships between simulated molecular state variables.

The current implementation uses:

```text
Random Forest Regression
```

The model uses simulated state variables as predictors and models a neuron-related disease-state quantity.

Feature importance is calculated to identify which simulated variables contribute most strongly to the fitted model.

### Machine-learning workflow

```text
ODE Simulation
      ↓
Simulated State Variables
      ↓
Feature Preparation
      ↓
Random Forest Regression
      ↓
Feature Importance
      ↓
Disease-State Modelling
```

### Feature Importance

![Feature importance from Random Forest modelling](results/figures/Figure7_FeatureImportance.png)

### Important limitation

The current implementation uses the available simulated data for model fitting and does not yet provide an independent train/test evaluation or cross-validation framework.

Therefore, the current machine-learning component is described as:

> **machine-learning disease-state modelling**

rather than a clinically validated predictive model.

Future development will include:

* train/test separation
* k-fold cross-validation
* independent evaluation
* appropriate regression metrics
* comparison with alternative models

---

# 7. In-Silico Perturbation / Drug Simulation

The project includes a computational perturbation module that modifies selected parameters of the ODE system to explore hypothetical changes in the modeled disease state.

The simulation compares:

```text
Baseline Model
      vs
Perturbed Model
```

The current perturbation represents a **hypothetical in-silico intervention**.

It should therefore not be interpreted as experimental drug efficacy or clinical drug-response prediction.

The purpose is to demonstrate how perturbing model parameters can influence the simulated disease-state trajectory.

### Drug Perturbation Simulation

![In-silico drug perturbation simulation](results/figures/Figure6_DrugSimulation.png)

---

# 8. Integrated Digital-Twin Representation

The final integration step combines outputs from multiple computational components, including:

```text
Machine Learning
       +
Feature Importance
       +
ODE Simulation
       +
Perturbation Simulation
       +
Regulatory Information
       ↓
Integrated Disease-State Summary
```

The pipeline generates machine-readable outputs including:

```text
digital_twin.json
digital_twin_summary.csv
```

These outputs provide a consolidated representation of the modeled disease state and simulated perturbation.

### Current scope

The current implementation represents a **research prototype for computational disease-state modelling**.

It is not intended to represent a clinically validated digital twin, patient-specific clinical decision-support system, or experimentally validated drug-response predictor.

---

# Key Results and Visual Outputs

The current repository contains figures generated directly from the computational workflow.

### Transcriptomic analysis

* PCA
* MA plot
* Volcano plot

### Dynamic modelling

* ODE-based disease-state simulation

### Machine learning

* Random Forest feature importance

### Perturbation analysis

* Baseline versus perturbed disease-state simulation

### Integrated outputs

* Digital-twin JSON representation
* Digital-twin summary table

---

# Repository Structure

```text
Neurotwin-Digital-Twin/
│
├── data/
│   └── Raw and processed data
│
├── R/
│   └── R-based analysis scripts
│
├── scripts/
│   └── Python analysis and modelling scripts
│
├── results/
│   ├── deseq2/
│   ├── enrichment/
│   ├── ppi/
│   ├── network/
│   ├── machine_learning/
│   └── figures/
│
├── figures/
│   ├── Figure1_PCA.png
│   ├── Figure2_MA.png
│   └── Figure3_Volcano.png
│
├── config.py
├── environment.yml
├── requirements.txt
├── README.md
└── LICENSE
```

---

# Software and Methods

| Component                | Method / Tool                      |
| ------------------------ | ---------------------------------- |
| Transcriptomics          | RNA-seq expression analysis        |
| Differential expression  | DESeq2                             |
| Dimensionality reduction | PCA                                |
| Functional analysis      | GO / KEGG / Reactome               |
| Network biology          | PPI network analysis               |
| Regulatory analysis      | Gene regulatory network            |
| Machine learning         | Random Forest Regression           |
| Dynamic modelling        | Ordinary Differential Equations    |
| Numerical integration    | `scipy.integrate.solve_ivp`        |
| Programming              | Python, R                          |
| Data analysis            | NumPy, pandas                      |
| Machine learning         | scikit-learn                       |
| Scientific computing     | SciPy                              |
| Visualization            | Matplotlib / R visualization tools |

---

# Reproducibility

## Python Environment

The project provides environment specifications for reproducible installation.

### Conda

```bash
conda env create -f environment.yml
conda activate neurotwin
```

If the environment already exists:

```bash
conda env update -f environment.yml
```

### Python Requirements

Alternatively:

```bash
pip install -r requirements.txt
```

---

# Running the Pipeline

The analysis scripts are organized sequentially.

A typical workflow is:

```text
01 → Data acquisition / preparation
02 → Transcriptomic analysis
03 → Differential expression
04 → Functional enrichment
05 → Network analysis
06 → Regulatory analysis
07 → Feature preparation
08 → ODE disease-state modelling
09 → Perturbation simulation
10 → Machine-learning modelling
11 → Digital-twin integration
```

The exact script names, inputs, and dependencies should be checked in the `scripts/` directory before execution because individual modules may require specific intermediate files.

---

# Key Outputs

## Transcriptomic Analysis

```text
PCA
MA plot
Volcano plot
Differential expression results
```

## Functional Analysis

```text
GO enrichment
KEGG enrichment
Reactome enrichment
```

## Network Analysis

```text
PPI network
Hub genes
Gene regulatory relationships
```

## Dynamic Modelling

```text
ODE trajectories
Baseline simulation
Perturbation simulation
```

## Machine Learning

```text
Feature importance
Model predictions
Disease-state modelling outputs
```

## Integrated Outputs

```text
digital_twin.json
digital_twin_summary.csv
```

---

# Scientific Interpretation

The main contribution of NeuroTwin is the integration of multiple computational layers rather than relying on a single analysis method.

```text
Transcriptomics
      ↓
Molecular Interpretation
      ↓
Network Biology
      ↓
Dynamic Modelling
      ↓
Machine Learning
      ↓
Perturbation Analysis
```

This provides a framework for exploring how molecular alterations can be represented as interacting dynamic states.

The current implementation demonstrates the feasibility of connecting transcriptomic and systems-level analyses with mathematical simulation and computational perturbation.

---

# Limitations

The current implementation is a computational research prototype and has several limitations.

### 1. Patient-Specific Modelling

The current ODE model is not parameterized using individual patient measurements.

### 2. Model Parameter Estimation

The ODE parameters are currently defined within the computational model rather than estimated through systematic parameter fitting against experimental longitudinal data.

### 3. Machine-Learning Validation

The current machine-learning module does not yet include an independent test set or cross-validation.

### 4. Perturbation Validation

The perturbation experiments are computational simulations and do not represent experimentally validated drug responses.

### 5. Clinical Translation

The framework is not currently intended for clinical diagnosis, prognosis, or treatment selection.

These limitations define the current project as a **proof-of-concept computational systems-biology framework**.

---

# Future Development

Planned improvements include:

* [ ] Patient-specific parameter estimation
* [ ] Parameter sensitivity analysis
* [ ] ODE parameter optimization
* [ ] Train/test separation for machine learning
* [ ] k-fold cross-validation
* [ ] Independent model evaluation
* [ ] Additional disease-state biomarkers
* [ ] More rigorous perturbation modelling
* [ ] Integration of longitudinal biological measurements
* [ ] External validation using independent datasets
* [ ] Improved uncertainty quantification
* [ ] Comparison of alternative dynamic modelling approaches

---

# Research Significance

NeuroTwin demonstrates an integrated approach to computational systems biology by connecting:

**omics data → molecular networks → dynamic modelling → machine learning → perturbation analysis**

The framework provides a foundation for future development of more data-driven and patient-specific disease modelling systems.

---

# Technologies

```text
Python
R
DESeq2
pandas
NumPy
scikit-learn
SciPy
Network analysis
GEO
GO / KEGG / Reactome
ODE modelling
Machine learning
```

---

# Project Status

**Status: Research Prototype / MSc Bioinformatics Project**

The current implementation demonstrates the integration of transcriptomic analysis, network biology, dynamic modelling, machine learning, and computational perturbation analysis.

The framework is intended for research and educational purposes and requires further validation before any clinical or therapeutic interpretation.

---

# Author

**Abinaya**

Integrated MSc Bioinformatics

---

# License

This project is released under the license included in this repository.

---

## Disclaimer

This repository contains computational research and simulation methods.

The results and perturbation simulations should not be interpreted as clinical predictions, medical advice, or experimentally validated therapeutic recommendations.
