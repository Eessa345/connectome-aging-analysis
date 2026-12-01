import pandas as pd
import numpy as np
from scipy.stats import ttest_ind
import matplotlib.pyplot as plt

# Load the datasets
meta = pd.read_csv(
    "META_File_IDs_Age_Gender_Education_Drug_Smoke_SKID_LEMON.csv"
)
brain = pd.read_csv("schaefer100_timeseries_long.csv")

# Identify Default Mode Network regions
dmn = [c for c in brain.columns if "_Default_" in c]

# Calculate mean DMN connectivity for each participant
results = []

for subject, data in brain.groupby("subject"):
    corr = data[dmn].corr().to_numpy()
    upper = corr[np.triu_indices(len(dmn), k=1)]

    results.append({
        "ID": subject,
        "DMN_connectivity": upper.mean()
    })

results = pd.DataFrame(results)

# Match connectivity scores to participant ages
merged = results.merge(meta[["ID", "Age"]], on="ID")

merged["Age_group"] = np.where(
    merged["Age"].str.split("-").str[0].astype(int) < 40,
    "Younger", "Older"
)

# Compare age groups
young = merged.loc[
    merged["Age_group"] == "Younger", "DMN_connectivity"
]
old = merged.loc[
    merged["Age_group"] == "Older", "DMN_connectivity"
]

print("Matched participants:", len(merged))
print("Unmatched participants:", len(results) - len(merged))

print("\nGroup statistics:")
print(merged.groupby("Age_group")["DMN_connectivity"]
      .agg(["count", "mean", "std"]))

# Welch's independent-samples t-test
test = ttest_ind(young, old, equal_var=False)

print("\nWelch's t-test:")
print("t-statistic:", test.statistic)
print("p-value:", test.pvalue)

# Save a boxplot
plt.figure(figsize=(8, 6))
plt.boxplot([young, old], labels=["Younger", "Older"])
plt.ylabel("Mean DMN functional connectivity (r)")
plt.xlabel("Age group")
plt.title("DMN Functional Connectivity by Age Group")
plt.tight_layout()
plt.savefig("dmn_connectivity.png", dpi=300)
plt.close()

print("\nGraph saved as dmn_connectivity.png")
