# -*- coding: utf-8 -*-
"""
Created on Tue Jun  4 10:05:18 2024

@author: mery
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
import time


#Import Libraries for Data Visualistation
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.figure_factory as ff
from plotly.subplots import make_subplots
import plotly.subplots as sp
import plotly.graph_objects as go
import calendar
import pycountry
import matplotlib.cm as cm
import plotly.subplots as sp

import json
from streamlit_lottie import st_lottie
import requests

progress_text = "Operation in progress. Please wait."
my_bar = st.progress(0, text=progress_text)

for percent_complete in range(100):
    time.sleep(0.01)
    my_bar.progress(percent_complete + 1, text=progress_text)
time.sleep(1)
my_bar.empty()

def data_visualization():
    st.title("Data Visualization")
    
    # Access the shared dataframes
    df = st.session_state.get('df')
    #df = st.session_state.get('df')
    
    # Your page-specific code here
    if df is not None:
        st.write("DataFrame:")
        st.dataframe(df)
 

st.markdown("# CrowdFunding Project Prediction")


# Access the shared dataframes

#df_raw = st.session_state.df_raw
df = st.session_state.df



#Data Visualization   
 
st.write('## 📊 Data Visualization')

st.subheader(':orange[Visual Analysis]')

with st.container():
   text_col, anim_col = st.columns([3, 2])
   with text_col:
      st.write("""
      **Welcome to the Crowdfunding Project Prediction Visualization Dashboard. In this part, we will explore :**
    - various metrics of Kickstarter projects.
    - understand trends over time.
    - gain insights into what makes a project successful.
