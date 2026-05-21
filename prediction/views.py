from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
import joblib
import numpy as np
import os
import pandas as pd

# Load the trained model and scaler
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, 'models', 'best_model.pkl')
SCALER_PATH = os.path.join(BASE_DIR, 'models', 'scaler.pkl')

# Load model and scaler (will be loaded when first needed)
model = None
scaler = None

def load_model_and_scaler():
    """Load the model and scaler if they exist"""
    global model, scaler
    try:
        if os.path.exists(MODEL_PATH) and os.path.exists(SCALER_PATH):
            model = joblib.load(MODEL_PATH)
            scaler = joblib.load(SCALER_PATH)
            return True
        return False
    except Exception as e:
        print(f"Error loading model: {e}")
        return False

def home(request):
    """Home page view"""
    context = {
        'title': 'Student Attendance Prediction System',
    }
    return render(request, 'prediction/home.html', context)

@login_required
def predict_view(request):
    """Prediction form view"""
    context = {
        'title': 'Make Prediction',
    }
    return render(request, 'prediction/predict.html', context)

@login_required
def predict_attendance(request):
    """Handle prediction request"""
    if request.method == 'POST':
        try:
            # Load model if not already loaded
            if model is None or scaler is None:
                success = load_model_and_scaler()
                if not success:
                    return JsonResponse({
                        'error': 'Model not found. Please train the model first by running train_model.py'
                    }, status=400)
            
            # Get input data from POST request
            features = {
                'date': int(request.POST.get('date', 0)),
                'day_of_week': int(request.POST.get('day_of_week')),
                'month': int(request.POST.get('month')),
                'season': int(request.POST.get('season')),
                'grade_level': int(request.POST.get('grade_level')),
                'subject': int(request.POST.get('subject')),
                'class_type': int(request.POST.get('class_type')),
                'class_period': int(request.POST.get('class_period')),
                'distance_km': float(request.POST.get('distance_km')),
                'transport_mode': int(request.POST.get('transport_mode')),
                'gpa': float(request.POST.get('gpa')),
                'study_hours_per_week': int(request.POST.get('study_hours_per_week')),
                'previous_attendance_rate': float(request.POST.get('previous_attendance_rate')),
                'health_status': int(request.POST.get('health_status')),
                'weather_condition': int(request.POST.get('weather_condition')),
            }
            
            # Create feature array in correct order
            feature_array = np.array([[
                features['date'],
                features['day_of_week'],
                features['month'],
                features['season'],
                features['grade_level'],
                features['subject'],
                features['class_type'],
                features['class_period'],
                features['distance_km'],
                features['transport_mode'],
                features['gpa'],
                features['study_hours_per_week'],
                features['previous_attendance_rate'],
                features['health_status'],
                features['weather_condition'],
            ]])
            
            # Scale the features
            feature_scaled = scaler.transform(feature_array)
            
            # Make prediction
            prediction = model.predict(feature_scaled)[0]
            prediction_proba = model.predict_proba(feature_scaled)[0]
            
            # Prepare response
            result = {
                'prediction': int(prediction),
                'prediction_text': 'Will Attend' if prediction == 1 else 'Will Not Attend',
                'probability': float(prediction_proba[1]) * 100,  # Probability of attending
                'confidence': float(max(prediction_proba)) * 100,
            }
            
            return JsonResponse(result)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Invalid request method'}, status=400)

@login_required
def analysis_view(request):
    """View for displaying EDA and model analysis"""
    context = {
        'title': 'Data Analysis & Model Performance',
    }
    
    # Check if model comparison file exists
    comparison_file = os.path.join(BASE_DIR, 'static', 'model_comparison.csv')
    if os.path.exists(comparison_file):
        df = pd.read_csv(comparison_file)
        context['model_comparison'] = df.to_dict('records')
    
    return render(request, 'prediction/analysis.html', context)

def about_view(request):
    """About page view"""
    context = {
        'title': 'About This Project',
    }
    return render(request, 'prediction/about.html', context)
