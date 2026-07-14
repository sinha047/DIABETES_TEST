# Diabetes Prediction Web App

A machine learning web application that predicts whether a person is likely to be diabetic based on key health metrics, built with **Python**, **Scikit-learn**, and **Streamlit**.

## 📋 Overview

This project uses a Support Vector Machine (SVM) classification model trained on the Pima Indians Diabetes Dataset to predict diabetes risk. The app takes in basic health parameters from the user and returns an instant prediction through a simple, interactive web interface.

## 🚀 Features

- Real-time diabetes prediction based on user input
- Clean and simple Streamlit UI
- Data preprocessing with StandardScaler for accurate predictions
- Trained SVM classifier for binary classification (Diabetic / Non-Diabetic)

## 🧠 Tech Stack

- **Python**
- **Scikit-learn** – model training (SVM Classifier)
- **Pandas & NumPy** – data handling and preprocessing
- **Streamlit** – web app interface
- **Pickle** – model and scaler serialization

## 📊 Input Parameters

The model takes the following inputs to make a prediction:

- Number of Pregnancies
- Glucose Level
- Blood Pressure
- Skin Thickness
- Insulin Level
- BMI (Body Mass Index)
- Diabetes Pedigree Function
- Age

## ⚙️ How It Works

1. User enters health metrics through the web interface.
2. Input data is standardized using a pre-fitted `StandardScaler`.
3. The trained SVM model processes the scaled data.
4. The app displays whether the person is **Diabetic** or **Non-Diabetic**.

## 🖥️ Running the App Locally

```bash
git clone https://github.com/yourusername/Diabetes-Prediction.git
cd Diabetes-Prediction
pip install -r requirements.txt
streamlit run web_app.py
```

## 📁 Project Structure

```
Diabetes-Prediction/
│
├── web_app.py              # Streamlit web application
├── diabetes_pred.sav       # Trained SVM model (pickle file)
├── scaler.sav               # Fitted StandardScaler (pickle file)
├── requirements.txt         # Python dependencies
└── README.md                 
```

## 📈 Model Performance

The SVM model was trained and evaluated on the Pima Indians Diabetes Dataset, achieving reliable accuracy in distinguishing between diabetic and non-diabetic cases based on the provided health indicators.

## ⚠️ Disclaimer

This tool is intended for educational and demonstrative purposes only. It is **not a substitute for professional medical advice, diagnosis, or treatment**. Always consult a qualified healthcare provider for medical concerns.

## 👤 Author

**Harsh**
