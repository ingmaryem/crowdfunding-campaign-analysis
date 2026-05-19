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
import json
from streamlit_lottie import st_lottie


st.markdown("# CrowdFunding Project Prediction")  

st.write('## 👋 Project Introduction') #Introduce project

st.subheader(':orange[Context]')

multi = """ Crowdfunding allows small time creative entrepreneurs to start-up there projects, by enabling them obtain funding from many different interested individuals or organization. The projects range from, artistic to profit ventures, and entail a wide variety of ideas from creative minds. 
"""
st.markdown(multi)

def load_lottiefile(filepath: str):
   with open(filepath, "r") as f:
    return json.load(f)
lottie_anim1  = load_lottiefile("page_2_anim.json")
st_lottie(lottie_anim1,height=350,width=500)

multi = """ 

There are several crowdfunding websites like Kickstarter, Indigo and more that provide a possibility for these young creative minds to display their ideas and attract investors who in return get rewards once the project is successfully launched.

"""
st.markdown(multi)

st.write('Our case study is based on information and data obtained from the Kickstarter website.')

st.write("In order for a Kickstarter campaign to be considered successful, the project needs to get hundred percent of the funding that the project founder is asking for before the specified launch date, otherwise it is deemed a failure. This is considered an :grey-background[**_all or nothing_**] approach because the backers receive their money back if a campaign is unsuccessful.")


st.subheader(':orange[Project Objective:]')

multi = """ In this Project, we will use information based on classification of previously successful and failed kickstarter projects to predict the success or failure of a crowdFunding Project,

Machine learning algorithms and models will be applied to the data in order to make analyse and make predictions for projects based on results obtained. 


Interest of the project:  
   • Guide creators to successfully set up their project campaign.  
   • Guide creators in making a decision on launching a Kickstarter campaign based on the topic of their project.  

Resources used for the project:  
  • Data:   
    ◦ Data crawled every month since January 2020 to December 2023 (+ 30000 lines)        
      https://webrobots.io/kickstarter-datasets/          
      https://www.kaggle.com/yashkantharia/kickstarter-campaigns-dataset-20 
"""
st.markdown(multi)
st.subheader(':orange[Aim of the Project]')
st.write('**Throught this project we intend to workout answers to these questions:** ')
st.write('- What are the chances of success once a project is uploaded on Kickstarter website?')
st.write('- How can you optimise your project for success?')



