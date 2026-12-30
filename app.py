import streamlit as st


st.set_page_config(
    page_title="Leap year | Home page",
    page_icon="./images/favicon-32x32.png",
)

st.title("Check the Leap Year!")

year = st.number_input("Enter the year here")

if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    st.success(f"{year} is a leap year!")
else:
    st.error(f"{year} is not a leap year!")






# name = st.text_input("Enter your name")
# age = st.number_input("Enter your age")
#
# st.write(f"Name: {name}")
# st.write(f"Age: {age}")


