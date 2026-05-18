import streamlit as st
import os
import plotly.graph_objects as go

from src.extractor import extract_text
from src.cleaner import clean_text
from src.matcher import calculate_similarity
from src.scorer import shortlist
from src.improvements import get_missing_skills

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="ATS Resume Screening Tool",
    layout="wide"
)

# ---------------- HEADER (FIXED + FANCY) ---------------- #

st.markdown("""
<h1 style="color:white; text-align:center;">
🤖 ATS Resume Screening System
</h1>

<p style="color:gray; text-align:center; font-size:16px;">
AI-powered Resume Matching | NLP | Machine Learning | Smart Hiring Engine
</p>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("Controls")

resumes = os.listdir("resumes")
selected_resume = st.sidebar.selectbox("Select Resume", resumes)

jobs = [
    "data_analyst.txt",
    "python_developer.txt",
    "ml_engineer.txt",
    "frontend_developer.txt",
    "backend_developer.txt"
]

selected_job = st.sidebar.selectbox("Select Job Description", jobs)

# ---------------- LOAD RESUME ---------------- #

resume_path = os.path.join("resumes", selected_resume)
resume_text = extract_text(resume_path)
clean_resume = clean_text(resume_text)

# ---------------- LOAD JOB DESCRIPTION ---------------- #

jd_path = os.path.join("job_descriptions", selected_job)

with open(jd_path, "r", encoding="utf-8") as f:
    jd_text = f.read()

clean_jd = clean_text(jd_text)

# ---------------- MATCHING ENGINE ---------------- #

score = calculate_similarity(clean_jd, clean_resume)
decision = shortlist(score)

missing_skills = get_missing_skills(clean_jd, clean_resume)

# ---------------- MAIN UI ---------------- #

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📄 Resume")
    st.text_area("", resume_text, height=300)

with col2:
    st.markdown("### 💼 Job Description")
    st.text_area("", jd_text, height=300)

# ---------------- RESULT ---------------- #

st.markdown("## 📊 ATS Result")

st.metric("Match Score", f"{score}%")
st.progress(int(score))

if decision == "Shortlisted":
    st.success(f"✅ {decision}")
elif decision == "Moderate Match":
    st.warning(f"⚠️ {decision}")
else:
    st.error(f"❌ {decision}")

# ---------------- GRAPH (SKILL COVERAGE) ---------------- #

st.markdown("### 📊 Skill Coverage Analysis")

skill_coverage = score
skill_deficit = 100 - score

fig = go.Figure(data=[go.Pie(
    labels=["Skill Coverage", "Skill Gap"],
    values=[skill_coverage, skill_deficit],
    hole=0.65,
    marker=dict(colors=["#00C853", "#D50000"])
)])

fig.update_layout(
    height=280,
    margin=dict(l=10, r=10, t=10, b=10),
    showlegend=True,
    annotations=[dict(
        text=f"{score}%",
        x=0.5,
        y=0.5,
        font_size=22,
        showarrow=False
    )]
)

st.plotly_chart(fig, use_container_width=False)

# ---------------- MISSING SKILLS ---------------- #

st.markdown("## 🛠 Skill Gap Report")

if missing_skills:
    for skill in missing_skills:
        st.write("❌ Missing:", skill)
else:
    st.success("No major skill gaps found!")

# ---------------- IMPROVEMENTS ---------------- #

st.markdown("## 🚀 Improvement Suggestions")

st.info("""
- Improve keyword alignment with job description  
- Add missing technical skills listed above  
- Include real-world project experience  
- Highlight achievements with metrics  
- Add certifications relevant to role  
- Improve ATS-friendly formatting  
""")