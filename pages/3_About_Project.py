# ======================================================
# IMPORT LIBRARY
# ======================================================

import streamlit as st

# ======================================================
# PAGE CONFIGURATION
# ======================================================

st.set_page_config(
    page_title="About Project",
    page_icon="ℹ️",
    layout="wide"
)

# ======================================================
# PAGE TITLE
# ======================================================

st.title("ℹ️ About Project")

st.write(
    "This project focuses on mental health risk assessment among university students "
    "using questionnaire-based analysis and data visualization techniques."
)

st.markdown("---")

# ======================================================
# PROJECT OBJECTIVES
# ======================================================

st.header("🎯 Project Objectives")

st.write("""
- Analyze factors related to student mental health
- Estimate possible mental health risk levels
- Provide personalized recommendations based on questionnaire responses
- Visualize mental health-related dataset information
""")

st.markdown("---")

# ======================================================
# DATASET INFORMATION
# ======================================================

st.header("📂 Dataset Information")

st.write("""
Dataset Name:
Malaysia University Mental Health Dataset

Source:
Kaggle Dataset Platform

Description:
This dataset contains student mental health survey responses collected from Malaysian university students.
""")

st.markdown("---")

# ======================================================
# FEATURES USED
# ======================================================

st.header("🧠 Features Used in Assessment")

st.write("""
- Gender
- Age
- Sleep Quality
- Depression Symptoms
- Anxiety Symptoms
- Panic Attack Symptoms
- Specialist Treatment
- Mental Health Support
- Study Stress Level
- Study Hours Per Week
- Academic Engagement
- Symptom Frequency in the Last 7 Days
""")

st.markdown("---")

# ======================================================
# TECHNOLOGIES USED
# ======================================================

st.header("💻 Technologies Used")

st.write("""
- Python
- Streamlit
- Pandas
- Plotly
""")

st.markdown("---")

# ======================================================
# DISCLAIMER
# ======================================================

st.header("⚠️ Disclaimer")

st.warning(
    "This system is developed for educational and analytical purposes only. "
    "It is not intended to replace professional mental health diagnosis or treatment."
)

st.markdown("---")

# ======================================================
# FOOTER
# ======================================================

st.markdown("""
<div style='text-align: center; color: gray; padding-top: 20px;'>

Developed by Muhammad Syahmi bin Md Taib  
Master of Data Science & Analytics

<br>

Faculty of Artificial Intelligence and Cyber Security

</div>
""", unsafe_allow_html=True)