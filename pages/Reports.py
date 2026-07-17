import streamlit as st
import pandas as pd
import plotly.express as px

from backend.database import get_all_candidates

# ==================================
# Page Configuration
# ==================================
st.set_page_config(
    page_title="Reports",
    page_icon="📑",
    layout="wide"
)

# ==================================
# Header
# ==================================
st.markdown("""
<div style='text-align:center;padding:20px;'>
<h1>📑 Recruitment Reports</h1>
<p>Generate reports and export candidate data.</p>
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
    st.warning("No candidate data available.")
    st.stop()

# ==================================
# KPI Cards
# ==================================
total = len(df)

avg_score = (
    round(df["match_score"].mean(), 1)
    if "match_score" in df.columns
    else 0
)

shortlisted = (
    len(df[df["status"] == "Shortlisted"])
    if "status" in df.columns
    else 0
)

interview = (
    len(df[df["status"] == "Interview"])
    if "status" in df.columns
    else 0
)

hired = (
    len(df[df["status"] == "Hired"])
    if "status" in df.columns
    else 0
)

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("👥 Total", total)
c2.metric("⭐ Avg Match", f"{avg_score}%")
c3.metric("📋 Shortlisted", shortlisted)
c4.metric("🎤 Interview", interview)
c5.metric("🏆 Hired", hired)

st.divider()

# ==================================
# Candidate Report
# ==================================
st.subheader("📋 Candidate Report")

columns = []

for col in [
    "name",
    "email",
    "experience",
    "skills",
    "match_score",
    "status"
]:
    if col in df.columns:
        columns.append(col)

report_df = df[columns]

st.dataframe(
    report_df,
    width="stretch",
    hide_index=True
)

st.divider()

# ==================================
# Download CSV
# ==================================
csv = report_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download CSV Report",
    data=csv,
    file_name="Recruitment_Report.csv",
    mime="text/csv"
)

st.divider()

# ==================================
# Status Chart
# ==================================
if "status" in df.columns:

    st.subheader("📊 Recruitment Status")

    status = df["status"].value_counts().reset_index()
    status.columns = ["Status", "Count"]

    fig = px.bar(
        status,
        x="Status",
        y="Count",
        color="Status",
        text="Count"
    )

    st.plotly_chart(fig, width="stretch")

st.divider()

# ==================================
# Top Candidates
# ==================================
if "match_score" in df.columns:

    st.subheader("🏆 Top Candidates")

    top = df.sort_values(
        by="match_score",
        ascending=False
    ).head(5)

    for _, row in top.iterrows():

        with st.container(border=True):

            left, right = st.columns([5,1])

            with left:

                st.markdown(f"""
### 👤 {row.get('name','N/A')}

💼 Experience: {row.get('experience','N/A')}

📧 Email: {row.get('email','N/A')}

🟢 Status: {row.get('status','N/A')}
""")

                score = row.get("match_score", 0)

                try:
                    score = float(score)
                except:
                    score = 0

                st.progress(score/100)

            with right:

                st.metric(
                    "Match",
                    f"{score}%"
                )

st.divider()

# ==================================
# AI Summary
# ==================================
st.subheader("🤖 AI Report Summary")

if avg_score >= 85:

    st.success("""
Excellent recruitment performance.

Most candidates are highly qualified.

Recommendation:
Proceed with final interviews.
""")

elif avg_score >= 70:

    st.warning("""
Good candidate pool.

Recommendation:
Conduct technical interviews before final selection.
""")

else:

    st.error("""
Candidate quality is below expectations.

Recommendation:
Review sourcing strategy and update job requirements.
""")

st.divider()

st.caption("Recruiter AI Agent | Reports Module")