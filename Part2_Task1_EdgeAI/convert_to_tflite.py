"""
Convert trained Keras model to TensorFlow Lite format
Optimized for edge deployment with quantization
"""

import tensorflow as tf
import numpy as np
import os

print("=" * 60)
print("TensorFlow Lite Conversion")
print("=" * 60)

def convert_to_tflite(model_path, output_path, quantization='float32'):
    """
    Convert Keras model to TensorFlow Lite format.
    
    Args:
        model_path: Path to saved Keras model
        output_path: Output path for .tflite file
        quantization: 'float32', 'float16', 'int8', or 'dynamic_range'
    """
    print(f"\n[INFO] Loading model from {model_path}...")
    
    # Load the Keras model
    model = tf.keras.models.load_model(model_path)
    
    print(f"[INFO] Model loaded successfully")
    print(f"[INFO] Model parameters: {model.count_params():,}")
    
    # Convert to TensorFlow Lite
    print(f"\n[INFO] Converting to TensorFlow Lite ({quantization})...")
    
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    
    # Apply quantization based on type
    if quantization == 'float16':
        print("[INFO] Applying Float16 quantization...")
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
        converter.target_spec.supported_types = [tf.float16]
    elif quantization == 'int8':
        print("[INFO] Applying INT8 quantization (requires representative dataset)...")
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
        # Note: For full INT8 quantization, you need a representative dataset
        # This is a simplified version
    elif quantization == 'dynamic_range':
        print("[INFO] Applying Dynamic Range quantization...")
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
    
    # Convert
    tflite_model = converter.convert()
    
    # Save
    with open(output_path, 'wb') as f:
        f.write(tflite_model)
    
    # Get file size
    file_size = os.path.getsize(output_path) / (1024 * 1024)
    print(f"\n[INFO] TensorFlow Lite model saved to {output_path}")
    print(f"[INFO] Model size: {file_size:.2f} MB")
    
    return tflite_model, file_size

def convert_with_quantization(model_path, output_path):
    """
    Convert with multiple quantization options for comparison.
    """
    results = {}
    
    # Float32 (baseline)
    print("\n" + "=" * 60)
    print("1. Converting to Float32 TFLite (baseline)")
    print("=" * 60)
    _, size_fp32 = convert_to_tflite(
        model_path, 
        output_path.replace('.tflite', '_fp32.tflite'),
        quantization='float32'
    )
    results['float32'] = size_fp32
    
    # Float16
    print("\n" + "=" * 60)
    print("2. Converting to Float16 TFLite (2x smaller)")
    print("=" * 60)
    _, size_fp16 = convert_to_tflite(
        model_path,
        output_path.replace('.tflite', '_fp16.tflite'),
        quantization='float16'
    )
    results['float16'] = size_fp16
    
    # Dynamic Range
    print("\n" + "=" * 60)
    print("3. Converting to Dynamic Range Quantized TFLite")
    print("=" * 60)
    _, size_dr = convert_to_tflite(
        model_path,
        output_path.replace('.tflite', '_dynamic_range.tflite'),
        quantization='dynamic_range'
    )
    results['dynamic_range'] = size_dr
    
    # Print comparison
    print("\n" + "=" * 60)
    print("Model Size Comparison")
    print("=" * 60)
    for quant_type, size in results.items():
        reduction = (1 - size / results['float32']) * 100
        print(f"{quant_type:20s}: {size:6.2f} MB ({reduction:+.1f}%)")
    
    return results

def get_model_info(tflite_path):
    """
    Get information about the TFLite model.
    """
    print(f"\n[INFO] Analyzing TFLite model: {tflite_path}")
    
    interpreter = tf.lite.Interpreter(model_path=tflite_path)
    interpreter.allocate_tensors()
    
    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()
    
    print("\nInput Details:")
    for detail in input_details:
        print(f"  Name: {detail['name']}")
        print(f"  Shape: {detail['shape']}")
        print(f"  Type: {detail['dtype']}")
    
    print("\nOutput Details:")
    for detail in output_details:
        print(f"  Name: {detail['name']}")
        print(f"  Shape: {detail['shape']}")
        print(f"  Type: {detail['dtype']}")
    
    return interpreter, input_details, output_details

def main():
    """Main conversion pipeline."""
    model_path = 'models/recyclable_classifier.h5'
    output_path = 'models/recyclable_classifier.tflite'
    
    # Check if model exists
    if not os.path.exists(model_path):
        print(f"[ERROR] Model not found at {model_path}")
        print("[INFO] Please run train_model.py first")
        return
    
    # Convert with multiple quantization options
    results = convert_with_quantization(model_path, output_path)
    
    # Get info about the recommended model (float16 for best balance)
    recommended_model = output_path.replace('.tflite', '_fp16.tflite')
    if os.path.exists(recommended_model):
        get_model_info(recommended_model)
    
    print("\n" + "=" * 60)
    print("Conversion Complete!")
    print("=" * 60)
    print("\nGenerated models:")
    print("  - recyclable_classifier_fp32.tflite (baseline)")
    print("  - recyclable_classifier_fp16.tflite (recommended for edge)")
    print("  - recyclable_classifier_dynamic_range.tflite (smallest)")
    print("\nNext step: Run test_tflite.py to test the converted models")

if __name__ == "__main__":
    main()

