import sys

from app.database import search_chunks
from app.embeddings import embed_texts


def search(document, question):
    vector = embed_texts([question], task_type="RETRIEVAL_QUERY")[0]
    return search_chunks(document, vector)


if __name__ == "__main__":
    for chunk in search(sys.argv[1], sys.argv[2]):
        print("--- Page", chunk["page"], "---")
        print(chunk["text"])