# -*- coding: utf-8 -*-
"""
Created on Mon Jun 17 10:31:44 2024

@author: ahimj
"""
#Import Libraries for StreamLit
import streamlit as st
import io
from io import StringIO
import importlib
import joblib
import os

#Import Libraries for Data Exploration
import pandas as pd
import seaborn as sns
import numpy as np


#Import Libraries for Data Visualistation
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.figure_factory as ff
from plotly.subplots import make_subplots
import plotly.subplots as sp
import plotly.graph_objects as go

# Machine Learning Libraries
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import OneHotEncoder
from sklearn.metrics import f1_score
from imblearn.over_sampling import RandomOverSampler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import roc_curve
from sklearn.metrics import auc
from sklearn.metrics import confusion_matrix 
from sklearn.metrics import precision_score 
from sklearn.metrics import recall_score 
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.model_selection import cross_val_score
from xgboost import XGBClassifier
import time

progress_text = "Operation in progress. Please wait."
my_bar = st.progress(0, text=progress_text)

for percent_complete in range(100):
    time.sleep(0.01)
    my_bar.progress(percent_complete + 1, text=progress_text)
time.sleep(1)
my_bar.empty()
    
 

st.title('CrowdFunding Project Prediction')

st.write('## 🖥️ Machine Learning')

st.subheader(':orange[The Models]')

# Initialize models


# Initialize models
models = {
    'K-Nearest Neighbors': {
        'class_report_image': "class_report_knn.png",      #change files path
        'roc_curve_image': "roc_curve_knn.png",
        'confusion_matrix':"conf_matrix_knn.png",
        'conclusions': """
             1. AUC: 0.6928
             2. Precision for "Failed" is 0.66, which means when the model predicts an outcome as "Failed", it is correct 66% of the time
             3. Recall for "Failed" is 0.38, which means out of all the actual "Failed" cases, the model only identifies 38% correctly
             4. Solution: model selection, re-training, handling class imbalance
    """},
    'Logistic Regression': {
        'class_report_image': "class_report_lr.png",
        'roc_curve_image': "roc_curve_lr.png",
        'confusion_matrix':"conf_matrix_lr.png",
        #'feature_importance':"feature_importance_lr.png",
        'feature_importance':"feature_importance_lr_new.png",
        'conclusions': """
            1. AUC: 0.7259
            2. F1-score indicates that the model achieves a reasonable balance between identifying true positives and minimizing false positives, but it's still not capturing enough of the "Failed" cases
            3. Main concern remains the low recall for "Failed" class
            4. Solution: feature engineering and selection, model selection"""
    },
    'Random Forest': {
        'class_report_image': "class_report_rf.png",
        'roc_curve_image': "roc_curve_rf.png",
        'confusion_matrix':"conf_matrix_rf.png",
        'feature_importance':"feature_importance_rf.png",
        'conclusions': """
            1. AUC: 0.7553
            2. Overall accuracy is 71%, good model performance by market standard
            3. Still decided to go for XGB for marginal gain and training purposes """
    },
    'XGBoost': {
        'class_report_image': "initial_classification_report.png",
        'roc_curve_image': "initial_roc_curve_xgb.png",
        'confusion_matrix':"initial_confusion_matrix_xgb.png",
        'feature_importance':"model_feature_importance.png",
        'conclusions': """
            1. AUC: 0.77867
            2. Slightly higher precision for both classes
            3. Improved recall - XGBoost is beter at identifying both types of outcomes
            4. Better balance between precision and recall (higher F1-score)
            5. This model has the higher predictive power, AUC 0.778. """,
        'fine_tuning_button': True
    }
}

# Define dropdown menu options
# Create tabs for each model
tab_titles = list(models.keys())
tabs = st.tabs(tab_titles)

#--------------------

for tab, model_name in zip(tabs, tab_titles):
    with tab:
# Model specific actions
            model_info = models[model_name]
            st.header(model_name)
            class_report_image = model_info['class_report_image']
            roc_curve_image = model_info['roc_curve_image']
            confusion_matrix = model_info['confusion_matrix']
            conclusions = model_info['conclusions']
            feature_importance = model_info.get('feature_importance')

            # Display confusion matrix and ROC curve side by side
            # Display Confusion Matrix
            st.markdown("<h1 style='font-size:24px;'>Confusion Matrix</h1>", unsafe_allow_html=True)
            st.image(model_info['confusion_matrix'], width=750)

            # Display ROC Curve
            st.markdown("<h1 style='font-size:24px;'>ROC Curve</h1>", unsafe_allow_html=True)
            st.image(model_info['roc_curve_image'], width=750)
            

            # Display Feature Importance
            st.markdown("<h1 style='font-size:24px;'>Feature Importance</h1>", unsafe_allow_html=True)
            if feature_importance and os.path.exists(feature_importance):  # Check if feature importance file path exists
                st.image(feature_importance, width=750)
            else:
                st.write("Feature Importance not available for this model.")
    
            # Display classification report for the selected model
            st.markdown("<h1 style='font-size:24px;'>Classification Report</h1>", unsafe_allow_html=True)
            st.image(model_info['class_report_image'], width=500)
            #with open(model_info['class_report_image'], 'r') as file:
                    #st.text(file.read())
            
            # Display conclusions
            st.markdown("<h1 style='font-size:24px;'>Conclusions</h1>", unsafe_allow_html=True)
            st.markdown(model_info['conclusions'])


        #Button to display fine tunning process
            if 'fine_tuning_button' in model_info and model_info['fine_tuning_button']:
                    if st.button('Fine tuning'):
                        st.markdown("<h1 style='font-size:20px;'>Classification Report</h1>", unsafe_allow_html=True)
                        st.image("best_model_classification_report.png", width=500)
                        #with open(r"C:\Users\ahimj\CrowdFunding_Project\Streamlit\best_model_classification_report.txt") as file:
                            #st.text(file.read())
                        
                        st.markdown("Best Model ROC AUC Score: 0.781", unsafe_allow_html=True)
                        st.image("best_model_roc_curve.png", width=800)
                        st.image("best_model_feature_importance.png", width=800)
