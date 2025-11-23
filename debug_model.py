import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import os

# Load the model
MODEL_PATH = 'plant_disease_model.h5'
CLASS_NAMES_PATH = 'class_names.txt'

try:
    model = load_model(MODEL_PATH)
    print("✅ Model loaded successfully")
    
    with open(CLASS_NAMES_PATH, 'r') as f:
        class_names = [line.strip() for line in f.readlines()]
    print(f"✅ Class names loaded: {len(class_names)} classes")
    
    # Print all class names
    print("\n📋 Available Classes:")
    for i, name in enumerate(class_names):
        print(f"{i}: {name}")
    
    # Test with random input
    print("\n🧪 Testing with random input:")
    random_input = np.random.random((1, 64, 64, 3))
    predictions = model.predict(random_input, verbose=0)
    
    print(f"Raw predictions shape: {predictions.shape}")
    print(f"Raw predictions: {predictions[0]}")
    
    # Get top 3 predictions
    top_indices = np.argsort(predictions[0])[-3:][::-1]
    print(f"\n🏆 Top 3 Predictions:")
    for i, idx in enumerate(top_indices):
        confidence = predictions[0][idx] * 100
        print(f"{i+1}. {class_names[idx]}: {confidence:.2f}%")
    
    # Check if predictions sum to 1 (should be close to 1)
    print(f"\n📊 Prediction sum: {np.sum(predictions[0]):.4f}")
    
    # Check for any NaN or infinite values
    print(f"Contains NaN: {np.isnan(predictions).any()}")
    print(f"Contains Inf: {np.isinf(predictions).any()}")
    
except Exception as e:
    print(f"❌ Error: {e}")






