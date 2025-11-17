# GitHub Setup and Push Instructions

## 📋 Prerequisites

1. **Git installed** on your system
2. **GitHub account** created
3. **Repository created** on GitHub (or we'll create it)

## 🚀 Step-by-Step: Push to GitHub

### Step 1: Initialize Git Repository (if not already done)

```bash
# Navigate to project directory
cd PLP-AI-WK6

# Initialize git repository
git init

# Check status
git status
```

### Step 2: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `PLP-AI-WK6`
3. Description: `AI Future Directions Assignment - Edge AI and IoT Projects`
4. Choose: **Public** or **Private**
5. **DO NOT** initialize with README, .gitignore, or license (we already have these)
6. Click **"Create repository"**

### Step 3: Add Remote and Push

```bash
# Add all files to staging
git add .

# Check what will be committed
git status

# Commit files
git commit -m "Initial commit: AI Future Directions Assignment

- Part 1: Theoretical Analysis (Edge AI & Quantum AI)
- Part 2, Task 1: Edge AI Prototype with TensorFlow Lite
- Part 2, Task 2: AI-Driven IoT Smart Agriculture Design
- Colab notebook and setup guides"

# Add remote repository (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/PLP-AI-WK6.git

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

### Step 4: Update README with Your GitHub URL

After pushing, update the README.md file:

1. Replace `YOUR_USERNAME` with your actual GitHub username in:
   - `README.md`
   - `QUICK_COLAB_GUIDE.md`
   - `EdgeAI_Colab_Notebook.ipynb`

2. Commit the update:
```bash
git add README.md QUICK_COLAB_GUIDE.md EdgeAI_Colab_Notebook.ipynb
git commit -m "Update GitHub URLs with actual username"
git push
```

## 🔄 Future Updates

When you make changes:

```bash
# Add changes
git add .

# Commit with descriptive message
git commit -m "Description of changes"

# Push to GitHub
git push
```

## 📝 Files Included in Repository

The following files will be pushed:
- ✅ All Python scripts
- ✅ All documentation (Markdown files)
- ✅ Colab notebook
- ✅ Requirements file
- ✅ .gitignore (excludes models, venv, etc.)

**Excluded** (via .gitignore):
- ❌ `venv/` (virtual environment)
- ❌ `models/` (trained models - too large)
- ❌ `*.h5`, `*.tflite` (model files)
- ❌ `__pycache__/` (Python cache)
- ❌ `.ipynb_checkpoints/` (Jupyter checkpoints)

## 🔗 After Pushing: Update Colab Links

### Update Colab Notebook Link

In your README.md, the Colab badge link should be:
```
https://colab.research.google.com/github/YOUR_USERNAME/PLP-AI-WK6/blob/main/EdgeAI_Colab_Notebook.ipynb
```

### Direct Colab Access

Users can open your notebook directly in Colab by visiting:
```
https://colab.research.google.com/github/YOUR_USERNAME/PLP-AI-WK6/blob/main/EdgeAI_Colab_Notebook.ipynb
```

## ✅ Verification

After pushing, verify:

1. **Check GitHub**: Visit `https://github.com/YOUR_USERNAME/PLP-AI-WK6`
2. **Verify files**: All files should be visible
3. **Test Colab link**: Click the Colab badge in README
4. **Clone test**: Try cloning in a new directory:
   ```bash
   git clone https://github.com/YOUR_USERNAME/PLP-AI-WK6.git
   ```

## 🎯 Quick Commands Reference

```bash
# Check status
git status

# Add all changes
git add .

# Commit
git commit -m "Your commit message"

# Push
git push

# Pull latest changes
git pull

# View commit history
git log

# View remote
git remote -v
```

## 🆘 Troubleshooting

### Problem: "Repository not found"
- **Solution**: Check that you've created the repository on GitHub first
- Verify the URL is correct: `https://github.com/YOUR_USERNAME/PLP-AI-WK6.git`

### Problem: "Authentication failed"
- **Solution**: Use GitHub Personal Access Token or SSH keys
- Or use GitHub Desktop for easier authentication

### Problem: "Large file" error
- **Solution**: Models are already in .gitignore
- If you see this, check that .gitignore is working: `git check-ignore -v filename`

### Problem: "Branch 'main' does not exist"
- **Solution**: Use `git branch -M main` to rename your branch

## 📚 Additional Resources

- [GitHub Docs](https://docs.github.com/)
- [Git Handbook](https://guides.github.com/introduction/git-handbook/)
- [GitHub Desktop](https://desktop.github.com/) (GUI alternative)

---

**Once pushed, your code will be accessible via GitHub and can be easily cloned in Colab! 🎉**

