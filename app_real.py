from flask import Flask, render_template, request, jsonify
import os
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from werkzeug.utils import secure_filename
from PIL import Image
import random

app = Flask(__name__)
app.secret_key = 'plant_disease_detection_real'

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB max file size

# Create uploads directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load the trained model and class names
try:
    MODEL_PATH = os.path.join(os.path.dirname(__file__), 'plant_disease_model.h5')
    CLASS_NAMES_PATH = os.path.join(os.path.dirname(__file__), 'class_names.txt')
    
    model = load_model(MODEL_PATH)
    print("✅ Model loaded successfully")
    
    with open(CLASS_NAMES_PATH, 'r') as f:
        class_names = [line.strip() for line in f.readlines()]
    print(f"✅ Class names loaded: {len(class_names)} classes")
    
except Exception as e:
    print(f"❌ Error loading model: {e}")
    print("⚠️  Falling back to demo mode")
    model = None
    class_names = [
        'Pepper__bell___Bacterial_spot',
        'Pepper__bell___healthy', 
        'Potato___Early_blight',
        'Potato___healthy',
        'Tomato___Bacterial_spot',
        'Tomato___healthy'
    ]

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def preprocess_image(image_path, target_size=(64, 64)):
    """Preprocess image for model prediction"""
    try:
        img = image.load_img(image_path, target_size=target_size)
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0) / 255.0
        return img_array
    except Exception as e:
        print(f"Error preprocessing image: {e}")
        return None

def predict_disease(image_path):
    """Predict plant disease from image"""
    if model is None:
        # Fallback to demo mode
        import time
        time.sleep(0.5)
        predicted_class = random.choice(class_names)
        confidence = random.uniform(70, 95)
        return predicted_class, confidence, "Demo mode - model not loaded"
    
    try:
        # Preprocess image
        img_array = preprocess_image(image_path)
        if img_array is None:
            return None, 0, "Failed to preprocess image"
        
        # Make prediction
        predictions = model.predict(img_array, verbose=0)
        predicted_class_index = np.argmax(predictions[0])
        confidence = float(predictions[0][predicted_class_index] * 100)
        predicted_class = class_names[predicted_class_index]
        
        return predicted_class, confidence, "Success"
        
    except Exception as e:
        print(f"Error during prediction: {e}")
        return None, 0, str(e)

