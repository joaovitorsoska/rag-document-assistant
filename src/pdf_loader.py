import re
from pypdf import PdfReader


def load_pdf(file_path):
    reader = PdfReader(file_path)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n\s*\n", "\n\n", text)
        text = text.strip()

        documents.append({
            "page": page_number,
            "text": text
        })

    return documents


if __name__ == "__main__":
    documents = load_pdf("data/artigo-cientifico.pdf")
    print(documents[0]["text"])