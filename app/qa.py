import sys

from google import genai

from app.config import GEMINI_API_KEY
from app.search import search

client = genai.Client(api_key=GEMINI_API_KEY)
MODEL = "gemini-3.5-flash-lite"


def answer_question(document, question):
    chunks = search(document, question)
    context = "\n\n".join(
        f"[Page {chunk['page']}]\n{chunk['text']}" for chunk in chunks
    )

    prompt = f"""Answer the question using only the notes below.
Mention the page number you used.
If the notes do not contain the answer, say you could not find it.

Notes:
{context}

Question: {question}
"""

    response = client.models.generate_content(model=MODEL, contents=prompt)
    return response.text


if __name__ == "__main__":
    print(answer_question(sys.argv[1], sys.argv[2]))