#!/usr/bin/env python3
"""
Test script for Plant Disease Detection App
This script tests if the app can start and load the model properly
"""

import os
import sys
import requests
import time
from pathlib import Path

def test_model_files():
    """Test if required model files exist"""
    print("🔍 Checking required files...")
    
    required_files = [
        'plant_disease_model.h5',
        'class_names.txt',
        'app.py'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
        else:
            print(f"✅ {file} - Found")
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    
    return True

def test_model_loading():
    """Test if the model can be loaded"""
    print("\n🧠 Testing model loading...")
    
    try:
        # Import and test model loading
        import tensorflow as tf
        from tensorflow.keras.models import load_model
        
        model_path = 'plant_disease_model.h5'
        model = load_model(model_path)
        print(f"✅ Model loaded successfully")
        print(f"   - Model type: {type(model)}")
        print(f"   - Input shape: {model.input_shape}")
        print(f"   - Output shape: {model.output_shape}")
        
        # Test class names
        with open('class_names.txt', 'r') as f:
            class_names = [line.strip() for line in f.readlines()]
        print(f"✅ Class names loaded: {len(class_names)} classes")
        
        return True
        
    except Exception as e:
        print(f"❌ Error loading model: {e}")
        return False

def test_flask_imports():
    """Test if Flask and other dependencies can be imported"""
    print("\n📦 Testing dependencies...")
    
    try:
        import flask
        import numpy
        from PIL import Image
        print("✅ All required packages can be imported")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_app_startup():
    """Test if the Flask app can start"""
    print("\n🚀 Testing app startup...")
    
    try:
        # Import the app
        from app import app
        
        # Test if app object is created
        if hasattr(app, 'route'):
            print("✅ Flask app object created successfully")
            return True
        else:
            print("❌ App object doesn't have expected Flask attributes")
            return False
            
    except Exception as e:
        print(f"❌ Error creating app: {e}")
        return False

def main():
    """Main test function"""
    print("🌱 Plant Disease Detection App - System Test")
    print("=" * 50)
    
    tests = [
        ("File Check", test_model_files),
        ("Dependencies", test_flask_imports),
        ("Model Loading", test_model_loading),
        ("App Creation", test_app_startup)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your app is ready to run.")
        print("\nTo start the app, run:")
        print("   python app.py")
        print("\nThen open http://localhost:5000 in your browser")
    else:
        print("⚠️  Some tests failed. Please check the issues above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())



