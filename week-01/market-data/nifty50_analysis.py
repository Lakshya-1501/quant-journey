# Download Nifty 50 data using yfinance: yf.download('NIFTY50.NS', start='2020-01-01') — plot with matplotlib 
# Compute: daily returns = (price_today / price_yesterday) - 1 — plot histogram of returns

import yfinance as yf
import matplotlib.pyplot as plt
import numpy as np
import os

os.makedirs("outputs", exist_ok=True)

nifty = yf.download('^NSEI', start='2020-01-01')
print("First 5 rows of data:\n")
print(nifty.head())

# Plot 1: Price chart
plt.figure(figsize=(12,6))
plt.plot(nifty.index, nifty['Close'])
plt.title('Nifty 50 Closing Prices')
plt.xlabel('Date')
plt.ylabel('Close Price')
plt.grid(True)
plt.savefig("outputs/nifty50_price.png")

# Computing Daily Returns
daily_returns = (nifty['Close'] / nifty['Close'].shift(1)) -1

# Plot 2: Histogram of Returns
plt.figure(figsize=(12,6))
plt.hist(daily_returns, bins=50)
plt.title('Histogram of Daily Returns')
plt.xlabel('Daily Return')
plt.ylabel('Frequency')
plt.grid(True)
plt.savefig("outputs/daily_returns_histogram.png")