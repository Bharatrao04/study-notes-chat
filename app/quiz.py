import json
import random
import sys

from google.genai import types

from app.database import get_chunks
from app.llm import generate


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

    config = types.GenerateContentConfig(response_mime_type="application/json")
    return json.loads(generate(prompt, config))


if __name__ == "__main__":
    for item in make_quiz(sys.argv[1]):
        print(item["question"])
        for option in item["options"]:
            print(" -", option)
        print("Answer:", item["answer"], "| Page:", item["page"])
        print()