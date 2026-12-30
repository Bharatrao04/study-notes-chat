import sys

from app.llm import generate
from app.search import search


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

    return generate(prompt)


if __name__ == "__main__":
    print(answer_question(sys.argv[1], sys.argv[2]))