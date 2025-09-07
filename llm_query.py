import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

API_KEY=os.getenv("GROQ_APQ_KEY")

client=Groq(
    api_key=API_KEY
)

def query_llm(prompt:str,model="meta-llama/llama-guard-4-12b") -> str:
    response=client.chat.completions.create(
        messages=[{"role":"user","content":prompt}],
        model=model,
        temperature=0.7,
        stream=False
    )
    return response.choices[0].message.content


