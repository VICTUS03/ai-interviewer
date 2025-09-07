from pydantic import BaseModel
from llm_query import query_llm

class Interview_Questions(BaseModel):
    questons:str

def generate_questions(role:str,resume_text:str,num_questions:int=5) -> list[Interview_Questions]:
    prompt=f""" 
You're an AI HR specialist. Generate {num_questions} interview questions for a candidate applying to this role: {role}.

Make questions based on the resume:

{resume_text}

Return in this JSON format:
[
  {{"question": "..." }},
  ...
]
"""
    result=query_llm(prompt)
    return result