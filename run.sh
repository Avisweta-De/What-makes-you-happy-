#!/bin/bash

# ============================================
# Happiness Prediction App - Setup Script
# ============================================

echo ""
echo "========================================"
echo "  What Makes You Happy? - App Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python from https://www.python.org"
    exit 1
fi

echo "[1/3] Python found!"
python3 --version

echo ""
echo "[2/3] Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

echo ""
echo "[3/3] Dependencies installed successfully!"
echo ""
echo "Starting the app..."
echo ""

# Run the Streamlit app
streamlit run app.py
