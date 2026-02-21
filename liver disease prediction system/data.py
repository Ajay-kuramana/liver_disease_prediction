import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

def generate_liver_disease_dataset(n_samples=1000):
    np.random.seed(42)
    
    # Define possible values for categorical features
    gender = np.random.choice(['Male', 'Female'], n_samples)
    
    # Generate numerical features with realistic ranges
    data = {
        'Age': np.random.randint(18, 80, n_samples),
        'Gender': gender,
        'Total_Bilirubin': np.round(np.random.uniform(0.1, 5.0, n_samples), 1),
        'Direct_Bilirubin': np.round(np.random.uniform(0.0, 2.5, n_samples), 1),
        'Alkaline_Phosphotase': np.random.randint(50, 400, n_samples),
        'Alamine_Aminotransferase': np.random.randint(10, 100, n_samples),
        'Aspartate_Aminotransferase': np.random.randint(10, 100, n_samples),
        'Total_Protiens': np.round(np.random.uniform(5.0, 8.5, n_samples), 1),
        'Albumin': np.round(np.random.uniform(2.5, 5.5, n_samples), 1),
        'Albumin_and_Globulin_Ratio': np.round(np.random.uniform(0.5, 2.0, n_samples), 1)
    }
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Generate target variable (Liver_Disease) based on some logic
    # Higher values of certain features increase likelihood of disease
    df['Liver_Disease'] = (
        (df['Total_Bilirubin'] > 1.5) |
        (df['Direct_Bilirubin'] > 0.7) |
        (df['Alkaline_Phosphotase'] > 200) |
        (df['Alamine_Aminotransferase'] > 50) |
        (df['Aspartate_Aminotransferase'] > 50) |
        (df['Albumin'] < 3.5)
    ).astype(int)
    
    # Add some noise to make it realistic
    noise = np.random.choice([0, 1], n_samples, p=[0.9, 0.1])
    df['Liver_Disease'] = df['Liver_Disease'] ^ noise
    
    # Encode categorical variable
    le = LabelEncoder()
    df['Gender'] = le.fit_transform(df['Gender'])
    
    # Save to CSV
    df.to_csv('liver_disease_dataset.csv', index=False)
    print(f"Generated dataset with {n_samples} samples and saved to 'liver_disease_dataset.csv'")

if __name__ == "__main__":
    generate_liver_disease_dataset()