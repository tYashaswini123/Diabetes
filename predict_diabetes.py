#!/usr/bin/env python3
"""
Diabetes Prediction Script
This script demonstrates how to use the trained Random Forest model to predict diabetes outcomes.
"""

import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import LabelEncoder

def load_model_and_scaler():
    """Load the trained model and scaler."""
    try:
        model = joblib.load('clf_outcome.pkl')
        scaler = joblib.load('scaler.pkl')
        print("Model and scaler loaded successfully!")
        return model, scaler
    except FileNotFoundError:
        print("Error: Model files not found. Please run the training script first.")
        return None, None

def predict_diabetes(model, scaler, patient_data):
    """
    Predict diabetes outcome for a patient.
    
    Parameters:
    - model: Trained Random Forest model
    - scaler: Fitted StandardScaler
    - patient_data: Dictionary with patient features
    
    Returns:
    - prediction: 0 (tested_negative) or 1 (tested_positive)
    - probability: Probability of positive outcome
    """
    
    # Create DataFrame from patient data
    df = pd.DataFrame([patient_data])
    
    # Scale the features
    df_scaled = scaler.transform(df)
    
    # Make prediction
    prediction = model.predict(df_scaled)[0]
    probability = model.predict_proba(df_scaled)[0][1]  # Probability of positive class
    
    return prediction, probability

def main():
    print("Diabetes Prediction System")
    print("=" * 40)
    
    # Load the model
    model, scaler = load_model_and_scaler()
    if model is None:
        return
    
    # Example patient data (you can modify these values)
    example_patient = {
        'preg': 1,      # Number of pregnancies
        'plas': 85,     # Plasma glucose concentration
        'pres': 66,     # Diastolic blood pressure
        'skin': 29,     # Triceps skin fold thickness
        'insu': 0,      # 2-Hour serum insulin
        'mass': 26.6,   # Body mass index
        'pedi': 0.351,  # Diabetes pedigree function
        'age': 31       # Age
    }
    
    print("\nExample Patient Data:")
    for feature, value in example_patient.items():
        print(f"{feature:20}: {value}")
    
    # Make prediction
    prediction, probability = predict_diabetes(model, scaler, example_patient)
    
    print(f"\nPrediction Results:")
    print(f"Outcome: {'tested_positive' if prediction == 1 else 'tested_negative'}")
    print(f"Probability of diabetes: {probability:.2%}")
    
    # Interactive prediction
    print("\n" + "=" * 40)
    print("Enter your own patient data (or press Enter to use example):")
    
    try:
        user_input = input("Use example data? (y/n): ").lower().strip()
        
        if user_input != 'n':
            print("Using example data...")
            patient_data = example_patient
        else:
            print("\nEnter patient data:")
            patient_data = {}
            
            features = {
                'preg': 'Number of pregnancies (0-17)',
                'plas': 'Plasma glucose concentration (0-199)',
                'pres': 'Diastolic blood pressure (0-122)',
                'skin': 'Triceps skin fold thickness (0-99)',
                'insu': '2-Hour serum insulin (0-846)',
                'mass': 'Body mass index (0.0-67.1)',
                'pedi': 'Diabetes pedigree function (0.078-2.42)',
                'age': 'Age (21-81)'
            }
            
            for feature, description in features.items():
                while True:
                    try:
                        value = input(f"{description}: ")
                        if value.strip() == "":
                            patient_data[feature] = example_patient[feature]
                            break
                        
                        if feature in ['mass', 'pedi']:
                            patient_data[feature] = float(value)
                        else:
                            patient_data[feature] = int(value)
                        break
                    except ValueError:
                        print("Invalid input. Please try again.")
            
            print("\nPatient Data Entered:")
            for feature, value in patient_data.items():
                print(f"{feature:20}: {value}")
        
        # Make prediction for user data
        prediction, probability = predict_diabetes(model, scaler, patient_data)
        
        print(f"\nPrediction Results:")
        print(f"Outcome: {'tested_positive' if prediction == 1 else 'tested_negative'}")
        print(f"Probability of diabetes: {probability:.2%}")
        
        # Risk assessment
        if probability < 0.3:
            risk_level = "Low"
        elif probability < 0.7:
            risk_level = "Medium"
        else:
            risk_level = "High"
        
        print(f"Risk Level: {risk_level}")
        
    except KeyboardInterrupt:
        print("\n\nPrediction cancelled by user.")
    except Exception as e:
        print(f"\nError during prediction: {e}")

if __name__ == "__main__":
    main()
