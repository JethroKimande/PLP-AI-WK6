"""
Edge AI Prototype: Recyclable Items Classification
Train a lightweight image classification model for edge deployment
"""

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
import numpy as np
import matplotlib.pyplot as plt
import os
from pathlib import Path

# Set random seeds for reproducibility
tf.random.set_seed(42)
np.random.seed(42)

# Create models directory
os.makedirs('models', exist_ok=True)

print("=" * 60)
print("Edge AI Prototype: Recyclable Items Classifier")
print("=" * 60)

# Model Configuration
IMG_SIZE = 224
BATCH_SIZE = 32
EPOCHS = 20
NUM_CLASSES = 4  # Paper, Plastic, Glass, Metal

# Class names for recyclable items
CLASS_NAMES = ['Paper', 'Plastic', 'Glass', 'Metal']

def create_synthetic_dataset():
    """
    Create a synthetic dataset for demonstration.
    In production, you would use real images from Kaggle or other sources.
    """
    print("\n[INFO] Creating synthetic dataset for demonstration...")
    print("[NOTE] In production, replace this with real dataset from Kaggle")
    
    # Generate synthetic data (simulating real images)
    num_samples_per_class = 200
    total_samples = num_samples_per_class * NUM_CLASSES
    
    # Create synthetic images with different patterns for each class
    X_train = []
    y_train = []
    
    for class_idx in range(NUM_CLASSES):
        for _ in range(num_samples_per_class):
            # Create synthetic image with class-specific patterns
            img = np.random.rand(IMG_SIZE, IMG_SIZE, 3) * 255
            
            # Add class-specific patterns
            if class_idx == 0:  # Paper - lighter, more uniform
                img = img * 0.7 + np.ones_like(img) * 80
            elif class_idx == 1:  # Plastic - more colorful
                img[:, :, 0] = img[:, :, 0] * 1.2  # More red
            elif class_idx == 2:  # Glass - more transparent (darker)
                img = img * 0.5
            else:  # Metal - more reflective (brighter)
                img = img * 1.3
            
            X_train.append(img.astype(np.uint8))
            y_train.append(class_idx)
    
    X_train = np.array(X_train)
    y_train = np.array(y_train)
    
    # Split into train/validation
    split_idx = int(0.8 * total_samples)
    indices = np.random.permutation(total_samples)
    
    X_train_data = X_train[indices[:split_idx]]
    y_train_data = y_train[indices[:split_idx]]
    X_val_data = X_train[indices[split_idx:]]
    y_val_data = y_train[indices[split_idx:]]
    
    # Normalize to [0, 1]
    X_train_data = X_train_data.astype('float32') / 255.0
    X_val_data = X_val_data.astype('float32') / 255.0
    
    # Convert labels to categorical
    y_train_data = keras.utils.to_categorical(y_train_data, NUM_CLASSES)
    y_val_data = keras.utils.to_categorical(y_val_data, NUM_CLASSES)
    
    print(f"[INFO] Training samples: {len(X_train_data)}")
    print(f"[INFO] Validation samples: {len(X_val_data)}")
    
    return (X_train_data, y_train_data), (X_val_data, y_val_data)

def build_lightweight_model():
    """
    Build a lightweight MobileNetV2-based model optimized for edge devices.
    """
    print("\n[INFO] Building lightweight MobileNetV2 model...")
    
    # Use MobileNetV2 as base (pre-trained on ImageNet)
    base_model = keras.applications.MobileNetV2(
        input_shape=(IMG_SIZE, IMG_SIZE, 3),
        include_top=False,
        weights='imagenet',
        alpha=0.35  # Width multiplier (smaller = faster, less accurate)
    )
    
    # Freeze base model initially
    base_model.trainable = False
    
    # Build model
    inputs = keras.Input(shape=(IMG_SIZE, IMG_SIZE, 3))
    
    # Preprocessing
    x = keras.applications.mobilenet_v2.preprocess_input(inputs)
    
    # Base model
    x = base_model(x, training=False)
    
    # Global average pooling
    x = layers.GlobalAveragePooling2D()(x)
    
    # Dropout for regularization
    x = layers.Dropout(0.2)(x)
    
    # Classification head
    outputs = layers.Dense(NUM_CLASSES, activation='softmax')(x)
    
    model = keras.Model(inputs, outputs)
    
    # Compile model
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy', 'top_k_categorical_accuracy']
    )
    
    print(f"[INFO] Model parameters: {model.count_params():,}")
    print(f"[INFO] Model size: {model.count_params() * 4 / (1024 * 1024):.2f} MB (FP32)")
    
    return model, base_model

