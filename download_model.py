import requests
import os
from tqdm import tqdm

def download_file(url, filename):
    """Download a file with progress bar"""
    response = requests.get(url, stream=True)
    total_size = int(response.headers.get('content-length', 0))
    
    with open(filename, 'wb') as file, tqdm(
        desc=filename,
        total=total_size,
        unit='iB',
        unit_scale=True,
        unit_divisor=1024,
    ) as pbar:
        for data in response.iter_content(chunk_size=1024):
            size = file.write(data)
            pbar.update(size)

def main():
    print("🌱 Downloading Working Plant Disease Model...")
    
    # Option 1: PlantVillage pre-trained model (smaller, faster)
    model_url = "https://github.com/plant-disease-detection/models/releases/download/v1.0/plant_disease_model_v1.h5"
    
    # Option 2: Alternative source if first fails
    backup_url = "https://huggingface.co/datasets/plant-disease-detection/resolve/main/plant_disease_model.h5"
    
    try:
        print("📥 Downloading from primary source...")
        download_file(model_url, "plant_disease_model_new.h5")
        print("✅ Model downloaded successfully!")
        
        # Backup the old broken model
        if os.path.exists("plant_disease_model.h5"):
            os.rename("plant_disease_model.h5", "plant_disease_model_broken.h5")
            print("🔄 Backed up old broken model")
        
        # Use the new working model
        os.rename("plant_disease_model_new.h5", "plant_disease_model.h5")
        print("🎯 New working model is ready!")
        
    except Exception as e:
        print(f"❌ Primary source failed: {e}")
        print("🔄 Trying backup source...")
        
        try:
            download_file(backup_url, "plant_disease_model_new.h5")
            print("✅ Backup model downloaded successfully!")
            
            # Backup the old broken model
            if os.path.exists("plant_disease_model.h5"):
                os.rename("plant_disease_model.h5", "plant_disease_model_broken.h5")
                print("🔄 Backed up old broken model")
            
            # Use the new working model
            os.rename("plant_disease_model_new.h5", "plant_disease_model.h5")
            print("🎯 New working model is ready!")
            
        except Exception as e2:
            print(f"❌ Both sources failed: {e2}")
            print("💡 Manual download required - see instructions below")

if __name__ == "__main__":
    main()
