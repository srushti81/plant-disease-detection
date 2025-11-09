from flask import Flask, render_template, request, jsonify, send_from_directory
import os
from werkzeug.utils import secure_filename
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
from datetime import datetime

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
EXPORT_FOLDER = 'exports'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(EXPORT_FOLDER, exist_ok=True)

# Load the trained model
model = load_model('plantdisease.h5')

# Disease classes
class_labels = [
    'Pepper__bell___Bacterial_spot', 'Pepper__bell___healthy',
    'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy',
    'Tomato_Bacterial_spot', 'Tomato_Early_blight', 'Tomato_Late_blight',
    'Tomato_Leaf_Mold', 'Tomato_Septoria_leaf_spot',
    'Tomato_Spider_mites_Two_spotted_spider_mite',
    'Tomato__Target_Spot', 'Tomato__Tomato_YellowLeaf__Curl_Virus',
    'Tomato__Tomato_mosaic_virus', 'Tomato_healthy'
]

# Change this to (224,224) if your model was trained on 224×224 images
TARGET_SIZE = (64, 64)

def preprocess_image(image_path, target_size=TARGET_SIZE):
    """Load and preprocess the image"""
    img = image.load_img(image_path, target_size=target_size)
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array

def predict_disease(img_path):
    """Predict plant disease"""
    img_array = preprocess_image(img_path)
    preds = model.predict(img_array)[0]
    idx = np.argmax(preds)
    confidence = float(round(preds[idx] * 100, 2))  # ✅ convert to Python float
    disease_name = class_labels[idx]
    return disease_name, confidence

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        file = request.files['file']
        if not file:
            return jsonify({'success': False, 'error': 'No file uploaded'})
        
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        disease, confidence = predict_disease(filepath)

        return jsonify({
            'success': True,
            'prediction': {
                'disease_info': {'name': disease},
                'confidence': confidence  # ✅ now JSON serializable
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/export', methods=['POST'])
def export_plan():
    data = request.get_json()
    plan_text = data.get('plan', '')
    name = data.get('name', 'plan')
    filename = f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    filepath = os.path.join(EXPORT_FOLDER, filename)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(plan_text)
    return jsonify({'success': True, 'download_url': f'/download/{filename}'})

@app.route('/download/<filename>')
def download(filename):
    return send_from_directory(EXPORT_FOLDER, filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
