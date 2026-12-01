# Tutorial 1: Visualizing Timeseries
# Adapted from the Connectome 2026-2027 Codebook

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Set up file path
PROJECT_DIR = Path.cwd()
CSV_FILE = PROJECT_DIR / "schaefer100_timeseries_long.csv"

print("Project directory:", PROJECT_DIR)
print("Timeseries file:", CSV_FILE)

# Load the dataset
timeseries_df = pd.read_csv(CSV_FILE)

print("Shape of dataframe:", timeseries_df.shape)
print(timeseries_df.head())

# Identify brain regions and subjects
column_names = timeseries_df.columns.tolist()
subject_ids = timeseries_df["subject"].unique().tolist()

print("Number of brain regions:", len(column_names) - 1)
print("Number of subjects:", len(subject_ids))

# Select one participant
subject_id = "sub-010003"
sub_df = timeseries_df[
    timeseries_df["subject"] == subject_id
].copy()

sub_df = sub_df.reset_index(drop=True)

print("Subject data shape:", sub_df.shape)

# Extract one brain region
region_name = "7Networks_LH_Vis_1"
region_ts = sub_df[region_name]

print("Timeseries shape:", region_ts.shape)
print(region_ts.head())

# Visualize the timeseries
plt.figure(figsize=(12, 4))
plt.plot(region_ts)
plt.title(f"{region_name} timeseries for {subject_id}")
plt.xlabel("Time point")
plt.ylabel("Activity")
plt.tight_layout()
plt.savefig("tutorial1_timeseries.png", dpi=300)
plt.close()

print("Tutorial 1 figure saved successfully.")
