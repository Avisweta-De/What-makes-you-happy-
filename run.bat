@echo off
REM ============================================
REM Happiness Prediction App - Setup Script
REM ============================================

echo.
echo ========================================
echo  What Makes You Happy? - App Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org
    pause
    exit /b 1
)

echo [1/3] Python found! Installing dependencies...
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo [2/3] Dependencies installed successfully!
echo.
echo [3/3] Starting the app...
echo.

REM Run the Streamlit app
streamlit run app.py

pause
