#!/usr/bin/env python3
"""
Diabetes Prediction Streamlit App
Interactive web interface for diabetes prediction using machine learning
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import joblib
from sklearn.preprocessing import LabelEncoder
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="Diabetes Prediction System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .prediction-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #1f77b4;
    }
    .success-box {
        background-color: #d4edda;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #28a745;
    }
    .warning-box {
        background-color: #fff3cd;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #ffc107;
    }
    .danger-box {
        background-color: #f8d7da;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #dc3545;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load the diabetes dataset"""
    try:
        df = pd.read_csv('diabetes.csv')
        return df
    except FileNotFoundError:
        st.error("Dataset not found. Please ensure 'diabetes.csv' is in the current directory.")
        return None

@st.cache_resource
def load_model_and_scaler():
    """Load the trained model and scaler"""
    try:
        model = joblib.load('clf_outcome.pkl')
        scaler = joblib.load('scaler.pkl')
        return model, scaler
    except FileNotFoundError:
        st.error("Model files not found. Please run the training script first.")
        return None, None

def predict_diabetes(model, scaler, patient_data):
    """Make diabetes prediction"""
    # Create DataFrame
    df = pd.DataFrame([patient_data])
    
    # Scale features
    df_scaled = scaler.transform(df)
    
    # Make prediction
    prediction = model.predict(df_scaled)[0]
    probability = model.predict_proba(df_scaled)[0]
    
    return prediction, probability

def main():
    # Title
    st.markdown('<h1 class="main-header">🏥 Diabetes Prediction System</h1>', unsafe_allow_html=True)
    
    # Load data and model
    df = load_data()
    model, scaler = load_model_and_scaler()
    
    if df is None or model is None:
        st.stop()
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Choose a page", [
        "🏠 Home", 
        "🔮 Make Prediction", 
        "📊 Data Analysis", 
        "📈 Model Performance",
        "🔍 Explore Dataset"
    ])
    
    if page == "🏠 Home":
        home_page(df)
    elif page == "🔮 Make Prediction":
        prediction_page(model, scaler)
    elif page == "📊 Data Analysis":
        analysis_page(df)
    elif page == "📈 Model Performance":
        model_performance_page()
    elif page == "🔍 Explore Dataset":
        explore_page(df)

def home_page(df):
    """Home page with project overview"""
    st.markdown("## Welcome to the Diabetes Prediction System")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Patients", len(df))
    
    with col2:
        positive_cases = len(df[df['class'] == 'tested_positive'])
        st.metric("Positive Cases", positive_cases)
    
    with col3:
        negative_cases = len(df[df['class'] == 'tested_negative'])
        st.metric("Negative Cases", negative_cases)
    
    st.markdown("---")
    
    st.markdown("""
    ### About This System
    
    This diabetes prediction system uses machine learning to analyze patient data and predict 
    the likelihood of diabetes. The system is built using:
    
    - **Random Forest Classifier** with 76.38% test accuracy
    - **Pima Indians Diabetes Database** with 768 patient records
    - **8 key medical features** for prediction
    
    ### Key Features
    - 🔮 **Real-time Prediction**: Get instant diabetes risk assessment
    - 📊 **Data Visualization**: Interactive charts and analysis
    - 📈 **Model Insights**: Feature importance and performance metrics
    - 🔍 **Dataset Explorer**: Browse and filter patient data
    
    ### How to Use
    1. Navigate to the **Make Prediction** page to assess diabetes risk
    2. Explore **Data Analysis** for insights into the dataset
    3. Check **Model Performance** for accuracy metrics
    4. Use **Explore Dataset** to browse patient records
    """)

