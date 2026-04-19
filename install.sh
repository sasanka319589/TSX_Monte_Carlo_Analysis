#!/bin/bash
# TSX Monte Carlo Analysis - Automatic Installation Script
# This script sets up the project automatically

echo "==========================================================================="
echo "  TSX Monte Carlo Analysis - Automatic Setup"
echo "==========================================================================="

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo ""
echo "📁 Project directory: $SCRIPT_DIR"
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

echo ""
echo "Step 1: Creating virtual environment..."
python3 -m venv "$SCRIPT_DIR/venv"

echo "✅ Virtual environment created"

echo ""
echo "Step 2: Activating virtual environment..."
source "$SCRIPT_DIR/venv/bin/activate"

echo "✅ Virtual environment activated"

echo ""
echo "Step 3: Upgrading pip..."
pip install --upgrade pip

echo "✅ pip upgraded"

echo ""
echo "Step 4: Installing required packages..."
pip install -r "$SCRIPT_DIR/requirements.txt"

echo "✅ All packages installed successfully!"

echo ""
echo "==========================================================================="
echo "  ✨ Setup Complete! ✨"
echo "==========================================================================="
echo ""
echo "Next steps:"
echo ""
echo "1. Activate the virtual environment each time you work on the project:"
echo "   source venv/bin/activate"
echo ""
echo "2. Launch Jupyter:"
echo "   jupyter notebook"
echo ""
echo "3. Open the quick start notebook:"
echo "   notebooks/01_Quick_Start_TSX_Analysis.ipynb"
echo ""
echo "==========================================================================="
echo ""
