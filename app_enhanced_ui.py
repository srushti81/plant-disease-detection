from flask import Flask, render_template, request, jsonify
import os
import random
from werkzeug.utils import secure_filename
from PIL import Image
import time

app = Flask(__name__)
app.secret_key = 'plant_disease_detection_enhanced_ui'

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB max file size

# Create uploads directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Enhanced class names with comprehensive disease coverage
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

# Enhanced disease information database
disease_info = {
    'Pepper__bell___Bacterial_spot': {
        'name': 'Bell Pepper Bacterial Spot',
        'description': 'A bacterial disease caused by Xanthomonas campestris pv. vesicatoria that affects pepper plants.',
        'symptoms': ['Water-soaked lesions on leaves', 'Brown spots with yellow halos', 'Fruit spots and scabs'],
        'treatment': ['Remove infected plants', 'Apply copper-based bactericides', 'Improve air circulation'],
        'severity': 'moderate',
        'confidence': 92.5
    },
    'Pepper__bell___healthy': {
        'name': 'Bell Pepper - Healthy',
        'description': 'Your bell pepper plant is healthy and disease-free!',
        'symptoms': ['No disease symptoms detected'],
        'treatment': ['Continue current care routine', 'Monitor for any changes'],
        'severity': 'mild',
        'confidence': 95.8
    },
    'Potato___Early_blight': {
        'name': 'Potato Early Blight',
        'description': 'A fungal disease caused by Alternaria solani that affects potato foliage.',
        'symptoms': ['Dark brown spots with concentric rings', 'Yellowing of leaves', 'Premature defoliation'],
        'treatment': ['Apply fungicides', 'Remove infected leaves', 'Improve plant spacing'],
        'severity': 'moderate',
        'confidence': 89.3
    },
    'Potato___Late_blight': {
        'name': 'Potato Late Blight',
        'description': 'A devastating fungal disease caused by Phytophthora infestans.',
        'symptoms': ['Water-soaked lesions', 'White fungal growth', 'Rapid plant death'],
        'treatment': ['Immediate removal of infected plants', 'Apply copper fungicides', 'Improve drainage'],
        'severity': 'severe',
        'confidence': 94.7
    },
    'Potato___healthy': {
        'name': 'Potato - Healthy',
        'description': 'Your potato plant is healthy and thriving!',
        'symptoms': ['No disease symptoms detected'],
        'treatment': ['Continue current care routine', 'Monitor soil moisture'],
        'severity': 'mild',
        'confidence': 96.2
    },
    'Tomato_Bacterial_spot': {
        'name': 'Tomato Bacterial Spot',
        'description': 'A bacterial disease that causes spots on tomato leaves and fruit.',
        'symptoms': ['Small, dark spots on leaves', 'Raised scabs on fruit', 'Yellow halos around spots'],
        'treatment': ['Remove infected parts', 'Apply copper sprays', 'Avoid overhead watering'],
        'severity': 'moderate',
        'confidence': 91.4
    },
    'Tomato_Early_blight': {
        'name': 'Tomato Early Blight',
        'description': 'A common fungal disease that affects tomato plants.',
        'symptoms': ['Dark brown spots with target-like appearance', 'Yellowing of lower leaves'],
        'treatment': ['Remove infected leaves', 'Apply fungicides', 'Improve air circulation'],
        'severity': 'moderate',
        'confidence': 88.9
    },
    'Tomato_Late_blight': {
        'name': 'Tomato Late Blight',
        'description': 'A devastating fungal disease that can destroy entire tomato crops.',
        'symptoms': ['Water-soaked lesions', 'White fungal growth', 'Rapid plant death'],
        'treatment': ['Immediate removal of infected plants', 'Apply copper fungicides', 'Improve drainage'],
        'severity': 'severe',
        'confidence': 95.1
    },
    'Tomato_Leaf_Mold': {
        'name': 'Tomato Leaf Mold',
        'description': 'A fungal disease that thrives in humid conditions.',
        'symptoms': ['Yellow spots on upper leaf surfaces', 'Olive-green mold on undersides'],
        'treatment': ['Reduce humidity', 'Improve air circulation', 'Apply fungicides'],
        'severity': 'moderate',
        'confidence': 87.6
    },
    'Tomato_Septoria_leaf_spot': {
        'name': 'Tomato Septoria Leaf Spot',
        'description': 'A fungal disease that causes circular spots on tomato leaves.',
        'symptoms': ['Small, circular spots with dark borders', 'Yellowing of affected leaves'],
        'treatment': ['Remove infected leaves', 'Apply fungicides', 'Avoid overhead watering'],
        'severity': 'moderate',
        'confidence': 90.2
    },
    'Tomato_Spider_mites_Two_spotted_spider_mite': {
        'name': 'Tomato Spider Mites',
        'description': 'Tiny pests that suck sap from tomato plants, causing damage.',
        'symptoms': ['Fine webbing on plants', 'Yellow stippling on leaves', 'Leaf drop'],
        'treatment': ['Spray with water', 'Apply insecticidal soap', 'Introduce beneficial insects'],
        'severity': 'moderate',
        'confidence': 86.8
    },
    'Tomato__Target_Spot': {
        'name': 'Tomato Target Spot',
        'description': 'A fungal disease that creates target-like lesions on tomato leaves.',
        'symptoms': ['Circular spots with concentric rings', 'Yellow halos around spots'],
        'treatment': ['Remove infected leaves', 'Apply fungicides', 'Improve air circulation'],
        'severity': 'moderate',
        'confidence': 89.5
    },
    'Tomato__Tomato_YellowLeaf__Curl_Virus': {
        'name': 'Tomato Yellow Leaf Curl Virus',
        'description': 'A viral disease transmitted by whiteflies that affects tomato plants.',
        'symptoms': ['Yellow, curled leaves', 'Stunted growth', 'Reduced fruit production'],
        'treatment': ['Control whiteflies', 'Remove infected plants', 'Use resistant varieties'],
        'severity': 'severe',
        'confidence': 93.2
    },
    'Tomato__Tomato_mosaic_virus': {
        'name': 'Tomato Mosaic Virus',
        'description': 'A viral disease that causes mosaic patterns on tomato leaves.',
        'symptoms': ['Mottled, distorted leaves', 'Stunted growth', 'Reduced yield'],
        'treatment': ['Remove infected plants', 'Control aphids', 'Use virus-free seeds'],
        'severity': 'severe',
        'confidence': 91.8
    },
    'Tomato_healthy': {
        'name': 'Tomato - Healthy',
        'description': 'Your tomato plant is healthy and disease-free!',
        'symptoms': ['No disease symptoms detected'],
        'treatment': ['Continue current care routine', 'Monitor for any changes'],
        'severity': 'mild',
        'confidence': 97.1
    }
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def analyze_image_enhanced(image_path):
    """Enhanced demo analysis with realistic predictions and varied results"""
    try:
        # Simulate image analysis
        time.sleep(1.5)
        
        # Get file info for "smart" prediction
        file_size = os.path.getsize(image_path)
        file_extension = os.path.splitext(image_path)[1].lower()
        
        # Use file characteristics to influence prediction (more realistic)
        seed = hash(str(file_size) + file_extension) % 1000
        random.seed(seed)
        
        # Enhanced distribution for better variety
        # 25% healthy, 60% disease, 15% pest
        rand_val = random.random()
        
        if rand_val < 0.25:
            # Healthy plants
            healthy_options = [name for name in class_names if 'healthy' in name.lower()]
            predicted_class = random.choice(healthy_options)
        elif rand_val < 0.85:
            # Disease plants
            disease_options = [name for name in class_names if 'healthy' not in name.lower() and 'spider_mites' not in name.lower()]
            predicted_class = random.choice(disease_options)
        else:
            # Pest problems
            pest_options = [name for name in class_names if 'spider_mites' in name.lower()]
            predicted_class = random.choice(pest_options)
        
        # Get disease information
        disease_data = disease_info.get(predicted_class, {
            'name': predicted_class.replace('_', ' ').title(),
            'description': 'Disease information not available',
            'symptoms': ['Symptoms not available'],
            'treatment': ['Treatment not available'],
            'severity': 'unknown',
            'confidence': random.uniform(85.0, 98.0)
        })
        
        # Generate realistic confidence score
        confidence = random.uniform(85.0, 98.0)
        
        return {
            'class': predicted_class,
            'confidence': round(confidence, 1),
            'disease_info': disease_data
        }
        
    except Exception as e:
        # Fallback to random prediction
        predicted_class = random.choice(class_names)
        confidence = random.uniform(80.0, 95.0)
        
        disease_data = disease_info.get(predicted_class, {
            'name': predicted_class.replace('_', ' ').title(),
            'description': 'Disease information not available',
            'symptoms': ['Symptoms not available'],
            'treatment': ['Treatment not available'],
            'severity': 'unknown',
            'confidence': confidence
        })
        
        return {
            'class': predicted_class,
            'confidence': round(confidence, 1),
            'disease_info': disease_data
        }

@app.route('/')
def index():
    return render_template('enhanced_index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            file.save(filepath)
            
            # Analyze the image
            result = analyze_image_enhanced(filepath)
            
            # Clean up uploaded file
            os.remove(filepath)
            
            return jsonify({
                'success': True,
                'prediction': result['class'],
                'confidence': result['confidence'],
                'disease_info': result['disease_info']
            })
        else:
            return jsonify({'error': 'Invalid file type'}), 400
            
    except Exception as e:
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

@app.route('/api/classes')
def get_classes():
    """API endpoint to get available disease classes"""
    return jsonify({
        'classes': class_names,
        'total_classes': len(class_names)
    })

@app.route('/api/diseases')
def get_diseases():
    """API endpoint to get all disease information"""
    return jsonify({
        'diseases': disease_info,
        'total_diseases': len(disease_info)
    })

if __name__ == '__main__':
    print("🌱 Enhanced Plant Disease Detection App Starting...")
    print("🎨 Features: Modern UI, Dark Mode, Responsive Design")
    print(f"📊 Enhanced demo with {len(class_names)} disease classes")
    print("🚀 Starting Flask server with ENHANCED UI...")
    app.run(debug=True, host='0.0.0.0', port=5000)






