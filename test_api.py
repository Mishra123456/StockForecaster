import requests
import json
import time

try:
    print("Sending request for AAPL...")
    start_time = time.time()
    response = requests.post("http://localhost:5000/api/analyze", 
                             json={"ticker": "AAPL"}, 
                             headers={"Content-Type": "application/json"})
    
    print(f"Status Code: {response.status_code}")
    print(f"Time Taken: {time.time() - start_time:.2f}s")
    
    if response.status_code == 200:
        print("Success!")
        data = response.json()
        print(f"Backtest Return: {data.get('backtest', {}).get('return_pct')}%")
        print(f"Win Rate: {data.get('backtest', {}).get('win_rate')}%")
        print(f"ADX Score: {data.get('prediction_5d', {}).get('adx_score')}")
    else:
        print("Error:")
        print(response.text)
except Exception as e:
    print(f"Request failed: {e}")
