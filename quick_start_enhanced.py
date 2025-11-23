#!/usr/bin/env python3
"""
🌱 Quick Start Enhanced Plant Disease Detection
Quick setup and training for comprehensive potato and bell pepper disease detection
"""

import os
import sys
import json
from pathlib import Path

def print_banner():
    """Print the application banner"""
    print("🌱" * 50)
    print("🌱 Enhanced Plant Disease Detection - Quick Start 🌱")
    print("🌱" * 50)
    print()

def create_enhanced_structure():
    """Create the enhanced dataset structure"""
    print("📁 Creating enhanced dataset structure...")
    
    # Enhanced classes with more potato and bell pepper diseases
    enhanced_classes = [
        # Bell Pepper Diseases (Enhanced)
        'Pepper__bell___Bacterial_spot',
        'Pepper__bell___Anthracnose',
        'Pepper__bell___Powdery_mildew',
        'Pepper__bell___Leaf_spot',
        'Pepper__bell___healthy',
        
        # Potato Diseases (Enhanced)
        'Potato___Early_blight',
        'Potato___Late_blight',
        'Potato___Common_scab',
        'Potato___Blackleg',
        'Potato___Ring_rot',
        'Potato___healthy',
        
        # Tomato Diseases (Enhanced)
        'Tomato_Bacterial_spot',
        'Tomato_Early_blight',
        'Tomato_Late_blight',
        'Tomato_Leaf_Mold',
        'Tomato_Septoria_leaf_spot',
        'Tomato_Spider_mites_Two_spotted_spider_mite',
        'Tomato__Target_Spot',
        'Tomato__Tomato_YellowLeaf__Curl_Virus',
        'Tomato__Tomato_mosaic_virus',
        'Tomato_healthy'
    ]
    
    # Create main dataset directory
    dataset_dir = Path("enhanced_dataset")
    dataset_dir.mkdir(exist_ok=True)
    
    # Create class directories
    for class_name in enhanced_classes:
        class_dir = dataset_dir / class_name
        class_dir.mkdir(exist_ok=True)
        print(f"✅ Created: {class_name}")
    
    # Create info file
    info = {
        "total_classes": len(enhanced_classes),
        "crops": {
            "Bell Peppers": 5,
            "Potatoes": 6,
            "Tomatoes": 10
        },
        "recommended_images_per_class": 100,
        "total_images_needed": len(enhanced_classes) * 100,
        "image_formats": ["jpg", "jpeg", "png"],
        "image_size": "64x64 pixels",
        "notes": [
            "Place training images in respective class folders",
            "Aim for 100+ images per class for best results",
            "Ensure images are clear and show the disease clearly",
            "Balance healthy vs diseased images"
        ]
    }
    
    with open(dataset_dir / "dataset_info.json", "w") as f:
        json.dump(info, f, indent=2)
    
    print(f"\n🎯 Enhanced dataset structure created!")
    print(f"📁 Location: {dataset_dir.absolute()}")
    print(f"📊 Total classes: {len(enhanced_classes)}")
    print(f"🖼️ Images needed: {len(enhanced_classes) * 100}")
    
    return dataset_dir

def show_data_sources():
    """Show where to find training data"""
    print("\n🌐 **Where to Find Training Images:**")
    print("=" * 50)
    
    sources = [
        ("🌱 PlantVillage Dataset", "plantvillage.org", "54,305 images across 38 classes"),
        ("📊 Kaggle Datasets", "kaggle.com/datasets", "Search: 'plant disease detection'"),
        ("🔬 Papers with Code", "paperswithcode.com", "Academic datasets and papers"),
        ("🌾 Agricultural Extensions", "University websites", "Local agricultural departments"),
        ("🏛️ Government Sites", "USDA, agricultural ministries", "Official disease guides")
    ]
    
    for name, url, description in sources:
        print(f"{name}")
        print(f"   📍 {url}")
        print(f"   💡 {description}")
        print()

def show_next_steps():
    """Show the next steps"""
    print("🚀 **Next Steps:**")
    print("=" * 30)
    
    steps = [
        "1. 📁 Dataset structure is ready in 'enhanced_dataset/' folder",
        "2. 🖼️ Download training images from sources above",
        "3. 📂 Place images in respective class folders",
        "4. 🧠 Run: python enhanced_training.py",
        "5. 🎯 Train your enhanced model!",
        "6. 🧪 Test with new plant images"
    ]
    
    for step in steps:
        print(f"   {step}")
    
    print(f"\n💡 **Pro Tip**: Start with 50 images per class, then expand!")
    print(f"🎯 **Goal**: 100+ images per class for best results")

def main():
    """Main function"""
    print_banner()
    
    # Create enhanced structure
    dataset_dir = create_enhanced_structure()
    
    # Show data sources
    show_data_sources()
    
    # Show next steps
    show_next_steps()
    
    print("\n" + "🌱" * 50)
    print("🎉 You're all set to enhance your plant disease detection model!")
    print("🌱" * 50)

if __name__ == "__main__":
    main()






