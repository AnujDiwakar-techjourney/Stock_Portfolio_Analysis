"""
02_analysis.py
Loads the price data, calculates returns, risk metrics, and portfolio performance
vs benchmark. Saves output CSVs that Power BI will read directly.
"""

import pandas as pd
import numpy as np
import os

INPUT_PATH = "../data/stock_prices.csv"
OUTPUT_DIR = "../data"
BENCHMARK_COL = "^NSEI"          # must match the benchmark ticker used in 01_fetch_data.py
RISK_FREE_RATE = 0.06            # annualized, adjust to current rate (e.g. 10Y G-Sec yield)
TRADING_DAYS = 252

def load_prices(path):
    df = pd.read_csv(path, index_col=0, parse_dates=True)
    return df

def calc_daily_returns(prices):
    return prices.pct_change().dropna()

def calc_cumulative_returns(daily_returns):
    return (1 + daily_returns).cumprod() - 1

def calc_annualized_volatility(daily_returns):
    return daily_returns.std() * np.sqrt(TRADING_DAYS)

def calc_annualized_return(daily_returns):
    return (1 + daily_returns.mean()) ** TRADING_DAYS - 1

def calc_sharpe_ratio(ann_return, ann_vol, risk_free=RISK_FREE_RATE):
    return (ann_return - risk_free) / ann_vol

def calc_max_drawdown(cumulative_returns):
    wealth_index = 1 + cumulative_returns
    prev_peaks = wealth_index.cummax()
    drawdown = (wealth_index - prev_peaks) / prev_peaks
    return drawdown

def build_equal_weight_portfolio(daily_returns, exclude_col):
    stock_cols = [c for c in daily_returns.columns if c != exclude_col]
    weights = np.repeat(1 / len(stock_cols), len(stock_cols))
    portfolio_returns = daily_returns[stock_cols].dot(weights)
    return portfolio_returns.rename("PORTFOLIO")

if __name__ == "__main__":
    prices = load_prices(INPUT_PATH)
    daily_returns = calc_daily_returns(prices)

    portfolio_returns = build_equal_weight_portfolio(daily_returns, BENCHMARK_COL)
    combined_returns = daily_returns.join(portfolio_returns)

    cumulative = calc_cumulative_returns(combined_returns)

    ann_return = calc_annualized_return(combined_returns)
    ann_vol = calc_annualized_volatility(combined_returns)
    sharpe = calc_sharpe_ratio(ann_return, ann_vol)

    summary = pd.DataFrame({
        "Annualized Return": ann_return,
        "Annualized Volatility": ann_vol,
        "Sharpe Ratio": sharpe
    })

    stock_cols = [c for c in daily_returns.columns if c != BENCHMARK_COL]
    correlation = daily_returns[stock_cols].corr()

    drawdown = calc_max_drawdown(cumulative[["PORTFOLIO", BENCHMARK_COL]])

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    cumulative.to_csv(f"{OUTPUT_DIR}/cumulative_returns.csv")
    summary.to_csv(f"{OUTPUT_DIR}/summary_stats.csv")
    correlation.to_csv(f"{OUTPUT_DIR}/correlation_matrix.csv")
    drawdown.to_csv(f"{OUTPUT_DIR}/drawdown.csv")
    daily_returns.to_csv(f"{OUTPUT_DIR}/daily_returns.csv")

    print("=== Summary Stats ===")
    print(summary.round(4))
    print("\nSaved 5 CSVs to ../data/")