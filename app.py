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
    ["Basic School", "Senior High School",
     "College of Education", "University", "Teacher"]
)

question = st.text_area("What would you like to learn today?")

if st.button("Submit Question"):
    if question.strip():
        try:
            client = OpenAI(
                api_key=st.secrets["OPENAI_API_KEY"]
            )

            with st.spinner("Preparing your answer..."):
                response = client.responses.create(
                    model="gpt-6.3-astra",
                    instructions=f"You are Bruce EduAI. Explain clearly to a learner at {level} level. Use simple language and examples.",
                    input=question
                )

            st.success("Bruce EduAI's Answer")
            st.markdown(response.output_text)

        except Exception:
            st.error("Unable to generate an answer. Check your API settings and logs.")
    else:
        st.warning("Please enter a question.")
