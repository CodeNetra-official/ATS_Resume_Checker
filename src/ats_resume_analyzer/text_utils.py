"""Text cleaning and keyword helper functions."""

from __future__ import annotations

import re
from collections import Counter

from ats_resume_analyzer.config import COMMON_RESUME_SECTIONS, STOP_WORDS


def clean_text(text: str) -> str:
    """Return lowercase text with extra spaces removed."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s-]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def tokenize(text: str) -> list[str]:
    """Split cleaned text into useful word tokens."""
    cleaned_text = clean_text(text)
    words = cleaned_text.split()
    return [word for word in words if word not in STOP_WORDS and len(word) > 1]


def extract_keywords(text: str, max_keywords: int) -> list[str]:
    """Extract frequent keywords from a job description."""
    words = tokenize(text)
    counts = Counter(words)
    return [word for word, _count in counts.most_common(max_keywords)]


def find_section_matches(resume_text: str) -> dict[str, bool]:
    """Check whether common resume section names appear in the resume."""
    cleaned_resume = clean_text(resume_text)
    return {
        section: section in cleaned_resume
        for section in COMMON_RESUME_SECTIONS
    }


def percentage(part: int | float, total: int | float) -> int:
    """Return a rounded percentage while avoiding division by zero."""
    if total == 0:
        return 0
    return round((part / total) * 100)

