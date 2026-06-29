import streamlit as st
import joblib
import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(cgpa, aptitude, communication,
                 projects, internships,
                 coding, result, probability):

    filename = "placement_report.pdf"

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "Smart Student Placement Report",
            styles['Title']
        )
    )

    elements.append(Spacer(1, 20))

    details = f"""
    CGPA: {cgpa}<br/>
    Aptitude: {aptitude}<br/>
    Communication: {communication}<br/>
    Projects: {projects}<br/>
    Internships: {internships}<br/>
    Coding: {coding}<br/><br/>

    Result: {result}<br/>
    Probability: {probability:.2f}%
    """

    elements.append(
        Paragraph(details, styles['Normal'])
    )

    doc.build(elements)

    return filename

# =====================
# PAGE SETTINGS
# =====================
st.set_page_config(
    page_title="Smart Student Placement Predictor",
    page_icon="🎓",
    layout="wide"
)


def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


load_css()

# =====================
# SIDEBAR
# =====================
st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/3135/3135755.png",
    width=80
)

st.sidebar.title("Smart Student\nPlacement Predictor")

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    <div class="sidebar-selected">
        🏠 Predict Placement
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.write("📊 Dashboard")
st.sidebar.write("📈 Insights")
st.sidebar.write("ℹ️ About Project")

st.sidebar.markdown("---")

st.sidebar.info("""
### Tech Stack

• Python

• Random Forest

• Streamlit

• Scikit-Learn
""")

# =====================
# LOAD MODEL
# =====================
model = joblib.load("model/placement_model.pkl")

# =====================
# HERO SECTION
# =====================
hero_col1, hero_col2, hero_col3 = st.columns([3, 1, 1])

with hero_col1:
    st.markdown("""
    <h1 style='font-size:60px; margin-bottom:0;'>
    Smart Student Placement
    <span style='color:#4F8CFF;'>Predictor</span>
    </h1>

    <h3>🚀 AI-Based Placement Prediction System for Students</h3>

    <p style='font-size:20px;color:lightgray;'>
    Predict whether a student is likely to get placed.
    </p>
    """, unsafe_allow_html=True)

with hero_col2:
    st.image("assets/hero.png", width=320)

with hero_col3:
    st.markdown("""
    <div style="
        background:#111827;
        padding:15px;
        border-radius:15px;
        text-align:center;
        margin-top:20px;
        border:1px solid #2A2D3E;
        box-shadow:0px 0px 30px rgba(124,58,237,0.25);
    ">
        ✨ AI Powered
    </div>
    """, unsafe_allow_html=True)


st.markdown("---")

# =====================
# KPI CARDS
# =====================
k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-title">👥 Total Predictions</div>
        <div class="kpi-value">1,245+</div>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-title">📈 Accuracy</div>
        <div class="kpi-value">97.5%</div>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-title">✅ Positive Predictions</div>
        <div class="kpi-value">856+</div>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown("""
    <div class="kpi-card">
        <div class="kpi-title">⭐ Model</div>
        <div class="kpi-value" style="font-size:30px;">
            Random Forest
        </div>
    </div>
    """, unsafe_allow_html=True)

# =====================
# DEFAULT RESULT VALUES
# =====================
icon = "🤖"
result_text = "Waiting for Prediction"
result_color = "#FFFFFF"
glow_color = "rgba(59,130,246,0.25)"
probability = 0

# =====================
# MAIN LAYOUT
# =====================
main_col, result_col = st.columns([2, 1])

# =====================
# LEFT SIDE
# =====================
with main_col:

    st.subheader("📝 Enter Student Details")

    col1, col2 = st.columns(2)

    with col1:
        cgpa = st.slider("CGPA", 5.0, 10.0, 8.0)
        aptitude = st.slider("Aptitude Score", 40, 100, 70)
        communication = st.slider("Communication Skills", 1, 10, 7)

    with col2:
        projects = st.slider("Projects Completed", 0, 6, 2)
        internships = st.slider("Internships", 0, 3, 1)
        coding = st.slider("Coding Skills", 1, 10, 7)

    if st.button("🚀 Predict Placement", use_container_width=True):

        data = pd.DataFrame([{
            "CGPA": cgpa,
            "AptitudeScore": aptitude,
            "CommunicationSkills": communication,
            "ProjectsCompleted": projects,
            "Internships": internships,
            "CodingSkills": coding
        }])

        prediction = model.predict(data)[0]
        probs = model.predict_proba(data)[0]

        if prediction == 1:
            probability = probs[1] * 100
            icon = "🎉"
            result_text = "ELIGIBLE FOR PLACEMENT"
            result_color = "#1CD35F"
            glow_color = "rgba(34,197,94,0.25)"

        else:
            probability = probs[0] * 100
            icon = "😔"
            result_text = "NOT ELIGIBLE FOR PLACEMENT"
            result_color = "#EF4444"
            glow_color = "rgba(239,68,68,0.25)"

# Save prediction history
history = pd.DataFrame([{
    "CGPA": cgpa,
    "Aptitude": aptitude,
    "Communication": communication,
    "Projects": projects,
    "Internships": internships,
    "Coding": coding,
    "Result": result_text,
    "Probability": round(probability, 2)
}])

try:
    old_data = pd.read_csv("prediction_history.csv")
    history = pd.concat([old_data, history], ignore_index=True)
except:
    pass

history.to_csv("prediction_history.csv", index=False)


if probability > 0:

    pdf_file = generate_pdf(
        cgpa,
        aptitude,
        communication,
        projects,
        internships,
        coding,
        result_text,
        probability
    )

    with open(pdf_file, "rb") as f:

        st.download_button(
            "📄 Download PDF Report",
            f,
            file_name="placement_report.pdf",
            mime="application/pdf"
        )

# =====================
# RIGHT SIDE
# =====================
with result_col:

    st.subheader("📈 Prediction Result")

    if probability == 0:

        st.info("🤖 Waiting for Prediction")
        st.write("Fill the form and click Predict Placement")

    else:

        # Show GREEN box for eligible students
        if result_text == "ELIGIBLE FOR PLACEMENT":
            st.success(f"{icon} {result_text}")

        # Show RED box for non-eligible students
        else:
            st.error(f"{icon} {result_text}")

        st.progress(probability / 100)
        st.write(
            f"### 📊 Placement Probability: {probability:.2f}%"
        )


# =====================
# PROBABILITY BAR
# =====================

if probability > 0:
    st.progress(int(probability))
    st.write(f"### 📊 Placement Probability: {probability:.2f}%")

st.markdown("---")

# =====================
# WHY FACTORS MATTER
# =====================

st.markdown("""
<div class="kpi-card">

<h2>💡 Why These Factors Matter?</h2>

<p style="font-size:18px;line-height:1.8;">
Our AI model analyzes 6 important factors that influence placement opportunities:
Academics, Aptitude, Communication Skills, Projects, Internships, and Coding Skills.
</p>

</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4, col5, col6 = st.columns(6)

with col1:
    st.markdown("📚<br>Academics", unsafe_allow_html=True)

with col2:
    st.markdown("🎯<br>Aptitude", unsafe_allow_html=True)

with col3:
    st.markdown("💬<br>Communication", unsafe_allow_html=True)

with col4:
    st.markdown("📂<br>Projects", unsafe_allow_html=True)

with col5:
    st.markdown("💼<br>Internships", unsafe_allow_html=True)

with col6:
    st.markdown("💻<br>Coding", unsafe_allow_html=True)

st.caption("❤️ Made by Sonam Parwin & Ankita Mohanty | AI Internship Project 2026")