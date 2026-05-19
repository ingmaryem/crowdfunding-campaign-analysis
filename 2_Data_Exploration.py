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
import time

     
progress_text = "Operation in progress. Please wait."
my_bar = st.progress(0, text=progress_text)

for percent_complete in range(100):
    time.sleep(0.01)
    my_bar.progress(percent_complete + 1, text=progress_text)
time.sleep(1)
my_bar.empty()

st.markdown("# CrowdFunding Project Prediction")



#Data Exploration    

st.write('## 📖 Data Exploration') 

st.subheader(':orange[Explore the Original Dataframe]')

multi = """ Understanding the unique features of the data collected is critical to the prediction of crowdfunding projects success.

We used a sample datafile from each month of the year between January 2019 to December 2023(48 .csv datafiles). The files were merged into one large data file. 

"""
st.markdown(multi)

st.write('At a glance, here is what the resulting dataset looked like:')

df_org_view = st.checkbox('Overview of the original dataframe')
if df_org_view:
   st.image('Overview of Original Dataframe.png')
   
df_org_missing_values = st.checkbox('Missing values per Column for original Dataframe')
if df_org_missing_values:
   st.image('Original dataframe_Sum of Missing values per column.png')
   
df_org_datatype_info = st.checkbox('Column DataTypes')
if df_org_datatype_info:
   st.write('**Variable Datatypes for original Dataframe:** bool(5), float64(11), int64(6), object(26)')


st.subheader(":orange[Description for all Variables]")


def description(variable):
    if variable == 'backers_count':
        describe = '**backers_count:** number of people who contributed funds to the project'
    
    elif variable == 'blurb':
        describe = '**blurb:** A short text description of the project'
    
    elif variable == 'category':
        describe =  '**category:** contains the category and sub-category of the project'
    
    elif variable == 'converted_pledged_amount':
        describe ="**converted_pledged_amount:** amount of money pledged, converted to the currency in the 'current_currency' column"
    
    elif variable =='country':
        describe = '**country:** country the project creator is from'
    
    elif variable =='created_at':
        describe ='**created_at:** date and time of when the project was initially created on Kickstarter'
    
    elif variable == 'creator':
        describe ='creator:** name of the project creator and other information about them, e.g. Kickstarter id number'
    
    elif variable =='currency':
        describe ='**currency:** original currency the project goal was denominated in'
    
    elif variable =='currency_symbol':
        describe ='**currency_symbol:** symbol of the original currency the project goal was denominated in'
    
    elif variable =='currency_trailing_code':
        describe = '**currency_trailing_code:** code of the original currency the project goal was denominated in'
    
    elif variable =='current_currency':
        describe ='**current_currency:** currency the project goal was converted to'
    
    elif variable == 'deadline':
        describe ='**deadline:** date and time of when the project will close for donations'
    
    elif variable =='disable_communication':
        describe ='**disable_communication** whether or not a project owner disabled communication with their backers'
    
    elif variable =='friends':
        describe ='**friends:** unclear (null or empty)'
    
    elif variable == 'fx_rate':
        describe = '**fx_rate:** foreign exchange rate between the original currency and the current_currency'
    
    elif variable =='goal':
        describe = '**goal:** funding goal'
    
    elif variable == 'is_backing':
        describe = '**is_backing:** unclear (null or false)'
    
    elif variable =='is_starrable':
        describe ='**is_starrable** whether or not a project can be starred (liked and saved) by users'
    
    elif variable =='is_starred':
        describe ='**is_starred:** whether or not a project has been starred (liked and saved) by users'
    
    elif variable == 'launched_at':
        describe = '**launched_at:**  date and time of when the project was launched for funding'
    
    elif variable == 'location':
        describe = '**location:** contains the town or city of the project creator'
    
    elif variable == 'name':
        describe = '**name:** name of the project'
    
    elif variable == 'permissions':        
        describe ='**permissions:** unclear (null or empty)'
    
    elif variable == "photo":
        describe ="**photo:** - contains a link and information to the project's photo/s"
    
    elif variable =='pledged':
        describe ='**pledged** amount pledged in the current_currency'
    
    elif variable == "profile":
        describe = "**profile:** details about the project's profile, including id number and various visual settings"
    
    elif variable =='slug':
        describe ='**slug:** name of the project with hyphens instead of spaces'
        
    elif variable =="source_url":
        describe ="**source_url:** url for the project's category"
        
    elif variable =='spotlight':
        describe ='**spotlight:** - after a project has been successful, it is given a spotlight status on the Kickstarter website'
            
    elif variable == 'staff_pick':
        describe ='**staff_pick** If someone from the Kickstarter team loves your project and highlights it as staff_pick when it was launched/live. It means extra exposure for your project, and it obtains a staff_pick badge'
    
    elif variable =='state':
        describe ='**state:** whether a project was successful, failed, canceled, suspending or still live'
        
    elif variable =="state_changed_at":
        describe ="**state_changed_at:** - date and time of when a project's status was changed (same as the deadline for successful and failed projects)"
            
    elif variable == 'static_usd_rate':
        describe ='static_usd_rate - conversion rate between the original currency and USD',
    
    elif variable == "urls":
        describe = "**urls:** url to the project's page"
        
    elif variable =='usd_pledged':
        describe = '**usd_pledged:** amount pledged in USD'
            
    elif variable =='usd_type':
        describe = '**usd_type:** domestic or international'
             
    else :
        describe = 'Unknown variable'
    
    return describe

variable_choice = ['backers_count', 'blurb', 'category', 'converted_pledged_amount','country','created_at','creator','currency','currency_symbol',
                   'currency_trailing_code','current_currency','deadline','disable_communication','friends','fx_rate','goal','is_backing','is_starrable',
                   'is_starred','launched_at','location','name','permissions',"photo", 'pledged',"profile",'slug',"source_url",'staff_pick','state',
                   "state_changed_at","urls",'usd_pledged','usd_type']

variable_option = st.selectbox('**Choose a variable from the list to view its description:**', variable_choice)
st.write('**Description👇**')
st.write(description(variable_option))



st.subheader(':orange[The Current Dataframe]')

st.write('In order to come to have the current shape of the Dataframe, the original dataset underwent data-cleaning and feature engineering. Based on existing data, new columns were created and irrelevant features were dropped, or transformed by extraction of useable data')

st.write('**View of the Current Dataframe**')

df_raw_view = st.checkbox('Shape of the current dataframe')
if df_raw_view:
   st.image('Shape of Current Dataframe.png')
   
   
df_raw_datatype_info = st.checkbox('DataType Information for current Dataframe')
if df_raw_datatype_info:
   st.image('DataType Information_Current dataframe.png')


