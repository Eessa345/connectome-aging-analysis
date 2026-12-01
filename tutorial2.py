# Tutorial 2: Functional Connectivity
# Adapted from the Connectome 2026-2027 Codebook

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from nilearn.datasets import fetch_atlas_schaefer_2018
from nilearn.connectome import ConnectivityMeasure

# 1. Set up file paths
PROJECT_DIR = Path.cwd()
CSV_FILE = PROJECT_DIR / "schaefer100_timeseries_long.csv"
RESULTS_DIR = PROJECT_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)

# 2. Load dataset
timeseries_df = pd.read_csv(CSV_FILE)
print("Dataset shape:", timeseries_df.shape)

# 3. Identify subjects and regions
subject_ids = timeseries_df["subject"].unique().tolist()
region_cols = timeseries_df.columns.drop("subject").tolist()

print("Number of subjects:", len(subject_ids))
print("Number of regions:", len(region_cols))

# 4. Fetch Schaefer atlas
schaefer = fetch_atlas_schaefer_2018(
    n_rois=100,
    yeo_networks=7,
    resolution_mm=2
)
print("Atlas labels:", len(schaefer.labels))

# 5. Calculate FC for one subject
subject_id = "sub-010003"

subject_timeseries = timeseries_df.loc[
    timeseries_df["subject"] == subject_id,
    region_cols
]

pearson_fc = subject_timeseries.corr()

print("\nPearson correlation matrix:")
print(pearson_fc.iloc[:5, :5])

correlation_measure = ConnectivityMeasure(
    kind="correlation"
)

subject_fc = correlation_measure.fit_transform(
    [subject_timeseries.to_numpy()]
)[0]

# 6. Static heatmap function
def save_heatmap(matrix, title, filename):
    plt.figure(figsize=(9, 8))
    plt.imshow(
        matrix,
        vmin=-1,
        vmax=1,
        cmap="coolwarm",
        origin="lower"
    )
    plt.colorbar(label="Correlation (r)")
    plt.title(title)
    plt.xlabel("Brain region")
    plt.ylabel("Brain region")
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / filename, dpi=300)
    plt.close()

save_heatmap(
    subject_fc,
    f"Functional connectivity for {subject_id}",
    "tutorial2_subject_fc.png"
)

# 7. Interactive heatmap function
def save_interactive(matrix, title, filename):
    fig = go.Figure(data=go.Heatmap(
        z=matrix,
        x=region_cols,
        y=region_cols,
        colorscale="RdBu_r",
        zmin=-1,
        zmax=1,
        colorbar=dict(title="Correlation (r)")
    ))
    fig.update_layout(
        title=title,
        xaxis_title="Brain region",
        yaxis_title="Brain region"
    )
    fig.update_xaxes(showticklabels=False)
    fig.update_yaxes(showticklabels=False)
    fig.write_html(str(RESULTS_DIR / filename))

save_interactive(
    subject_fc,
    f"Functional connectivity for {subject_id}",
    "tutorial2_subject_fc.html"
)

# 8. Calculate FC for all participants
subject_timeseries_list = []

for subj in subject_ids:
    subj_timeseries = timeseries_df.loc[
        timeseries_df["subject"] == subj,
        region_cols
    ].to_numpy()

    subject_timeseries_list.append(subj_timeseries)

print("\nCalculating connectivity for all subjects...")

correlation_measure = ConnectivityMeasure(
    kind="correlation"
)

fc_stack = correlation_measure.fit_transform(
    subject_timeseries_list
)

mean_fc = correlation_measure.mean_

print("FC stack shape:", fc_stack.shape)
print("Mean FC shape:", mean_fc.shape)

print("\nMean FC matrix:")
print(pd.DataFrame(
    mean_fc,
    index=region_cols,
    columns=region_cols
).iloc[:5, :5])

# 9. Visualize mean FC
save_heatmap(
    mean_fc,
    "Mean functional connectivity across all subjects",
    "tutorial2_mean_fc.png"
)

save_interactive(
    mean_fc,
    "Mean functional connectivity across all subjects",
    "tutorial2_mean_fc.html"
)

# 10. Save results
np.save(RESULTS_DIR / "subject_fc_stack.npy", fc_stack)
np.save(RESULTS_DIR / "subject_ids.npy", np.array(subject_ids))
np.save(RESULTS_DIR / "region_names.npy", np.array(region_cols))
np.save(RESULTS_DIR / "mean_fc.npy", mean_fc)

# 11. Reload saved arrays
loaded_fc_stack = np.load(
    RESULTS_DIR / "subject_fc_stack.npy"
)

loaded_subject_ids = np.load(
    RESULTS_DIR / "subject_ids.npy"
)

loaded_region_names = np.load(
    RESULTS_DIR / "region_names.npy"
)

print("\nLoaded FC stack:", loaded_fc_stack.shape)
print("Loaded subject IDs:", loaded_subject_ids.shape)
print("Loaded region names:", loaded_region_names.shape)

# 12. Extract one participant
subject_index = loaded_subject_ids.tolist().index(subject_id)
subject_fc_loaded = loaded_fc_stack[subject_index]

print("Subject index:", subject_index)
print("Loaded subject FC shape:", subject_fc_loaded.shape)

# 13. Visualize loaded matrix
save_heatmap(
    subject_fc_loaded,
    f"Loaded functional connectivity for {subject_id}",
    "tutorial2_loaded_fc.png"
)

print("\nTutorial 2 completed successfully.")
