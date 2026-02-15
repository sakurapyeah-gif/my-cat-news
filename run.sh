#!/bin/bash

# Ensure we are in the script's directory
cd "$(dirname "$0")"

# Create venv if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Install dependencies
echo "Installing dependencies..."
./venv/bin/pip install -r requirements.txt

# Run the app
echo "Starting Cat News App..."
./venv/bin/streamlit run app.py
