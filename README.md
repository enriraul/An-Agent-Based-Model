# An Agent-Based Model of the Stellar Mass Distribution

## Reproducibility and Data Description

This repository contains the source code, model parameters, and representative simulation data required to reproduce and verify the results presented in the study:

**"An agent-based model of the stellar mass distribution"**

The repository provides the necessary files to reproduce the simulations, generate stellar mass distributions, and analyze the resulting initial mass function (IMF) slopes.

## Contents

* `parameters.txt`  
  Model parameters used in the simulations.

* `modelo_protoestrella_mass.py`  
  Main simulation script used to generate the stellar mass distributions.

* `DataHist.py`  
  Script used to compute histograms and analyze the IMF slope.

* `Data_model/`  
  Contains representative outputs from the simulations:

  * `.csv`: histogram data generated from the simulations.
  * `.txt`: processed numerical results.
  * `.png`: visualization of the IMF distributions.

The files included in this repository correspond to selected simulation runs and are provided for validation and reproducibility purposes.

## How to Reproduce the Results

1. Ensure that Python is installed (recommended version: Python 3.x).

2. Install the required libraries:

   * numpy
   * scipy
   * matplotlib

3. Run the main simulation:

   ```bash
   python modelo_protoestrella_mass.py
