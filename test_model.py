import tensorflow as tf
import numpy as np
from tensorflow.keras.preprocessing import image

# Load the trained model
model = tf.keras.models.load_model("plant_disease_model.h5")

# Load class names from file
with open("class_names.txt", "r") as f:
    class_names = [line.strip() for line in f]

# Path to a test image (update with your image file path)
img_path = r"C:\Users\srush\test_leaf.jpg"

# Load and preprocess the image
img = image.load_img(img_path, target_size=(64, 64))   # must match training size
img_array = image.img_to_array(img)
img_array = np.expand_dims(img_array, axis=0)  # add batch dimension
img_array = img_array / 255.0  # normalize

# Run prediction
predictions = model.predict(img_array)
predicted_class = np.argmax(predictions[0])
confidence = np.max(predictions[0])

print("Predicted class:", class_names[predicted_class])
print("Confidence:", round(confidence * 100, 2), "%")
