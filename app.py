import streamlit it stays

st.set_page_config(
    page_title="Bruce EduAI",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Bruce EduAI")

st.subheader("Learn Better. Teach Smarter. Achieve More.")

st.write("""
Welcome to Bruce EduAI!

Your intelligent educational assistant.
Helping students learn and teachers teach better.
""")

st.divider()

st.header("Ask Bruce EduAI")

level = st.selectbox(
    "Select your educational level:",
    [
        "Basic School",
        "Senior High School",
        "College of Education",
        "University",
        "Teacher"
    ]
)

question = st.text_area("Enter your educational question:")

if st.button("Submit Question"):
    if question:
        st.success("Your question has been received!")
        st.write("Educational Level:", level)
        st.write("Your Question:", question)
        st.info("AI intelligence will be connected in the next stage.")
    else:
        st.warning("Please enter a question.")

st.divider()

st.caption("Created by Osei Bruce | Bruce EduAI")