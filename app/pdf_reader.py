import sys

from pypdf import PdfReader


def read_pdf(path):
    reader = PdfReader(path)
    pages = []

    for number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        pages.append({"page": number, "text": text})

    return pages


if __name__ == "__main__":
    for item in read_pdf(sys.argv[1]):
        print("--- Page", item["page"], "---")
        print(item["text"][:200])