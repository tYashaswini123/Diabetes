#!/usr/bin/env python3
"""
Diabetes Prediction Project
This script runs the main analysis and machine learning pipeline from the notebook.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import missingno as msno
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans, DBSCAN
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import accuracy_score, classification_report, roc_auc_score
import joblib
import warnings
warnings.filterwarnings('ignore')

def main():
    print("Starting Diabetes Prediction Project...")
    
    # Load the dataset
    print("Loading diabetes dataset...")
    try:
        diabetes_df = pd.read_csv('diabetes.csv')
        print(f"Dataset loaded successfully! Shape: {diabetes_df.shape}")
    except FileNotFoundError:
        print("Error: diabetes.csv not found. Please ensure the file is in the current directory.")
        return
    
    # Display basic information
    print("\nDataset Info:")
    print(diabetes_df.info())
    
    print("\nFirst few rows:")
    print(diabetes_df.head())
    
    print("\nDataset description:")
    print(diabetes_df.describe())
    
    # Check for missing values
    print("\nMissing values:")
    print(diabetes_df.isnull().sum())
    
    # Create a copy for preprocessing
    diabetes_df_copy = diabetes_df.copy(deep=True)
    
    # Replace 0 values with NaN for certain columns (as they might represent missing data)
    # Using the actual column names from the dataset
    diabetes_df_copy[['plas', 'pres', 'skin', 'insu', 'mass']] = \
        diabetes_df_copy[['plas', 'pres', 'skin', 'insu', 'mass']].replace(0, np.nan)
    
    print("\nMissing values after replacing 0s:")
    print(diabetes_df_copy.isnull().sum())
    
    # Fill missing values
    diabetes_df_copy['plas'].fillna(diabetes_df_copy['plas'].mean(), inplace=True)
    diabetes_df_copy['pres'].fillna(diabetes_df_copy['pres'].mean(), inplace=True)
    diabetes_df_copy['skin'].fillna(diabetes_df_copy['skin'].median(), inplace=True)
    diabetes_df_copy['insu'].fillna(diabetes_df_copy['insu'].median(), inplace=True)
    diabetes_df_copy['mass'].fillna(diabetes_df_copy['mass'].median(), inplace=True)
    
    # Check outcome distribution
    print("\nOutcome distribution:")
    outcome_counts = diabetes_df["class"].value_counts()
    print(outcome_counts)
    
    # Encode the target variable
    le = LabelEncoder()
    diabetes_df_copy['outcome_encoded'] = le.fit_transform(diabetes_df_copy['class'])
    
    # Correlation analysis
    print("\nCorrelation with Outcome:")
    numeric_df = diabetes_df_copy.select_dtypes(include=['number'])
    correlation_with_outcome = numeric_df.corr(method='pearson')['outcome_encoded'].drop('outcome_encoded')
    print(correlation_with_outcome)
    
    # Prepare data for machine learning
    X = diabetes_df_copy.drop(['class', 'outcome_encoded'], axis=1)
    y = diabetes_df_copy['outcome_encoded']
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.33, random_state=7)
    print(f"\nTraining set size: {X_train.shape}")
    print(f"Test set size: {X_test.shape}")
    
    # Train Random Forest model
    print("\nTraining Random Forest model...")
    rfc = RandomForestClassifier(n_estimators=200, random_state=42)
    rfc.fit(X_train, y_train)
    
    # Make predictions
    rfc_train = rfc.predict(X_train)
    predictions = rfc.predict(X_test)
    
    # Calculate accuracy
    train_accuracy = accuracy_score(y_train, rfc_train)
    test_accuracy = accuracy_score(y_test, predictions)
    
    print(f"Training Accuracy: {train_accuracy:.4f}")
    print(f"Test Accuracy: {test_accuracy:.4f}")
    
    # Classification report
    print("\nClassification Report:")
    print(classification_report(y_test, predictions, target_names=['tested_negative', 'tested_positive']))
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'feature': X.columns,
        'importance': rfc.feature_importances_
    }).sort_values('importance', ascending=False)
    
    print("\nFeature Importance:")
    print(feature_importance)
    
    # Clustering analysis
    print("\nPerforming clustering analysis...")
    
    # Scale the data
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # K-means clustering
    kmeans = KMeans(n_clusters=5, random_state=42)
    cluster_labels = kmeans.fit_predict(X_scaled)
    
    # Add cluster labels to dataframe
    X_df = pd.DataFrame(X)
    X_df["cluster"] = cluster_labels
    
    print("Cluster distribution:")
    cluster_counts = X_df['cluster'].value_counts().sort_index()
    print(cluster_counts)
    
    # Save the model and scaler
    print("\nSaving model and scaler...")
    joblib.dump(rfc, "clf_outcome.pkl")
    joblib.dump(scaler, "scaler.pkl")
    print("Model and scaler saved successfully!")
    
    # Test prediction on a sample
    print("\nTesting prediction on a sample record...")
    sample_record = X.iloc[0:1]  # First record
    sample_prediction = rfc.predict(sample_record)[0]
    sample_true = y.iloc[0]
    
    print(f"Sample record: {sample_record.values[0]}")
    print(f"True outcome: {sample_true} ({le.inverse_transform([sample_true])[0]})")
    print(f"Predicted outcome: {sample_prediction} ({le.inverse_transform([sample_prediction])[0]})")
    print(f"Prediction {'CORRECT' if sample_prediction == sample_true else 'INCORRECT'}")
    
    print("\nDiabetes Prediction Project completed successfully!")
    
    # Optional: Generate some visualizations
    try:
        print("\nGenerating visualizations...")
        
        # Outcome distribution plot
        plt.figure(figsize=(8, 6))
        outcome_counts.plot(kind="bar", color=["#0392cf", "#7bc043"])
        plt.title("Diabetes Outcome Distribution")
        plt.xlabel("Outcome")
        plt.ylabel("Count")
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig("outcome_distribution.png", dpi=300, bbox_inches='tight')
        plt.close()
        
        # Feature importance plot
        plt.figure(figsize=(10, 6))
        feature_importance.plot(x='feature', y='importance', kind='bar')
        plt.title("Feature Importance in Random Forest Model")
        plt.xlabel("Features")
        plt.ylabel("Importance")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig("feature_importance.png", dpi=300, bbox_inches='tight')
        plt.close()
        
        print("Visualizations saved as PNG files!")
        
    except Exception as e:
        print(f"Warning: Could not generate visualizations: {e}")

if __name__ == "__main__":
    main()
