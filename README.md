# Age-Related Differences in Resting-State Functional Connectivity

## Project Overview

This project was conducted for the 2026–2027 Connectomics Research Competition, Track 2: Macroscale Connectomics (Humans), Introductory Level.

## Research Question

Does functional connectivity within the Default Mode Network differ between younger and older adults?

An exploratory extension compared within-network functional connectivity across all seven resting-state brain networks.

## Dataset

This project uses preprocessed resting-state fMRI data from the Leipzig Mind-Brain-Body (LEMON) dataset.

- Younger adults (20–40 years): 151
- Older adults (55–80 years): 68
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

The analysis was performed using Python 3.9.6.

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Download the following files from the official competition data repository:

https://tinyurl.com/Connectome2026-27Repository

Place both files in the repository root:

- `schaefer100_timeseries_long.csv`
- `META_File_IDs_Age_Gender_Education_Drug_Smoke_SKID_LEMON.csv`

Run the following commands from the repository root:

```bash
python tutorial1.py
python analysis.py
python tutorial2.py
python tutorial4.py
python tutorial4_extended.py
python research_extension.py
```

Tutorial 1 produces a standalone time series visualization.

The initial Default Mode Network analysis is performed by `analysis.py`.

Tutorial 2 generates the following intermediate files in the `results/` directory:

- `subject_fc_stack.npy`
- `subject_ids.npy`
- `region_names.npy`
- `mean_fc.npy`

Tutorial 4 generates `results/tutorial4_summary.csv`, which is required by the extended statistical analysis.

Participant-level intermediate files are kept locally and are not included in the public repository.

An internet connection may be required to retrieve the Schaefer atlas.

## Main Findings

The initial analysis found no statistically significant difference in Default Mode Network connectivity between younger and older adults (p = 0.7399).

The exploratory analysis identified significant differences in five of the seven brain networks following Benjamini-Hochberg false discovery rate correction.

Older adults showed higher mean within-network connectivity in the Somatomotor, Dorsal Attention, Ventral Attention and Frontoparietal networks, and lower connectivity in the Limbic network.

No statistically significant differences were found in the Visual or Default Mode networks.

The initial analysis used mean raw Pearson correlations, while the seven-network extension used mean Fisher-transformed correlations from the Nilearn connectivity analysis.

These findings represent associations between age group and functional connectivity and do not establish causation.
