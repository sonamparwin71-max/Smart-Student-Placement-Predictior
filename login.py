import streamlit as st

st.set_page_config(
    page_title="Login",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 Smart Student Placement Predictor")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):

    if username == "admin" and password == "1234":
        st.success("Login Successful!")
        st.switch_page("app.py")

    else:
        st.error("Invalid Username or Password")