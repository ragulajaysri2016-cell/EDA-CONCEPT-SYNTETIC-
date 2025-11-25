#!/usr/bin/env python3
"""
analysis.py
Performs EDA on synthetic_transactions.csv:
 - descriptive statistics (mean, median, std, IQR) for numerical columns
 - frequency counts and relative frequencies for categorical columns
 - creates three visualizations: histogram (TransactionAmount), bar chart (ProductCategory counts), boxplot (TransactionAmount by Region)
Outputs:
 - text outputs saved to analysis_results.txt
 - plots saved as PNG files
"""
import pandas as pd
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt

proj = Path(__file__).parent
csv_path = proj / "synthetic_transactions.csv"
out_txt = proj / "analysis_results.txt"
plots_dir = proj / "plots"
plots_dir.mkdir(exist_ok=True)

df = pd.read_csv(csv_path, parse_dates=["TransactionDate"])

# Numerical descriptive statistics
num_cols = ["Age", "TransactionAmount"]
desc = {}
for col in num_cols:
    s = df[col].dropna()
    desc[col] = {
        "count": int(s.count()),
        "mean": float(s.mean()),
        "median": float(s.median()),
        "std": float(s.std()),
        "min": float(s.min()),
        "max": float(s.max()),
        "q1": float(s.quantile(0.25)),
        "q3": float(s.quantile(0.75)),
        "IQR": float(s.quantile(0.75) - s.quantile(0.25))
    }

# Categorical frequency tables
cat_cols = ["ProductCategory", "Region"]
freqs = {}
for col in cat_cols:
    vc = df[col].value_counts(dropna=False)
    rel = (vc / len(df)).round(4)
    freqs[col] = pd.DataFrame({"count": vc, "relative_frequency": rel})

# Save textual analysis
with open(out_txt, "w", encoding="utf-8") as f:
    f.write("Descriptive statistics (numerical):\n")
    for col, stats in desc.items():
        f.write(f"--- {col} ---\n")
        for k, v in stats.items():
            f.write(f"{k}: {v}\n")
        f.write("\n")
    f.write("\nFrequency tables (categorical):\n")
    for col, table in freqs.items():
        f.write(f"--- {col} ---\n")
        f.write(table.to_string())
        f.write("\n\n")

# Create visualizations
# 1. Histogram of TransactionAmount
plt.figure(figsize=(8,5))
plt.hist(df["TransactionAmount"].dropna(), bins=30)
plt.title("Histogram of TransactionAmount")
plt.xlabel("TransactionAmount")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(plots_dir / "hist_transaction_amount.png")
plt.close()

# 2. Bar chart of ProductCategory distribution
plt.figure(figsize=(8,5))
vc = df["ProductCategory"].value_counts()
vc.plot(kind="bar")
plt.title("ProductCategory Distribution")
plt.xlabel("ProductCategory")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(plots_dir / "bar_product_category.png")
plt.close()

# 3. Box plot comparing TransactionAmount across Region
plt.figure(figsize=(8,5))
df.boxplot(column="TransactionAmount", by="Region", grid=False)
plt.title("TransactionAmount by Region")
plt.suptitle("")  # remove automatic suptitle
plt.xlabel("Region")
plt.ylabel("TransactionAmount")
plt.tight_layout()
plt.savefig(plots_dir / "box_transaction_by_region.png")
plt.close()

print("Analysis complete. Results saved to analysis_results.txt and plots/")
