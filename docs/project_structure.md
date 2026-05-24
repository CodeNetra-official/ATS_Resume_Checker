# Project Structure Guide

This project separates the code into small files so beginners can understand each part.

## `app.py`

The Streamlit user interface. It collects resume and job description text, calls the analyzer, and displays results.

## `src/ats_resume_analyzer/analyzer.py`

The main scoring logic. Start here if you want to understand how the ATS score is calculated.

## `src/ats_resume_analyzer/resume_parser.py`

Functions for reading uploaded `.txt`, `.pdf`, and `.docx` files.

## `src/ats_resume_analyzer/text_utils.py`

Small helper functions for cleaning text, tokenizing words, extracting keywords, and checking sections.

## `tests/test_analyzer.py`

Basic tests to make sure the analyzer works as expected.

