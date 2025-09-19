import streamlit as st

# Title
st.title("🚀 Render + Streamlit Demo")

# Input text
name = st.text_input("Enter your name:", "")

# Button
if st.button("Say Hello"):
    if name:
        st.success(f"Hello, {name}! 👋 Welcome to Streamlit on Render.")
    else:
        st.warning("Please enter your name first!")

# Slider
age = st.slider("Select your age:", 1, 100, 18)
st.write(f"Your age is: {age}")

# Chart
st.line_chart([1, 3, 2, 4, 5, 7, 6])
