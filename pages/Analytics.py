import streamlit as st
import pandas as pd
import plotly.express as px

from backend.database import get_all_candidates

# ==================================
# Page Configuration
# ==================================
st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
    layout="wide"
)

# ==================================
# Header
# ==================================
st.markdown("""
<div style='text-align:center;padding:20px;'>
<h1>📊 Recruitment Analytics</h1>
<p>AI-powered recruitment insights and statistics</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ==================================
# Load Data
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
    st.warning("No candidate data available.")
    st.stop()

# ==================================
# KPI Cards
# ==================================
total = len(df)

shortlisted = (
    len(df[df["status"] == "Shortlisted"])
    if "status" in df.columns else 0
)

interview = (
    len(df[df["status"] == "Interview"])
    if "status" in df.columns else 0
)

hired = (
    len(df[df["status"] == "Hired"])
    if "status" in df.columns else 0
)

avg_score = (
    round(df["match_score"].mean(), 1)
    if "match_score" in df.columns else 0
)

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("👥 Total", total)
c2.metric("⭐ Avg Match", f"{avg_score}%")
c3.metric("📋 Shortlisted", shortlisted)
c4.metric("📅 Interviews", interview)
c5.metric("🎯 Hired", hired)

st.divider()

# ==================================
# Charts
# ==================================
left, right = st.columns(2)

with left:

    st.subheader("🥧 Candidate Status")

    if "status" in df.columns:

        status = df["status"].value_counts().reset_index()
        status.columns = ["Status", "Count"]

        fig = px.pie(
            status,
            names="Status",
            values="Count",
            hole=0.45,
            color_discrete_sequence=px.colors.qualitative.Set2
        )

        st.plotly_chart(fig, width="stretch")

    else:
        st.info("Status data unavailable.")

with right:

    st.subheader("📈 Match Score Distribution")

    if "match_score" in df.columns:

        fig = px.histogram(
            df,
            x="match_score",
            nbins=10,
            color_discrete_sequence=["#4F46E5"]
        )

        st.plotly_chart(fig, width="stretch")

    else:
        st.info("Match score unavailable.")

st.divider()

# ==================================
# Experience Chart
# ==================================
if "experience" in df.columns:

    st.subheader("💼 Experience Distribution")

    exp = df["experience"].value_counts().reset_index()
    exp.columns = ["Experience", "Candidates"]

    fig = px.bar(
        exp,
        x="Experience",
        y="Candidates",
        color="Candidates",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, width="stretch")

st.divider()

# ==================================
# Top Candidates
# ==================================
if "match_score" in df.columns:

    st.subheader("🏆 Top 10 Candidates")

    top = df.sort_values(
        by="match_score",
        ascending=False
    ).head(10)

    cols = []

    for col in [
        "name",
        "experience",
        "skills",
        "match_score",
        "status"
    ]:
        if col in top.columns:
            cols.append(col)

    st.dataframe(
        top[cols],
        width="stretch",
        hide_index=True
    )

st.divider()

# ==================================
# AI Insights
# ==================================
st.subheader("🤖 AI Insights")

if avg_score >= 85:

    st.success("""
Excellent candidate pool.

Most candidates are highly suitable for the job.
Schedule interviews for candidates above 85%.
""")

elif avg_score >= 70:

    st.warning("""
Average candidate quality is good.

Additional screening is recommended.
""")

else:

    st.error("""
Candidate quality is below expectations.

Review the job description or sourcing strategy.
""")

st.divider()

st.caption("Recruiter AI Agent | Analytics Dashboard")