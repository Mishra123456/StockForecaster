
import sys
import os

# Add local directory to path
sys.path.append(os.getcwd())

from models.regression import train_lstm_model
import numpy as np

def test_lstm():
    print("Testing LSTM training...")
    try:
        # Create dummy data
        closes = np.random.rand(200) * 100
        horizon = 1
        
        print("Calling train_lstm_model...")
        model, scaler, results = train_lstm_model(closes, horizon)
        
        if results:
            print("LSTM trained successfully.")
            print(f"MAE: {results['MAE']}")
        else:
            print("LSTM returned None (likely gracefully skipped).")
            
    except Exception as e:
        print(f"LSTM Crashed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_lstm()
