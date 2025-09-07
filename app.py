from pdf_utils import extract_text_from_pdf
from prompts import generate_questions

pdf_path = r"C:\Users\pratik p kakade\Downloads\old resume.pdf"


resume_text = extract_text_from_pdf(pdf_path)


role = "Backend Developer"


questions = generate_questions(role, resume_text)


print(f"\nInterview Questions for role: {role}")
for i, q in enumerate(questions, 1):
    question_text = q if isinstance(q, str) else getattr(q, "question", str(q))
    print(f"{i}. {question_text}")
from pdf_utils import extract_text_from_pdf
from prompts import generate_questions


pdf_path = r"C:\Users\pratik p kakade\Downloads\old resume.pdf"


resume_text = extract_text_from_pdf(pdf_path)


role = "Backend Developer"


questions = generate_questions(role, resume_text)


print(f"\nInterview Questions for role: {role}")
for i, q in enumerate(questions, 1):
    question_text = q if isinstance(q, str) else getattr(q, "question", str(q))
    print(f"{i}. {question_text}")
