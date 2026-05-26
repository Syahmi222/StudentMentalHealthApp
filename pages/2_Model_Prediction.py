import streamlit as st
import time

from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# =========================================
# CUSTOM BUTTON COLORS
# =========================================
st.markdown("""
<style>

/* CHECK RESULT BUTTON - BLUE */
div.stButton > button:first-child {
    background-color: #1f77ff;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 0.6em 1em;
    font-weight: bold;
}

div.stButton > button:first-child:hover {
    background-color: #005ce6;
    color: white;
}

/* RESET BUTTON - RED */
div.stButton > button[kind="secondary"] {
    background-color: #ff4b4b;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 0.6em 1em;
    font-weight: bold;
}

div.stButton > button[kind="secondary"]:hover {
    background-color: #d93636;
    color: white;
}

</style>
""", unsafe_allow_html=True)

st.set_page_config(
    page_title="Mental Health Risk Check",
    page_icon="🧠",
    layout="wide"
)

# ======================================================
# PDF EXPORT FUNCTION
# ======================================================

def generate_pdf_result(risk_points, risk_percentage, risk_category, risk_reasons, recommendations):

    buffer = BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=A4)

    width, height = A4

    y = height - 50

    # TITLE
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(
        50,
        y,
        "Student Mental Health Risk Assessment Result"
    )

    # RISK SUMMARY
    y -= 40

    pdf.setFont("Helvetica", 11)

    pdf.drawString(
        50,
        y,
        f"Risk Category: {risk_category}"
    )

    y -= 20

    pdf.drawString(
        50,
        y,
        f"Risk Points: {risk_points}"
    )

    y -= 20

    pdf.drawString(
        50,
        y,
        f"Risk Percentage: {risk_percentage:.0f}%"
    )

    # CONTRIBUTING FACTORS
    y -= 40

    pdf.setFont("Helvetica-Bold", 13)

    pdf.drawString(
        50,
        y,
        "Contributing Factors:"
    )

    pdf.setFont("Helvetica", 10)

    for reason in risk_reasons:

        y -= 18

        pdf.drawString(
            60,
            y,
            f"- {reason}"
        )

    # RECOMMENDATIONS
    y -= 35

    pdf.setFont("Helvetica-Bold", 13)

    pdf.drawString(
        50,
        y,
        "Personalized Recommendations:"
    )

    pdf.setFont("Helvetica", 10)

    for rec in recommendations:

        y -= 18

        pdf.drawString(
            60,
            y,
            f"- {rec}"
        )

    # DISCLAIMER
    y -= 40

    pdf.setFont("Helvetica-Oblique", 9)

    pdf.drawString(
        50,
        y,
        "Disclaimer: This report is for educational purposes only."
    )

    y -= 15

    pdf.drawString(
        50,
        y,
        "It is not intended as a medical diagnosis."
    )

    pdf.save()

    buffer.seek(0)

    return buffer

if "scroll" in st.query_params:
    st.markdown(
        """
        <script>
            window.scrollTo(0, 0);
        </script>
        """,
        unsafe_allow_html=True
    )
    del st.query_params["scroll"]

st.title("🧠 Student Mental Health Risk Questionnaire")

st.write(
    "Answer the following questionnaire to estimate possible mental health risk factors."
)

st.markdown("---")

# ==============================
# 1. BASIC INFORMATION
# ==============================

st.subheader("1. Basic Information")

gender = st.selectbox(
    "Gender",
    ["Female", "Male"]
)

age_group = st.selectbox(
    "Age Group",
    ["17 - 25 Years Old", "26 - 35 Years Old", "35 Years Old and Above"]
)

st.markdown("---")

# ==============================
# 2. SLEEP QUALITY SECTION
# ==============================

st.subheader("2. Sleep Quality Assessment")

st.caption("Scale: 1 = Strongly Disagree | 5 = Strongly Agree")

