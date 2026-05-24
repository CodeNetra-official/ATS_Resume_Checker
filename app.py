"""Streamlit app for the ATS Resume Analyzer."""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from ats_resume_analyzer import analyze_resume
from ats_resume_analyzer.config import APP_NAME
from ats_resume_analyzer.resume_parser import read_resume_file


st.set_page_config(page_title=APP_NAME, page_icon=":page_facing_up:", layout="wide")


def load_uploaded_resume() -> str:
    """Return resume text from an uploaded file or empty string."""
    uploaded_file = st.file_uploader(
        "Upload resume",
        type=["txt", "pdf", "docx"],
    )

    if uploaded_file is None:
        return ""

    try:
        return read_resume_file(uploaded_file.name, uploaded_file.getvalue())
    except ValueError as error:
        st.error(str(error))
        return ""


st.title(APP_NAME)
st.caption("Compare a resume with a job description and find improvement areas.")

left_column, right_column = st.columns(2)

with left_column:
    st.subheader("Resume")
    uploaded_resume_text = load_uploaded_resume()
    resume_text = st.text_area(
        "Paste resume text",
        value=uploaded_resume_text,
        height=360,
        placeholder="Paste resume text here or upload a resume file.",
    )

with right_column:
    st.subheader("Job Description")
    job_description = st.text_area(
        "Paste job description",
        height=420,
        placeholder="Paste the job description here.",
    )

if st.button("Analyze Resume", type="primary"):
    if not resume_text.strip() or not job_description.strip():
        st.warning("Please provide both resume text and a job description.")
    else:
        result = analyze_resume(resume_text, job_description)

        st.divider()
        st.header(f"ATS Match Score: {result.score}%")

        score_columns = st.columns(3)
        score_columns[0].metric("Keyword Match", f"{result.keyword_score}%")
        score_columns[1].metric("Section Score", f"{result.section_score}%")
        score_columns[2].metric("Length Score", f"{result.length_score}%")

        matched_column, missing_column = st.columns(2)

        with matched_column:
            st.subheader("Matched Keywords")
            if result.matched_keywords:
                st.write(", ".join(result.matched_keywords))
            else:
                st.info("No important keywords matched yet.")

        with missing_column:
            st.subheader("Missing Keywords")
            if result.missing_keywords:
                st.write(", ".join(result.missing_keywords))
            else:
                st.success("No major keyword gaps found.")

        st.subheader("Resume Sections")
        for section, exists in result.section_matches.items():
            label = section.title()
            st.write(f"{'Found' if exists else 'Missing'}: {label}")

        st.subheader("Suggestions")
        for suggestion in result.suggestions:
            st.write(f"- {suggestion}")
