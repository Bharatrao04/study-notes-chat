import sys

from app.chunker import make_chunks
from app.database import save_chunks
from app.embeddings import embed_texts
from app.pdf_reader import read_pdf


def ingest(path, name=None):
    chunks = make_chunks(read_pdf(path))
    if not chunks:
        raise ValueError("No text found. Is this a scanned PDF?")
    texts = [chunk["text"] for chunk in chunks]
    vectors = []

    for start in range(0, len(texts), 100):
        vectors.extend(embed_texts(texts[start:start + 100]))

    save_chunks(name or path, chunks, vectors)
    return len(chunks)


if __name__ == "__main__":
    print("Saved chunks:", ingest(sys.argv[1]))