sleep_q1 = st.radio(
    "I usually get enough sleep at night.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

sleep_q2 = st.radio(
    "I wake up feeling rested.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

sleep_q3 = st.radio(
    "I can focus well during the day because of my sleep.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

sleep_q4 = st.radio(
    "I rarely experience sleep disturbance.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

sleep_q5 = st.radio(
    "My sleep schedule is consistent.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

st.markdown("---")

# ==============================
# 3. MENTAL HEALTH INDICATORS
# ==============================

st.subheader("3. Mental Health Indicators")

st.caption("Answer these based on your recent condition.")

depression_indicator = st.radio(
    "In the past few weeks, I often feel sad, hopeless, or lose interest in daily activities.",
    ["No", "Yes"],
    horizontal=True
)

anxiety_indicator = st.radio(
    "I often feel worried, nervous, or anxious even without a clear reason.",
    ["No", "Yes"],
    horizontal=True
)

panic_indicator = st.radio(
    "I have experienced sudden intense fear, panic, or physical discomfort such as fast heartbeat.",
    ["No", "Yes"],
    horizontal=True
)

specialist_treatment = st.radio(
    "I am currently receiving or have received specialist treatment for mental health concerns.",
    ["No", "Yes"],
    horizontal=True
)

mental_health_support = st.radio(
    "I have access to mental health support such as counselling, trusted friends, family, or university support services.",
    ["No", "Yes"],
    horizontal=True
)

st.markdown("---")

# ==============================
# 4. STUDY STRESS LEVEL
# ==============================

st.subheader("4. Study Stress Level Assessment")

st.caption("Scale: 1 = Strongly Disagree | 5 = Strongly Agree")

stress_q1 = st.radio(
    "I often feel overwhelmed by my academic workload.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

stress_q2 = st.radio(
    "I feel pressured by deadlines, tests, or assignments.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

stress_q3 = st.radio(
    "I find it difficult to relax because of study-related stress.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

stress_q4 = st.radio(
    "My academic responsibilities affect my emotional well-being.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

stress_q5 = st.radio(
    "I often worry about my academic performance.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

st.markdown("---")

# ==============================
# 5. ACADEMIC ENGAGEMENT
# ==============================

st.subheader("5. Academic Engagement Assessment")

st.caption("Scale: 1 = Strongly Disagree | 5 = Strongly Agree")

engagement_q1 = st.radio(
    "I actively participate during classes or academic activities.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

engagement_q2 = st.radio(
    "I stay motivated to complete academic tasks.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

engagement_q3 = st.radio(
    "I feel interested in what I am learning.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

engagement_q4 = st.radio(
    "I manage my academic responsibilities consistently.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

engagement_q5 = st.radio(
    "I feel connected and involved in my academic environment.",
    [1, 2, 3, 4, 5],
    horizontal=True
)

st.markdown("---")

# ==============================
# 6. STUDY HOURS PER WEEK
# ==============================

st.subheader("6. Study Hours Per Week")

study_hours = st.radio(
    "On average, how many hours do you study per week outside class?",
    [
        "Less than 5 hours",
        "5 - 10 hours",
        "11 - 20 hours",
        "More than 20 hours"
    ],
    horizontal=False
)

st.markdown("---")

# ==============================
# 7. SYMPTOM FREQUENCY LAST 7 DAYS
# ==============================

st.subheader("6. Symptom Frequency in the Last 7 Days")

st.caption("How often have you experienced the following in the past 7 days?")

frequency_options = {
    "Never": 1,
    "Rarely": 2,
    "Sometimes": 3,
    "Often": 4,
    "Very Often": 5
}

symptom_q1 = st.radio(
    "Feeling emotionally exhausted.",
    list(frequency_options.keys()),
    horizontal=True
)

symptom_q2 = st.radio(
    "Having difficulty concentrating.",
    list(frequency_options.keys()),
    horizontal=True
)

symptom_q3 = st.radio(
    "Feeling overwhelmed by daily responsibilities.",
    list(frequency_options.keys()),
    horizontal=True
)

symptom_q4 = st.radio(
    "Losing interest in usual activities.",
    list(frequency_options.keys()),
    horizontal=True
)

symptom_q5 = st.radio(
    "Feeling mentally drained.",
    list(frequency_options.keys()),
    horizontal=True
)

st.markdown("---")

# ==============================
# 3. CALCULATE RISK
# ==============================

sleep_score = (sleep_q1 + sleep_q2 + sleep_q3 + sleep_q4 + sleep_q5) / 5
stress_score = (stress_q1 + stress_q2 + stress_q3 + stress_q4 + stress_q5) / 5
engagement_score = (engagement_q1 + engagement_q2 + engagement_q3 + engagement_q4 + engagement_q5) / 5
symptom_score = (frequency_options[symptom_q1] + frequency_options[symptom_q2] + frequency_options[symptom_q3] + frequency_options[symptom_q4] + frequency_options[symptom_q5]) / 5

risk_points = 0
risk_reasons = []

if sleep_score <= 2:
    risk_points += 2
    risk_reasons.append("Your sleep quality appears to be low.")
elif sleep_score <= 3:
    risk_points += 1
    risk_reasons.append("Your sleep quality appears to be moderate and may need improvement.")
else:
    risk_reasons.append("Your sleep quality appears to be good.")
if depression_indicator == "Yes":
    risk_points += 2
    risk_reasons.append("You reported signs commonly related to depressive symptoms.")

if anxiety_indicator == "Yes":
    risk_points += 1
    risk_reasons.append("You reported anxiety-related symptoms.")

if panic_indicator == "Yes":
    risk_points += 1
    risk_reasons.append("You reported panic attack-related symptoms.")

if specialist_treatment == "Yes":
    risk_points += 1
    risk_reasons.append("You have indicated receiving specialist treatment, which may reflect existing mental health concerns.")

if mental_health_support == "No":
    risk_points += 1
    risk_reasons.append("You may have limited mental health support available.")
if stress_score >= 4:
    risk_points += 2
    risk_reasons.append("Your study stress level appears to be high.")
elif stress_score >= 3:
    risk_points += 1
    risk_reasons.append("Your study stress level appears to be moderate.")
else:
    risk_reasons.append("Your study stress level appears to be manageable.")

if engagement_score <= 2:
    risk_points += 2
    risk_reasons.append("Your academic engagement appears to be low.")
elif engagement_score <= 3:
    risk_points += 1
    risk_reasons.append("Your academic engagement appears to be moderate.")
else:
    risk_reasons.append("Your academic engagement appears to be healthy.")

if study_hours == "Less than 5 hours":
    risk_points += 1
    risk_reasons.append("Your study hours may be too low, which may affect academic confidence.")

elif study_hours == "More than 20 hours":
    risk_points += 1
    risk_reasons.append("Your study hours may be too high, which may contribute to burnout.")

else:
    risk_reasons.append("Your study hours appear to be within a manageable range.")
    
if symptom_score >= 4:
    risk_points += 2
    risk_reasons.append("You reported frequent mental health-related symptoms in the last 7 days.")
elif symptom_score >= 3:
    risk_points += 1
    risk_reasons.append("You reported occasional mental health-related symptoms in the last 7 days.")
else:
    risk_reasons.append("You reported low symptom frequency in the last 7 days.")
    
# ==============================
# 4. RESULT BUTTON
# ==============================
        
# Risk Percentage
risk_percentage = min((risk_points / 12) * 100, 100)
    
# SESSION STATE
if "submitted" not in st.session_state:
    st.session_state.submitted = False

# =========================================
# CENTER CHECK BUTTON
# =========================================
if not st.session_state.submitted:

    col1, col2, col3 = st.columns([1,2,1])

    with col2:
        if st.button(
            "Check Mental Health Risk",
            type="primary",
            use_container_width=True
        ):
            with st.spinner("Analyzing mental health assessment..."):
                 time.sleep(6)
                 st.session_state.submitted = True
                 st.rerun()

if st.session_state.submitted:

    st.subheader("Mental Health Risk Result")

    # SET BAR COLOR
    if risk_points >= 12:
        bar_color = "#ff4b4b"   # red
    elif risk_points >= 4:
        bar_color = "#f1c232"   # yellow
    else:
        bar_color = "#2ecc71"   # green

    # CUSTOM PROGRESS BAR
    st.markdown(f"""
    <div style="
        width:100%;
        background-color:#2a2d3a;
        border-radius:10px;
        height:25px;
        overflow:hidden;
        margin-bottom:10px;
    ">
        <div style="
            width:{risk_percentage}%;
            background-color:{bar_color};
            height:100%;
            text-align:center;
            color:white;
            font-weight:bold;
            line-height:25px;
        ">
            {risk_percentage:.0f}%
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.caption(f"Estimated Mental Health Risk Level: {risk_percentage:.0f}%")

    st.markdown("### Risk Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Risk Points", risk_points)

    with col2:
        st.metric("Risk Percentage", f"{risk_percentage:.0f}%")

    with col3:
        if risk_points >= 12:
            st.metric("Risk Category", "High")
        elif risk_points >= 4:
            st.metric("Risk Category", "Moderate")
        else:
            st.metric("Risk Category", "Low")
            
    if risk_points >= 12:
            st.error("🚨 EXTREME MENTAL HEALTH RISK")
            st.info(
        "This assessment suggests that your current mental health condition may require attention. "
        "Please consider seeking professional or academic support if symptoms continue."
    )
    elif risk_points >= 4:
            st.warning("⚠️ MODERATE MENTAL HEALTH RISK")
            st.info(
        "Your responses suggest moderate mental health concerns that may improve with "
        "better lifestyle balance, stress management, and social support."
    )
    else:
            st.success("🍀 LOW MENTAL HEALTH RISK")
            st.success(
        "Your responses indicate generally healthy mental well-being habits."
    )

    st.subheader("What contributed to this result?")

    for reason in risk_reasons:
            st.write(f"⚠️ {reason}")

    st.subheader("Personalized Recommendation")

    recommendations = []

    if sleep_score <= 3:
        recommendations.append("Improve sleep consistency by setting a regular sleep and wake-up schedule.")

    if stress_score >= 3:
        recommendations.append("Manage study stress by breaking assignments into smaller tasks and taking short breaks.")

    if engagement_score <= 3:
        recommendations.append("Increase academic engagement by joining class discussions, study groups, or academic support sessions.")

    if study_hours == "Less than 5 hours":
        recommendations.append("Increase study time gradually to build academic confidence and consistency.")

    elif study_hours == "More than 20 hours":
        recommendations.append("Balance study time with rest to reduce burnout risk.")

    if symptom_score >= 3:
        recommendations.append("Monitor repeated symptoms and consider speaking to a trusted person or university support service.")

    if mental_health_support == "No":
        recommendations.append("Consider reaching out to available mental health support such as counselling, family, friends, or student affairs.")

    if not recommendations:
        recommendations.append("Maintain your current healthy habits and continue monitoring your well-being regularly.")

    for rec in recommendations:
        st.write(f"✅ {rec}")

# ======================================================
# PDF EXPORT
# ======================================================

    if risk_points >= 12:
        risk_category = "High"

    elif risk_points >= 4:
        risk_category = "Moderate"

    else:
        risk_category = "Low"

    pdf_file = generate_pdf_result(
        risk_points,
        risk_percentage,
        risk_category,
        risk_reasons,
        recommendations
    )

# =========================================
# RESET BUTTON AT BOTTOM
# =========================================
if st.session_state.submitted:

    st.markdown("<br>", unsafe_allow_html=True)
    
    left_space, col1, col2, right_space = st.columns([1,2,2,1])
    with col1:
        st.download_button(
        label="📄 Export PDF",
        data=pdf_file,
        file_name="mental_health_risk_result.pdf",
        mime="application/pdf",
        use_container_width=True
    )
        
    with col2:
        if st.button(
            "Reset Assessment",
            type="secondary",
            use_container_width=True
        ):
            st.session_state.submitted = False
            st.query_params["reset"] = "top"
            st.rerun()

    st.markdown("---")

    st.warning(
        "Disclaimer: This questionnaire is for educational and analytical purposes only. "
        "It is not a medical diagnosis tool."
    )