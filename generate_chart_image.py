import pandas as pd
import matplotlib.pyplot as plt
import os

# Read the sample data
df = pd.read_csv('sample_stock_data.csv')
df['Date'] = pd.to_datetime(df['Date'])
df.set_index('Date', inplace=True)

# Create a chart image similar to what a user might upload
plt.figure(figsize=(12, 6), facecolor='white')
plt.plot(df.index, df['Close'], color='blue', linewidth=2)
plt.title('Sample Stock Chart', fontsize=16)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Price', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()

# Save as image
plt.savefig('sample_chart.png', dpi=100)
print("Created sample_chart.png")
