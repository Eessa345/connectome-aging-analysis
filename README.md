# Age-Related Differences in Resting-State Functional Connectivity

## Project Overview

This project was conducted for the 2026–2027 Connectomics Research Competition, Track 2: Macroscale Connectomics (Humans), Introductory Level.

## Research Question

Does functional connectivity within the Default Mode Network differ between younger and older adults?

An exploratory extension compared within-network functional connectivity across all seven resting-state brain networks.

## Dataset

This project uses preprocessed resting-state fMRI data from the Leipzig Mind-Brain-Body (LEMON) dataset.

- Younger adults: 151
- Older adults: 68
- Total participants analyzed: 219
- Brain regions: 100

Dataset reference: https://doi.org/10.1038/sdata.2018.308

Competition handbook: https://clematisresearch.github.io/connectomeguide/

The original datasets are not included in this repository. They can be obtained through the official competition materials.

## Analysis Files

- `analysis.py`: Initial Default Mode Network analysis.
- `tutorial1.py`: Time series visualization.
- `tutorial2.py`: Functional connectivity analysis.
- `tutorial4.py`: Age-group statistical comparisons.
- `tutorial4_extended.py`: Multiple-comparison correction, bootstrapping and permutation testing.
- `research_extension.py`: Comparison across seven brain networks.
- `requirements.txt`: Python package dependencies.
- `results/`: Research figures and aggregate statistical results.

## Reproducing the Analysis

Install Python and the dependencies listed in `requirements.txt` using:

`python -m pip install -r requirements.txt`

Download the required neuroimaging and demographic datasets from the official competition materials and place them in the project directory.

Run the tutorial scripts in numerical order, followed by the extended statistical analysis and research extension.

## Main Findings

The initial analysis found no statistically significant difference in Default Mode Network connectivity between younger and older adults (p = 0.7399).

The exploratory analysis identified significant differences in five of the seven brain networks following false discovery rate correction.

These findings represent associations between age group and functional connectivity and do not establish causation.

