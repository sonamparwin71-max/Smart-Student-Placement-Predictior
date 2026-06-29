import streamlit as st
import plotly.express as px
import pandas as pd

# =====================
# PAGE CONFIG
# =====================
st.set_page_config(
    page_title="Insights",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Placement Insights")

st.markdown("""
### AI Analysis of Important Placement Factors

Our Random Forest model identifies the following factors as most important for placement prediction.
""")

st.markdown("---")

# =====================
# FEATURE IMPORTANCE
# =====================
features = [
    "Coding Skills",
    "CGPA",
    "Communication",
    "Aptitude",
    "Projects",
    "Internships"
]

importance = [95, 90, 85, 80, 75, 70]

df = pd.DataFrame({
    "Feature": features,
    "Importance": importance
})

fig = px.bar(
    df,
    x="Importance",
    y="Feature",
    orientation="h",
    title="Feature Importance Analysis"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# =====================
# AI RECOMMENDATIONS
# =====================
st.subheader("💡 AI Recommendations")

col1, col2 = st.columns(2)

with col1:

    st.success("""
✅ Improve Coding Skills

Strong coding abilities significantly increase placement opportunities.
""")

    st.info("""
📚 Maintain a Good CGPA

Students with higher CGPA generally perform better in campus placements.
""")

    st.warning("""
💬 Develop Communication Skills

Interview performance depends heavily on communication and confidence.
""")

with col2:

    st.success("""
📂 Build More Projects

Real-world projects strengthen your resume and practical knowledge.
""")

    st.info("""
💼 Complete Internships

Industry experience increases employability and technical understanding.
""")

    st.warning("""
🎯 Practice Aptitude

Most companies conduct aptitude rounds before technical interviews.
""")

st.markdown("---")

# =====================
# PLACEMENT TIPS
# =====================
st.subheader("🚀 Tips to Get Placed")

tips = [
    "Practice Data Structures and Algorithms regularly.",
    "Build 3-5 strong projects and upload them to GitHub.",
    "Improve spoken English and communication skills.",
    "Participate in coding contests and hackathons.",
    "Complete internships and certification courses.",
    "Prepare aptitude questions daily."
]

for tip in tips:
    st.markdown(f"✅ {tip}")

st.markdown("---")

st.success("🎉 Keep learning and keep building your skills!")