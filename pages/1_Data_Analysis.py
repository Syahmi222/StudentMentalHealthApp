# ======================================================
# IMPORT LIBRARIES
# ======================================================

import streamlit as st
import pandas as pd
import plotly.express as px

# ======================================================
# PAGE CONFIGURATION
# ======================================================

st.set_page_config(
    page_title="Data Analysis",
    page_icon="📊",
    layout="wide"
)

# ======================================================
# PAGE TITLE
# ======================================================

st.title("📊 Mental Health Data Analysis")

st.write(
    "This page presents exploratory data analysis and visualization "
    "for the Malaysia University Mental Health Dataset."
)

# ======================================================
# LOAD DATASET
# ======================================================

df = pd.read_csv("malaysia_university_mentalhealth.csv")

# ======================================================
# DATASET OVERVIEW
# ======================================================

st.subheader("Dataset Overview")

# CREATE 3 COLUMNS
col1, col2, col3 = st.columns(3)

# TOTAL ROWS
with col1:
    st.metric("Rows", df.shape[0])

# TOTAL COLUMNS
with col2:
    st.metric("Columns", df.shape[1])

# DATASET SOURCE
with col3:
    st.metric("Malaysia Dataset", "Yes")

st.markdown("---")

# ======================================================
# DATASET PREVIEW
# ======================================================

st.subheader("Dataset Preview")

# DISPLAY FIRST 20 ROWS
st.dataframe(df.head(20), use_container_width=True)

st.markdown("---")

# ======================================================
# DEPRESSION DISTRIBUTION CHART
# ======================================================

st.subheader("Depression Distribution")

# COUNT VALUES
depression_count = df["Depression"].value_counts().reset_index()

# RENAME COLUMNS
depression_count.columns = ["Depression", "Count"]

# CREATE BAR CHART
fig1 = px.bar(
    depression_count,
    x="Depression",
    y="Count",
    color="Depression",
    text="Count",
    title="Depression Distribution among Students"
)

# DISPLAY CHART
st.plotly_chart(fig1, use_container_width=True)

st.markdown("---")

# ======================================================
# GENDER DISTRIBUTION CHART
# ======================================================

st.subheader("Gender Distribution")

# COUNT VALUES
gender_count = df["Gender"].value_counts().reset_index()

# RENAME COLUMNS
gender_count.columns = ["Gender", "Count"]

# CREATE PIE CHART
fig2 = px.pie(
    gender_count,
    names="Gender",
    values="Count",
    hole=0.45,
    title="Gender Distribution among Students"
)

# DISPLAY CHART
st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# ======================================================
# STUDY STRESS LEVEL DISTRIBUTION
# ======================================================

st.subheader("Study Stress Level Distribution")

# CREATE HISTOGRAM
fig3 = px.histogram(
    df,
    x="StudyStressLevel",
    color="StudyStressLevel",
    title="Study Stress Level Distribution among Students"
)

# DISPLAY CHART
st.plotly_chart(fig3, use_container_width=True)

st.markdown("---")

# ======================================================
# SLEEP QUALITY DISTRIBUTION
# ======================================================

st.subheader("Sleep Quality Distribution")

# CREATE HISTOGRAM
fig4 = px.histogram(
    df,
    x="SleepQuality",
    color="SleepQuality",
    title="Sleep Quality Distribution among Students"
)

# DISPLAY CHART
st.plotly_chart(fig4, use_container_width=True)

st.markdown("---")

# ======================================================
# ACADEMIC ENGAGEMENT DISTRIBUTION
# ======================================================

st.subheader("Academic Engagement Distribution")

# CREATE HISTOGRAM
fig5 = px.histogram(
    df,
    x="AcademicEngagement",
    color="AcademicEngagement",
    title="Academic Engagement Distribution among Students"
)

# DISPLAY CHART
st.plotly_chart(fig5, use_container_width=True)

st.markdown("---")

# ======================================================
# FOOTER
# ======================================================

st.markdown("""
<div style='text-align: center; color: gray; padding-top: 20px;'>

Developed by Muhammad Syahmi bin Md Taib
<br>
Master of Technology in Data Science and Analytics
<br>                     
Faculty of Artificial Intelligence and Cyber Security (FAIX)

</div>
""", unsafe_allow_html=True)