def prediction_page(model, scaler):
    """Prediction page with input form"""
    st.markdown("## 🔮 Diabetes Risk Prediction")
    
    st.markdown("""
    Enter patient information below to get a diabetes risk assessment.
    All fields are required for accurate prediction.
    """)
    
    # Input form
    with st.form("prediction_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            preg = st.number_input("Number of Pregnancies", min_value=0, max_value=17, value=1, help="Number of times pregnant")
            plas = st.number_input("Plasma Glucose Concentration", min_value=0, max_value=199, value=120, help="Plasma glucose concentration (mg/dL)")
            pres = st.number_input("Diastolic Blood Pressure", min_value=0, max_value=122, value=70, help="Diastolic blood pressure (mm Hg)")
            skin = st.number_input("Triceps Skin Fold Thickness", min_value=0, max_value=99, value=20, help="Triceps skin fold thickness (mm)")
        
        with col2:
            insu = st.number_input("2-Hour Serum Insulin", min_value=0, max_value=846, value=80, help="2-Hour serum insulin (mu U/ml)")
            mass = st.number_input("Body Mass Index", min_value=0.0, max_value=67.1, value=25.0, format="%.1f", help="Body mass index (weight in kg/(height in m)^2)")
            pedi = st.number_input("Diabetes Pedigree Function", min_value=0.078, max_value=2.42, value=0.5, format="%.3f", help="Diabetes pedigree function")
            age = st.number_input("Age", min_value=21, max_value=81, value=30, help="Age (years)")
        
        submitted = st.form_submit_button("🔮 Predict Diabetes Risk", use_container_width=True)
        
        if submitted:
            # Prepare data
            patient_data = {
                'preg': preg,
                'plas': plas,
                'pres': pres,
                'skin': skin,
                'insu': insu,
                'mass': mass,
                'pedi': pedi,
                'age': age
            }
            
            # Make prediction
            prediction, probability = predict_diabetes(model, scaler, patient_data)
            
            # Display results
            st.markdown("---")
            st.markdown("## 📋 Prediction Results")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if prediction == 1:
                    st.markdown('<div class="danger-box"><h3>⚠️ High Risk</h3><p>Patient is likely to have diabetes</p></div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="success-box"><h3>✅ Low Risk</h3><p>Patient is unlikely to have diabetes</p></div>', unsafe_allow_html=True)
            
            with col2:
                risk_prob = probability[1] * 100
                st.metric("Diabetes Probability", f"{risk_prob:.1f}%")
            
            with col3:
                if risk_prob < 30:
                    risk_level = "Low"
                    color = "green"
                elif risk_prob < 70:
                    risk_level = "Medium"
                    color = "orange"
                else:
                    risk_level = "High"
                    color = "red"
                
                st.markdown(f"**Risk Level:** <span style='color: {color}; font-weight: bold;'>{risk_level}</span>", unsafe_allow_html=True)
            
            # Probability visualization
            fig = go.Figure(go.Indicator(
                mode = "gauge+number",
                value = risk_prob,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Diabetes Risk Probability"},
                gauge = {
                    'axis': {'range': [None, 100]},
                    'bar': {'color': "darkblue"},
                    'steps': [
                        {'range': [0, 30], 'color': "lightgreen"},
                        {'range': [30, 70], 'color': "yellow"},
                        {'range': [70, 100], 'color': "red"}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 90
                    }
                }
            ))
            
            st.plotly_chart(fig, use_container_width=True)

def analysis_page(df):
    """Data analysis page"""
    st.markdown("## 📊 Data Analysis")
    
    # Outcome distribution
    st.markdown("### Diabetes Outcome Distribution")
    fig = px.pie(df, names='class', title="Distribution of Diabetes Outcomes")
    st.plotly_chart(fig, use_container_width=True)
    
    # Feature distributions
    st.markdown("### Feature Distributions")
    
    # Encode target for correlation
    le = LabelEncoder()
    df_encoded = df.copy()
    df_encoded['outcome_encoded'] = le.fit_transform(df['class'])
    
    numeric_cols = ['preg', 'plas', 'pres', 'skin', 'insu', 'mass', 'pedi', 'age']
    
    # Correlation heatmap
    st.markdown("#### Correlation Matrix")
    corr_matrix = df_encoded[numeric_cols + ['outcome_encoded']].corr()
    fig = px.imshow(corr_matrix, text_auto=True, aspect="auto", title="Feature Correlation Matrix")
    st.plotly_chart(fig, use_container_width=True)
    
    # Feature distributions by outcome
    st.markdown("#### Feature Distributions by Outcome")
    
    selected_feature = st.selectbox("Select feature to analyze", numeric_cols)
    
    fig = px.box(df, x='class', y=selected_feature, title=f"Distribution of {selected_feature} by Diabetes Outcome")
    st.plotly_chart(fig, use_container_width=True)
    
    # Statistical summary
    st.markdown("### Statistical Summary")
    st.dataframe(df[numeric_cols].describe())

def model_performance_page():
    """Model performance page"""
    st.markdown("## 📈 Model Performance")
    
    # Performance metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Training Accuracy", "100.0%")
    with col2:
        st.metric("Test Accuracy", "76.38%")
    with col3:
        st.metric("Model Type", "Random Forest")
    
    # Feature importance (from the analysis)
    st.markdown("### Feature Importance")
    
    features = ['plas', 'mass', 'age', 'pedi', 'pres', 'insu', 'skin', 'preg']
    importance = [0.258787, 0.155987, 0.133624, 0.130036, 0.087009, 0.082900, 0.077196, 0.074462]
    
    importance_df = pd.DataFrame({
        'Feature': features,
        'Importance': importance
    }).sort_values('Importance', ascending=True)
    
    fig = px.bar(importance_df, x='Importance', y='Feature', orientation='h',
                 title="Feature Importance in Random Forest Model")
    st.plotly_chart(fig, use_container_width=True)
    
    # Model details
    st.markdown("### Model Configuration")
    
    model_info = {
        'Algorithm': 'Random Forest Classifier',
        'Number of Estimators': 200,
        'Random State': 42,
        'Training Set Size': '514 samples',
        'Test Set Size': '254 samples',
        'Cross-validation': 'Train-Test Split (67%-33%)'
    }
    
    for key, value in model_info.items():
        st.write(f"**{key}:** {value}")
    
    # Classification report info
    st.markdown("### Classification Performance")
    
    performance_data = {
        'Class': ['tested_negative', 'tested_positive'],
        'Precision': [0.81, 0.68],
        'Recall': [0.82, 0.66],
        'F1-Score': [0.82, 0.67],
        'Support': [162, 92]
    }
    
    performance_df = pd.DataFrame(performance_data)
    st.dataframe(performance_df, use_container_width=True)

def explore_page(df):
    """Dataset exploration page"""
    st.markdown("## 🔍 Explore Dataset")
    
    # Dataset overview
    st.markdown("### Dataset Overview")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Records", len(df))
    with col2:
        st.metric("Features", len(df.columns) - 1)
    with col3:
        st.metric("Positive Cases", len(df[df['class'] == 'tested_positive']))
    with col4:
        st.metric("Negative Cases", len(df[df['class'] == 'tested_negative']))
    
    # Filters
    st.markdown("### Filter Data")
    col1, col2 = st.columns(2)
    
    with col1:
        outcome_filter = st.selectbox("Filter by Outcome", ['All', 'tested_positive', 'tested_negative'])
        age_range = st.slider("Age Range", int(df['age'].min()), int(df['age'].max()), 
                             (int(df['age'].min()), int(df['age'].max())))
    
    with col2:
        bmi_range = st.slider("BMI Range", float(df['mass'].min()), float(df['mass'].max()), 
                             (float(df['mass'].min()), float(df['mass'].max())))
        glucose_range = st.slider("Glucose Range", int(df['plas'].min()), int(df['plas'].max()), 
                                 (int(df['plas'].min()), int(df['plas'].max())))
    
    # Apply filters
    filtered_df = df.copy()
    
    if outcome_filter != 'All':
        filtered_df = filtered_df[filtered_df['class'] == outcome_filter]
    
    filtered_df = filtered_df[
        (filtered_df['age'] >= age_range[0]) & 
        (filtered_df['age'] <= age_range[1]) &
        (filtered_df['mass'] >= bmi_range[0]) & 
        (filtered_df['mass'] <= bmi_range[1]) &
        (filtered_df['plas'] >= glucose_range[0]) & 
        (filtered_df['plas'] <= glucose_range[1])
    ]
    
    st.markdown(f"### Filtered Dataset ({len(filtered_df)} records)")
    
    # Display filtered data
    st.dataframe(filtered_df, use_container_width=True)
    
    # Download filtered data
    csv = filtered_df.to_csv(index=False)
    st.download_button(
        label="Download Filtered Data as CSV",
        data=csv,
        file_name='filtered_diabetes_data.csv',
        mime='text/csv',
    )

if __name__ == "__main__":
    main()
