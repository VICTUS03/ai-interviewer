import streamlit as st
import tempfile
from pdf_utils import extract_text_from_pdf
from prompts import generate_questions

st.title("🧠 Smart Interview AI")
st.write("Upload your resume and enter a job role to generate interview questions using AI.")

# Input role
role = st.text_input("Enter Job Role (e.g., Data Scientist)")

# Upload resume
uploaded = st.file_uploader("Upload your resume (PDF)", type="pdf")

# Proceed when both resume and role are provided
if uploaded and role:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded.read())
        resume_text = extract_text_from_pdf(tmp_file.name)

    if st.button("Generate Questions"):
        with st.spinner("Generating questions..."):
            questions = generate_questions(role, resume_text)

            st.subheader("🧾 Interview Questions:")
            for i, q in enumerate(questions, 1):
                question_text = q if isinstance(q, str) else getattr(q, "question", str(q))
                st.markdown(f"**{i}.** {question_text}")
