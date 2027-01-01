import os
import shutil
import tempfile

from fastapi import APIRouter, HTTPException, UploadFile
from google.genai import errors
from pypdf.errors import PdfReadError

from app.ingest import ingest
from app.routes.helpers import ai_error

router = APIRouter()


@router.post("/upload")
def upload(file: UploadFile):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Please upload a PDF file.")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp:
        shutil.copyfileobj(file.file, temp)

    try:
        count = ingest(temp.name, name=file.filename)
    except (ValueError, PdfReadError) as error:
        raise HTTPException(400, str(error))
    except errors.APIError as error:
        raise ai_error(error)
    finally:
        os.remove(temp.name)

    return {"document": file.filename, "chunks": count}