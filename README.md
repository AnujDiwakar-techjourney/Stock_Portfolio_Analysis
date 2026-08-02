# Stock Market Portfolio Analysis

An end-to-end analysis of an equal-weighted 5-stock portfolio vs the Nifty 50 benchmark,
covering returns, risk (volatility, Sharpe ratio, drawdown), and diversification (correlation).
Built with Python for data processing and Power BI for the interactive dashboard.

## Business Question
Would an equal-weighted portfolio of 5 large-cap stocks have outperformed the Nifty 50
over the last 5 years — and how much additional risk did that outperformance carry?

## Tech Stack
- **Python** (yfinance, pandas, numpy) — data collection & financial calculations
- **Power BI** — interactive dashboard
- **Matplotlib/Seaborn** — quick exploratory charts

## Project Structure
Stock_Portfolio_Analysis/
├── data/ # Generated CSVs (prices, returns, metrics)
├── scripts/
│ ├── 01_fetch_data.py # Pulls historical prices via yfinance
│ ├── 02_analysis.py # Returns, volatility, Sharpe ratio, drawdown, correlation
│ └── 03_visualize.py # Quick matplotlib sanity-check charts
├── dashboard/
│ └── portfolio_dashboard.pbix
├── outputs/ # Charts and dashboard screenshots
├── requirements.txt
└── README.md

## How to Run
```bash
git clone https://github.com/<AnujDiwakar-techjourney>/Stock_Portfolio_Analysis.git
cd Stock_Portfolio_Analysis
python -m venv venv
source venv/Scripts/activate   # Git Bash on Windows
pip install -r requirements.txt

cd scripts
python 01_fetch_data.py
python 02_analysis.py
python 03_visualize.py
```

Then open `dashboard/portfolio_dashboard.pbix` in Power BI Desktop to explore the interactive dashboard.

## Key Metrics Calculated
- **Annualized Return** — average yearly return per stock and portfolio
- **Annualized Volatility** — risk, as standard deviation of returns (annualized)
- **Sharpe Ratio** — return earned per unit of risk taken
- **Max Drawdown** — largest peak-to-trough decline
- **Correlation Matrix** — diversification benefit across holdings

## Dashboard
The Power BI dashboard includes 4 pages:
1. **Overview** — Portfolio vs Nifty 50 cumulative return line chart, with a date-range slicer
2. **Risk** — Annualized volatility & Sharpe ratio by stock (bar charts)
3. **Diversification** — Correlation heatmap across the 5 stocks
4. **Drawdown** — Portfolio vs benchmark drawdown, including the 2020 COVID crash

![Dashboard Overview](outputs/dashboard_overview.png)

## Key Finding
An equal-weighted portfolio of 5 large-cap Indian stocks (Reliance, TCS, Infosys, HDFC Bank,
ICICI Bank) outperformed the Nifty 50 by 2.2 percentage points annually (17.78% vs 15.58%)
over 2020–2025, while also achieving a higher Sharpe ratio (0.593 vs 0.529) — indicating the
outperformance was earned efficiently rather than through excess risk-taking. The portfolio's
volatility (19.88%) remained close to the benchmark's (18.09%) despite holding individually
riskier stocks, demonstrating a real diversification benefit.

## Individual Stock Performance
| Stock | Annualized Return | Volatility | Sharpe Ratio |
|---|---|---|---|
| ICICI Bank | 22.83% | 29.72% | 0.566 |
| Infosys | 21.79% | 27.41% | 0.576 |
| Reliance | 19.68% | 28.27% | 0.484 |
| TCS | 12.65% | 23.77% | 0.280 |
| HDFC Bank | 12.37% | 25.68% | 0.248 |
| **Portfolio** | **17.78%** | **19.88%** | **0.593** |
| Nifty 50 | 15.58% | 18.09% | 0.529 |

## Next Steps / Extensions
- Add sector-weighted or market-cap-weighted portfolio comparison
- Backtest a quarterly rebalancing strategy
- Add a price forecasting model (ARIMA/Prophet) as a stretch goal

## Author
Anuj Diwakar —>  [anujdiwakar745@gmail.com]
