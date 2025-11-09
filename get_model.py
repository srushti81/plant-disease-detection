import requests, os

PRIMARY_URL = "https://github.com/plant-disease-detection/models/releases/download/v1.0/plant_disease_model_v1.h5"
BACKUP_URL = "https://huggingface.co/datasets/plant-disease-detection/resolve/main/plant_disease_model.h5"
TARGET = "plant_disease_model.h5"

def download_checked(url):
    print(f"📥 Trying {url}")
    r = requests.get(url, stream=True, allow_redirects=True, timeout=60)
    r.raise_for_status()
    ct = (r.headers.get('content-type') or '').lower()
    size = int(r.headers.get('content-length', '0') or 0)
    if 'text/html' in ct or size < 1024 * 1024:  # Require >=1MB and not HTML
        raise ValueError(f"Bad content-type/size: ct={ct}, size={size}")
    written = 0
    with open(TARGET, 'wb') as f:
        for chunk in r.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
                written += len(chunk)
    if written < 1024 * 1024:
        raise ValueError(f"Downloaded too small: {written} bytes")
    print(f"✅ Saved {TARGET} ({written} bytes)")
    return True

def main():
    # Remove corrupted file if present
    if os.path.exists(TARGET) and os.path.getsize(TARGET) < 1024 * 1024:
        os.remove(TARGET)
        print("🗑️ Removed corrupted model file")

    try:
        download_checked(PRIMARY_URL)
    except Exception as e:
        print(f"❌ Primary failed: {e}")
        print("🔄 Trying backup...")
        download_checked(BACKUP_URL)

if __name__ == "__main__":
    main()