""")
   with anim_col:
      def load_lottiefile(filepath: str):
         with open(filepath, "r") as f:
          return json.load(f)
      #lottie_anim1  = load_lottiefile(r"C:\Users\ahimj\CrowdFunding_Project\Streamlit\anim1.json")
      lottie_anim1  = load_lottiefile("anim1.json")
      st_lottie(lottie_anim1,height=350,width=350)
st.divider()
# Plotting the number of projects launched each month
with st.container():
   st.write('### :orange[📈 Kickstarter Trends: 📊 Projects Launched, 🙌 Backers, 💵 Pledged Amounts, and 🏆 Successful Projects  (2009-2023)]')
   st.write("""
    #### 🕰️ How has Fundraising changed over the time? Notice any peaks or drops? Let's dive in.
    - The project count steadily grew from 2009 to 2014. There was a significant increase in 2014, maintaining high levels thereafter with a slight dip from 2015 to 2016. From 2021 to 2023, there was a notable decrease in project numbers.
    - The number of backers increased from 2009 to 2015, slightly decreased from 2016 to 2018, peaked in December 2020, and then decreased until 2023 
    """)
   df_monthly_projects = df.set_index('launched_at').category.resample('MS').count().reset_index()

   fig_projects = px.line(
   df_monthly_projects,
    x='launched_at',
    y='category',
    labels={'launched_at': 'Launch Date', 'category': 'Number of Projects'},
     title='Number of projects launched on Kickstarter, 2009-2023'
     )
   fig_projects.update_traces(line=dict(color='blue'))
   fig_projects.update_layout(xaxis_range=['2009-01-01', '2023-12-01'],yaxis=dict(showgrid=False))



# Plotting the number of backers 
   backers_per_year = df.set_index('launched_at')['backers_count'].resample('Y').sum().reset_index()

   fig_backers = px.line(
   backers_per_year,
   x='launched_at',
   y='backers_count',
   labels={'launched_at': 'Year', 'backers_count': 'Number of Backers'},
   title='Number of Backers on Kickstarter, 2009-2023'
      )

   fig_backers.update_traces(line=dict(color='purple'))
   fig_backers.update_layout(
   yaxis=dict(showgrid=False)
)

   col1, col2 = st.columns(2)

   with col1:
      st.plotly_chart(fig_projects,use_container_width=True)

   with col2:
      st.plotly_chart(fig_backers,use_container_width=True) 
# Plotting the cumulative amount pledged on Kickstarter
   st.write("""
    - The cumulative amount pledged has been increasing more rapidly from 2012 onwards 
    - The number of successful projects increased from 2009 to 2015, with a slight decrease from 2015 to 2016, peaked in 2019, and then declined again. 
    """)
   df_cumulative_pledged = df.set_index('launched_at').sort_index().usd_pledged.cumsum().reset_index()

   fig_pledged = px.line(
   df_cumulative_pledged,
   x='launched_at',
   y='usd_pledged',
   labels={'launched_at': 'Launch Date', 'usd_pledged': 'Cumulative Amount Pledged ($)'},
   title='Cumulative pledges on Kickstarter, 2009-2023'
   )
   fig_pledged.update_traces(line=dict(color='orange'))
   fig_pledged.update_layout(xaxis_range=['2009-01-01', '2023-12-30'],yaxis=dict(showgrid=False))




# Success Rate Over Years

   success_over_years = df[df['state'] == 'successful'].groupby('year_launched').size()
   line_fig = px.line(success_over_years, x=success_over_years.index, y=success_over_years.values,
   title='Successful Projects Over Years', labels={'x': 'Year', 'y': 'Number of successful projects'})
   line_fig.update_layout(showlegend=False, xaxis=dict(showgrid=True), yaxis=dict(showgrid=True), plot_bgcolor='white',
                                   xaxis_showgrid=False, yaxis_showgrid=False)
   line_fig.update_traces(line=dict(color='green')) 


   col3, col4 = st.columns(2)

   with col3:
      st.plotly_chart(fig_pledged,use_container_width=True)

   with col4:
      st.plotly_chart(line_fig,use_container_width=True)
st.divider()
#selection of a year 
st.subheader('🌍 :orange[Success Rate of Projects by Country]')
st.write(""" #### 🌍 How Do Success Rates and Project Distribution Vary Across Different Countries?
         """ )
st.write("### Select Year(s) to Visualize")
unique_years = sorted(df['year_launched'].unique())
selected_years = st.multiselect("Choose year(s):", unique_years, default=unique_years)
if not selected_years:
   st.error("Please select at least one year.")
else:
 # Filter data based on selected years
   filtered_df = df[df['year_launched'].isin(selected_years)]
#map plot with bar chart 
def get_iso3(country_name):
   try:
      country = pycountry.countries.get(name=country_name)
      if country:
         return country.alpha_3
      else:
         return country_name  
   except LookupError:
      return country_name 
# Apply the function to get ISO-3 codes
filtered_df['country_iso3'] = filtered_df['country_name'].apply(get_iso3)

   
iso3_mapping = {
'the Netherlands': 'NLD',
'the United Kingdom': 'GBR',
'the United States': 'USA'
}
# Ensure 'country_iso3' column exists before replacing values
if 'country_iso3' in filtered_df.columns:
    filtered_df['country_iso3'] = filtered_df['country_iso3'].replace(iso3_mapping)

# success rates calculation 
success_counts = filtered_df[filtered_df['state'] == 'successful'].groupby('country_iso3').size().reset_index(name='successful_count')
total_counts = filtered_df.groupby('country_iso3').size().reset_index(name='total_count')
success_rates = pd.merge(success_counts, total_counts, on='country_iso3')
success_rates['success_rate'] = success_rates['successful_count'] / success_rates['total_count'] * 100
#define a unique color 
color_scale=px.colors.sequential.Plasma
# choropleth map
fig_map = px.choropleth(success_rates,
                locations='country_iso3',
                locationmode='ISO-3',
                color='success_rate',
                color_continuous_scale=color_scale,
                title='Success Rate of Projects by Country',
                labels={'success_rate': 'Success Rate (%)'}
                )
fig_map.update_layout(height=600, width=900,
              coloraxis_colorbar=dict(thickness=20, len=0.5),
              coloraxis=dict(cmin=0, cmax=100)
              )
# bar plot for project distribution among countries
   #Sort the data based on 'total_count' in descending order
success_rates_sorted = success_rates.sort_values(by='total_count', ascending=False)
bar_fig = px.bar(success_rates_sorted, x='country_iso3', y='total_count',
             title='Project Distribution by Country',
             labels={'total_count': 'Total Projects', 'country_iso3': 'Country'},
             color='success_rate',
             color_continuous_scale=color_scale
             )
st.write(""" - The majority of projects originate from the US, surpassing the second most prolific country, the UK, by more than six times in total project count. While other countries participate, their number of projects is negligible compared to the US.
   """)
 # Place the map and bar plot side by side
col5, col6 = st.columns(2)

with col5:
    st.plotly_chart(fig_map,use_container_width=True)

with col6:
   st.plotly_chart(bar_fig,use_container_width=True) 
st.divider()
# Plotting the distribution of pledged amounts for each category
# Log-transform the 'usd_pledged' column

st.subheader('💰:orange[Kickstarter Metrics by Category, Goal amount and Pledged amount]')
st.write(""" #### 💰 How are the fundraising goals and pledged amounts distributed across different categories? Let's explore their influence on the success and failure rates among these categories.
         """)
st.write("""
- The distribution was heavily positively skewed, so we applied a log transformation to make the trend clearer.

