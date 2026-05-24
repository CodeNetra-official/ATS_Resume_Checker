"""Core ATS-style resume analysis logic."""

from __future__ import annotations

from dataclasses import dataclass

from ats_resume_analyzer.config import MAX_KEYWORDS, MIN_RESUME_WORDS
from ats_resume_analyzer.text_utils import (
    clean_text,
    extract_keywords,
    find_section_matches,
    percentage,
    tokenize,
)


@dataclass(frozen=True)
class AnalysisResult:
    """Structured result returned by the analyzer."""

    score: int
    keyword_score: int
    section_score: int
    length_score: int
    matched_keywords: list[str]
    missing_keywords: list[str]
    section_matches: dict[str, bool]
    suggestions: list[str]


def analyze_resume(
    resume_text: str,
    job_description: str,
    max_keywords: int = MAX_KEYWORDS,
) -> AnalysisResult:
    """Compare a resume with a job description and return a score report."""
    resume_tokens = set(tokenize(resume_text))
    job_keywords = extract_keywords(job_description, max_keywords=max_keywords)

    matched_keywords = [
        keyword for keyword in job_keywords
        if keyword in resume_tokens or keyword in clean_text(resume_text)
    ]
    missing_keywords = [
        keyword for keyword in job_keywords
        if keyword not in matched_keywords
    ]

    keyword_score = percentage(len(matched_keywords), len(job_keywords))

    section_matches = find_section_matches(resume_text)
    section_score = percentage(
        sum(section_matches.values()),
        len(section_matches),
    )

    resume_word_count = len(tokenize(resume_text))
    length_score = 100 if resume_word_count >= MIN_RESUME_WORDS else percentage(
        resume_word_count,
        MIN_RESUME_WORDS,
    )

    score = round(
        (keyword_score * 0.65)
        + (section_score * 0.25)
        + (length_score * 0.10)
    )

    suggestions = build_suggestions(
        missing_keywords=missing_keywords,
        section_matches=section_matches,
        resume_word_count=resume_word_count,
    )

    return AnalysisResult(
        score=score,
        keyword_score=keyword_score,
        section_score=section_score,
        length_score=length_score,
        matched_keywords=matched_keywords,
        missing_keywords=missing_keywords,
        section_matches=section_matches,
        suggestions=suggestions,
    )


def build_suggestions(
    missing_keywords: list[str],
    section_matches: dict[str, bool],
    resume_word_count: int,
) -> list[str]:
    """Create friendly suggestions based on analysis gaps."""
    suggestions = []

    if missing_keywords:
        top_missing = ", ".join(missing_keywords[:8])
        suggestions.append(
            f"Add relevant missing keywords naturally: {top_missing}."
        )

    missing_sections = [
        section for section, exists in section_matches.items()
        if not exists
    ]
    if missing_sections:
        suggestions.append(
            "Add clear resume sections for: "
            + ", ".join(missing_sections)
            + "."
        )

    if resume_word_count < MIN_RESUME_WORDS:
        suggestions.append(
            "Add more details about projects, achievements, tools, and impact."
        )

    if not suggestions:
        suggestions.append(
            "Great match. Review formatting and make sure achievements include numbers where possible."
        )

    return suggestions

