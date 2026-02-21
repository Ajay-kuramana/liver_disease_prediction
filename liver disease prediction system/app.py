from flask import Flask, render_template, request
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle
import os

app = Flask(__name__)

# Load or train model
MODEL_PATH = 'liver_model.pkl'
if os.path.exists(MODEL_PATH):
    with open(MODEL_PATH, 'rb') as f:
        model = pickle.load(f)
else:
    # Load dataset
    df = pd.read_csv('liver_disease_dataset.csv')
    X = df.drop('Liver_Disease', axis=1)
    y = df['Liver_Disease']
    
    # Train model
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)
    
    # Save model
    with open(MODEL_PATH, 'wb') as f:
        pickle.dump(model, f)

# Simplified treatment advice for liver disease
TREATMENT_ADVICE = """
**Simple Advice for Liver Disease:**

- See a liver specialist for a treatment plan.
- Eat healthy: more fruits, vegetables, and lean proteins; less junk food and sugar.
- Stop drinking alcohol completely.
- Exercise regularly (e.g., 30 min walking, 5 days a week).
- Quit smoking to protect your liver.
- Take only doctor-approved medications.
- Get regular check-ups to monitor your liver.

**Note**: Consult a doctor for personalized advice.
"""

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get form data
        features = [
            float(request.form['age']),
            1 if request.form['gender'] == 'Male' else 0,
            float(request.form['total_bilirubin']),
            float(request.form['direct_bilirubin']),
            float(request.form['alkaline_phosphotase']),
            float(request.form['alamine_aminotransferase']),
            float(request.form['aspartate_aminotransferase']),
            float(request.form['total_proteins']),
            float(request.form['albumin']),
            float(request.form['albumin_globulin_ratio'])
        ]
        
        # Make prediction
        prediction = model.predict([features])[0]
        probability = model.predict_proba([features])[0][1]
        
        if prediction == 1:
            result = "Liver Disease Detected"
            color = "red"
            advice = TREATMENT_ADVICE
        else:
            result = "No Liver Disease"
            color = "green"
            advice = None
        
        return render_template('index.html', 
                             prediction=result,
                             probability=f"{probability*100:.2f}%",
                             color=color,
                             advice=advice)
    except Exception as e:
        return render_template('index.html', prediction=f"Error: {str(e)}", color="red")

if __name__ == '__main__':
    app.run(debug=True)