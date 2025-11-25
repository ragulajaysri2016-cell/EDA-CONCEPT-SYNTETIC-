#!/usr/bin/env python3
"""generate_data.py
Regenerate the synthetic dataset (same structure as in the project).
"""
import numpy as np
import pandas as pd
from pathlib import Path

def generate(n=1000, seed=42, out="synthetic_transactions.csv"):
    np.random.seed(seed)
    customer_ids = np.arange(100000, 100000 + n)
    ages = np.random.randint(18, 75, size=n)
    transaction_amount = np.round(np.random.exponential(scale=80, size=n) + np.random.normal(20, 10, size=n), 2)
    transaction_amount = np.clip(transaction_amount, 1, None)
    product_categories = np.random.choice(['Electronics','Clothing','Home & Garden','Groceries','Sports','Health'], size=n, p=[0.18,0.2,0.15,0.3,0.1,0.07])
    regions = np.random.choice(['North','South','East','West','Central'], size=n)
    start = pd.to_datetime('2024-01-01')
    transaction_dates = start + pd.to_timedelta(np.random.randint(0, 365, size=n), unit='d')

    df = pd.DataFrame({
        "CustomerID": customer_ids,
        "Age": ages,
        "TransactionAmount": transaction_amount,
        "ProductCategory": product_categories,
        "Region": regions,
        "TransactionDate": transaction_dates
    })
    df.to_csv(out, index=False)
    print(f"Saved synthetic dataset to {out} (rows={len(df)})")

if __name__ == "__main__":
    generate()
