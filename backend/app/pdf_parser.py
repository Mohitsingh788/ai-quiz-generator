import fitz  # PyMuPDF
from fastapi import UploadFile


async def extract_text(upload: UploadFile) -> str:
    """Extract plain text from an uploaded PDF, page-tagged for citation."""
    data = await upload.read()
    doc = fitz.open(stream=data, filetype="pdf")
    parts: list[str] = []
    for i, page in enumerate(doc, start=1):
        text = page.get_text("text").strip()
        if text:
            parts.append(f"[page {i}]\n{text}")
    doc.close()
    return "\n\n".join(parts)
