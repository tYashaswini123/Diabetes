# Diabetes Prediction Project

This project implements a machine learning system for predicting diabetes outcomes based on various medical features. The system uses a Random Forest classifier trained on the Pima Indians Diabetes Database.

## Project Overview

The project includes:
- **Data Analysis**: Comprehensive exploration of the diabetes dataset
- **Data Preprocessing**: Handling missing values and feature scaling
- **Machine Learning**: Random Forest classification model
- **Clustering Analysis**: K-means clustering for risk assessment
- **Model Persistence**: Saved models for future use
- **Prediction Interface**: Interactive script for making predictions

## Dataset

The project uses the Pima Indians Diabetes Database, which contains 768 samples with 8 features:
- `preg`: Number of pregnancies
- `plas`: Plasma glucose concentration
- `pres`: Diastolic blood pressure
- `skin`: Triceps skin fold thickness
- `insu`: 2-Hour serum insulin
- `mass`: Body mass index
- `pedi`: Diabetes pedigree function
- `age`: Age

**Target Variable**: `class` (tested_negative or tested_positive)

## Files Description

- `diabetes.csv`: The diabetes dataset
- `run_diabetes_project.py`: Main script to run the complete analysis pipeline
- `predict_diabetes.py`: Interactive script for making predictions
- `clf_outcome.pkl`: Trained Random Forest model
- `scaler.pkl`: Fitted StandardScaler for feature scaling
- `Untitled-1.ipynb`: Original Jupyter notebook
- `PROJECT REPORT Yashaswini T.docx`: Project documentation
- `outcome_distribution.png`: Visualization of outcome distribution
- `feature_importance.png`: Feature importance plot

## Installation

1. Ensure Python 3.7+ is installed
2. Install required packages:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn joblib missingno kneed
```

## Usage

### Running the Complete Analysis

To run the full diabetes analysis pipeline:

```bash
python run_diabetes_project.py
```

This will:
- Load and analyze the dataset
- Preprocess the data
- Train a Random Forest model
- Perform clustering analysis
- Generate visualizations
- Save the trained model and scaler

### Making Predictions

To use the trained model for predictions:

```bash
python predict_diabetes.py
```

The script will:
- Load the trained model
- Allow you to input patient data or use example data
- Provide diabetes prediction with probability
- Assess risk level

## Model Performance

- **Training Accuracy**: 100%
- **Test Accuracy**: 76.38%
- **Model Type**: Random Forest Classifier
- **Number of Estimators**: 200

## Feature Importance

The most important features for diabetes prediction are:
1. **Plasma glucose concentration** (25.9%)
2. **Body mass index** (15.6%)
3. **Age** (13.4%)
4. **Diabetes pedigree function** (13.0%)

## Clustering Results

The K-means clustering identified 5 patient clusters:
- Cluster 0: 42 patients
- Cluster 1: 178 patients
- Cluster 2: 183 patients
- Cluster 3: 226 patients
- Cluster 4: 139 patients

## Data Preprocessing

- Missing values (represented as 0) are replaced with appropriate statistics
- Features are scaled using StandardScaler
- Target variable is encoded using LabelEncoder

## Visualizations

The project generates:
- Outcome distribution plot
- Feature importance plot
- Various exploratory data analysis plots

## Model Persistence

Trained models are saved as pickle files:
- `clf_outcome.pkl`: Random Forest classifier
- `scaler.pkl`: StandardScaler for feature scaling

## Future Improvements

- Implement cross-validation for better model evaluation
- Add more machine learning algorithms for comparison
- Create a web interface for predictions
- Implement ensemble methods
- Add feature engineering techniques

## Requirements

- Python 3.7+
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- joblib
- missingno
- kneed

## Author

Yashaswini T

## License

This project is for educational and research purposes.

## Acknowledgments

- Pima Indians Diabetes Database
- Scikit-learn library
- Python data science community
