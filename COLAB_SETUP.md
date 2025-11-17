# Running in Google Colab - Step by Step Guide

## 🚀 Quick Start

### Option 1: Upload Files to Colab (Recommended)

1. **Open Google Colab**
   - Go to https://colab.research.google.com/
   - Sign in with your Google account

2. **Create New Notebook**
   - Click "New Notebook"

3. **Upload Project Files**
   - Click the folder icon (📁) on the left sidebar
   - Click "Upload" button
   - Upload these files:
     - `Part2_Task1_EdgeAI/train_model.py`
     - `Part2_Task1_EdgeAI/convert_to_tflite.py`
     - `Part2_Task1_EdgeAI/test_tflite.py`

4. **Run Setup Cell**
   ```python
   # Install dependencies (TensorFlow is pre-installed in Colab)
   !pip install tensorflow-lite
   
   # Create necessary directories
   import os
   os.makedirs('Part2_Task1_EdgeAI/models', exist_ok=True)
   ```

5. **Run Training**
   ```python
   %cd Part2_Task1_EdgeAI
   !python train_model.py
   ```

### Option 2: Use GitHub (Better for Large Projects)

1. **Upload to GitHub** (if you have a repo)
   - Push your code to GitHub
   - Or use GitHub Gist

2. **Clone in Colab**
   ```python
   !git clone https://github.com/yourusername/PLP-AI-WK6.git
   %cd PLP-AI-WK6
   ```

### Option 3: Use Google Drive

1. **Upload to Google Drive**
   - Upload the entire project folder to Google Drive

2. **Mount Drive in Colab**
   ```python
   from google.colab import drive
   drive.mount('/content/drive')
   
   # Navigate to your project
   %cd /content/drive/MyDrive/PLP-AI-WK6
   ```

## 📝 Complete Colab Notebook Code

Copy and paste this into a new Colab notebook:

```python
# ============================================================================
# Edge AI Prototype - Google Colab Setup
# ============================================================================

# Step 1: Install dependencies
print("Installing dependencies...")
!pip install -q tensorflow-lite

# Step 2: Create directory structure
import os
os.makedirs('Part2_Task1_EdgeAI/models', exist_ok=True)
print("Directory structure created!")

# Step 3: Check TensorFlow version
import tensorflow as tf
print(f"TensorFlow version: {tf.__version__}")

# Step 4: Upload files (run this cell, then upload files manually)
# Or use the file uploader below
```

## 🔧 Detailed Instructions

### Step-by-Step Process

#### Step 1: Create New Colab Notebook
1. Visit: https://colab.research.google.com/
2. Click "New Notebook"
3. Rename it: "Edge AI Prototype"

#### Step 2: Install Dependencies
Create a new cell and run:
```python
!pip install tensorflow-lite
```

#### Step 3: Upload Your Files
**Method A: Direct Upload**
1. Click the folder icon (📁) in left sidebar
2. Click "Upload" 
3. Upload:
   - `train_model.py`
   - `convert_to_tflite.py`
   - `test_tflite.py`

**Method B: Use File Uploader**
```python
from google.colab import files
uploaded = files.upload()  # Select your .py files
```

**Method C: Create Files Directly in Colab**
```python
# Copy content from your local files and paste here
# Or use the file creation method below
```

#### Step 4: Create Directory Structure
```python
import os
os.makedirs('Part2_Task1_EdgeAI/models', exist_ok=True)
```

#### Step 5: Run Training
```python
%cd Part2_Task1_EdgeAI
!python train_model.py
```

#### Step 6: Convert to TFLite
```python
!python convert_to_tflite.py
```

#### Step 7: Test Performance
```python
!python test_tflite.py
```

## 📋 Complete Colab Notebook Template

I'll create a ready-to-use Colab notebook file for you.

## 💡 Tips for Colab

1. **GPU Acceleration** (Optional but faster):
   - Runtime → Change runtime type → GPU
   - Free tier includes GPU access

2. **Save Your Work**:
   - File → Save a copy in Drive
   - Or download as .ipynb

3. **Session Timeout**:
   - Colab sessions timeout after inactivity
   - Save important outputs/download models

4. **Download Results**:
   ```python
   from google.colab import files
   files.download('Part2_Task1_EdgeAI/models/recyclable_classifier_fp16.tflite')
   ```

## 🎯 Quick Copy-Paste Solution

See `EdgeAI_Colab_Notebook.ipynb` for a complete ready-to-run notebook!

