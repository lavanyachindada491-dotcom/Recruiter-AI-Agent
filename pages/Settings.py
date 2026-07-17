import streamlit as st

# ==================================
# Page Configuration
# ==================================
st.set_page_config(
    page_title="Settings",
    page_icon="⚙️",
    layout="wide"
)

# ==================================
# Header
# ==================================
st.markdown("""
<div style='text-align:center;padding:20px;'>
<h1>⚙️ Settings</h1>
<p>Configure your Recruiter AI Agent</p>
</div>
""", unsafe_allow_html=True)

st.divider()

# ==================================
# AI Configuration
# ==================================
st.subheader("🤖 AI Configuration")

col1, col2 = st.columns(2)

with col1:

    ai_model = st.selectbox(
        "AI Model",
        [
            "Gemini Pro",
            "GPT-4",
            "Claude",
            "Llama 3"
        ]
    )

    temperature = st.slider(
        "AI Creativity",
        0.0,
        1.0,
        0.3
    )

with col2:

    max_tokens = st.number_input(
        "Maximum Tokens",
        value=2048,
        step=512
    )

    language = st.selectbox(
        "Language",
        [
            "English",
            "Hindi",
            "Telugu"
        ]
    )

st.divider()

# ==================================
# Resume Settings
# ==================================
st.subheader("📄 Resume Settings")

allowed_formats = st.multiselect(
    "Allowed Resume Formats",
    [
        "PDF",
        "DOCX"
    ],
    default=["PDF", "DOCX"]
)

max_file = st.slider(
    "Maximum File Size (MB)",
    1,
    20,
    10
)

st.divider()

# ==================================
# Database Settings
# ==================================
st.subheader("💾 Database")

db_status = st.checkbox(
    "Database Connected",
    value=True,
    disabled=True
)

auto_backup = st.checkbox(
    "Enable Auto Backup",
    value=True
)

backup_days = st.selectbox(
    "Backup Frequency",
    [
        "Daily",
        "Weekly",
        "Monthly"
    ]
)

st.divider()

# ==================================
# Notification Settings
# ==================================
st.subheader("🔔 Notifications")

email_notify = st.checkbox(
    "Email Notifications",
    value=True
)

interview_notify = st.checkbox(
    "Interview Alerts",
    value=True
)

report_notify = st.checkbox(
    "Weekly Reports",
    value=False
)

st.divider()

# ==================================
# Appearance
# ==================================
st.subheader("🎨 Appearance")

theme = st.radio(
    "Theme",
    [
        "Light",
        "Dark"
    ],
    horizontal=True
)

font = st.selectbox(
    "Font Size",
    [
        "Small",
        "Medium",
        "Large"
    ]
)

st.divider()

# ==================================
# Security
# ==================================
st.subheader("🔐 Security")

change_password = st.button("🔑 Change Password")

clear_cache = st.button("🧹 Clear Cache")

reset_settings = st.button("♻ Reset Settings")

st.divider()

# ==================================
# Save
# ==================================
if st.button("💾 Save Settings", use_container_width="stretch"):

    st.success("✅ Settings saved successfully!")

st.divider()

# ==================================
# About
# ==================================
st.subheader("ℹ About")

st.info("""
**Recruiter AI Agent**

Version : **1.0**

Developed using:

- Streamlit
- Gemini AI
- SQLite
- LangChain
- Python
""")

st.caption("© 2026 Recruiter AI Agent")