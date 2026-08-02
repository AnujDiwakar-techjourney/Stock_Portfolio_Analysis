"""
01_fetch_data.py
Downloads historical adjusted close prices for a chosen set of stocks + a benchmark index,
and saves them as a clean CSV for downstream analysis.
"""

import yfinance as yf
import pandas as pd
import os

# ---- CONFIG: edit these to fit your portfolio ----
TICKERS = ["RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS"]
BENCHMARK = "^NSEI"  # Nifty 50. Use "^GSPC" for S&P 500 if using US stocks.
START_DATE = "2020-01-01"
END_DATE = "2025-12-31"
OUTPUT_PATH = "../data/stock_prices.csv"
# ---------------------------------------------------

def fetch_data(tickers, benchmark, start, end):
    all_tickers = tickers + [benchmark]
    print(f"Downloading data for: {all_tickers}")

    data = yf.download(all_tickers, start=start, end=end, auto_adjust=False)["Adj Close"]

    # Drop rows where everything is NaN (non-trading days across all tickers)
    data = data.dropna(how="all")

    # Forward-fill small gaps (holidays that differ between exchanges), then drop remaining NaNs
    data = data.ffill().dropna()

    return data


if __name__ == "__main__":
    df = fetch_data(TICKERS, BENCHMARK, START_DATE, END_DATE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    df.to_csv(OUTPUT_PATH)
    print(f"Saved {df.shape[0]} rows x {df.shape[1]} columns to {OUTPUT_PATH}")
    print(df.head())