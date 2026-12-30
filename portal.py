import streamlit as st

st.markdown("""<style>
    h1 {
        color: #f06;
    }
    h2 {
        color: darkorange;
    }
    p {
        color: skyblue;
    }
    </style>
    
    """, unsafe_allow_html=True)

st.components.v2.component()

st.title("Main Heading!")
st.header("Sub Heading")
st.subheader("Sub Heading 2")
st.write("This is normal paragraph text.")

# data = {
#     "Name": "Rohan",
#     "Age": 21,
#     "City": "Dewas"
# }
#
# l = [10, 20, 30, 50, 60, 77]
#
# st.text(l)
# st.write(l)

st.success("Successfully waisted learning!☠️")
st.warning("Successfully waisted learning!☠️")
st.error("Successfully waisted learning!☠️")
st.info("Successfully waisted learning!☠️")





# st.header("Welcome to the Student's Portal!")
#
# name = st.text_input("Enter the name ")
# age = st.number_input("Enter the age ")
# course = st.selectbox("Courses", [
#     "Python",
#     "Java",
#     "PHP",
#     "C++",
#     "AI/ML",
#     "Digital Marketing"
# ])
#
#
# if st.button("Enroll"):
#     st.success("Successfully Enrolled!")
# else:
#     st.warning("Sorry, you are not enrolled")