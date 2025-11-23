import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Dense, Flatten, Dropout, BatchNormalization, GlobalAveragePooling2D
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.applications import ResNet50V2, EfficientNetB0
import matplotlib.pyplot as plt
import json

class EnhancedPlantDiseaseTrainer:
    def __init__(self):
        self.img_height = 64
        self.img_width = 64
        self.batch_size = 32
        self.epochs = 50
        self.learning_rate = 0.001
        
        # Enhanced class names with more diseases
        self.enhanced_classes = [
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
        
        self.num_classes = len(self.enhanced_classes)
        print(f"🌱 Training model for {self.num_classes} disease classes")
        
    def create_enhanced_model(self):
        """Create an enhanced CNN model with better architecture"""
        print("🏗️ Building enhanced model architecture...")
        
        # Option 1: Custom CNN (faster training, good for demo)
        model = Sequential([
            # First Convolutional Block
            Conv2D(64, (3, 3), activation='relu', input_shape=(self.img_height, self.img_width, 3)),
            BatchNormalization(),
            Conv2D(64, (3, 3), activation='relu'),
            MaxPooling2D(2, 2),
            Dropout(0.25),
            
            # Second Convolutional Block
            Conv2D(128, (3, 3), activation='relu'),
            BatchNormalization(),
            Conv2D(128, (3, 3), activation='relu'),
            MaxPooling2D(2, 2),
            Dropout(0.25),
            
            # Third Convolutional Block
            Conv2D(256, (3, 3), activation='relu'),
            BatchNormalization(),
            Conv2D(256, (3, 3), activation='relu'),
            MaxPooling2D(2, 2),
            Dropout(0.25),
            
            # Flatten and Dense Layers
            Flatten(),
            Dense(512, activation='relu'),
            BatchNormalization(),
            Dropout(0.5),
            Dense(256, activation='relu'),
            Dropout(0.3),
            Dense(self.num_classes, activation='softmax')
        ])
        
        # Compile the model
        model.compile(
            optimizer=Adam(learning_rate=self.learning_rate),
            loss='categorical_crossentropy',
            metrics=['accuracy', 'top_3_accuracy']
        )
        
        print("✅ Enhanced model created successfully!")
        return model
    
    def create_transfer_learning_model(self):
        """Create a model using transfer learning (better accuracy, slower training)"""
        print("🔄 Creating transfer learning model...")
        
        # Use EfficientNetB0 as base
        base_model = EfficientNetB0(
            weights='imagenet',
            include_top=False,
            input_shape=(self.img_height, self.img_width, 3)
        )
        
        # Freeze base model layers
        base_model.trainable = False
        
        model = Sequential([
            base_model,
            GlobalAveragePooling2D(),
            Dense(512, activation='relu'),
            BatchNormalization(),
            Dropout(0.5),
            Dense(256, activation='relu'),
            Dropout(0.3),
            Dense(self.num_classes, activation='softmax')
        ])
        
        model.compile(
            optimizer=Adam(learning_rate=self.learning_rate),
            loss='categorical_crossentropy',
            metrics=['accuracy', 'top_3_accuracy']
        )
        
        print("✅ Transfer learning model created!")
        return model
    
    def setup_data_generators(self, data_dir):
        """Setup data generators with augmentation"""
        print("📊 Setting up data generators...")
        
        # Data augmentation for training
        train_datagen = ImageDataGenerator(
            rescale=1./255,
            rotation_range=20,
            width_shift_range=0.2,
            height_shift_range=0.2,
            shear_range=0.2,
            zoom_range=0.2,
            horizontal_flip=True,
            fill_mode='nearest',
            validation_split=0.2
        )
        
        # Only rescaling for validation
        val_datagen = ImageDataGenerator(
            rescale=1./255,
            validation_split=0.2
        )
        
        # Training generator
        train_generator = train_datagen.flow_from_directory(
            data_dir,
            target_size=(self.img_height, self.img_width),
            batch_size=self.batch_size,
            class_mode='categorical',
            subset='training',
            shuffle=True
        )
        
        # Validation generator
        val_generator = val_datagen.flow_from_directory(
            data_dir,
            target_size=(self.img_height, self.img_width),
            batch_size=self.batch_size,
            class_mode='categorical',
            subset='validation',
            shuffle=False
        )
        
        print(f"✅ Training samples: {train_generator.samples}")
        print(f"✅ Validation samples: {val_generator.samples}")
        
        return train_generator, val_generator
    
    def setup_callbacks(self):
        """Setup training callbacks"""
        callbacks = [
            # Early stopping to prevent overfitting
            EarlyStopping(
                monitor='val_loss',
                patience=10,
                restore_best_weights=True,
                verbose=1
            ),
            
            # Reduce learning rate when plateau is reached
            ReduceLROnPlateau(
                monitor='val_loss',
                factor=0.5,
                patience=5,
                min_lr=1e-7,
                verbose=1
            ),
            
            # Save best model
            ModelCheckpoint(
                'enhanced_plant_disease_model.h5',
                monitor='val_accuracy',
                save_best_only=True,
                verbose=1
            )
        ]
        
        return callbacks
    
    def train_model(self, model, train_generator, val_generator):
        """Train the enhanced model"""
        print("🚀 Starting enhanced training...")
        
        callbacks = self.setup_callbacks()
        
        # Train the model
        history = model.fit(
            train_generator,
            epochs=self.epochs,
            validation_data=val_generator,
            callbacks=callbacks,
            verbose=1
        )
        
        return history
    
    def save_class_names(self):
        """Save enhanced class names"""
        with open('enhanced_class_names.txt', 'w') as f:
            for class_name in self.enhanced_classes:
                f.write(f"{class_name}\n")
        print("✅ Enhanced class names saved!")
    
    def plot_training_history(self, history):
        """Plot training history"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
        
        # Plot accuracy
        ax1.plot(history.history['accuracy'], label='Training Accuracy')
        ax1.plot(history.history['val_accuracy'], label='Validation Accuracy')
        ax1.set_title('Model Accuracy')
        ax1.set_xlabel('Epoch')
        ax1.set_ylabel('Accuracy')
        ax1.legend()
        ax1.grid(True)
        
        # Plot loss
        ax2.plot(history.history['loss'], label='Training Loss')
        ax2.plot(history.history['val_loss'], label='Validation Loss')
        ax2.set_title('Model Loss')
        ax2.set_xlabel('Epoch')
        ax2.set_ylabel('Loss')
        ax2.legend()
        ax2.grid(True)
        
        plt.tight_layout()
        plt.savefig('training_history.png', dpi=300, bbox_inches='tight')
        print("📊 Training history plot saved!")
    
    def create_sample_dataset_structure(self):
        """Create sample dataset structure for training"""
        print("📁 Creating sample dataset structure...")
        
        # Create directories for each class
        for class_name in self.enhanced_classes:
            os.makedirs(f"sample_dataset/{class_name}", exist_ok=True)
        
        # Create a sample data structure file
        sample_structure = {
            "dataset_structure": "sample_dataset/",
            "classes": self.enhanced_classes,
            "recommended_images_per_class": 100,
            "total_images_needed": len(self.enhanced_classes) * 100,
            "image_formats": ["jpg", "jpeg", "png"],
            "image_size": f"{self.img_height}x{self.img_width}",
            "notes": "Place training images in respective class folders"
        }
        
        with open('sample_dataset/dataset_info.json', 'w') as f:
            json.dump(sample_structure, f, indent=2)
        
        print("✅ Sample dataset structure created!")
        print("📋 Check 'sample_dataset/dataset_info.json' for details")
    
    def run_training_pipeline(self, data_dir=None):
        """Run the complete training pipeline"""
        print("🎯 Starting Enhanced Plant Disease Training Pipeline...")
        
        # Create sample dataset structure if no data directory provided
        if data_dir is None:
            self.create_sample_dataset_structure()
            print("💡 No data directory provided. Created sample structure.")
            print("📁 Add your training images to the 'sample_dataset' folder")
            return
        
        # Check if data directory exists
        if not os.path.exists(data_dir):
            print(f"❌ Data directory '{data_dir}' not found!")
            return
        
        try:
            # Create enhanced model
            model = self.create_enhanced_model()
            
            # Setup data generators
            train_generator, val_generator = self.setup_data_generators(data_dir)
            
            # Train the model
            history = self.train_model(model, train_generator, val_generator)
            
            # Save enhanced class names
            self.save_class_names()
            
            # Plot training history
            self.plot_training_history(history)
            
            print("🎉 Enhanced training completed successfully!")
            print("📁 Files created:")
            print("   - enhanced_plant_disease_model.h5 (best model)")
            print("   - enhanced_class_names.txt (class names)")
            print("   - training_history.png (training plots)")
            
        except Exception as e:
            print(f"❌ Training failed: {e}")

def main():
    print("🌱 Enhanced Plant Disease Detection Model Trainer")
    print("=" * 50)
    
    trainer = EnhancedPlantDiseaseTrainer()
    
    # Check if user has training data
    data_dir = input("Enter your training data directory path (or press Enter to create sample structure): ").strip()
    
    if data_dir:
        trainer.run_training_pipeline(data_dir)
    else:
        trainer.run_training_pipeline()

if __name__ == "__main__":
    main()






