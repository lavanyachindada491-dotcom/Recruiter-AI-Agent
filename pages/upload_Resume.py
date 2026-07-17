import streamlit as st
import os

from backend.parser import extract_text
from backend.extractor import extract_resume_details
from backend.matcher import match_resume
from backend.database import insert_candidate
from utils.parser import parse_ai_response

# ===========================
# Page Configuration
# ===========================
st.set_page_config(
    page_title="Upload Resume",
    page_icon="📄",
    layout="wide"
)

# ===========================
# Header
# ===========================
st.markdown("""
<div style="text-align:center;padding:20px;">
    <h1>📄 Upload Resume</h1>
    <p>Upload a candidate's resume and compare it with the Job Description.</p>
</div>
""", unsafe_allow_html=True)

st.divider()

UPLOAD_FOLDER = "data/resumes"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ===========================
# Upload Section
# ===========================
col1, col2 = st.columns(2)

with col1:

    st.subheader("📂 Resume")

    uploaded_file = st.file_uploader(
        "Choose Resume",
        type=["pdf", "docx"]
    )

with col2:

    st.subheader("📄 Job Description")

    job_description = st.text_area(
        "Paste Job Description",
        height=250,
        placeholder="Paste the job description here..."
    )

st.markdown("<br>", unsafe_allow_html=True)

# ===========================
# Analyze Button
# ===========================
col1, col2, col3 = st.columns([1,2,1])

with col2:
    analyze = st.button(
        "🚀 Analyze Resume",
        width="stretch"
    )

st.divider()

# ===========================
# Process Resume
# ===========================
if analyze:

    if uploaded_file is None:
        st.error("Please upload a resume.")
        st.stop()

    if job_description.strip() == "":
        st.error("Please enter a Job Description.")
        st.stop()

    save_path = os.path.join(
        UPLOAD_FOLDER,
        uploaded_file.name
    )

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    with st.spinner("Analyzing Resume..."):

        resume_text = extract_text(save_path)

        details = extract_resume_details(resume_text)

        candidate = parse_ai_response(details)

        match_result = match_resume(
            resume_text,
            job_description
        )

    st.success("✅ Resume Analysis Completed")

    st.divider()

    # ===========================
    # Candidate Details
    # ===========================
    st.subheader("👤 Candidate Details")

    c1, c2 = st.columns(2)

    with c1:

        st.metric("Name", candidate.get("Name","N/A"))
        st.metric("Email", candidate.get("Email","N/A"))
        st.metric("Phone", candidate.get("Phone","N/A"))
        st.metric("Education", candidate.get("Education","N/A"))

    with c2:

        st.metric("Experience", candidate.get("Experience","N/A"))
        st.metric("Projects", candidate.get("Projects","N/A"))
        st.metric("Certifications", candidate.get("Certifications","N/A"))

    st.divider()

    # ===========================
    # Skills
    # ===========================
    st.subheader("🛠 Skills")

    st.success(candidate.get("Skills","N/A"))

    st.divider()

    # ===========================
    # Resume Match
    # ===========================
    st.subheader("🎯 Resume Match Analysis")

    st.info(match_result)

    st.divider()

    # ===========================
    # Save Candidate
    # ===========================
    insert_candidate(
        candidate.get("Name",""),
        candidate.get("Email",""),
        candidate.get("Phone",""),
        candidate.get("Skills",""),
        candidate.get("Education",""),
        candidate.get("Experience",""),
        candidate.get("Projects",""),
        candidate.get("Certifications","")
    )

    st.success("✅ Candidate saved successfully!")