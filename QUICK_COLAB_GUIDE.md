# 🚀 Quick Guide: Run in Google Colab (5 Minutes)

## Method 1: Clone from GitHub (Recommended) ⭐

### Step 1: Open Colab
- Go to: https://colab.research.google.com/
- Click "New Notebook"

### Step 2: Clone Repository
```python
# Clone the repository
!git clone https://github.com/JethroKimande/PLP-AI-WK6.git

# Navigate to project
%cd PLP-AI-WK6

# Install dependencies
!pip install -q tensorflow-lite
import os
os.makedirs('Part2_Task1_EdgeAI/models', exist_ok=True)
```

### Step 3: Run Training
```python
%cd Part2_Task1_EdgeAI
!python train_model.py
!python convert_to_tflite.py
!python test_tflite.py
```

**That's it!** The code is automatically pulled from GitHub. 🎉

## Method 2: Upload Files (Alternative)

### Step 1: Open Colab
- Go to: https://colab.research.google.com/
- Click "New Notebook"

### Step 2: Upload Files
1. Click folder icon (📁) on left sidebar
2. Click "Upload" button
3. Upload these 3 files:
   - `Part2_Task1_EdgeAI/train_model.py`
   - `Part2_Task1_EdgeAI/convert_to_tflite.py`
   - `Part2_Task1_EdgeAI/test_tflite.py`

### Step 3: Run This Code
Copy and paste into Colab cells:

**Cell 1: Setup**
```python
!pip install -q tensorflow-lite
import os
os.makedirs('Part2_Task1_EdgeAI/models', exist_ok=True)
import tensorflow as tf
print(f"TensorFlow: {tf.__version__}")
```

**Cell 2: Train**
```python
%cd Part2_Task1_EdgeAI
!python train_model.py
```

**Cell 3: Convert**
```python
!python convert_to_tflite.py
```

**Cell 4: Test**
```python
!python test_tflite.py
```

**Cell 5: Download Results (Optional)**
```python
from google.colab import files
files.download('models/recyclable_classifier_fp16.tflite')
```

## Method 3: Use the Notebook File

1. **Open the notebook directly from GitHub**:
   - Go to: `https://colab.research.google.com/github/JethroKimande/PLP-AI-WK6/blob/main/EdgeAI_Colab_Notebook.ipynb`
   - Or upload `EdgeAI_Colab_Notebook.ipynb` to Colab

2. **Run all cells**:
   - Runtime → Run all
   - Or run cells one by one (Shift+Enter)

## Method 4: Google Drive Integration

```python
# Mount Google Drive
from google.colab import drive
drive.mount('/content/drive')

# Navigate to your project
%cd /content/drive/MyDrive/PLP-AI-WK6/Part2_Task1_EdgeAI

# Run scripts
!python train_model.py
!python convert_to_tflite.py
!python test_tflite.py
```

## ⚡ Enable GPU (Faster Training)

1. Runtime → Change runtime type
2. Hardware accelerator → GPU
3. Save
4. Training will be 3-5x faster!

## 📥 Download Results

```python
from google.colab import files

# Download models
files.download('Part2_Task1_EdgeAI/models/recyclable_classifier_fp16.tflite')
files.download('Part2_Task1_EdgeAI/models/training_history.png')
```

## 🎯 Expected Output

After running all cells, you should see:
- ✅ Model trained (90%+ accuracy)
- ✅ 3 TFLite models created (FP32, FP16, Dynamic Range)
- ✅ Performance comparison table
- ✅ Training history plot

## ⏱️ Time Estimate

- Setup: 1 minute
- Training: 5-10 minutes (CPU) or 2-3 minutes (GPU)
- Conversion: 30 seconds
- Testing: 1 minute
- **Total: ~10-15 minutes**

## 💡 Pro Tips

1. **Save to Drive**: File → Save a copy in Drive
2. **Keep Session Alive**: Run a cell every 10-15 minutes
3. **Download Models**: Save TFLite models before session ends
4. **Use GPU**: Much faster for training!

---

**That's it! Your Edge AI prototype will run in the cloud! 🎉**

