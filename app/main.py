from fastapi import FastAPI

from app.database import create_tables
from app.routes import ask, quiz, upload

app = FastAPI(title="Chat With Your Study Notes")
create_tables()

app.include_router(upload.router)
app.include_router(ask.router)
app.include_router(quiz.router)