# -*- coding: utf-8 -*-
"""
Created on Tue Jul 14 16:42:04 2026

@author: harsh
"""

import numpy as np
import pickle

# loading the saved model
loaded_model = pickle.load(open('C:/Users/harsh/OneDrive/Desktop/ML Projects/2. Diabetes Prediction/Diabetes-Prediction/diabetes_pred.sav', 'rb'))

# Eg,{ 8,	183,	64,	0,	0,	23.3,	0.672,	32}

input_data = (8,	183,	64,	0,	0,	23.3,	0.672,	32)

# changing the input_data as a numpy array
input_data_as_numpy_array = np.asarray(input_data)

# reshape the array as we are predicting for one instance
input_data_reshaped = input_data_as_numpy_array.reshape(1,-1)


prediction = loaded_model.predict(input_data_reshaped)
print(prediction)

##############################################################################

if(prediction[0]==0):
  print('The person is Non-Diabetic')
else:
  print('The person is Diabetic')