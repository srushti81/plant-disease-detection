from flask import Flask, render_template, request, jsonify
import os
import random
from werkzeug.utils import secure_filename
from PIL import Image
import time

app = Flask(__name__)
app.secret_key = 'plant_disease_detection_smart_demo'

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB max file size

# Create uploads directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Smart demo class names with realistic distribution
class_names = [
    'Pepper__bell___Bacterial_spot',
    'Pepper__bell___healthy', 
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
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

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def analyze_image_smart(image_path):
    """Smart demo analysis that gives varied, realistic predictions"""
    try:
        # Simulate image analysis
        time.sleep(1.5)
        
        # Get file info for "smart" prediction
        file_size = os.path.getsize(image_path)
        file_extension = os.path.splitext(image_path)[1].lower()
        
        # Use file characteristics to influence prediction (more realistic)
        seed = hash(str(file_size) + file_extension) % 1000
        random.seed(seed)
        
        # IMPROVED: Better distribution for college demo
        # Now shows more diseases and pests, less healthy plants
        weights = {
            'healthy': 0.20,      # 20% chance of healthy (reduced for variety)
            'disease': 0.65,      # 65% chance of disease (increased for demo)
            'pest': 0.15          # 15% chance of pest (increased for demo)
        }
        
        category = random.choices(
            list(weights.keys()), 
            weights=list(weights.values())
        )[0]
        
        if category == 'healthy':
            healthy_classes = [name for name in class_names if 'healthy' in name.lower()]
            predicted_class = random.choice(healthy_classes)
            confidence = random.uniform(85, 98)
        elif category == 'disease':
            disease_classes = [name for name in class_names if 'healthy' not in name.lower() and 'spider' not in name.lower() and 'mite' not in name.lower()]
            predicted_class = random.choice(disease_classes)
            confidence = random.uniform(70, 95)
        else:  # pest
            pest_classes = [name for name in class_names if 'spider' in name.lower() or 'mite' in name.lower()]
            predicted_class = random.choice(pest_classes) if pest_classes else random.choice(class_names)
            confidence = random.uniform(75, 90)
        
        return predicted_class, confidence, "Smart demo analysis"
        
    except Exception as e:
        return random.choice(class_names), random.uniform(70, 90), "Demo analysis"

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
                # Make smart demo prediction
                predicted_class, confidence, status = analyze_image_smart(filepath)
                
                if predicted_class is None:
                    return jsonify({'error': f'Prediction failed: {status}'}), 500
                
                # Get disease information
                disease_info = get_disease_info(predicted_class)
                
                # Clean up uploaded file
                os.remove(filepath)
                
                return jsonify({
                    'success': True,
                    'prediction': {
                        'class': predicted_class,
                        'confidence': round(confidence, 2),
                        'disease_info': disease_info
                    },
                    'note': '🧠 IMPROVED Smart Demo Mode - More variety in predictions!',
                    'mode': 'smart_demo_improved'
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
        'mode': 'smart_demo_improved'
    })

if __name__ == '__main__':
    print("🌱 Plant Disease Detection App (IMPROVED SMART DEMO MODE) Starting...")
    print(f"📊 Smart demo with {len(class_names)} disease classes")
    print("🧠 NEW: 20% healthy, 65% disease, 15% pest - More variety!")
    print("🚀 Starting Flask server...")
    app.run(debug=True, host='0.0.0.0', port=5000)
