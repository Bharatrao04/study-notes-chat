from fastapi import HTTPException

from app.database import get_chunks


def check_document(document):
    if not get_chunks(document):
        raise HTTPException(404, "Document not found. Upload it first.")


def ai_error(error):
    return HTTPException(503, f"AI error {error.code}: {error.message}")