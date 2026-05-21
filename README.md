# 🎓 Student Attendance Prediction System

A comprehensive Django web application that uses Machine Learning to predict student attendance based on various factors including academic performance, environmental conditions, and personal circumstances.

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Dataset](#dataset)
- [Machine Learning Models](#machine-learning-models)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Screenshots](#screenshots)

## 🎯 Project Overview

This project fulfills the requirements for a final year assignment by implementing a complete data science pipeline:

1. **Exploratory Data Analysis (EDA)** - Comprehensive statistical analysis and visualization
2. **Machine Learning** - Training and comparing 5 different algorithms
3. **Model Evaluation** - Detailed performance metrics and comparison
4. **Web Deployment** - Django-based web application for real-time predictions

## ✨ Features

- 📊 **Interactive Dashboard** - Clean, modern UI for easy navigation
- 🔐 **User Authentication** - Secure login and registration system
- 🔮 **Real-time Predictions** - Instant attendance predictions with probability scores
- 📈 **Data Visualization** - Beautiful charts showing EDA results and model performance
- 🤖 **Multiple ML Models** - Comparison of 5 different algorithms
- 💾 **Model Persistence** - Trained models saved for quick predictions
- 📱 **Responsive Design** - Works on desktop and mobile devices
- 👤 **User Profiles** - Personal account management

## 📊 Dataset

- **Total Records**: 10,514 student attendance records
- **Features**: 15 input features + 1 target variable
- **Target Variable**: `attended` (0 = Not Attended, 1 = Attended)

### Feature Categories:

1. **Temporal Features**
   - Date, Day of Week, Month, Season

2. **Academic Features**
   - Grade Level, Subject, Class Type, Class Period, GPA, Study Hours

3. **Logistics Features**
   - Distance from School, Transport Mode

4. **Personal Features**
   - Health Status, Previous Attendance Rate

5. **Environmental Features**
   - Weather Condition

## 🤖 Machine Learning Models

The system trains and compares the following algorithms:

1. **Logistic Regression** - Baseline linear model
2. **Random Forest** - Ensemble of decision trees
3. **Gradient Boosting** - Sequential boosting algorithm
4. **XGBoost** - Advanced gradient boosting
5. **Support Vector Machine (SVM)** - Maximum margin classifier

### Evaluation Metrics:

- Accuracy
- Precision
- Recall
- F1-Score
- ROC-AUC
- Confusion Matrix

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Step 1: Clone or Download the Project

```bash
# If you have the zip file, extract it
unzip student_attendance_project.zip
cd student_attendance_project
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Train the Machine Learning Models

**IMPORTANT**: You must run this before using the web application!

```bash
python train_model.py
```

This script will:
- Perform comprehensive EDA
- Create visualizations
- Train all 5 ML models
- Evaluate and compare them
- Save the best model

Expected output files:
- `models/best_model.pkl` - Trained model
- `models/scaler.pkl` - Feature scaler
- `models/model_info.txt` - Model metadata
- `static/visualizations/*.png` - Analysis charts
- `static/model_comparison.csv` - Performance comparison

### Step 4: Run Django Migrations

```bash
python manage.py migrate
```

### Step 5: Start the Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## 📖 Usage

### 1. Home Page
- Overview of the system
- Dataset statistics
- Quick navigation to other pages
- Login/Sign up options

### 2. Authentication
- **Sign Up**: Create a new account with username, email, and password
- **Login**: Access the system with your credentials
- **Profile**: View and manage your account information
- **Logout**: Securely log out of your session

### 3. Predict Page (Login Required)
- Fill in the student information form
- Click "Predict Attendance"
- View prediction results with probability scores

### 4. Analysis Page (Login Required)
- View model performance comparison
- Explore EDA visualizations
- See confusion matrix and ROC curves

### 5. About Page
- Detailed project information
- Technology stack
- Feature descriptions

## 📁 Project Structure

```
student_attendance_project/
│
├── manage.py                      # Django management script
├── requirements.txt               # Python dependencies
├── train_model.py                # ML model training script
├── student_attendance.csv        # Dataset
├── README.md                     # This file
│
├── attendance_system/            # Django project settings
│   ├── __init__.py
│   ├── settings.py              # Project settings
│   ├── urls.py                  # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
│
├── prediction/                   # Django app for predictions
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py                 # View functions
│   ├── urls.py                  # App URL routing
│   └── templates/
│       └── prediction/
│           ├── base.html        # Base template
│           ├── home.html        # Home page
│           ├── predict.html     # Prediction form
│           ├── analysis.html    # Analysis & visualizations
│           └── about.html       # About page
│
├── accounts/                    # Django app for authentication
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py                 # Auth view functions
│   ├── forms.py                 # Login & Registration forms
│   ├── urls.py                  # Auth URL routing
│   └── templates/
│       └── accounts/
│           ├── login.html       # Login page
│           ├── register.html    # Sign up page
│           └── profile.html     # User profile
│
├── models/                       # Saved ML models (created after training)
│   ├── best_model.pkl
│   ├── scaler.pkl
│   └── model_info.txt
│
└── static/                       # Static files (created after training)
    ├── model_comparison.csv
    └── visualizations/
        ├── model_comparison.png
        ├── confusion_matrix.png
        ├── target_distribution.png
        ├── correlation_heatmap.png
        ├── feature_distributions.png
        ├── attendance_by_categories.png
        └── gpa_vs_study_hours.png
```

## 🛠 Technologies Used

### Backend
- **Django 4.2** - Web framework
- **Python 3.x** - Programming language

### Data Science & ML
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Scikit-learn** - Machine learning algorithms
- **XGBoost** - Gradient boosting
- **Joblib** - Model serialization

### Visualization
- **Matplotlib** - Basic plotting
- **Seaborn** - Statistical visualizations

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling
- **JavaScript** - Interactivity

## 🎨 Screenshots

### Home Page
The landing page provides an overview of the system and quick access to all features.

### Prediction Interface
Interactive form where users can input student information and receive instant predictions.

### Analysis Dashboard
Comprehensive visualizations showing:
- Model performance comparison
- EDA results
- Correlation heatmaps
- Feature distributions

## 📈 Model Performance

After training, you can view detailed performance metrics in the Analysis page. The system automatically selects the best-performing model based on F1-Score.

Expected performance (approximate):
- Accuracy: 90-95%
- Precision: 90-95%
- Recall: 90-95%
- F1-Score: 90-95%

## 🔧 Troubleshooting

### Issue: Models not found
**Solution**: Make sure you've run `python train_model.py` before starting the server.

### Issue: Import errors
**Solution**: Install all dependencies with `pip install -r requirements.txt`

### Issue: Port already in use
**Solution**: Use a different port: `python manage.py runserver 8080`

### Issue: Visualizations not showing
**Solution**: Check that the `static/visualizations/` directory exists and contains the PNG files.

## 📝 Assignment Completion Checklist

✅ Dataset and Problem Description
✅ Exploratory Data Analysis (EDA)
✅ Machine Learning Models (5 algorithms)
✅ Model Evaluation (comprehensive metrics)
✅ Model Deployment (Django web application)
✅ User Interface for predictions
✅ Visualization of results

## 🎓 Academic Note

This project demonstrates:
- Complete ML pipeline implementation
- Data preprocessing and feature engineering
- Model training and hyperparameter tuning
- Model evaluation and comparison
- Web application deployment
- Clean, professional code structure

## 📄 License

This project is created for educational purposes as part of a final year assignment.

## 🤝 Contributing

This is an academic project. For suggestions or improvements, please contact the developer.

## 📞 Support

For any questions or issues:
1. Check the Troubleshooting section
2. Review the code comments
3. Consult the Django and Scikit-learn documentation

---

**Created with ❤️ for Final Year Project**

*Last Updated: 2024*
