from fastapi import APIRouter
from google.genai import errors

from app.quiz import make_quiz
from app.routes.helpers import ai_error, check_document

router = APIRouter()


@router.get("/quiz")
def quiz(document: str):
    check_document(document)
    try:
        return {"questions": make_quiz(document)}
    except errors.APIError as error:
        raise ai_error(error)