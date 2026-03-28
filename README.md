# 📈 Nifty 50 Momentum Strategy

![Python](https://img.shields.io/badge/Python-3.8+-blue) ![License](https://img.shields.io/badge/license-MIT-green)

A long-short momentum trading strategy backtested on Nifty 50 stocks from 2015–2025. Goes long on the top 10 momentum stocks and short on the bottom 10, benchmarked against the Nifty 50 index.

## Overview

Two versions are included:

- **v1 — Monthly rebalancing** (`momentum_v1.py`): Uses 3-month rolling log returns on monthly close prices to rank momentum.
- **v2 — Daily signals with EMA** (`momentum_v2.py`): Uses a combination of EMA and simple moving average on daily prices for more precise signal generation.

## Strategy Logic

- **Universe**: All 50 Nifty 50 constituents
- **Signal**: Rank stocks by momentum score each period
- **Long**: Top 10 ranked stocks | **Short**: Bottom 10 ranked stocks
- Returns calculated as log returns; ranks are shifted by 1 period (no lookahead bias)
- **Benchmark**: Nifty 50 index (`^NSEI`)

## Performance Metrics

| Metric | Description |
|---|---|
| CAGR | Annualised compounded return |
| Sharpe Ratio | Risk-adjusted return (annualised) |
| Max Drawdown | Worst peak-to-trough loss |
| Win Rate | % of profitable periods |

## Requirements
```
pip install pandas numpy yfinance matplotlib
```

## Usage
```bash
git clone https://github.com/your-username/nifty-momentum-strategy
cd nifty-momentum-strategy

python momentum_v1.py   # Monthly version
python momentum_v2.py   # Daily EMA version
```

## File Structure
```
nifty-momentum-strategy/
├── momentum_v1.py     # Monthly rebalancing
├── momentum_v2.py     # Daily EMA-based (improved)
└── README.md
```

## Disclaimer

For educational purposes only. Not financial advice. Past backtest performance does not guarantee future results.
