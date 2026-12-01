import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind
from statsmodels.stats.multitest import multipletests

# Load connectivity matrices and participant information
fc = np.load("results/subject_fc_stack.npy")
regions = np.load("results/region_names.npy").astype(str)
subjects = np.load("results/subject_ids.npy").astype(str)

meta = pd.read_csv("results/tutorial4_summary.csv")

assert np.array_equal(
    subjects, meta["subject_id"].astype(str).to_numpy()
)

# Apply Fisher z-transformation
z = np.arctanh(np.clip(fc, -0.999999, 0.999999))

networks = {
    "Vis": "Visual",
    "SomMot": "Somatomotor",
    "DorsAttn": "Dorsal Attention",
    "SalVentAttn": "Ventral Attention",
    "Limbic": "Limbic",
    "Cont": "Frontoparietal",
    "Default": "Default Mode"
}

results = []

for code, name in networks.items():

    indices = np.array([
        i for i, region in enumerate(regions)
        if region.split("_")[2] == code
    ])

    assert len(indices) >= 2

    a, b = np.triu_indices(len(indices), k=1)

    scores = z[:, indices[a], indices[b]].mean(axis=1)

    young = scores[meta["age_group"] == "Young"]
    old = scores[meta["age_group"] == "Old"]

    test = ttest_ind(young, old, equal_var=False)

    results.append({
        "Network": name,
        "Regions": len(indices),
        "Young_n": len(young),
        "Old_n": len(old),
        "Young_mean": young.mean(),
        "Old_mean": old.mean(),
        "Young_SE": young.std(ddof=1)/np.sqrt(len(young)),
        "Old_SE": old.std(ddof=1)/np.sqrt(len(old)),
        "t_statistic": test.statistic,
        "p_value": test.pvalue
    })

results = pd.DataFrame(results)

results["FDR_p"] = multipletests(
    results["p_value"], method="fdr_bh"
)[1]

results["Significant"] = results["FDR_p"] < 0.05

print(results.round(6).to_string(index=False))

results.to_csv(
    "results/seven_network_results.csv",
    index=False
)

# Plot network connectivity by age group
x = np.arange(len(results))
width = 0.35

fig, ax = plt.subplots(figsize=(12, 6))

ax.bar(
    x-width/2, results["Young_mean"], width,
    yerr=results["Young_SE"],
    label="Younger adults", capsize=4
)

ax.bar(
    x+width/2, results["Old_mean"], width,
    yerr=results["Old_SE"],
    label="Older adults", capsize=4
)

for i, row in results.iterrows():
    if row["Significant"]:
        height = max(
            row["Young_mean"] + row["Young_SE"],
            row["Old_mean"] + row["Old_SE"]
        )
        ax.text(i, height+0.025, "*",
                ha="center", fontsize=16)

ax.set_xticks(x)
ax.set_xticklabels(
    results["Network"], rotation=25, ha="right"
)
ax.set_ylabel("Mean functional connectivity (Fisher z)")
ax.set_title("Within-Network Connectivity by Age Group")
ax.legend()
ax.margins(y=0.15)

fig.text(
    0.5, 0.01,
    "Error bars: SEM. * FDR-adjusted p < 0.05.",
    ha="center"
)

plt.tight_layout(rect=[0, 0.04, 1, 1])
plt.savefig("results/seven_network_comparison.png", dpi=300)
plt.close()

print("\nResearch extension completed.")
