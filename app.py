import streamlit as st
from openai import OpenAI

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
File "app.py", line 25
    st.title("Bruce EduAI"
                         ^
SyntaxError: invalid syntax
question = st.text_area("What would you like to learn today?")

if st.button("Submit Question"):
    if not question.strip():
        st.warning("Please enter your question.")
    else:
        try:
            client = OpenAI(
                api_key=st.secrets["OPENAI_API_KEY"]
            )

            with st.spinner("Bruce EduAI is preparing your answer..."):
                response = client.responses.create(
                    model="gpt-6.3-astra",
                    instructions=f"""
                    You are Bruce EduAI, an educational assistant.
                    The learner's level is {level}.

                    Explain topics clearly and accurately.
                    Use simple language and relevant examples.
                    Help students and teachers understand their subjects.
                    """,
                    input=question
                )

            st.success("Bruce EduAI's Answer")
            st.markdown(response.output_text)

        except Exception:
            st.error(
                "Unable to generate an answer. "
                "Please check the API settings or app logs."
            )
