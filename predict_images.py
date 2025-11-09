import os
import math
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# ----------- Configurations -------------
MODEL_PATH = r"C:\Users\srush\.kaggle\plant_disease_model.h5"
CLASS_NAMES_PATH = r"C:\Users\srush\.kaggle\class_names.txt"
IMAGE_FOLDER = r"C:\Users\srush\.kaggle\test_images"
IMG_SIZE = (224, 224)  # replace with your model's input size
COLS = 4  # number of columns in the grid
# --------------------------------------

# Load the model
try:
    model = load_model(MODEL_PATH)
    print(" Model loaded successfully")
except Exception as e:
    print(" Error loading model:", e)
    exit()

# Load class names
try:
    with open(CLASS_NAMES_PATH, 'r') as f:
        class_names = [line.strip() for line in f.readlines()]
    print(" Class names loaded:", class_names)
except Exception as e:
    print(" Error loading class names:", e)
    exit()

# Get list of image files
img_files = [f for f in os.listdir(IMAGE_FOLDER) if f.lower().endswith(('png', 'jpg', 'jpeg'))]
if not img_files:
    print(" No images found in folder:", IMAGE_FOLDER)
    exit()
print(f" Found {len(img_files)} images:", img_files)

# Determine grid size
rows = math.ceil(len(img_files) / COLS)
plt.figure(figsize=(20, 5 * rows))

# Loop through images and predict
for i, img_file in enumerate(img_files):
    img_path = os.path.join(IMAGE_FOLDER, img_file)
    
    # Load and preprocess image
    img = image.load_img(img_path, target_size=IMG_SIZE)
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0

    # Make prediction
    pred = model.predict(img_array)
    pred_class = class_names[np.argmax(pred)]
    confidence = np.max(pred) * 100

    # Plot in grid
    plt.subplot(rows, COLS, i + 1)
    plt.imshow(img)
    plt.title(f"{pred_class} ({confidence:.1f}%)")
    plt.axis('off')

plt.tight_layout()
plt.show()
