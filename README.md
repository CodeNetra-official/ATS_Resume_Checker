# ATS Resume Analyzer

A beginner-friendly Python project that compares a resume with a job description and gives an ATS-style match report.

The project is designed to be easy to read:

- `src/ats_resume_analyzer/` contains the main Python logic.
- `app.py` contains the Streamlit web interface.
- `sample_data/` contains example resume and job description text.
- `tests/` contains simple tests for the analyzer.

## Features

- Upload or paste resume text.
- Paste a job description.
- Calculate an ATS match score.
- Show matched keywords and missing keywords.
- Check common resume sections.
- Give beginner-friendly improvement suggestions.

## Project Structure

```text
ats-resume-analyzer/
├── app.py
├── README.md
├── requirements.txt
├── pyproject.toml
├── .env.example
├── .gitignore
├── docs/
│   └── project_structure.md
├── sample_data/
│   ├── sample_job_description.txt
│   └── sample_resume.txt
├── src/
│   └── ats_resume_analyzer/
│       ├── __init__.py
│       ├── analyzer.py
│       ├── config.py
│       ├── resume_parser.py
│       └── text_utils.py
└── tests/
    └── test_analyzer.py
```

## Setup

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit app:

```bash
streamlit run app.py
```

Run tests:

```bash
pytest
```

## How It Works

1. The resume text and job description are cleaned.
2. Important keywords are extracted from the job description.
3. The analyzer checks how many of those keywords appear in the resume.
4. The final score combines:
   - keyword match score
   - resume section score
   - length/readability score

This is a learning project, not a replacement for a real recruiting system.