def train_model(model, train_data, val_data):
    """
    Train the model with data augmentation.
    """
    print("\n[INFO] Training model...")
    
    X_train, y_train = train_data
    X_val, y_val = val_data
    
    # Data augmentation
    data_augmentation = keras.Sequential([
        layers.RandomRotation(0.1),
        layers.RandomZoom(0.1),
        layers.RandomFlip("horizontal"),
    ])
    
    # Callbacks
    callbacks = [
        keras.callbacks.EarlyStopping(
            monitor='val_accuracy',
            patience=5,
            restore_best_weights=True
        ),
        keras.callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=3,
            min_lr=1e-7
        ),
        keras.callbacks.ModelCheckpoint(
            'models/best_model.h5',
            monitor='val_accuracy',
            save_best_only=True,
            verbose=1
        )
    ]
    
    # Train
    history = model.fit(
        X_train, y_train,
        batch_size=BATCH_SIZE,
        epochs=EPOCHS,
        validation_data=(X_val, y_val),
        callbacks=callbacks,
        verbose=1
    )
    
    return history, model

def fine_tune_model(model, base_model, train_data, val_data):
    """
    Fine-tune the model by unfreezing some layers.
    """
    print("\n[INFO] Fine-tuning model...")
    
    # Unfreeze top layers
    base_model.trainable = True
    for layer in base_model.layers[:-20]:
        layer.trainable = False
    
    # Recompile with lower learning rate
    model.compile(
        optimizer=keras.optimizers.Adam(learning_rate=0.0001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )
    
    X_train, y_train = train_data
    X_val, y_val = val_data
    
    history_fine = model.fit(
        X_train, y_train,
        batch_size=BATCH_SIZE,
        epochs=5,
        validation_data=(X_val, y_val),
        verbose=1
    )
    
    return history_fine

def plot_training_history(history, history_fine=None):
    """
    Plot training history.
    """
    fig, axes = plt.subplots(1, 2, figsize=(12, 4))
    
    # Accuracy
    axes[0].plot(history.history['accuracy'], label='Train Accuracy')
    axes[0].plot(history.history['val_accuracy'], label='Val Accuracy')
    if history_fine:
        axes[0].plot(history_fine.history['accuracy'], label='Fine-tune Train')
        axes[0].plot(history_fine.history['val_accuracy'], label='Fine-tune Val')
    axes[0].set_title('Model Accuracy')
    axes[0].set_xlabel('Epoch')
    axes[0].set_ylabel('Accuracy')
    axes[0].legend()
    axes[0].grid(True)
    
    # Loss
    axes[1].plot(history.history['loss'], label='Train Loss')
    axes[1].plot(history.history['val_loss'], label='Val Loss')
    if history_fine:
        axes[1].plot(history_fine.history['loss'], label='Fine-tune Train')
        axes[1].plot(history_fine.history['val_loss'], label='Fine-tune Val')
    axes[1].set_title('Model Loss')
    axes[1].set_xlabel('Epoch')
    axes[1].set_ylabel('Loss')
    axes[1].legend()
    axes[1].grid(True)
    
    plt.tight_layout()
    plt.savefig('models/training_history.png', dpi=150)
    print("\n[INFO] Training history saved to models/training_history.png")

def evaluate_model(model, val_data):
    """
    Evaluate the model and print metrics.
    """
    print("\n" + "=" * 60)
    print("Model Evaluation")
    print("=" * 60)
    
    X_val, y_val = val_data
    
    # Evaluate
    results = model.evaluate(X_val, y_val, verbose=0)
    
    print(f"\nValidation Loss: {results[0]:.4f}")
    print(f"Validation Accuracy: {results[1]:.4f}")
    if len(results) > 2:
        print(f"Top-K Accuracy: {results[2]:.4f}")
    
    # Predictions
    predictions = model.predict(X_val, verbose=0)
    predicted_classes = np.argmax(predictions, axis=1)
    true_classes = np.argmax(y_val, axis=1)
    
    # Per-class accuracy
    print("\nPer-class Accuracy:")
    for i, class_name in enumerate(CLASS_NAMES):
        mask = true_classes == i
        if mask.sum() > 0:
            acc = (predicted_classes[mask] == i).mean()
            print(f"  {class_name}: {acc:.4f}")
    
    return results

def main():
    """Main training pipeline."""
    # Create dataset
    train_data, val_data = create_synthetic_dataset()
    
    # Build model
    model, base_model = build_lightweight_model()
    
    # Print model summary
    print("\n" + "=" * 60)
    print("Model Architecture Summary")
    print("=" * 60)
    model.summary()
    
    # Train
    history = train_model(model, train_data, val_data)
    
    # Fine-tune (optional)
    # history_fine = fine_tune_model(model, base_model, train_data, val_data)
    
    # Plot history
    plot_training_history(history)
    
    # Evaluate
    results = evaluate_model(model, val_data)
    
    # Save final model
    model.save('models/recyclable_classifier.h5')
    print("\n[INFO] Model saved to models/recyclable_classifier.h5")
    
    print("\n" + "=" * 60)
    print("Training Complete!")
    print("=" * 60)
    print(f"Final Validation Accuracy: {results[1]:.4f}")
    print("\nNext steps:")
    print("1. Run convert_to_tflite.py to convert to TensorFlow Lite")
    print("2. Run test_tflite.py to test the converted model")

if __name__ == "__main__":
    main()

