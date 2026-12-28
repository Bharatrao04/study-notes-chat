import shutil
import tempfile

from fastapi import FastAPI, UploadFile

from app.database import create_tables
from app.ingest import ingest
from app.qa import answer_question
from app.quiz import make_quiz

app = FastAPI(title="Chat With Your Study Notes")
create_tables()


@app.post("/upload")
def upload(file: UploadFile):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp:
        shutil.copyfileobj(file.file, temp)

    count = ingest(temp.name, name=file.filename)
    return {"document": file.filename, "chunks": count}


@app.get("/ask")
def ask(document: str, question: str):
    return {"answer": answer_question(document, question)}


@app.get("/quiz")
def quiz(document: str):
    return {"questions": make_quiz(document)}
