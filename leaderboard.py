import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Leaderboard",
    page_icon="🏆",
    layout="wide"
)

st.title("🏆 Student Leaderboard")

if os.path.exists("prediction_history.csv"):

    df = pd.read_csv("prediction_history.csv")

    df = df.sort_values(
        by="Probability",
        ascending=False
    )

    df.index = df.index + 1

    st.dataframe(
        df,
        use_container_width=True
    )

    st.success(
        "Students ranked by placement probability."
    )

else:

    st.warning(
        "No prediction data available yet."
    )