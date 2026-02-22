The Liver Disease Prediction System is a Machine Learning-based web application designed to predict the likelihood of liver disease in patients using key medical attributes. By analyzing clinical parameters such as bilirubin levels, liver enzymes, protein levels, and other diagnostic indicators, 
the system provides an early prediction that can support medical professionals in decision-making.This project aims to assist healthcare practitioners by offering a quick, data-driven assessment tool that helps in identifying potential liver conditions at an early stage,
improving the chances of timely treatment and better patient outcomes.

Problem Statement

Liver disease is a major health concern that can become life-threatening if not diagnosed at an early stage. Accurate detection often depends on detailed medical analysis and expert interpretation, which can sometimes be time-consuming and subject to human limitations.

To address this challenge, this project leverages Machine Learning techniques to analyze clinical data and assist in early prediction. The system is designed to:

1.Identify meaningful patterns in patient medical records

2.Predict the probability of liver disease based on diagnostic attributes

3.Deliver instant, user-friendly results through a web-based interface

4.By combining medical data analysis with intelligent algorithms, the system aims to support healthcare professionals in making faster and more informed decisions.

Tech Stack :

The following technologies and tools were used to develop this project:

🔹 Backend

Python – Core programming language used for development

Django / Flask – Web framework used to build and manage the web application

Scikit-learn – Machine Learning library used for training and evaluating the prediction model

🔹 Frontend

HTML – Structure of the web pages

CSS – Styling and layout design

Bootstrap – Responsive and user-friendly UI components

🔹 Libraries & Tools

Pandas – Data manipulation and preprocessing

NumPy – Numerical computations

Matplotlib – Data visualization

Scikit-learn – Model building and evaluation

Pickle – Model serialization and deployment

🔹 Database

SQLite

📁 Project Structure :
LIVER-DISEASE-PREDICTION-SYSTEM/
│
├── static/
│   ├── styles.css
│   └── New Text Document.txt
│
├── templates/
│   ├── index.html
│   └── New Text Document.txt
│
├── app.py
├── data.py
├── liver_disease_dataset.csv
├── liver_model.pkl
└── README.md

🧠 Machine Learning Tools :
Scikit-learn:
Scikit-learn is the primary machine learning library used to build, train, and evaluate the liver disease prediction model using reliable classification algorithms.

Pandas:
Pandas is used to load the dataset, structure the data properly, and perform necessary preprocessing steps such as cleaning and feature selection before training the model.

NumPy:
NumPy is used for performing numerical computations and handling array-based data efficiently, supporting the mathematical operations required during model development.

Pickle:
Pickle is used to save the trained machine learning model as a .pkl file, enabling it to be easily loaded into the Flask application for real-time predictions without retraining.
