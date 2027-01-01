from fastapi import APIRouter
from google.genai import errors

from app.qa import answer_question
from app.routes.helpers import ai_error, check_document

router = APIRouter()


@router.get("/ask")
def ask(document: str, question: str):
    check_document(document)
    try:
        return {"answer": answer_question(document, question)}
    except errors.APIError as error:
        raise ai_error(error)