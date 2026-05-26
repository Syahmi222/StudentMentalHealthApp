import streamlit as st

st.set_page_config(
    page_title="Student Mental Health App",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Student Mental Health Risk Assessment System")

st.write(
    "Welcome to the Student Mental Health Risk Assessment System. "
    "This application helps evaluate possible mental health risk "
    "among university students based on questionnaire analysis."
)

st.markdown("---")

st.subheader("📌 Features")

st.write("""
- Mental Health Risk Assessment
- Interactive Questionnaire
- Personalized Recommendations
- Mental Health Data Analysis Dashboard
- Visualization of Student Mental Health Dataset
""")

st.markdown("---")

st.info(
    "Use the sidebar on the left to navigate through the system."
)

st.markdown("---")

st.markdown("""
<div style='text-align: center; color: gray; padding-top: 20px;'>

Developed by Muhammad Syahmi bin Md Taib  
Master of Data Science & Analytics

<br>

Faculty of Artificial Intelligence and Cyber Security

</div>
""", unsafe_allow_html=True)