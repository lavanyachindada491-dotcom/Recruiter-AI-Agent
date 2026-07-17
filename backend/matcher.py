from langchain_groq import ChatGroq
from utils.config import GROQ_API_KEY

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile"
)

def match_resume(resume_text, job_description):

    prompt = f"""
You are an expert AI Recruiter.

Compare the following resume with the job description.

Return the result in this format:

Match Score:
Matching Skills:
Missing Skills:
Recommendation:

Resume:
{resume_text}

Job Description:
{job_description}
"""

    response = llm.invoke(prompt)

    return response.content