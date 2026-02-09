
import requests
import json
import time

BASE_URL = "http://localhost:5000"

def test_server():
    print("Checking server health...")
    try:
        # 1. Health check (or root)
        resp = requests.get(BASE_URL + "/")
        print(f"Root endpoint: {resp.status_code}")
    except Exception as e:
        print(f"Root endpoint failed: {e}")
        return

    print("\nTesting /api/analyze (Expect Crash?)...")
    try:
        # 2. Simple analysis request
        payload = {"ticker": "AAPL"}
        resp = requests.post(BASE_URL + "/api/analyze", json=payload, timeout=30)
        
        if resp.status_code == 200:
            print("Analysis Success (200)")
            data = resp.json()
            print(f"Ticker: {data.get('ticker')}")
        else:
            print(f"Analysis Failed: {resp.status_code}")
            print(resp.text[:200])
            
    except requests.exceptions.ConnectionError:
        print("CRITICAL: Connection Reset/Refused! Server likely CRASHED.")
    except Exception as e:
        print(f"Request Error: {e}")

if __name__ == "__main__":
    test_server()
