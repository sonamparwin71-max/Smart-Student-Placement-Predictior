import streamlit as st
import pandas as pd
import plotly.express as px
import os

# =====================
# PAGE CONFIG
# =====================
st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Placement Dashboard")
st.markdown("---")

# =====================
# LOAD DATA
# =====================
if os.path.exists("prediction_history.csv"):

    df = pd.read_csv("prediction_history.csv")

    total_predictions = len(df)
    placed_count = len(df[df["Result"] == "PLACED"])
    not_placed_count = len(df[df["Result"] == "NOT PLACED"])

else:

    total_predictions = 0
    placed_count = 0
    not_placed_count = 0

# =====================
# KPI CARDS
# =====================
c1, c2, c3 = st.columns(3)

with c1:
    st.metric("👥 Total Predictions", total_predictions)

with c2:
    st.metric("🎉 Placed", placed_count)

with c3:
    st.metric("😔 Not Placed", not_placed_count)

st.markdown("---")

# =====================
# PIE CHART
# =====================
if total_predictions > 0:

    pie_data = pd.DataFrame({
        "Status": ["Placed", "Not Placed"],
        "Count": [placed_count, not_placed_count]
    })

    fig = px.pie(
        pie_data,
        values="Count",
        names="Status",
        title="Placement Distribution",
        hole=0.4
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("📋 Prediction History")
    st.dataframe(df, use_container_width=True)

else:

    st.info("No predictions available yet. Make some predictions first!")

if total_predictions > 0:

    csv = df.to_csv(index=False)

    st.download_button(
        label="📥 Download Prediction History",
        data=csv,
        file_name="prediction_history.csv",
        mime="text/csv"
    )