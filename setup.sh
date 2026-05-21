#!/bin/bash

echo "════════════════════════════════════════════════════════════════════════════════"
echo "           🎓 STUDENT ATTENDANCE PREDICTION SYSTEM - SETUP 🎓"
echo "════════════════════════════════════════════════════════════════════════════════"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null
then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python found: $(python3 --version)"
echo ""

# Step 1: Install dependencies
echo "────────────────────────────────────────────────────────────────────────────────"
echo "STEP 1: Installing Dependencies"
echo "────────────────────────────────────────────────────────────────────────────────"
pip install -r requirements.txt
echo ""

# Step 2: Train models
echo "────────────────────────────────────────────────────────────────────────────────"
echo "STEP 2: Training Machine Learning Models"
echo "────────────────────────────────────────────────────────────────────────────────"
echo "⚠️  This will take 2-5 minutes..."
python3 train_model.py
echo ""

# Step 3: Run migrations
echo "────────────────────────────────────────────────────────────────────────────────"
echo "STEP 3: Setting Up Database"
echo "────────────────────────────────────────────────────────────────────────────────"
python3 manage.py makemigrations
python3 manage.py migrate
echo ""

# Success message
echo "════════════════════════════════════════════════════════════════════════════════"
echo "                          ✅ SETUP COMPLETE! ✅"
echo "════════════════════════════════════════════════════════════════════════════════"
echo ""
echo "To start the server, run:"
echo "    python3 manage.py runserver"
echo ""
echo "Then open your browser to:"
echo "    http://127.0.0.1:8000/"
echo ""
echo "════════════════════════════════════════════════════════════════════════════════"
