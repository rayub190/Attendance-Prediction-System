@echo off
echo ================================================================================
echo            STUDENT ATTENDANCE PREDICTION SYSTEM - SETUP
echo ================================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo Python found!
python --version
echo.

REM Step 1: Install dependencies
echo --------------------------------------------------------------------------------
echo STEP 1: Installing Dependencies
echo --------------------------------------------------------------------------------
pip install -r requirements.txt
echo.

REM Step 2: Train models
echo --------------------------------------------------------------------------------
echo STEP 2: Training Machine Learning Models
echo --------------------------------------------------------------------------------
echo This will take 2-5 minutes...
python train_model.py
echo.

REM Step 3: Run migrations
echo --------------------------------------------------------------------------------
echo STEP 3: Setting Up Database
echo --------------------------------------------------------------------------------
python manage.py makemigrations
python manage.py migrate
echo.

REM Success message
echo ================================================================================
echo                           SETUP COMPLETE!
echo ================================================================================
echo.
echo To start the server, run:
echo     python manage.py runserver
echo.
echo Then open your browser to:
echo     http://127.0.0.1:8000/
echo.
echo ================================================================================
pause
