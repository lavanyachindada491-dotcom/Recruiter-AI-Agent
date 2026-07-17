import streamlit as st
import pandas as pd

from backend.database import get_all_candidates

# ==================================
# Page Configuration
# ==================================
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🎤",
    layout="wide"
)

# ==================================
# Header
# ==================================
st.markdown("""
<div style='text-align:center;padding:20px;'>
<h1>🎤 AI Interview Assistant</h1>
<p>Generate interview recommendations based on candidate profiles.</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ==================================
# Load Candidates
# ==================================
try:
    candidates = get_all_candidates()

    if isinstance(candidates, list):
        df = pd.DataFrame(candidates)
    else:
        df = candidates

except Exception:
    df = pd.DataFrame()

if df.empty:
    st.warning("No candidates found. Upload resumes first.")
    st.stop()

# ==================================
# Select Candidate
# ==================================
st.subheader("👤 Select Candidate")

candidate_names = df["name"].tolist()

selected_name = st.selectbox(
    "Choose a Candidate",
    candidate_names
)

candidate = df[df["name"] == selected_name].iloc[0]

st.divider()

# ==================================
# Candidate Information
# ==================================
left, right = st.columns(2)

with left:
    st.subheader("📋 Candidate Details")

    st.write(f"**Name:** {candidate.get('name', 'N/A')}")
    st.write(f"**Email:** {candidate.get('email', 'N/A')}")
    st.write(f"**Experience:** {candidate.get('experience', 'N/A')}")
    st.write(f"**Education:** {candidate.get('education', 'N/A')}")

with right:
    st.subheader("🛠 Skills")

    st.success(candidate.get("skills", "No skills available"))

st.divider()

# ==================================
# Interview Recommendation
# ==================================
st.subheader("🤖 Interview Recommendation")

match_score = candidate.get("match_score", 80)

try:
    match_score = float(match_score)
except:
    match_score = 80

if match_score >= 85:
    recommendation = "✅ Strongly Recommended"
    level = "Senior"
elif match_score >= 70:
    recommendation = "🟡 Recommended"
    level = "Mid-Level"
else:
    recommendation = "🔴 Needs Further Evaluation"
    level = "Junior"

st.metric("Match Score", f"{match_score}%")
st.success(recommendation)
st.info(f"Suggested Interview Level: **{level}**")

st.divider()

# ==================================
# Technical Questions
# ==================================
st.subheader("💻 Suggested Technical Questions")

skills = str(candidate.get("skills", "")).lower()

questions = []

if "python" in skills:
    questions.extend([
        "Explain Python decorators.",
        "What is the difference between a list and a tuple?",
        "How does exception handling work in Python?"
    ])

if "sql" in skills:
    questions.extend([
        "Explain INNER JOIN and LEFT JOIN.",
        "What is database normalization?"
    ])

if "machine learning" in skills or "ml" in skills:
    questions.extend([
        "Explain overfitting and underfitting.",
        "What is the difference between supervised and unsupervised learning?"
    ])

if "java" in skills:
    questions.extend([
        "Explain JVM, JDK, and JRE.",
        "What is polymorphism in Java?"
    ])

if "react" in skills:
    questions.extend([
        "Explain React Hooks.",
        "What is the Virtual DOM?"
    ])

if not questions:
    questions = [
        "Tell me about yourself.",
        "Describe one challenging project you worked on.",
        "Why should we hire you?",
        "Explain your problem-solving approach."
    ]

for i, question in enumerate(questions, start=1):
    st.write(f"**{i}. {question}**")

st.divider()

# ==================================
# HR Questions
# ==================================
st.subheader("🗣 HR Interview Questions")

hr_questions = [
    "Tell me about yourself.",
    "Why do you want to join our company?",
    "Describe a challenging situation you handled.",
    "Where do you see yourself in 5 years?",
    "What are your strengths and weaknesses?"
]

for i, question in enumerate(hr_questions, start=1):
    st.write(f"**{i}. {question}**")

st.divider()

# ==================================
# Final Recommendation
# ==================================
st.subheader("📌 Final Recommendation")

if match_score >= 85:
    st.success("Proceed to the final interview round.")
elif match_score >= 70:
    st.warning("Conduct a technical interview before making a decision.")
else:
    st.error("Additional evaluation or training is recommended.")

st.divider()

st.caption("Recruiter AI Agent | AI Interview Assistant")