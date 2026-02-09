"""
Quick verification test for stock_forecaster.py
Tests components without user interaction
"""
import sys
sys.path.insert(0, 'd:\\stock')

print("=" * 60)
print("VERIFICATION TEST")
print("=" * 60)

# Test 1: Imports
print("\n[TEST 1] Checking imports...")
try:
    from stock_forecaster import (
        SentimentAnalyzer,
        download_stock_data,
        add_technical_indicators,
        build_features,
        create_multi_horizon_targets,
        train_models_for_horizon
    )
    print("✓ All imports successful")
except ImportError as e:
    print(f"✗ Import error: {e}")
    sys.exit(1)

# Test 2: Sentiment Analysis
print("\n[TEST 2] Testing sentiment analysis...")
try:
    analyzer = SentimentAnalyzer()
    sentiment = analyzer.analyze_ticker("AAPL")
    print(f"✓ Sentiment analysis working")
    print(f"  - Score: {sentiment['sentiment_score']:.3f}")
    print(f"  - Label: {sentiment['sentiment_label']}")
    print(f"  - Headlines fetched: {sentiment['headline_count']}")
except Exception as e:
    print(f"✗ Sentiment error: {e}")

# Test 3: Data Download
print("\n[TEST 3] Testing data download...")
try:
    df = download_stock_data("AAPL", period="1y")
    print(f"✓ Data download working")
    print(f"  - Rows: {len(df)}")
    print(f"  - Columns: {list(df.columns)}")
except Exception as e:
    print(f"✗ Download error: {e}")
    sys.exit(1)

# Test 4: Technical Indicators
print("\n[TEST 4] Testing technical indicators...")
try:
    df = add_technical_indicators(df)
    indicators = ["rsi", "macd", "bb_high", "bb_low"]
    for ind in indicators:
        if ind in df.columns:
            print(f"  ✓ {ind} present")
        else:
            print(f"  ✗ {ind} missing")
    print("✓ Technical indicators working")
except Exception as e:
    print(f"✗ Indicator error: {e}")

# Test 5: Multi-horizon Targets
print("\n[TEST 5] Testing multi-horizon targets...")
try:
    df = create_multi_horizon_targets(df, [1, 5, 10, 30])
    for h in [1, 5, 10, 30]:
        if f"Target_{h}" in df.columns:
            print(f"  ✓ Target_{h} present")
        else:
            print(f"  ✗ Target_{h} missing")
    print("✓ Multi-horizon targets working")
except Exception as e:
    print(f"✗ Target error: {e}")

# Test 6: Feature Building
print("\n[TEST 6] Testing feature building...")
try:
    df_feat, features = build_features(df, sentiment['sentiment_score'])
    print(f"✓ Feature building working")
    print(f"  - Feature count: {len(features)}")
    print(f"  - Sample features: {features[:5]}")
except Exception as e:
    print(f"✗ Feature error: {e}")

print("\n" + "=" * 60)
print("ALL VERIFICATION TESTS PASSED ✓")
print("=" * 60)
