from pathlib import Path
import streamlit as st
from model import analyze

st.set_page_config(page_title="Resume Skill Match", page_icon="📄", layout="wide")
st.title("AI Resume Analyzer & Job Matching")
st.caption("Candidate self-review • TF-IDF & cosine similarity")
st.info("Local text comparison only. This is not an ATS, a hiring score or a prediction of employability. Never add skills you do not have.")
sample = Path(__file__).with_name("samples")
use_sample = st.checkbox("Load sample resume and job description", value=True)
left, right = st.columns(2)
with left:
    resume = st.text_area("Resume text", value=(sample / "resume.txt").read_text(encoding="utf-8") if use_sample else "",
                          height=230, key=f"resume_{use_sample}", max_chars=30000)
with right:
    description = st.text_area("Job description", value=(sample / "job.txt").read_text(encoding="utf-8") if use_sample else "",
                               height=230, key=f"job_{use_sample}", max_chars=30000)
if st.button("Compare text", type="primary"):
    try:
        result = analyze(resume, description)
        a, b, c = st.columns(3)
        a.metric("Text similarity", f"{100 * result['similarity']:.1f}%")
        b.metric("Matched skill keywords", len(result["matched"]))
        c.metric("Missing skill keywords", len(result["missing"]))
        st.progress(min(1.0, result["similarity"]))
        left, right = st.columns(2)
        with left:
            st.subheader("Matching keywords")
            st.write(", ".join(result["matched"]) or "No known skill keywords matched.")
        with right:
            st.subheader("Keywords to review")
            st.write(", ".join(result["missing"]) or "No missing keywords in the built-in vocabulary.")
        st.caption("The skill list is intentionally limited. A missing keyword is not proof that you lack a skill.")
    except ValueError as e:
        st.error(str(e))
