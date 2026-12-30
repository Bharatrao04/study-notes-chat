import time

from google import genai
from google.genai import errors

from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)
MODELS = ["gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]


def generate(prompt, config=None):
    for model in MODELS:
        for wait in (5, 15, 0):
            try:
                response = client.models.generate_content(
                    model=model, contents=prompt, config=config
                )
                return response.text
            except errors.APIError as error:
                last_error = error
                print(model, "failed:", error.code, error.message)
                if error.code not in (429, 500, 503):
                    break
                time.sleep(wait)
    raise last_error