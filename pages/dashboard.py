import streamlit as st
import pandas as pd
import plotly.express as px

from backend.database import get_all_candidates

# ==================================
# Page Config
# ==================================
st.set_page_config(
    page_title="Recruiter AI Dashboard",
    page_icon="🤖",
    layout="wide"
)

# ==================================
# Header
# ==================================
st.markdown("""
<div style='text-align:center;padding:15px;'>
    <h1 style='color:#4F46E5;'>🤖 Recruiter AI Dashboard</h1>
    <h4 style='color:gray;'>AI-Powered Resume Screening & Recruitment System</h4>
</div>
""", unsafe_allow_html=True)

st.divider()

# ==================================
# Load Database
# ==================================
try:
    candidates = get_all_candidates()

    if isinstance(candidates, list):
        df = pd.DataFrame(candidates)
    else:
        df = candidates

except:
    df = pd.DataFrame()

# ==================================
# KPIs
# ==================================
total = len(df)

shortlisted = len(df[df["status"] == "Shortlisted"]) if "status" in df.columns else 0
interview = len(df[df["status"] == "Interview"]) if "status" in df.columns else 0
hired = len(df[df["status"] == "Hired"]) if "status" in df.columns else 0

c1, c2, c3, c4 = st.columns(4)

c1.metric("👥 Candidates", total)
c2.metric("⭐ Shortlisted", shortlisted)
c3.metric("📅 Interviews", interview)
c4.metric("🎯 Hired", hired)

st.divider()

# ==================================
# Charts
# ==================================
left, right = st.columns(2)

with left:

    st.subheader("📊 Candidate Status")

    if not df.empty and "status" in df.columns:

        status = df["status"].value_counts().reset_index()
        status.columns = ["Status", "Count"]

        fig = px.pie(
            status,
            names="Status",
            values="Count",
            hole=0.5,
            title="Recruitment Pipeline"
        )

        st.plotly_chart(fig, width="stretch")

    else:
        st.info("No candidate data available.")

with right:

    st.subheader("⭐ Match Score Distribution")

    if not df.empty and "match_score" in df.columns:

        fig = px.histogram(
            df,
            x="match_score",
            nbins=10,
            title="Candidate Scores"
        )

        st.plotly_chart(fig, width="stretch")

    else:
        st.info("No scores available.")

st.divider()

# ==================================
# Recent Candidates
# ==================================
st.subheader("👥 Recent Candidates")

if not df.empty:

    cols = []

    for col in [
        "name",
        "experience",
        "skills",
        "match_score",
        "status"
    ]:
        if col in df.columns:
            cols.append(col)

    st.dataframe(
        df[cols],
        width="stretch",
        hide_index=True
    )

else:
    st.info("No candidates uploaded yet.")

st.divider()

# ==================================
# Top Candidates
# ==================================
st.subheader("🏆 Top Candidates")

if not df.empty and "match_score" in df.columns:

    top = df.sort_values(
        "match_score",
        ascending=False
    ).head(5)

    for _, row in top.iterrows():

        with st.container(border=True):

            col1, col2 = st.columns([5, 1])

            with col1:

                st.markdown(f"""
### 👤 {row['name']}

**Experience:** {row['experience']}

**Status:** {row['status']}
""")

                st.progress(int(row["match_score"]) / 100)

            with col2:

                st.metric(
                    "Match",
                    f"{row['match_score']}%"
                )

else:

    st.info("No ranking available.")

st.divider()

# ==================================
# AI Insights
# ==================================
st.subheader("🤖 AI Insights")

if not df.empty:

    avg = round(df["match_score"].mean(), 1)

    col1, col2 = st.columns([1,2])

    with col1:
        st.metric("Average Match", f"{avg}%")

    with col2:

        if avg >= 85:
            st.success("Excellent candidate pool. Consider scheduling interviews.")

        elif avg >= 70:
            st.warning("Good candidate pool. More screening recommended.")

        else:
            st.error("Candidate quality is below target.")

else:
    st.info("Upload resumes to generate AI insights.")

st.divider()

# ==================================
# Quick Actions
# ==================================
st.subheader("⚡ Quick Actions")

c1, c2, c3 = st.columns(3)

with c1:
    st.button("📄 Upload Resume")

with c2:
    st.button("📊 Analytics")

with c3:
    st.button("👥 Candidates")

st.divider()

st.caption(
    "© 2026 Recruiter AI Agent | Streamlit • Gemini • SQLite • LangChain"
)