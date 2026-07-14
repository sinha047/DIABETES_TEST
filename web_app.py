# -*- coding: utf-8 -*-
"""
Created on Tue Jul 14 17:02:32 2026

@author: harsh
"""

import numpy as np
import pickle
import streamlit as st

# loading the saved model
loaded_model = pickle.load(open('C:/Users/harsh/OneDrive/Desktop/ML Projects/2. Diabetes Prediction/Diabetes-Prediction/diabetes_pred.sav', 'rb'))

# creating a function
def diabetes_pred(input_data):
    input_data = (8,	183,	64,	0,	0,	23.3,	0.672,	32)

    # changing the input_data as a numpy array
    input_data_as_numpy_array = np.asarray(input_data)

    # reshape the array as we are predicting for one instance
    input_data_reshaped = input_data_as_numpy_array.reshape(1,-1)


    prediction = loaded_model.predict(input_data_reshaped)
    print(prediction)

    ##############################################################################

    if(prediction[0]==0):
      return 'The person is Non-Diabetic'
    else:
      return 'The person is Diabetic'
  

def main():
    # giving a title
    st.title('DIABETES PREDICTION')
    
    # getting the input data from the user


    Pregnancies = st.text_input('Number of Pregnancies')
    Glucose = st.text_input('Glucose Level')
    BloodPressure = st.text_input('Blood Pressure value')
    SkinThickness = st.text_input('Skin Thickness value')
    Insulin = st.text_input('Insulin Level')
    BMI = st.text_input('BMI value')
    DiabetesPedigreeFunction = st.text_input('Diabetes Pedigree Function value')
    Age = st.text_input('Age of the Person')
    
    
    # code for prediction
    Diagnosis = ''
    
    # creating a button for prediction
    if st.button('DIABETES TEST RESULTS'):
        Diagnosis = diabetes_pred([Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age])
    
    
    st.success(Diagnosis)
    
    
    
    
if __name__ == '__main__':
    main()
    