# 🌱 Plant Disease Detection AI

A modern web application that uses artificial intelligence to detect plant diseases from images. Built with Flask, TensorFlow, and a pre-trained Convolutional Neural Network (CNN) model.

## ✨ Features

- **AI-Powered Detection**: Uses a pre-trained CNN model to identify plant diseases
- **Modern Web Interface**: Beautiful, responsive design with drag-and-drop functionality
- **Real-time Analysis**: Get instant results with confidence scores
- **Comprehensive Disease Info**: Detailed descriptions, symptoms, and treatment recommendations
- **Multiple Plant Types**: Supports Tomato, Potato, and Bell Pepper plants
- **17 Disease Categories**: Including healthy plant detection

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Your trained model file (`plant_disease_model.h5`)
- Class names file (`class_names.txt`)

### Installation

1. **Clone or download the project files**
   ```bash
   # Make sure you have these files in your project directory:
   - app.py
   - plant_disease_model.h5
   - class_names.txt
   - requirements.txt
   - templates/ (folder with HTML files)
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:5000`

## 📁 Project Structure

```
plant-disease-detection/
├── app.py                          # Main Flask application
├── plant_disease_model.h5          # Pre-trained TensorFlow model
├── class_names.txt                 # Disease class names
├── requirements.txt                # Python dependencies
├── templates/                      # HTML templates
│   ├── index.html                 # Main page
│   └── about.html                 # About page
├── uploads/                        # Temporary upload directory (auto-created)
└── README.md                       # This file
```

## 🔧 Configuration

The app automatically loads your model and class names from the current directory. Make sure:

- `plant_disease_model.h5` is in the same directory as `app.py`
- `class_names.txt` is in the same directory as `app.py`
- The model expects 64x64 pixel RGB images as input

## 📊 Supported Diseases

### 🍅 Tomato Plants
- Bacterial Spot
- Early Blight
- Late Blight
- Leaf Mold
- Septoria Leaf Spot
- Spider Mites
- Target Spot
- Yellow Leaf Curl Virus
- Mosaic Virus
- Healthy (No Disease)

### 🥔 Potato Plants
- Early Blight
- Late Blight
- Healthy (No Disease)

### 🫑 Bell Pepper Plants
- Bacterial Spot
- Healthy (No Disease)

## 🎯 How to Use

1. **Upload an Image**
   - Click the upload area or drag and drop an image
   - Supported formats: PNG, JPG, JPEG, GIF
   - Maximum file size: 16MB

2. **AI Analysis**
   - The system automatically processes your image
   - Uses the CNN model to detect disease patterns

3. **Get Results**
   - View the detected disease with confidence score
   - Read detailed information about symptoms and treatment
   - Understand the severity level

## 🛠️ Technical Details

### Model Architecture
- **Type**: Convolutional Neural Network (CNN)
- **Input**: 64x64 RGB images
- **Output**: 17 disease classes
- **Framework**: TensorFlow/Keras

### Backend
- **Framework**: Flask (Python)
- **Image Processing**: PIL/Pillow
- **AI**: TensorFlow for model inference

### Frontend
- **HTML5/CSS3**: Modern, responsive design
- **Bootstrap 5**: UI framework
- **JavaScript**: Interactive features and AJAX
- **Font Awesome**: Icons

## 🔍 API Endpoints

- `GET /` - Main application page
- `GET /about` - About page
- `POST /predict` - Disease prediction endpoint
- `GET /api/classes` - List all supported disease classes

## 📱 Browser Compatibility

- Chrome (recommended)
- Firefox
- Safari
- Edge
- Mobile browsers (responsive design)

## 🚨 Troubleshooting

### Common Issues

1. **Model not loading**
   - Ensure `plant_disease_model.h5` is in the correct directory
   - Check file permissions

2. **Dependencies not found**
   - Run `pip install -r requirements.txt`
   - Check Python version (3.8+ required)

3. **Port already in use**
   - Change port in `app.py` line: `app.run(port=5001)`
   - Or kill the process using port 5000

4. **Memory issues**
   - The model loads into memory on startup
   - Ensure sufficient RAM (2GB+ recommended)

### Error Messages

- **"Model not loaded"**: Check model file exists and is readable
- **"File size too large"**: Reduce image size (max 16MB)
- **"Invalid file type"**: Use supported image formats only

## 🔒 Security Notes

- File uploads are validated for type and size
- Uploaded files are automatically deleted after processing
- No persistent storage of user images
- Model files should be kept secure

## 📈 Performance Tips

- Use clear, well-lit images for better accuracy
- Ensure the plant leaf is the main focus
- Avoid shadows or reflections
- Use images with good contrast

## 🤝 Contributing

This is a demonstration project. For production use:

1. Implement proper error handling
2. Add user authentication
3. Include logging and monitoring
4. Add rate limiting
5. Implement proper security measures

## 📄 License

This project is for educational and research purposes. The AI model is trained on the PlantVillage dataset.

## 🙏 Acknowledgments

- PlantVillage dataset contributors
- TensorFlow development team
- Flask framework developers
- Plant pathology research community

## 📞 Support

For technical issues or questions:
1. Check the troubleshooting section above
2. Verify all files are in the correct locations
3. Ensure Python and dependencies are properly installed
4. Check console output for error messages

---

**Note**: This application is designed for educational and research purposes. For commercial agricultural decisions, please consult with certified plant pathologists and agricultural experts.



