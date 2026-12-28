import sys

from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.pdf_reader import read_pdf


def make_chunks(pages):
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = []

    for item in pages:
        for piece in splitter.split_text(item["text"]):
            chunks.append({"page": item["page"], "text": piece})

    return chunks


if __name__ == "__main__":
    chunks = make_chunks(read_pdf(sys.argv[1]))
    print("Total chunks:", len(chunks))
    for chunk in chunks[:3]:
        print("--- Page", chunk["page"], "---")
        print(chunk["text"])
        