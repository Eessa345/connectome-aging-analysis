# Adapted from Connectome 2026-2027 Tutorial 4
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import shapiro, levene, ttest_ind

PROJECT_DIR = Path.cwd()
RESULTS_DIR = PROJECT_DIR / "results"

# Load saved connectivity data
fc_stack = np.load(RESULTS_DIR / "subject_fc_stack.npy")
subject_ids = np.load(RESULTS_DIR / "subject_ids.npy", allow_pickle=True).astype(str)
region_names = np.load(RESULTS_DIR / "region_names.npy", allow_pickle=True).astype(str)

meta = pd.read_csv(
    PROJECT_DIR / "META_File_IDs_Age_Gender_Education_Drug_Smoke_SKID_LEMON.csv"
)

meta = meta.rename(columns={"ID": "subject_id", "Age": "age_bin"})
meta["subject_id"] = meta["subject_id"].astype(str).str.strip()

def label_age_group(age_bin):
    if pd.isna(age_bin):
        return np.nan
    low = int(str(age_bin).split("-")[0])
    if low < 40:
        return "Young"
    if low >= 55:
        return "Old"
    return np.nan

meta["age_group"] = meta["age_bin"].apply(label_age_group)

analysis_meta = pd.DataFrame({
    "subject_id": subject_ids
}).merge(
    meta[["subject_id", "age_group"]],
    on="subject_id",
    how="left",
    validate="one_to_one"
)

print("FC stack shape:", fc_stack.shape)
print("\nAge groups:")
print(analysis_meta["age_group"].value_counts(dropna=False))

# Fisher z-transformation
def fisher_z_transform(fc):
    fc = np.clip(fc, -0.999999, 0.999999)
    z = np.arctanh(fc)
    np.fill_diagonal(z, np.nan)
    return z

fc_stack_z = np.array([
    fisher_z_transform(fc) for fc in fc_stack
])

# Identify seven resting-state networks
NETWORK_NAME_MAP = {
    "Vis": "Visual",
    "SomMot": "SMN",
    "DorsAttn": "DAN",
    "SalVentAttn": "VAN",
    "Limbic": "Limbic",
    "Cont": "FPN",
    "Default": "DMN"
}

network_labels = np.array([
    NETWORK_NAME_MAP[r.split("_")[2]]
    for r in region_names
])

networks = list(dict.fromkeys(network_labels))

print("\nNetwork region counts:")
for net in networks:
    print(net, np.sum(network_labels == net))

# Calculate overall within- and between-network FC
def get_overall_fc(mat, kind):
    upper = np.triu(np.ones(mat.shape, dtype=bool), k=1)
    same = network_labels[:, None] == network_labels[None, :]

    if kind == "within":
        mask = same & upper
    else:
        mask = (~same) & upper

    return np.nanmean(mat[mask])

summary_df = analysis_meta.copy()

for name, stack in [
    ("raw", fc_stack),
    ("z", fc_stack_z)
]:
    for kind in ["within", "between"]:
        summary_df[f"{name}_{kind}_all"] = [
            get_overall_fc(mat, kind)
            for mat in stack
        ]

summary_df.to_csv(
    RESULTS_DIR / "tutorial4_summary.csv",
    index=False
)

# Statistical comparisons
columns = [
    "raw_within_all",
    "raw_between_all",
    "z_within_all",
    "z_between_all"
]

fig, axes = plt.subplots(2, 2, figsize=(10, 8))

for col, ax in zip(columns, axes.flat):

    young = summary_df.loc[
        summary_df["age_group"] == "Young", col
    ].dropna()

    old = summary_df.loc[
        summary_df["age_group"] == "Old", col
    ].dropna()

    test = ttest_ind(young, old, equal_var=False)

    pooled_sd = np.sqrt(
        ((len(young)-1)*young.var(ddof=1)
        + (len(old)-1)*old.var(ddof=1))
        / (len(young)+len(old)-2)
    )

    d = (young.mean() - old.mean()) / pooled_sd

    print("\n====================")
    print(col)
    print(f"Young: n={len(young)}, mean={young.mean():.6f}, SD={young.std():.6f}")
    print(f"Old: n={len(old)}, mean={old.mean():.6f}, SD={old.std():.6f}")
    print(f"Shapiro Young p={shapiro(young).pvalue:.6g}")
    print(f"Shapiro Old p={shapiro(old).pvalue:.6g}")
    print(f"Levene p={levene(young, old).pvalue:.6g}")
    print(f"Welch t={test.statistic:.6f}")
    print(f"Degrees of freedom={test.df:.4f}")
    print(f"p-value={test.pvalue:.6g}")
    print(f"Cohen's d={d:.6f}")

    ax.bar(
        ["Young", "Old"],
        [young.mean(), old.mean()],
        yerr=[young.sem(), old.sem()],
        capsize=5
    )

    ax.set_title(col.replace("_", " "))
    ax.set_ylabel("Mean FC")

plt.tight_layout()
plt.savefig(
    RESULTS_DIR / "tutorial4_group_comparison.png",
    dpi=300
)
plt.close()

print("\nTutorial 4 core analysis completed successfully.")
