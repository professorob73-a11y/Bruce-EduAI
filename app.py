import streamlit as st

st.set_page_config(
    page_title="Bruce EduAI",
    page_icon="🎓"
)

st.title("🎓 Bruce EduAI")

st.subheader("Learn Better. Teach Smarter. Achieve More.")

st.write("Welcome to your educational AI assistant!")

level = st.selectbox(
    "Choose your educational level",
    ["Basic School", "SHS", "College of Education", "University", "Teacher"]
)

question = st.text_area("Ask your educational question")

if st.button("Submit Question"):
    if question:
        st.success("Your question has been received!")
        st.write("Educational Level:", level)
        st.write("Your Question:", question)
    else:
        st.warning("Please enter a question.")

st.caption("Created by Osei Bruce | Bruce EduAI")
