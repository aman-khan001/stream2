import streamlit as st

st.text_input("Enter your name","aman")

st.text_area("Enter your comment here")

st.multiselect("Cities", ["Dewas", "Indore", "Ujjain", "Bhopal", "Dholakpur"])
st.selectbox("Cities", ["Dewas", "Indore", "Ujjain", "Bhopal"])
st.radio("Gender", ["Male", "Female"])
st.checkbox("Python")
st.checkbox("Java")
st.slider("Age", 18, 100)
st.date_input("Date")
st.time_input("In Time")
photo = st.file_uploader("Upload your photo")