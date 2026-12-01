import numpy as np
import pandas as pd
from scipy.stats import ttest_ind
from statsmodels.stats.multitest import multipletests

df = pd.read_csv("results/tutorial4_summary.csv")

columns = [
    "raw_within_all",
    "raw_between_all",
    "z_within_all",
    "z_between_all"
]

rng = np.random.default_rng(42)
results = []

for col in columns:
    young = df.loc[
        df["age_group"] == "Young", col
    ].dropna().to_numpy()

    old = df.loc[
        df["age_group"] == "Old", col
    ].dropna().to_numpy()

    test = ttest_ind(young, old, equal_var=False)
    observed = young.mean() - old.mean()

    combined = np.concatenate([young, old])
    extreme = 0
    n_perm = 10000

    for _ in range(n_perm):
        shuffled = rng.permutation(combined)
        difference = (
            shuffled[:len(young)].mean()
            - shuffled[len(young):].mean()
        )

        if abs(difference) >= abs(observed):
            extreme += 1

    permutation_p = (extreme + 1) / (n_perm + 1)

    bootstrap = np.array([
        rng.choice(young, len(young), replace=True).mean()
        - rng.choice(old, len(old), replace=True).mean()
        for _ in range(10000)
    ])

    lower, upper = np.percentile(bootstrap, [2.5, 97.5])

    results.append({
        "Measure": col,
        "Young_mean": young.mean(),
        "Old_mean": old.mean(),
        "Difference": observed,
        "Welch_p": test.pvalue,
        "Permutation_p": permutation_p,
        "CI_lower": lower,
        "CI_upper": upper
    })

results = pd.DataFrame(results)

results["FDR_Welch_p"] = multipletests(
    results["Welch_p"], method="fdr_bh"
)[1]

results["FDR_permutation_p"] = multipletests(
    results["Permutation_p"], method="fdr_bh"
)[1]

print(results.to_string(index=False))

results.to_csv(
    "results/tutorial4_extended_results.csv",
    index=False
)

print("\nExtended statistical analysis completed.")
