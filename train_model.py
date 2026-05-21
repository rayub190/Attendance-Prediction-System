"""
Student Attendance Prediction - Complete ML Pipeline
This script performs EDA, trains multiple ML models, and saves the best model
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from xgboost import XGBClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                            f1_score, roc_auc_score, confusion_matrix, 
                            classification_report, roc_curve)
import joblib
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)

def load_data():
    """Load the student attendance dataset"""
    df = pd.read_csv('student_attendance.csv')
    print("="*80)
    print("DATASET LOADED SUCCESSFULLY")
    print("="*80)
    print(f"\nDataset Shape: {df.shape}")
    print(f"Number of Samples: {df.shape[0]}")
    print(f"Number of Features: {df.shape[1]}")
    return df

def exploratory_data_analysis(df):
    """Perform comprehensive EDA"""
    print("\n" + "="*80)
    print("EXPLORATORY DATA ANALYSIS")
    print("="*80)
    
    # 1. Basic Information
    print("\n1. DATASET INFO:")
    print("-"*80)
    print(df.info())
    
    # 2. First few rows
    print("\n2. FIRST 5 ROWS:")
    print("-"*80)
    print(df.head())
    
    # 3. Statistical Summary
    print("\n3. STATISTICAL SUMMARY:")
    print("-"*80)
    print(df.describe())
    
    # 4. Missing Values
    print("\n4. MISSING VALUES CHECK:")
    print("-"*80)
    missing = df.isnull().sum()
    print(missing[missing > 0] if missing.sum() > 0 else "No missing values found!")
    
    # 5. Duplicates
    print("\n5. DUPLICATE CHECK:")
    print("-"*80)
    duplicates = df.duplicated().sum()
    print(f"Number of duplicate rows: {duplicates}")
    
    # 6. Target Variable Distribution
    print("\n6. TARGET VARIABLE DISTRIBUTION:")
    print("-"*80)
    print(df['attended'].value_counts())
    print(f"\nAttendance Rate: {df['attended'].mean()*100:.2f}%")
    
    # 7. Correlation Analysis
    print("\n7. TOP CORRELATIONS WITH TARGET:")
    print("-"*80)
    correlations = df.corr()['attended'].sort_values(ascending=False)
    print(correlations)
    
    return df

def create_visualizations(df):
    """Create and save EDA visualizations"""
    print("\n" + "="*80)
    print("CREATING VISUALIZATIONS")
    print("="*80)
    
    # 1. Target Distribution
    plt.figure(figsize=(8, 6))
    df['attended'].value_counts().plot(kind='bar', color=['#FF6B6B', '#4ECDC4'])
    plt.title('Distribution of Attendance', fontsize=16, fontweight='bold')
    plt.xlabel('Attended (0=No, 1=Yes)')
    plt.ylabel('Count')
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig('static/visualizations/target_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Target distribution saved")
    
    # 2. Correlation Heatmap
    plt.figure(figsize=(14, 10))
    correlation_matrix = df.corr()
    sns.heatmap(correlation_matrix, annot=False, cmap='coolwarm', center=0, 
                square=True, linewidths=1, cbar_kws={"shrink": 0.8})
    plt.title('Feature Correlation Heatmap', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('static/visualizations/correlation_heatmap.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Correlation heatmap saved")
    
    # 3. Distribution of Key Features
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    features = ['gpa', 'study_hours_per_week', 'previous_attendance_rate', 
                'distance_km', 'grade_level', 'class_period']
    
    for idx, feature in enumerate(features):
        ax = axes[idx//3, idx%3]
        df[feature].hist(bins=30, ax=ax, color='skyblue', edgecolor='black')
        ax.set_title(f'Distribution of {feature}', fontweight='bold')
        ax.set_xlabel(feature)
        ax.set_ylabel('Frequency')
    
    plt.tight_layout()
    plt.savefig('static/visualizations/feature_distributions.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Feature distributions saved")
    
    # 4. Attendance by Categorical Variables
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    categorical_features = ['weather_condition', 'health_status', 'transport_mode', 'season']
    
    for idx, feature in enumerate(categorical_features):
        ax = axes[idx//2, idx%2]
        attendance_by_cat = df.groupby(feature)['attended'].mean()
        attendance_by_cat.plot(kind='bar', ax=ax, color='coral')
        ax.set_title(f'Attendance Rate by {feature}', fontweight='bold')
        ax.set_ylabel('Attendance Rate')
        ax.set_xlabel(feature)
        ax.set_ylim([0, 1])
    
    plt.tight_layout()
    plt.savefig('static/visualizations/attendance_by_categories.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Categorical analysis saved")
    
    # 5. GPA vs Study Hours (colored by attendance)
    plt.figure(figsize=(10, 6))
    colors = df['attended'].map({0: 'red', 1: 'green'})
    plt.scatter(df['gpa'], df['study_hours_per_week'], c=colors, alpha=0.5)
    plt.xlabel('GPA', fontsize=12)
    plt.ylabel('Study Hours per Week', fontsize=12)
    plt.title('GPA vs Study Hours (Red=Absent, Green=Present)', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('static/visualizations/gpa_vs_study_hours.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ GPA vs Study Hours plot saved")

def prepare_data(df):
    """Prepare data for machine learning"""
    print("\n" + "="*80)
    print("DATA PREPARATION")
    print("="*80)
    
    # Separate features and target
    X = df.drop(['student_id', 'attended'], axis=1)
    y = df['attended']
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\nTraining set size: {X_train.shape[0]}")
    print(f"Testing set size: {X_test.shape[0]}")
    print(f"Number of features: {X_train.shape[1]}")
    
    # Scale the features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Save the scaler
    joblib.dump(scaler, 'models/scaler.pkl')
    print("\n✓ Scaler saved successfully")
    
    return X_train_scaled, X_test_scaled, y_train, y_test, X_train.columns

def train_models(X_train, X_test, y_train, y_test):
    """Train multiple ML models and compare performance"""
    print("\n" + "="*80)
    print("MODEL TRAINING AND EVALUATION")
    print("="*80)
    
    models = {
        'Logistic Regression': LogisticRegression(max_iter=1000, random_state=42),
        'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42),
        'Gradient Boosting': GradientBoostingClassifier(n_estimators=100, random_state=42),
        'XGBoost': XGBClassifier(n_estimators=100, random_state=42, eval_metric='logloss'),
        'SVM': SVC(probability=True, random_state=42)
    }
    
    results = {}
    
    for name, model in models.items():
        print(f"\n{'='*80}")
        print(f"Training {name}...")
        print(f"{'='*80}")
        
        # Train the model
        model.fit(X_train, y_train)
        
        # Make predictions
        y_pred = model.predict(X_test)
        y_pred_proba = model.predict_proba(X_test)[:, 1]
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        roc_auc = roc_auc_score(y_test, y_pred_proba)
        
        results[name] = {
            'model': model,
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'roc_auc': roc_auc,
            'y_pred': y_pred,
            'y_pred_proba': y_pred_proba
        }
        
        print(f"\nResults for {name}:")
        print(f"  Accuracy:  {accuracy:.4f}")
        print(f"  Precision: {precision:.4f}")
        print(f"  Recall:    {recall:.4f}")
        print(f"  F1-Score:  {f1:.4f}")
        print(f"  ROC-AUC:   {roc_auc:.4f}")
    
    return results, y_test

def evaluate_and_visualize(results, y_test):
    """Create evaluation visualizations and select best model"""
    print("\n" + "="*80)
    print("MODEL COMPARISON AND SELECTION")
    print("="*80)
    
    # Create comparison dataframe
    comparison_df = pd.DataFrame({
        'Model': list(results.keys()),
        'Accuracy': [r['accuracy'] for r in results.values()],
        'Precision': [r['precision'] for r in results.values()],
        'Recall': [r['recall'] for r in results.values()],
        'F1-Score': [r['f1_score'] for r in results.values()],
        'ROC-AUC': [r['roc_auc'] for r in results.values()]
    })
    
    print("\n" + comparison_df.to_string(index=False))
    
    # Save comparison table
    comparison_df.to_csv('static/model_comparison.csv', index=False)
    
    # Plot model comparison
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    
    # Bar plot for all metrics
    metrics = ['Accuracy', 'Precision', 'Recall', 'F1-Score', 'ROC-AUC']
    comparison_df.set_index('Model')[metrics].plot(kind='bar', ax=axes[0], width=0.8)
    axes[0].set_title('Model Performance Comparison', fontsize=14, fontweight='bold')
    axes[0].set_ylabel('Score')
    axes[0].set_ylim([0.7, 1.0])
    axes[0].legend(loc='lower right')
    axes[0].grid(axis='y', alpha=0.3)
    
    # ROC Curves
    for name, result in results.items():
        fpr, tpr, _ = roc_curve(y_test, result['y_pred_proba'])
        axes[1].plot(fpr, tpr, label=f"{name} (AUC={result['roc_auc']:.3f})")
    
    axes[1].plot([0, 1], [0, 1], 'k--', label='Random Classifier')
    axes[1].set_xlabel('False Positive Rate')
    axes[1].set_ylabel('True Positive Rate')
    axes[1].set_title('ROC Curves Comparison', fontsize=14, fontweight='bold')
    axes[1].legend(loc='lower right')
    axes[1].grid(alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('static/visualizations/model_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n✓ Model comparison visualization saved")
    
    # Select best model (based on F1-score)
    best_model_name = comparison_df.loc[comparison_df['F1-Score'].idxmax(), 'Model']
    best_model = results[best_model_name]['model']
    
    print(f"\n🏆 BEST MODEL: {best_model_name}")
    print(f"   F1-Score: {results[best_model_name]['f1_score']:.4f}")
    
    # Confusion Matrix for best model
    cm = confusion_matrix(y_test, results[best_model_name]['y_pred'])
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False,
                xticklabels=['Not Attended', 'Attended'],
                yticklabels=['Not Attended', 'Attended'])
    plt.title(f'Confusion Matrix - {best_model_name}', fontsize=14, fontweight='bold')
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.tight_layout()
    plt.savefig('static/visualizations/confusion_matrix.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("✓ Confusion matrix saved")
    
    return best_model, best_model_name

def save_best_model(model, model_name):
    """Save the best performing model"""
    joblib.dump(model, 'models/best_model.pkl')
    
    # Save model metadata
    with open('models/model_info.txt', 'w') as f:
        f.write(f"Best Model: {model_name}\n")
        f.write(f"Saved on: {pd.Timestamp.now()}\n")
    
    print(f"\n✓ Best model ({model_name}) saved successfully!")

def main():
    """Main execution function"""
    print("\n" + "="*80)
    print("STUDENT ATTENDANCE PREDICTION - MACHINE LEARNING PIPELINE")
    print("="*80)
    
    # Create necessary directories
    import os
    os.makedirs('static/visualizations', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    
    # 1. Load Data
    df = load_data()
    
    # 2. Exploratory Data Analysis
    df = exploratory_data_analysis(df)
    
    # 3. Create Visualizations
    create_visualizations(df)
    
    # 4. Prepare Data
    X_train, X_test, y_train, y_test, feature_names = prepare_data(df)
    
    # 5. Train Models
    results, y_test = train_models(X_train, X_test, y_train, y_test)
    
    # 6. Evaluate and Select Best Model
    best_model, best_model_name = evaluate_and_visualize(results, y_test)
    
    # 7. Save Best Model
    save_best_model(best_model, best_model_name)
    
    print("\n" + "="*80)
    print("PIPELINE COMPLETED SUCCESSFULLY!")
    print("="*80)
    print("\nGenerated Files:")
    print("  - models/best_model.pkl")
    print("  - models/scaler.pkl")
    print("  - models/model_info.txt")
    print("  - static/model_comparison.csv")
    print("  - static/visualizations/*.png")
    print("\nYou can now run the Django server to use the web application!")
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
