#!/bin/bash
# Quick script to push to GitHub
# Replace YOUR_USERNAME with your actual GitHub username

echo "========================================"
echo "GitHub Push Script"
echo "========================================"
echo ""

# Check if git is initialized
if [ ! -d .git ]; then
    echo "Initializing git repository..."
    git init
    echo ""
fi

# Add all files
echo "Adding files to staging..."
git add .
echo ""

# Show status
echo "Current status:"
git status
echo ""

# Commit
echo "Committing changes..."
git commit -m "Initial commit: AI Future Directions Assignment

- Part 1: Theoretical Analysis (Edge AI & Quantum AI)
- Part 2, Task 1: Edge AI Prototype with TensorFlow Lite
- Part 2, Task 2: AI-Driven IoT Smart Agriculture Design
- Colab notebook and setup guides"
echo ""

# Check if remote exists
if ! git remote | grep -q origin; then
    echo ""
    echo "========================================"
    echo "IMPORTANT: Add your GitHub remote first!"
    echo "========================================"
    echo "Run this command (replace YOUR_USERNAME):"
    echo "  git remote add origin https://github.com/YOUR_USERNAME/PLP-AI-WK6.git"
    echo ""
    exit 1
fi

# Push
echo "Pushing to GitHub..."
git branch -M main
git push -u origin main
echo ""

echo "========================================"
echo "Done! Check your GitHub repository."
echo "========================================"

