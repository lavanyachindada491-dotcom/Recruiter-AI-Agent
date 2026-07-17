from langchain_groq import ChatGroq
from utils.config import GROQ_API_KEY

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile"
)

def extract_resume_details(text):

    prompt = f"""
You are an expert AI Resume Parser.

Analyze the following resume and extract ONLY the information below.

Return the output exactly in this format:

Name:
Email:
Phone:
Skills:
Education:
Experience:
Projects:
Certifications:

Resume:

{text}
"""

    response = llm.invoke(prompt)

    return response.content