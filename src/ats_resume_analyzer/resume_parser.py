"""Read resume content from uploaded files."""

from __future__ import annotations

from io import BytesIO


def read_text_file(file_bytes: bytes) -> str:
    """Read a plain text resume."""
    return file_bytes.decode("utf-8", errors="ignore")


def read_pdf_file(file_bytes: bytes) -> str:
    """Read text from a PDF resume."""
    from pypdf import PdfReader

    reader = PdfReader(BytesIO(file_bytes))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages)


def read_docx_file(file_bytes: bytes) -> str:
    """Read text from a DOCX resume."""
    from docx import Document

    document = Document(BytesIO(file_bytes))
    return "\n".join(paragraph.text for paragraph in document.paragraphs)


def read_resume_file(file_name: str, file_bytes: bytes) -> str:
    """Read resume text based on the uploaded file extension."""
    lower_name = file_name.lower()

    if lower_name.endswith(".txt"):
        return read_text_file(file_bytes)
    if lower_name.endswith(".pdf"):
        return read_pdf_file(file_bytes)
    if lower_name.endswith(".docx"):
        return read_docx_file(file_bytes)

    raise ValueError("Unsupported file type. Please upload .txt, .pdf, or .docx.")

