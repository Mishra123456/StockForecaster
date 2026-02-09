import requests
import os

# Configuration
BASE_URL = 'http://localhost:5000/api'
IMAGE_FILE = 'sample_chart.png'

def test_image_upload():
    print("Testing Image Upload...")
    
    if not os.path.exists(IMAGE_FILE):
        print(f"Error: {IMAGE_FILE} not found. Run generate_chart_image.py first.")
        return

    url = f"{BASE_URL}/upload-image"
    files = {'file': open(IMAGE_FILE, 'rb')}
    
    try:
        print(f"Uploading {IMAGE_FILE} to {url}...")
        response = requests.post(url, files=files)
        
        if response.status_code == 200:
            print("\n✅ Upload Success!")
            data = response.json()
            print("\nResponse Data:")
            print(f"Ticker: {data.get('ticker')}")
            print(f"Trend: {data.get('image_analysis', {}).get('trend')}")
            print(f"Last Price: {data.get('last_price')}")
            print(f"Prediction: {data.get('prediction_5d')}")
            print("\nGenerated Files:")
            for key, path in data.get('files', {}).items():
                print(f"- {key}: {path}")
        else:
            print(f"\n❌ Upload Failed: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")

if __name__ == "__main__":
    test_image_upload()