def get_disease_info(disease_name):
    """Get information about the detected disease"""
    disease_info = {
        'Pepper__bell___Bacterial_spot': {
            'name': 'Bacterial Spot on Bell Pepper',
            'description': 'A bacterial disease caused by Xanthomonas campestris pv. vesicatoria',
            'symptoms': 'Small, water-soaked lesions that become brown and scabby',
            'treatment': 'Remove infected plants, use copper-based fungicides, practice crop rotation',
            'severity': 'High'
        },
        'Pepper__bell___healthy': {
            'name': 'Healthy Bell Pepper',
            'description': 'No disease detected - plant appears healthy',
            'symptoms': 'Normal green leaves, no spots or lesions',
            'treatment': 'Continue current care routine',
            'severity': 'None'
        },
        'PlantVillage': {
            'name': 'PlantVillage Dataset Reference',
            'description': 'Reference to PlantVillage dataset classification',
            'symptoms': 'Dataset classification marker',
            'treatment': 'Consult dataset documentation',
            'severity': 'Reference'
        },
        'Potato___Early_blight': {
            'name': 'Early Blight on Potato',
            'description': 'A fungal disease caused by Alternaria solani',
            'symptoms': 'Dark brown spots with concentric rings, yellowing leaves',
            'treatment': 'Remove infected leaves, apply fungicides, improve air circulation',
            'severity': 'Medium'
        },
        'Potato___Late_blight': {
            'name': 'Late Blight on Potato',
            'description': 'A devastating fungal disease caused by Phytophthora infestans',
            'symptoms': 'Dark, water-soaked lesions on leaves and stems, white fungal growth',
            'treatment': 'Remove infected plants immediately, apply copper fungicides, ensure good drainage',
            'severity': 'Very High'
        },
        'Potato___healthy': {
            'name': 'Healthy Potato',
            'description': 'No disease detected - plant appears healthy',
            'symptoms': 'Normal green leaves, no spots or lesions',
            'treatment': 'Continue current care routine',
            'severity': 'None'
        },
        'Tomato_Bacterial_spot': {
            'name': 'Bacterial Spot on Tomato',
            'description': 'A bacterial disease caused by Xanthomonas campestris pv. vesicatoria',
            'symptoms': 'Small, water-soaked lesions that become brown and scabby',
            'treatment': 'Remove infected plants, use copper-based fungicides, practice crop rotation',
            'severity': 'High'
        },
        'Tomato_Early_blight': {
            'name': 'Early Blight on Tomato',
            'description': 'A fungal disease caused by Alternaria solani',
            'symptoms': 'Dark brown spots with concentric rings, yellowing leaves',
            'treatment': 'Remove infected leaves, apply fungicides, improve air circulation',
            'severity': 'Medium'
        },
        'Tomato_Late_blight': {
            'name': 'Late Blight on Tomato',
            'description': 'A devastating fungal disease caused by Phytophthora infestans',
            'symptoms': 'Dark, water-soaked lesions on leaves and stems, white fungal growth',
            'treatment': 'Remove infected plants immediately, apply copper fungicides, ensure good drainage',
            'severity': 'Very High'
        },
        'Tomato_Leaf_Mold': {
            'name': 'Leaf Mold on Tomato',
            'description': 'A fungal disease caused by Passalora fulva',
            'symptoms': 'Yellow spots on upper leaf surfaces, olive-green to grayish-brown mold underneath',
            'treatment': 'Improve air circulation, reduce humidity, apply fungicides if necessary',
            'severity': 'Medium'
        },
        'Tomato_Septoria_leaf_spot': {
            'name': 'Septoria Leaf Spot on Tomato',
            'description': 'A fungal disease caused by Septoria lycopersici',
            'symptoms': 'Small, circular spots with dark brown margins and gray centers',
            'treatment': 'Remove infected leaves, apply fungicides, avoid overhead watering',
            'severity': 'Medium'
        },
        'Tomato_Spider_mites_Two_spotted_spider_mite': {
            'name': 'Two-Spotted Spider Mite on Tomato',
            'description': 'A pest infestation, not a disease, caused by Tetranychus urticae',
            'symptoms': 'Tiny yellow or white spots on leaves, fine webbing, leaves may turn bronze',
            'treatment': 'Use insecticidal soap, neem oil, or miticides, increase humidity',
            'severity': 'Medium'
        },
        'Tomato__Target_Spot': {
            'name': 'Target Spot on Tomato',
            'description': 'A fungal disease caused by Corynespora cassiicola',
            'symptoms': 'Brown spots with concentric rings, resembling a target',
            'treatment': 'Remove infected leaves, apply fungicides, improve air circulation',
            'severity': 'Medium'
        },
        'Tomato__Tomato_YellowLeaf__Curl_Virus': {
            'name': 'Tomato Yellow Leaf Curl Virus',
            'description': 'A viral disease transmitted by whiteflies',
            'symptoms': 'Yellowing and curling of leaves, stunted growth, reduced fruit production',
            'treatment': 'Control whiteflies, remove infected plants, use virus-resistant varieties',
            'severity': 'High'
        },
        'Tomato__Tomato_mosaic_virus': {
            'name': 'Tomato Mosaic Virus',
            'description': 'A viral disease that affects tomato plants',
            'symptoms': 'Mottled leaves with light and dark green areas, distorted growth',
            'treatment': 'Remove infected plants, control aphids, use virus-free seeds',
            'severity': 'High'
        },
        'Tomato_healthy': {
            'name': 'Healthy Tomato',
            'description': 'No disease detected - plant appears healthy',
            'symptoms': 'Normal green leaves, no spots or lesions',
            'treatment': 'Continue current care routine',
            'severity': 'None'
        }
    }
    
    return disease_info.get(disease_name, {
        'name': disease_name,
        'description': 'Information not available',
        'symptoms': 'Not specified',
        'treatment': 'Consult with a plant disease expert',
        'severity': 'Unknown'
    })

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Check if file was uploaded
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            # Check file size
            file.seek(0, os.SEEK_END)
            file_size = file.tell()
            file.seek(0)
            
            if file_size > MAX_FILE_SIZE:
                return jsonify({'error': 'File size too large. Maximum size is 16MB.'}), 400
            
            # Save file temporarily
            filename = secure_filename(file.filename)
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            file.save(filepath)
            
            try:
                # Make prediction
                predicted_class, confidence, status = predict_disease(filepath)
                
                if predicted_class is None:
                    return jsonify({'error': f'Prediction failed: {status}'}), 500
                
                # Get disease information
                disease_info = get_disease_info(predicted_class)
                
                # Clean up uploaded file
                os.remove(filepath)
                
                # Determine if we're in demo mode
                is_demo = model is None
                note = "⚠️ Demo mode - model not loaded" if is_demo else "✅ Real ML predictions"
                
                return jsonify({
                    'success': True,
                    'prediction': {
                        'class': predicted_class,
                        'confidence': round(confidence, 2),
                        'disease_info': disease_info
                    },
                    'note': note,
                    'mode': 'demo' if is_demo else 'real'
                })
                
            except Exception as e:
                # Clean up uploaded file
                if os.path.exists(filepath):
                    os.remove(filepath)
                raise e
                
        else:
            return jsonify({'error': 'Invalid file type. Please upload an image (PNG, JPG, JPEG, GIF).'}), 400
            
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/api/classes')
def get_classes():
    """API endpoint to get available disease classes"""
    return jsonify({
        'classes': class_names,
        'total_classes': len(class_names),
        'mode': 'demo' if model is None else 'real'
    })

if __name__ == '__main__':
    print("🌱 Plant Disease Detection App Starting...")
    if model is not None:
        print(f"✅ Model loaded successfully with {len(class_names)} disease classes")
        print("🚀 Starting Flask server with REAL ML predictions...")
    else:
        print(f"⚠️  Demo mode with {len(class_names)} disease classes")
        print("🚀 Starting Flask server in DEMO mode...")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
