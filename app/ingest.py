import sys
import time

from google.genai import errors

from app.chunker import make_chunks
from app.database import save_chunks
from app.embeddings import embed_texts
from app.pdf_reader import read_pdf


def embed_with_retry(texts, attempts=5):
    for attempt in range(attempts):
        try:
            return embed_texts(texts)
        except errors.APIError as error:
            if error.code != 429 or attempt == attempts - 1:
                raise
            print("Rate limit reached. Waiting 60 seconds...")
            time.sleep(60)


def ingest(path, name=None):
    chunks = make_chunks(read_pdf(path))
    if not chunks:
        raise ValueError("No text found. Is this a scanned PDF?")

    texts = [chunk["text"] for chunk in chunks]
    vectors = []

    for start in range(0, len(texts), 50):
        vectors.extend(embed_with_retry(texts[start:start + 50]))

    save_chunks(name or path, chunks, vectors)
    return len(chunks)


if __name__ == "__main__":
    print("Saved chunks:", ingest(sys.argv[1]))