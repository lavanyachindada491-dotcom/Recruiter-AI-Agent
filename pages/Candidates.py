import streamlit as st
import pandas as pd

from backend.database import get_all_candidates

# =====================================
# Page Configuration
# =====================================
st.set_page_config(
    page_title="Candidates",
    page_icon="👥",
    layout="wide"
)

# =====================================
# Header
# =====================================
st.markdown("""
<div style='text-align:center;padding:20px'>
    <h1>👥 Candidate Database</h1>
    <p>Manage and search all recruited candidates.</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# =====================================
# Load Candidates
# =====================================
try:
    candidates = get_all_candidates()

    if isinstance(candidates, list):
        df = pd.DataFrame(candidates)
    else:
        df = candidates

except Exception:
    df = pd.DataFrame()

# =====================================
# No Data
# =====================================
if df.empty:
    st.warning("No candidates found. Upload resumes first.")
    st.stop()

# =====================================
# Statistics
# =====================================
total = len(df)

avg_score = 0
if "match_score" in df.columns:
    avg_score = round(df["match_score"].mean(), 1)

col1, col2 = st.columns(2)

with col1:
    st.metric("👥 Total Candidates", total)

with col2:
    st.metric("⭐ Average Match", f"{avg_score}%")

st.divider()

# =====================================
# Search & Filter
# =====================================
left, right = st.columns([2, 1])

with left:

    search = st.text_input(
        "🔍 Search Candidate",
        placeholder="Enter candidate name..."
    )

with right:

    if "status" in df.columns:

        status = st.selectbox(
            "Filter Status",
            ["All"] + sorted(df["status"].dropna().unique().tolist())
        )
    else:
        status = "All"

# =====================================
# Apply Filters
# =====================================
filtered = df.copy()

if search:

    if "name" in filtered.columns:
        filtered = filtered[
            filtered["name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

if status != "All":

    if "status" in filtered.columns:
        filtered = filtered[
            filtered["status"] == status
        ]

# =====================================
# Candidate Table
# =====================================
st.subheader("📋 Candidate List")

columns = []

for col in [
    "name",
    "email",
    "experience",
    "skills",
    "match_score",
    "status"
]:
    if col in filtered.columns:
        columns.append(col)

st.dataframe(
    filtered[columns],
    width="stretch",
    hide_index=True
)

st.divider()

# =====================================
# Top Candidates
# =====================================
if "match_score" in df.columns:

    st.subheader("🏆 Top Candidates")

    top = df.sort_values(
        by="match_score",
        ascending=False
    ).head(5)

    for _, row in top.iterrows():

        with st.container(border=True):

            col1, col2 = st.columns([5, 1])

            with col1:

                st.markdown(f"""
### 👤 {row.get('name','N/A')}

📧 {row.get('email','N/A')}

💼 Experience: {row.get('experience','N/A')}

🟢 Status: {row.get('status','N/A')}
""")

                score = row.get("match_score", 0)

                try:
                    score = float(score)
                except:
                    score = 0

                st.progress(score / 100)

            with col2:

                st.metric(
                    "Match",
                    f"{score}%"
                )

st.divider()

# =====================================
# Footer
# =====================================
st.caption(
    "Recruiter AI Agent | Candidate Management"
)