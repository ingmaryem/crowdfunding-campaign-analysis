# -*- coding: utf-8 -*-
"""
Created on Tue Jun  4 10:05:18 2024

@author: ahimj
"""
#Import Libraries for StreamLit
import streamlit as st
import io
from io import StringIO
import importlib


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
import json
from streamlit_lottie import st_lottie

st.markdown("# CrowdFunding Project Prediction")
#st.sidebar.markdown("# 4. Conclusion 👋")

st.write('## 💬 Conclusion')

st.write('### :orange[Next Steps....]')

st.write(""" With each of us hustling with our own busy schedules, time was our biggest constraint while working on this project and grasping new concepts. 

**if we had more time....**

1. **Demonstration of Machine Learning Models:**
   - A short demo, on how our model predicts the success or failure of the project, with given sample data. Showcasing how different features impact predictions
    and allowing for interactive exploration of the model's behavior. would have given a deeper insight on how the model works.

2. **Model Performace Enhancement:**
   - This involves hyperparameter tuning for our selected model and the others models. 
     Experimenting with different algorithsm to further compare and understand the models'performace while experimenting with different algorithms, and ensemble methods to enhance predictive accuracy and robustness.
   
3. **Dimensionality Reduction:**
   - Implementing Principal Component Analysis (PCA) or other dimensionality reduction techniques would help in identifying the most significant features, reducing noise, and improving model performance.

4. **Time-Series Analysis:**
   - Conducting a more detailed time-series analysis could uncover trends and seasonal patterns in project launches and success rates. This would help in understanding how external factors influence project outcomes over time.

5. **Exploring External Data Sources:**
   - Integrating additional data sources,would provide a more comprehensive understanding of the factors influencing project success on Kickstarter.
""")


st.write('### :orange[Questions & Comments]')

def load_lottiefile(filepath: str):
   with open(filepath, "r") as f:
    return json.load(f)
lottie_anim1  = load_lottiefile("conclusion_anim.json")
st_lottie(lottie_anim1,height=800,width=800)

    

