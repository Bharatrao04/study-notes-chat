import os
import shutil
import tempfile

from fastapi import FastAPI, HTTPException, UploadFile
from google.genai import errors
from pypdf.errors import PdfReadError

from app.database import create_tables, get_chunks
from app.ingest import ingest
from app.qa import answer_question
from app.quiz import make_quiz

app = FastAPI(title="Chat With Your Study Notes")
create_tables()


def check_document(document):
    if not get_chunks(document):
        raise HTTPException(404, "Document not found. Upload it first.")


@app.post("/upload")
def upload(file: UploadFile):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Please upload a PDF file.")

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp:
        shutil.copyfileobj(file.file, temp)

    try:
        count = ingest(temp.name, name=file.filename)
    except (ValueError, PdfReadError) as error:
        raise HTTPException(400, str(error))
    except errors.APIError:
        raise HTTPException(503, "AI service is busy. Try again later.")
    finally:
        os.remove(temp.name)

    return {"document": file.filename, "chunks": count}


@app.get("/ask")
def ask(document: str, question: str):
    check_document(document)
    try:
        return {"answer": answer_question(document, question)}
    except errors.APIError:
        raise HTTPException(503, "AI service is busy. Try again later.")


@app.get("/quiz")
def quiz(document: str):
    check_document(document)
    try:
        return {"questions": make_quiz(document)}
    except errors.APIError:
        raise HTTPException(503, "AI service is busy. Try again later.")