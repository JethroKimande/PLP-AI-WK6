"""
Test script to verify code structure and imports without full execution
This script checks if the code files are properly structured and can be imported
"""

import os
import sys
import ast
from pathlib import Path

def check_python_syntax(file_path):
    """Check if Python file has valid syntax."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            code = f.read()
        ast.parse(code)
        return True, "Valid syntax"
    except SyntaxError as e:
        return False, f"Syntax error: {e}"
    except Exception as e:
        return False, f"Error: {e}"

def check_file_exists(file_path):
    """Check if file exists."""
    return os.path.exists(file_path)

def main():
    """Main test function."""
    print("=" * 60)
    print("Code Structure and Syntax Test")
    print("=" * 60)
    
    # Files to check
    files_to_check = [
        "Part2_Task1_EdgeAI/train_model.py",
        "Part2_Task1_EdgeAI/convert_to_tflite.py",
        "Part2_Task1_EdgeAI/test_tflite.py",
    ]
    
    # Documentation files
    doc_files = [
        "README.md",
        "requirements.txt",
        "Part1_Theoretical_Analysis.md",
        "Part2_Task1_EdgeAI/edge_ai_report.md",
        "Part2_Task2_IoT/smart_agriculture_design.md",
        "Part2_Task2_IoT/data_flow_diagram.txt",
        "ASSIGNMENT_SUMMARY.md",
    ]
    
    print("\n1. Checking Python Files (Syntax Validation)")
    print("-" * 60)
    all_python_ok = True
    for file_path in files_to_check:
        if check_file_exists(file_path):
            is_valid, message = check_python_syntax(file_path)
            status = "[OK]" if is_valid else "[ERROR]"
            print(f"{status} {file_path}: {message}")
            if not is_valid:
                all_python_ok = False
        else:
            print(f"[ERROR] {file_path}: File not found")
            all_python_ok = False
    
    print("\n2. Checking Documentation Files")
    print("-" * 60)
    all_docs_ok = True
    for file_path in doc_files:
        exists = check_file_exists(file_path)
        status = "[OK]" if exists else "[ERROR]"
        print(f"{status} {file_path}: {'Found' if exists else 'Not found'}")
        if not exists:
            all_docs_ok = False
    
    print("\n3. Checking Directory Structure")
    print("-" * 60)
    directories = [
        "Part2_Task1_EdgeAI",
        "Part2_Task1_EdgeAI/models",
        "Part2_Task2_IoT",
    ]
    all_dirs_ok = True
    for dir_path in directories:
        exists = os.path.isdir(dir_path)
        status = "[OK]" if exists else "[ERROR]"
        print(f"{status} {dir_path}/: {'Exists' if exists else 'Missing'}")
        if not exists:
            all_dirs_ok = False
    
    print("\n4. Checking Requirements File")
    print("-" * 60)
    if check_file_exists("requirements.txt"):
        with open("requirements.txt", 'r') as f:
            requirements = f.read().strip().split('\n')
        print(f"[OK] Found {len(requirements)} requirements")
        for req in requirements:
            if req.strip() and not req.strip().startswith('#'):
                print(f"  - {req.strip()}")
    else:
        print("[ERROR] requirements.txt not found")
    
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    if all_python_ok and all_docs_ok and all_dirs_ok:
        print("[SUCCESS] All checks passed!")
        print("\nNote: Full functionality test requires:")
        print("  - TensorFlow 2.13+ (large package, ~500MB)")
        print("  - Other dependencies from requirements.txt")
        print("\nTo run full tests:")
        print("  1. Free up disk space (need ~2GB free)")
        print("  2. pip install -r requirements.txt")
        print("  3. cd Part2_Task1_EdgeAI")
        print("  4. python train_model.py")
        return 0
    else:
        print("[FAILED] Some checks failed. Please review the errors above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())

