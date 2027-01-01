import streamlit as st

st.set_page_config(
    page_title="Bruce EduAI",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Bruce EduAI")

st.subheader("Learn Better. Teach Smarter. Achieve More.")

st.write("Welcome to your personal educational AI assistant.")

level = st.selectbox(
    "Select your educational level",
    [
        "Basic School",
        "Senior High School",
        "College of Education",
        "University",
        "Teacher"
    ]
)

question = st.text_area("What would you like to learn today?")

if st.button("Submit Question"):
    if question.strip():
        st.success("Your question has been received!")
        st.write("Educational Level:", level)
        st.write("Your Question:", question)
    else:
        st.warning("Please enter your question.")
