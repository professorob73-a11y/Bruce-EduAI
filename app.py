import streamlit as st

st.set_page_config(
    page_title="Bruce EduAI",
    page_icon="🎓"
)

st.title("🎓 Bruce EduAI")
st.subheader("Learn Better. Teach Smarter. Achieve More.")

st.write("Your educational learning assistant.")

level = st.selectbox(
    "Choose your educational level",
    ["Basic School", "SHS", "College of Education", "University", "Teacher"]
)

question = st.text_area("Ask your educational question")

def generate_answer(question):
    q = question.lower()

    if "importance of education" in q:
        return """
        Education is important because:

        1. It provides knowledge and skills.
        2. It develops critical thinking.
        3. It creates employment opportunities.
        4. It promotes good citizenship.
        5. It contributes to national development.
        """

    elif "importance of water" in q:
        return """
        Water is important because:

        1. It helps the body function properly.
        2. It is used for cooking.
        3. It supports agriculture.
        4. It helps maintain cleanliness.
        5. It supports plants and animals.
        """

    elif "curriculum" in q:
        return """
        A curriculum is the planned learning experiences
        provided by an educational institution.

        Its major components include:
        1. Objectives
        2. Content
        3. Teaching and learning activities
        4. Assessment
        """

    else:
        return """
        Thank you for your question!

        This topic has not yet been added to the demonstration
        knowledge base. More educational topics will be added
        as Bruce EduAI develops.
        """

if st.button("Generate Answer"):
    if question.strip():
        st.success("Bruce EduAI has prepared an answer!")
        st.subheader("Your Answer")
        st.write(generate_answer(question))
        st.caption(f"Educational Level: {level}")
    else:
        st.warning("Please enter a question.")

st.caption("Created by Osei Bruce | Bruce EduAI")