- In the fundraising goal distribution, the box plots are generally small, indicating low variability within most categories. However, there are numerous outliers.This log transformation makes it clearer that Technology projects generally set significantly higher fundraising goals compared to Art projects.
- In the pledged amount distribution, the box plots are larger, indicating higher variability within most categories. There are fewer outliers overall, but notable outliers are present in the Comics, Dance, and Publishing categories.
""")

df['log_usd_pledged'] = np.log(df['usd_pledged'] + 1)
df['log_usd_goal'] = np.log(df['goal'] + 1)  

# Sort categories by median of log-transformed goals
sorted_categories_goal = df.groupby('category')['log_usd_goal'].median().sort_values().index

# Create sorted box plot for goals
fig_box_2 = px.box(df, x='category', y='log_usd_goal',
               title='Fundraising Goals of Kickstarter Projects by Category',
               labels={'category': 'Category', 'log_usd_goal': 'Goal(log-transformed $)'},
               category_orders={'category': sorted_categories_goal},
               color_discrete_sequence=['#0083B8'])

fig_box_2.update_layout(
xaxis_title=dict(text='Category', font=dict(size=12, family='Arial', color='black')),
yaxis_title=dict(text='Goal', font=dict(size=12, family='Arial', color='black')),
title=dict(text='Fundraising Goals of Kickstarter Projects by Category', font=dict(size=16), x=0, y=0.95)
)

# Sort categories by median of log-transformed pledged amounts
sorted_categories_pledged = df.groupby('category')['log_usd_pledged'].median().sort_values().index

# Create sorted box plot for pledged amounts
fig_box = px.box(df, x='category', y='log_usd_pledged',
             title='Amount Pledged on Kickstarter by Category',
             labels={'category': 'Category', 'log_usd_pledged': 'Amount Pledged(log-transformed $)'},
             category_orders={'category': sorted_categories_pledged},
             color_discrete_sequence=['#0083B8'])

fig_box.update_layout(
xaxis=dict(title='Category', title_font=dict(size=12, family='Arial', color='black')),
yaxis=dict(title='Amount Pledged', title_font=dict(size=12, family='Arial', color='black')),
title=dict(text='Amount Pledged on Kickstarter by Category', font=dict(size=16)),
margin=dict(t=80, b=50, l=80, r=50)
)

col7, col8 = st.columns(2)
with col7:
   st.plotly_chart(fig_box_2, use_container_width=True)
with col8:
   st.plotly_chart(fig_box, use_container_width=True)

#plot the median goal and median pledged per category
# Calculate the median goal and median pledged per category
median_goal_sorted = df.groupby('category')['goal'].median().sort_values(ascending=False)
median_pledged_sorted = df.groupby('category')['usd_pledged'].median().sort_values(ascending=False)

# Create a subplot with 1 row and 2 columns
fig_3 = make_subplots(rows=1, cols=2, subplot_titles=('Median Project Goal ($)', 'Median Pledged per Project ($)'))

st.write("""
- Based on this distribution, we chose to highlight the median fundraising goal and median pledged amount by category. Among all categories, Technology exhibited the highest median goal, followed by Food and Film & Videos. In contrast, Design showed the highest median pledged amount. It's noteworthy that median goals generally surpass median pledged amounts across categories.
""")

# Median project goal bar plot
fig_3.add_trace(
go.Bar(
    x=median_goal_sorted.index,
    y=median_goal_sorted.values,
    marker=dict(color= 'darkturquoise'),
    name='Median Project Goal'
),
row=1, col=1
)

# Median pledged per project bar plot
fig_3.add_trace(
go.Bar(
    x=median_pledged_sorted.index,
    y=median_pledged_sorted.values,
    marker=dict(color='darkturquoise'),
    name='Median Pledged per Project'
),
row=1, col=2
)

# Update layout for better appearance
fig_3.update_layout(
showlegend=False,
xaxis_title_text='Category',
yaxis_title_text='USD',yaxis_showgrid=False,
xaxis2_title_text='Category',
yaxis2_title_text='USD',yaxis2_showgrid=False,
margin=dict(t=100, b=50)
)

# Display the plot in Streamlit
st.plotly_chart(fig_3)  

st.write("""
- The categories with the highest success rates are Comics, Dance, and Design, whereas Technology, Journalism, and Crafts show the lowest success rates. Conversely, for failure rates, Crafts, Journalism, and Technology exhibit the highest rates.

