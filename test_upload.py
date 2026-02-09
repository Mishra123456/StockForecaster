import requests
import json

# Test CSV upload
url = "http://localhost:5000/api/upload"
files = {'file': open('sample_stock_data.csv', 'rb')}

print("Uploading CSV file...")
response = requests.post(url, files=files)

print(f"\nStatus Code: {response.status_code}")
print(f"\nResponse:")
try:
    print(json.dumps(response.json(), indent=2))
except:
    print(response.text)

