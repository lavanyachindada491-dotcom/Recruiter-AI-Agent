import streamlit as st
import os

from backend.database import create_database

# ==========================
# Page Configuration
# ==========================
st.set_page_config(
    page_title="Recruiter AI Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================
# Load CSS
# ==========================
def load_css():
    with open("assets/style.css", encoding="utf-8") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# ==========================
# Create Database
# ==========================
create_database()

# ==========================
# Create Upload Folder
# ==========================
os.makedirs("data/resumes", exist_ok=True)

# ==========================
# Home Page
# ==========================
st.title("🤖 Recruiter AI Agent")

st.markdown("""
## Welcome 👋

This AI-powered recruitment system helps recruiters:

- 📄 Upload resumes
- 🤖 Extract candidate information
- 🎯 Match resumes with job descriptions
- 👥 Manage candidate database
- 📊 View analytics
- 🎤 Generate interview questions
- 📑 Export reports

Use the sidebar to navigate through the application.
""")

st.info("👈 Select a page from the left sidebar to get started.")

st.image(
    "https://images.unsplash.com/photo-1521737604893-d14cc237f11d",
    width="stretch"
)


st.success("Recruiter AI Agent is ready.")