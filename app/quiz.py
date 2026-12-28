import json
import random
import sys

from google import genai
from google.genai import types

from app.config import GEMINI_API_KEY
from app.database import get_chunks

client = genai.Client(api_key=GEMINI_API_KEY)
MODEL = "gemini-3.5-flash-lite"


def make_quiz(document, count=3):
    chunks = get_chunks(document)
    picked = random.sample(chunks, min(5, len(chunks)))
    notes = "\n\n".join(f"[Page {c['page']}]\n{c['text']}" for c in picked)

    prompt = f"""Create {count} multiple choice questions from these notes.
Return a JSON list. Each item must have the keys:
"question", "options" (4 strings), "answer" (one of the options), "page".

Notes:
{notes}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(response.text)


if __name__ == "__main__":
    for item in make_quiz(sys.argv[1]):
        print(item["question"])
        for option in item["options"]:
            print(" -", option)
        print("Answer:", item["answer"], "| Page:", item["page"])
        print()