- Categories like Comics, Dance, and Design may have higher success rates because they set realistic goals that are attainable within their community or niche, whereas categories like Technology, Journalism, and Crafts may face challenges in meeting their ambitious funding goals.
- From a business perspective, categories like Crafts may struggle to captivate the attention of investors due to various factors such as market demand, perceived value proposition, or competitive landscape. Understanding these dynamics can help project creators better strategize their funding goals and campaign approaches to enhance their success rates. 
""")

# Plot success rate by category
# Aggregate data by category and state
category_counts = df.groupby('category')['state'].value_counts().unstack(fill_value=0)

# Calculate total projects per category
category_counts['total'] = category_counts.sum(axis=1)

# Calculate success and failure rates
category_counts['success_rate'] = category_counts['successful'] / category_counts['total']
category_counts['failure_rate'] = category_counts['failed'] / category_counts['total']

# Reset index for plotting
category_rates = category_counts.reset_index()
# Sort by success rate
category_rates_sorted = category_rates.sort_values(by='success_rate', ascending=False)
fig_success = px.bar(category_rates_sorted, x='category', y='success_rate',
                 title='Success Rate by Category',
                 labels={'success_rate': 'Success Rate', 'category': 'Category'},
                 color_discrete_sequence = ['#6FCF97']
                 )

fig_success.update_layout(xaxis_title=None, yaxis_title='Success Rate',yaxis=dict(showgrid=False))
# Sort by failure rate
category_rates_sorted = category_rates.sort_values(by='failure_rate', ascending=False)

# Plot failure rate by category
fig_failure = px.bar(category_rates_sorted, x='category', y='failure_rate',
                 title='Failure Rate by Category',
                 labels={'failure_rate': 'Failure Rate', 'category': 'Category'},
                color_discrete_sequence = ['#FF8080'])

fig_failure.update_layout(xaxis_title=None, yaxis_title='Failure Rate',yaxis=dict(showgrid=False))

col9, col10 = st.columns(2)

with col9:
    st.plotly_chart(fig_success,use_container_width=True)

with col10:
   st.plotly_chart(fig_failure,use_container_width=True) 

st.divider()
st.subheader('📊:orange[Various metrics of Kickstarter projects by launch month.]')
st.write(""" #### **🚀When is the optimal time to launch a project?**
   """ )
st.write("""
- July emerges as the most popular month for project launches, while December is the least frequent.
- Interestingly, both months show lower success rates, median pledge amounts, backers per project, and median pledged amounts per backer.
- Median goal sizes remain relatively consistent across most months, with January being an exception for slightly smaller goals.
- October stands out as the optimal launch month, boasting the highest median pledged amount per project, success rate, and backers per project.
""")

# Function to create plots of months using Plotly
def plot_monthly_stats(df):
# Create subplots
   fig = make_subplots(
    rows=3, cols=2, 
    subplot_titles=(
        'Number of projects launched', 
        'Median project goal ($)', 
        'Median pledged per project ($)', 
        'Proportion of successful projects', 
        'Median backers per project', 
        '' )  )
   color = ['#0083B8']
   months = list(calendar.month_name)[1:]

# Number of projects launched
   proj_count = df.groupby('launch_month').size().reindex(months)
   fig.add_trace(go.Bar(x=proj_count.index, y=proj_count, marker_color=color[0]), row=1, col=1)

# Median project goal
   median_goal = df.groupby('launch_month')['goal'].median().reindex(months)
   fig.add_trace(go.Bar(x=median_goal.index, y=median_goal, marker_color=color[0]), row=1, col=2)

# Median pledged per project
   median_pledged = df.groupby('launch_month')['usd_pledged'].median().reindex(months)
   fig.add_trace(go.Bar(x=median_pledged.index, y=median_pledged, marker_color=color[0]), row=2, col=1)

# Proportion of successful projects
   month_df = pd.get_dummies(df.set_index('launch_month')['state']).groupby('launch_month').sum()
   prop_success = month_df.div(month_df.sum(axis=1), axis=0)['successful'].reindex(months)
   fig.add_trace(go.Bar(x=prop_success.index, y=prop_success, marker_color=color[0]), row=2, col=2)

# Median backers per project
   median_backers = df.groupby('launch_month')['backers_count'].median().reindex(months)
   fig.add_trace(go.Bar(x=median_backers.index, y=median_backers, marker_color=color[0]), row=3, col=1)

# Update layout
   fig.update_layout(
    height=1000, 
    title_text='',
    showlegend=False )
   return fig

# Streamlit function
def main():
    
   fig = plot_monthly_stats(df)
   st.plotly_chart(fig)

if __name__ == "__main__":
   main()
   
   # Plotting the campaign days histogram using Plotly
fig_11 = go.Figure()

st.write (""" - Most campaigns typically last between 30 to 40 days from launch to deadline. This duration allows projects to sustain interest and prompt immediate support from backers. It avoids the risk of waning enthusiasm over a longer period, ensuring creators can engage effectively and leverage initial interest to maximize funding success.
- August sees the highest number of campaign deadlines because many projects start in July, typically lasting around 30 days. This timing results in a peak of campaigns ending in August.
          """)
# Create a histogram
fig_11.add_trace(go.Histogram(
x=df['campaign_days'],
xbins=dict(start=0, end=70, size=10),
marker_color='#0083B8',
name='Frequency'
))

# Update layout for the histogram
fig_11.update_layout(
title='Campaign Days Frequency',
xaxis_title='Campaign Days',
yaxis_title='Frequency',
bargap=0.2,
template='plotly_white'
)

# Count the number of campaign days by count for bar chart
deadline_counts = df['deadline_month'].value_counts().sort_index()
months_in_order = list(calendar.month_name)[1:]  
deadline_counts = deadline_counts.reindex(months_in_order)
# Plotting the campaign days count bar chart using Plotly
fig_deadline = go.Figure(data=[
go.Bar(x=deadline_counts.index, y=deadline_counts.values, marker_color='#0083B8')
])

# Update layout for the bar chart
fig_deadline.update_layout(
title='Number of campaign deadline by month',
xaxis_title='Month',
yaxis_title='Frequency',
xaxis_tickangle=-45
)
col11, col12 = st.columns(2)

with col11:
    st.plotly_chart(fig_11,use_container_width=True)

with col12:
   st.plotly_chart(fig_deadline,use_container_width=True)


# Count success and failure based on staff_pick
pick_df = pd.get_dummies(df.set_index('staff_pick').state).groupby('staff_pick').sum()

# Plotly figure for Success/Failed based on staff_pick
fig_staff_pick = go.Figure()

# Define colors for success and failure
colors = ['#FF8080', '#6FCF97']  

# Add bars for success and failure
fig_staff_pick.add_trace(go.Bar(
x=pick_df.index,
y=pick_df['failed'],
name='Failed',
marker_color=colors[0]
))
fig_staff_pick.add_trace(go.Bar(
x=pick_df.index,
y=pick_df['successful'],
name='Successful',
marker_color=colors[1]
))

# Update layout for Success/Failed based on staff_pick
fig_staff_pick.update_layout(
title='Success/Failed based on Staff Pick',
xaxis_title='Staff Pick',
yaxis_title='Count',yaxis=dict(showgrid=False),
barmode='group',
template='plotly_white'
)

# Grouping median backers count by staff_pick
median_backers = df.groupby('staff_pick')['backers_count'].median().reset_index()

# Define the figure
fig_backers_count = go.Figure()

# Add bars for median backers count
fig_backers_count.add_trace(go.Bar(
x=median_backers['staff_pick'],
y=median_backers['backers_count'],
marker_color=['#FF8080', '#6FCF97'],
text=median_backers['backers_count'],  
textposition='outside',  
))

# Update layout for Median backers count
fig_backers_count.update_layout(
title='Median Backers Count based on Staff Pick',
xaxis_title='Staff Pick',
yaxis_title='Median Backers Count',
barmode='group',  
template='plotly_white', yaxis=dict(showgrid=False)
)


# Plotly figure for Median goal amount
fig_goal = go.Figure()

x_categories = ['False', 'True']  

# Add bar for Median goal amount
fig_goal.add_trace(go.Bar(
x=x_categories,
y=df.groupby('staff_pick')['goal'].median(),
marker_color=colors
))

# Update layout for Median goal amount
fig_goal.update_layout(
title='Median Goal Amount based on Staff Pick',
xaxis_title='Staff Pick',
yaxis_title='Median Goal Amount',yaxis=dict(showgrid=False),
barmode='group', 
template='plotly_white'
)

# Plotly figure for Median pledged amount
fig_pledged = go.Figure()

x_categories = ['False', 'True'] 

# Add bar for Median pledged amount
fig_pledged.add_trace(go.Bar(
x=x_categories,
y=df.groupby('staff_pick')['usd_pledged'].median(),
marker_color=colors
))

# Update layout for Median pledged amount
fig_pledged.update_layout(
title='Median Pledged Amount based on Staff Pick',
xaxis_title='Staff Pick',
yaxis_title='Median Pledged Amount',yaxis=dict(showgrid=False),
barmode='group',  
template='plotly_white'
)

# Display the figures using Streamlit columns
st.subheader('🌟:orange[Kickstarter Metrics by Staff Pick Status]')
st.write("""
- Projects endorsed as "staff-picked" have a significantly lower failure rate of around 10%, whereas projects not endorsed have a higher failure rate of approximately 45%.
- On average, staff-picked projects attract nearly eight times more backers compared to those not selected by staff.
- The median goal and pledged amount for staff-picked projects are both set at $10,000 USD.
""")

# Display the figures in columns
col13, col14, col15, col16 = st.columns(4)

with col13:
   st.plotly_chart(fig_staff_pick)

with col14:
   st.plotly_chart(fig_backers_count)

with col15:
   st.plotly_chart(fig_goal)

with col16:
   st.plotly_chart(fig_pledged)







