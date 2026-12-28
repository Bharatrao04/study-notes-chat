from google import genai
from google.genai import types

from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def embed_texts(texts, task_type="RETRIEVAL_DOCUMENT"):
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=texts,
        config=types.EmbedContentConfig(
            task_type=task_type,
            output_dimensionality=768,
        ),
    )
    return [item.values for item in result.embeddings]


if __name__ == "__main__":
    vectors = embed_texts(["A queue follows FIFO.", "A stack follows LIFO."])
    print("Vectors:", len(vectors))
    print("Numbers in each:", len(vectors[0]))
    print("First five:", vectors[0][:5])