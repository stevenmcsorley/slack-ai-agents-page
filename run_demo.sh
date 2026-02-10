#!/bin/bash

echo "Running Code Review Partner demo..."
echo "=================================================="

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 not found"
    exit 1
fi

# Run the test bot analysis
python3 test_bot_analysis.py

echo "=================================================="
echo "Demo complete!"