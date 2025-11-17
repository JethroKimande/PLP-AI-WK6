@echo off
REM Quick script to push to GitHub
REM Replace YOUR_USERNAME with your actual GitHub username

echo ========================================
echo GitHub Push Script
echo ========================================
echo.

REM Check if git is initialized
if not exist .git (
    echo Initializing git repository...
    git init
    echo.
)

REM Add all files
echo Adding files to staging...
git add .
echo.

REM Show status
echo Current status:
git status
echo.

REM Commit
echo Committing changes...
git commit -m "Initial commit: AI Future Directions Assignment

- Part 1: Theoretical Analysis (Edge AI ^& Quantum AI)
- Part 2, Task 1: Edge AI Prototype with TensorFlow Lite
- Part 2, Task 2: AI-Driven IoT Smart Agriculture Design
- Colab notebook and setup guides"
echo.

REM Check if remote exists
git remote -v >nul 2>&1
if errorlevel 1 (
    echo.
    echo ========================================
    echo IMPORTANT: Add your GitHub remote first!
    echo ========================================
    echo Run this command (replace YOUR_USERNAME):
    echo   git remote add origin https://github.com/YOUR_USERNAME/PLP-AI-WK6.git
    echo.
    pause
    exit /b
)

REM Push
echo Pushing to GitHub...
git branch -M main
git push -u origin main
echo.

echo ========================================
echo Done! Check your GitHub repository.
echo ========================================
pause

