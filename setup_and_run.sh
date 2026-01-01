#!/bin/bash

# Setup and Run Script for Data Science Analysis
# This script checks dependencies and runs the analysis

echo "=========================================="
echo "Data Science Task - Setup & Run Script"
echo "=========================================="
echo ""

# Check if Python 3 is available
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed."
    echo "Please install Python 3 and try again."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Check for required packages
echo "Checking for required packages..."
echo ""

MISSING_PACKAGES=()

python3 << 'EOF'
import sys
packages = {
    'pandas': 'pandas',
    'numpy': 'numpy',
    'matplotlib': 'matplotlib',
    'seaborn': 'seaborn',
    'scipy': 'scipy'
}

missing = []
for module, package in packages.items():
    try:
        __import__(module)
        print(f"✓ {package} is installed")
    except ImportError:
        print(f"✗ {package} is NOT installed")
        missing.append(package)

if missing:
    print("\nMissing packages:", ', '.join(missing))
    sys.exit(1)
else:
    print("\nAll required packages are installed!")
    sys.exit(0)
EOF

EXIT_CODE=$?

if [ $EXIT_CODE -ne 0 ]; then
    echo ""
    echo "=========================================="
    echo "INSTALLATION REQUIRED"
    echo "=========================================="
    echo ""
    echo "Please install the missing packages by running:"
    echo ""
    echo "  pip3 install -r requirements.txt"
    echo ""
    echo "Or install individually:"
    echo "  pip3 install pandas numpy matplotlib seaborn scipy"
    echo ""
    echo "After installation, run this script again."
    exit 1
fi

echo ""
echo "=========================================="
echo "RUNNING ANALYSIS"
echo "=========================================="
echo ""

# Create plots directory if it doesn't exist
mkdir -p plots

# Run the analysis
python3 data_analysis.py

echo ""
echo "=========================================="
echo "ANALYSIS COMPLETE"
echo "=========================================="
echo ""
echo "Check the 'plots/' directory for visualizations"
echo "Check the current directory for CSV output files"
echo ""

