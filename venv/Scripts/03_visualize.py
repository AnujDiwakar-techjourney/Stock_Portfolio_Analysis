"""
03_visualize.py
Quick matplotlib charts to sanity-check the analysis before building the Power BI dashboard.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

DATA_DIR = "../data"
OUTPUT_DIR = "../outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# Cumulative returns: Portfolio vs Benchmark
cumulative = pd.read_csv(f"{DATA_DIR}/cumulative_returns.csv", index_col=0, parse_dates=True)
plt.figure(figsize=(10, 5))
cumulative[["PORTFOLIO", "^NSEI"]].plot(ax=plt.gca())
plt.title("Portfolio vs Nifty 50 - Cumulative Returns")
plt.ylabel("Cumulative Return")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/cumulative_returns.png")
plt.close()

# Correlation heatmap
correlation = pd.read_csv(f"{DATA_DIR}/correlation_matrix.csv", index_col=0)
plt.figure(figsize=(6, 5))
sns.heatmap(correlation, annot=True, cmap="coolwarm", center=0)
plt.title("Stock Correlation Matrix")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/correlation_heatmap.png")
plt.close()

# Drawdown
drawdown = pd.read_csv(f"{DATA_DIR}/drawdown.csv", index_col=0, parse_dates=True)
plt.figure(figsize=(10, 4))
drawdown.plot(ax=plt.gca())
plt.title("Drawdown: Portfolio vs Benchmark")
plt.ylabel("Drawdown")
plt.tight_layout()
plt.savefig(f"{OUTPUT_DIR}/drawdown.png")
plt.close()

print(f"Charts saved to {OUTPUT_DIR}/")