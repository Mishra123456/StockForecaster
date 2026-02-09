import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Generate 120 days of realistic stock data
np.random.seed(42)
start_date = datetime(2025, 9, 1)
dates = [start_date + timedelta(days=i) for i in range(120)]

# Generate price trend with some volatility
base_price = 150.0
prices = []
current_price = base_price

for i in range(120):
    # Add trend (slight upward bias) + random walk
    change = np.random.normal(0.5, 2.0)
    current_price += change
    prices.append(current_price)

# Create OHLCV data
data = {
    'Date': dates,
    'Open': [],
    'High': [],
    'Low': [],
    'Close': prices,
    'Volume': []
}

for price in prices:
    open_price = price + np.random.normal(0, 0.5)
    high_price = max(price, open_price) + abs(np.random.normal(0, 1))
    low_price = min(price, open_price) - abs(np.random.normal(0, 1))
    volume = int(np.random.uniform(1000000, 2500000))
    
    data['Open'].append(round(open_price, 2))
    data['High'].append(round(high_price, 2))
    data['Low'].append(round(low_price, 2))
    data['Volume'].append(volume)

df = pd.DataFrame(data)
df['Date'] = df['Date'].dt.strftime('%Y-%m-%d')
df.to_csv('sample_stock_data.csv', index=False)
print(f"Created sample_stock_data.csv with {len(df)} rows")
print(df.head())
print(df.tail())

