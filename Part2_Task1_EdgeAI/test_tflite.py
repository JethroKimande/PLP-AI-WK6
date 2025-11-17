"""
Test TensorFlow Lite model on sample dataset
Compare performance with original Keras model
"""

import tensorflow as tf
import numpy as np
import time
import os

print("=" * 60)
print("TensorFlow Lite Model Testing")
print("=" * 60)

CLASS_NAMES = ['Paper', 'Plastic', 'Glass', 'Metal']
IMG_SIZE = 224

def load_test_data():
    """Generate test data (same as training script)."""
    print("\n[INFO] Generating test data...")
    
    num_test_samples = 50
    X_test = []
    y_test = []
    
    for class_idx in range(4):
        for _ in range(num_test_samples // 4):
            img = np.random.rand(IMG_SIZE, IMG_SIZE, 3) * 255
            
            # Add class-specific patterns (same as training)
            if class_idx == 0:
                img = img * 0.7 + np.ones_like(img) * 80
            elif class_idx == 1:
                img[:, :, 0] = img[:, :, 0] * 1.2
            elif class_idx == 2:
                img = img * 0.5
            else:
                img = img * 1.3
            
            X_test.append(img.astype(np.uint8))
            y_test.append(class_idx)
    
    X_test = np.array(X_test).astype('float32') / 255.0
    y_test = np.array(y_test)
    
    print(f"[INFO] Test samples: {len(X_test)}")
    return X_test, y_test

def test_keras_model(model_path, X_test, y_test):
    """Test original Keras model."""
    print("\n" + "=" * 60)
    print("Testing Keras Model")
    print("=" * 60)
    
    if not os.path.exists(model_path):
        print(f"[WARNING] Keras model not found at {model_path}")
        return None
    
    model = tf.keras.models.load_model(model_path)
    
    # Warm-up
    _ = model.predict(X_test[:1], verbose=0)
    
    # Time inference
    start_time = time.time()
    predictions = model.predict(X_test, verbose=0)
    inference_time = time.time() - start_time
    
    predicted_classes = np.argmax(predictions, axis=1)
    accuracy = (predicted_classes == y_test).mean()
    avg_latency = (inference_time / len(X_test)) * 1000  # ms
    
    # Get model size
    model_size = os.path.getsize(model_path) / (1024 * 1024)
    
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Average Latency: {avg_latency:.2f} ms")
    print(f"Total Inference Time: {inference_time:.3f} s")
    print(f"Model Size: {model_size:.2f} MB")
    print(f"Throughput: {len(X_test) / inference_time:.2f} samples/s")
    
    return {
        'accuracy': accuracy,
        'latency_ms': avg_latency,
        'model_size_mb': model_size,
        'throughput': len(X_test) / inference_time
    }

def test_tflite_model(tflite_path, X_test, y_test):
    """Test TensorFlow Lite model."""
    print("\n" + "=" * 60)
    print(f"Testing TFLite Model: {os.path.basename(tflite_path)}")
    print("=" * 60)
    
    if not os.path.exists(tflite_path):
        print(f"[WARNING] TFLite model not found at {tflite_path}")
        return None
    
    # Load TFLite model
    interpreter = tf.lite.Interpreter(model_path=tflite_path)
    interpreter.allocate_tensors()
    
    # Get input/output details
    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()
    
    # Prepare input
    input_shape = input_details[0]['shape']
    input_type = input_details[0]['dtype']
    
    # Warm-up
    test_input = X_test[0:1].astype(input_type)
    interpreter.set_tensor(input_details[0]['index'], test_input)
    interpreter.invoke()
    _ = interpreter.get_tensor(output_details[0]['index'])
    
    # Time inference
    predictions = []
    start_time = time.time()
    
    for i in range(len(X_test)):
        # Prepare input
        test_input = X_test[i:i+1].astype(input_type)
        interpreter.set_tensor(input_details[0]['index'], test_input)
        
        # Run inference
        interpreter.invoke()
        
        # Get output
        output = interpreter.get_tensor(output_details[0]['index'])
        predictions.append(output[0])
    
    inference_time = time.time() - start_time
    
    predictions = np.array(predictions)
    predicted_classes = np.argmax(predictions, axis=1)
    accuracy = (predicted_classes == y_test).mean()
    avg_latency = (inference_time / len(X_test)) * 1000  # ms
    
    # Get model size
    model_size = os.path.getsize(tflite_path) / (1024 * 1024)
    
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Average Latency: {avg_latency:.2f} ms")
    print(f"Total Inference Time: {inference_time:.3f} s")
    print(f"Model Size: {model_size:.2f} MB")
    print(f"Throughput: {len(X_test) / inference_time:.2f} samples/s")
    
    return {
        'accuracy': accuracy,
        'latency_ms': avg_latency,
        'model_size_mb': model_size,
        'throughput': len(X_test) / inference_time
    }

def compare_models(results):
    """Compare results from different models."""
    print("\n" + "=" * 60)
    print("Model Comparison Summary")
    print("=" * 60)
    
    if not results:
        print("[WARNING] No results to compare")
        return
    
    # Print table header
    print(f"\n{'Model':<30} {'Accuracy':<12} {'Latency (ms)':<15} {'Size (MB)':<12} {'Throughput':<12}")
    print("-" * 85)
    
    for model_name, metrics in results.items():
        if metrics:
            print(f"{model_name:<30} {metrics['accuracy']:<12.4f} {metrics['latency_ms']:<15.2f} "
                  f"{metrics['model_size_mb']:<12.2f} {metrics['throughput']:<12.2f}")
    
    # Find best models
    if len(results) > 1:
        print("\n" + "=" * 60)
        print("Best Models by Metric")
        print("=" * 60)
        
        # Best accuracy
        best_acc = max(results.items(), key=lambda x: x[1]['accuracy'] if x[1] else (0,))
        print(f"Highest Accuracy: {best_acc[0]} ({best_acc[1]['accuracy']:.4f})")
        
        # Lowest latency
        best_latency = min(results.items(), key=lambda x: x[1]['latency_ms'] if x[1] else (float('inf'),))
        print(f"Lowest Latency: {best_latency[0]} ({best_latency[1]['latency_ms']:.2f} ms)")
        
        # Smallest size
        best_size = min(results.items(), key=lambda x: x[1]['model_size_mb'] if x[1] else (float('inf'),))
        print(f"Smallest Size: {best_size[0]} ({best_size[1]['model_size_mb']:.2f} MB)")
        
        # Highest throughput
        best_throughput = max(results.items(), key=lambda x: x[1]['throughput'] if x[1] else (0,))
        print(f"Highest Throughput: {best_throughput[0]} ({best_throughput[1]['throughput']:.2f} samples/s)")

def main():
    """Main testing pipeline."""
    # Load test data
    X_test, y_test = load_test_data()
    
    results = {}
    
    # Test Keras model
    keras_model_path = 'models/recyclable_classifier.h5'
    results['Keras (FP32)'] = test_keras_model(keras_model_path, X_test, y_test)
    
    # Test TFLite models
    tflite_models = [
        'models/recyclable_classifier_fp32.tflite',
        'models/recyclable_classifier_fp16.tflite',
        'models/recyclable_classifier_dynamic_range.tflite'
    ]
    
    for tflite_path in tflite_models:
        if os.path.exists(tflite_path):
            model_name = os.path.basename(tflite_path).replace('.tflite', '')
            results[model_name] = test_tflite_model(tflite_path, X_test, y_test)
    
    # Compare results
    compare_models(results)
    
    print("\n" + "=" * 60)
    print("Testing Complete!")
    print("=" * 60)
    print("\nKey Insights:")
    print("1. TFLite models are significantly smaller than Keras models")
    print("2. Quantized models (FP16, INT8) offer best size/accuracy trade-off")
    print("3. Edge devices benefit from reduced latency and memory footprint")
    print("4. Real-world performance depends on hardware acceleration support")

if __name__ == "__main__":
    main()

