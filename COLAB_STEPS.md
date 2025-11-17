# 🎯 Google Colab Setup - Visual Step-by-Step

## Quick Start (3 Steps)

### 📌 Step 1: Open Colab & Create Notebook
```
1. Go to: https://colab.research.google.com/
2. Click "New Notebook" button
3. Rename it: "Edge AI Prototype"
```

### 📌 Step 2: Upload Your Files
```
1. Click folder icon (📁) on LEFT sidebar
2. Click "Upload" button
3. Upload these 3 files:
   ✓ train_model.py
   ✓ convert_to_tflite.py
   ✓ test_tflite.py
   
   Make sure they go into: Part2_Task1_EdgeAI/ folder
```

### 📌 Step 3: Run These Code Cells

**Cell 1: Setup**
```python
!pip install -q tensorflow-lite
import os
os.makedirs('Part2_Task1_EdgeAI/models', exist_ok=True)
import tensorflow as tf
print(f"TensorFlow: {tf.__version__}")
```

**Cell 2: Train Model**
```python
%cd Part2_Task1_EdgeAI
!python train_model.py
```

**Cell 3: Convert to TFLite**
```python
!python convert_to_tflite.py
```

**Cell 4: Test Performance**
```python
!python test_tflite.py
```

**Cell 5: Download Results**
```python
from google.colab import files
files.download('Part2_Task1_EdgeAI/models/recyclable_classifier_fp16.tflite')
```

---

## 🚀 Alternative: Use the Notebook File

1. **Upload `EdgeAI_Colab_Notebook.ipynb`** to Colab
2. **Click "Runtime" → "Run all"**
3. **Done!** 🎉

---

## ⚡ Enable GPU (Optional but Recommended)

1. Click **"Runtime"** menu
2. Click **"Change runtime type"**
3. Select **"GPU"** under Hardware accelerator
4. Click **"Save"**
5. Training will be 3-5x faster!

---

## 📁 File Structure in Colab

After uploading, your Colab should look like:
```
/content/
└── Part2_Task1_EdgeAI/
    ├── train_model.py
    ├── convert_to_tflite.py
    ├── test_tflite.py
    └── models/          (created automatically)
        ├── recyclable_classifier.h5
        ├── recyclable_classifier_fp16.tflite
        └── ...
```

---

## ⏱️ Expected Timeline

| Step | Time |
|------|------|
| Setup | 1 min |
| Training (CPU) | 5-10 min |
| Training (GPU) | 2-3 min |
| Conversion | 30 sec |
| Testing | 1 min |
| **Total** | **~10-15 min** |

---

## ✅ Success Indicators

You'll know it's working when you see:
- ✅ "Model saved to models/recyclable_classifier.h5"
- ✅ "TensorFlow Lite model saved..."
- ✅ Performance comparison table
- ✅ Accuracy: ~90%

---

## 🆘 Troubleshooting

**Problem**: "File not found"
- **Solution**: Make sure files are in `Part2_Task1_EdgeAI/` folder

**Problem**: "Module not found"
- **Solution**: Run the setup cell first (`!pip install -q tensorflow-lite`)

**Problem**: Session disconnected
- **Solution**: Colab sessions timeout. Re-run cells or save to Drive

**Problem**: Out of memory
- **Solution**: Restart runtime: Runtime → Restart runtime

---

## 💾 Save Your Work

1. **Save Notebook**: File → Save a copy in Drive
2. **Download Models**: Use the download cell
3. **Export Results**: Download training history plot

---

**That's it! Your code will run in the cloud! ☁️🚀**

