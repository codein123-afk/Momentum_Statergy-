import pandas as pd 
import numpy as np 
import yfinance as yf 
import matplotlib.pyplot as plt

stocks = [
"ADANIENT.NS","APOLLOHOSP.NS","ASIANPAINT.NS","AXISBANK.NS","BAJAJ-AUTO.NS","BAJFINANCE.NS",
"BAJAJFINSV.NS","BEL.NS","BHARTIARTL.NS","BPCL.NS","BRITANNIA.NS","CIPLA.NS",
"COALINDIA.NS","DRREDDY.NS","EICHERMOT.NS","GRASIM.NS","HCLTECH.NS","HDFCBANK.NS","HDFCLIFE.NS",
"HEROMOTOCO.NS","HINDALCO.NS","HINDUNILVR.NS","ICICIBANK.NS","INDUSINDBK.NS","INFY.NS",
"ITC.NS","JSWSTEEL.NS","KOTAKBANK.NS","LT.NS","M&M.NS","MARUTI.NS",
"NESTLEIND.NS","NTPC.NS","ONGC.NS","POWERGRID.NS","RELIANCE.NS","SBILIFE.NS",
"SBIN.NS","SHRIRAMFIN.NS","SUNPHARMA.NS","TATACONSUM.NS","TATAMOTORS.NS","TATASTEEL.NS",
"TCS.NS","TECHM.NS","TITAN.NS","ULTRACEMCO.NS","WIPRO.NS","LTIM.NS","ADANIPORTS.NS"]


data=yf.download(stocks,start="2015-01-01",end="2025-01-01")
prices_close=data["Close"][stocks]
prices_open=data["Open"][stocks]
montly_close=prices_close.resample('ME').last()
montly_open=prices_open.resample('ME').first()

#for momentum 
log_momentum=np.log(montly_close/montly_close.shift(1))
return_3_months=log_momentum.rolling(window=3).sum()
#print(return_3_months)

rank=return_3_months.rank(axis=1,ascending=False).shift(1)
top_10 = rank <=10
bottom_10= rank >=40
print(top_10)
log_returns=np.log(montly_close/montly_open)

long_return = log_returns.where(top_10).mean(axis=1)
short_returns = log_returns.where(bottom_10).mean(axis=1)
potfolio_returns = long_return+short_returns


potfolio_returns = potfolio_returns.fillna(0)
total_returns = np.exp(potfolio_returns).cumprod()
print(total_returns)


nifty_50=yf.download("^NSEI",start="2015-01-01",end="2025-01-01")
nifty_50_close=nifty_50["Close"].resample('ME').last()
nifty_50_log_returns=np.log(nifty_50_close/nifty_50_close.shift(1))
nifty_50_returns=(np.exp(nifty_50_log_returns)).fillna(1).cumprod()
#print(nifty_50_returns)


initial_amount=10000
invested=total_returns*10000
benchmark=nifty_50_returns*10000
benchmark = benchmark.squeeze()

#print(type(invested))
#print(type(benchmark))
#print(invested.shape)
#print(benchmark.shape)



year=len(potfolio_returns)/12
cagr = (total_returns.iloc[-1] ** (1/year)) - 1
sahrpe_ratio=(potfolio_returns.mean()/potfolio_returns.std()) * np.sqrt(12)
rolling_max = total_returns.cummax()
max_dd = ((total_returns - rolling_max) / rolling_max).min()
win_rate = (potfolio_returns > 0).sum() / len(potfolio_returns)

print(f"Total Returns: {total_returns.iloc[-1]}")
print(f"CAGR:         {cagr:.2%}")
print(f"Sharpe Ratio: {sahrpe_ratio:.2f}")
print(f"Max Drawdown: {max_dd:.2%}")
print(f"Win Rate:     {win_rate:.2%}")
print(f"Total Return: {(total_returns.iloc[-1] - 1):.2%}")

invested.plot(label="Momentum Strategy")
benchmark.plot(label="Nifty 50")
plt.axhline(y=10000, color="black", linestyle="--", label="Starting Cash")
plt.legend()
plt.xlabel("Date")
plt.ylabel("Portfolio Value (INR)")
plt.title("Momentum Strategy vs Nifty 50")
plt.grid(True)
plt.show()
