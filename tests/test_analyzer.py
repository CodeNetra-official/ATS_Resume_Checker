from ats_resume_analyzer import analyze_resume


def test_analyze_resume_returns_high_score_for_matching_resume():
    resume = """
    Summary
    Python developer with SQL, Git, Pandas, Streamlit, REST APIs, and data analysis.
    Skills
    Python, SQL, Git, Pandas, Streamlit, REST APIs, Data Analysis
    Experience
    Built dashboards and data tools.
    Projects
    Created resume analyzer app.
    Education
    Computer Science
    """
    job_description = "Python SQL Git Pandas Streamlit REST APIs Data Analysis"

    result = analyze_resume(resume, job_description)

    assert result.score >= 80
    assert "python" in result.matched_keywords
    assert result.section_matches["skills"] is True


def test_analyze_resume_finds_missing_keywords():
    resume = "Summary\nFrontend developer with HTML and CSS."
    job_description = "Python SQL Machine Learning"

    result = analyze_resume(resume, job_description)

    assert result.score < 80
    assert "python" in result.missing_keywords
    assert result.suggestions

