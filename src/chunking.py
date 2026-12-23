from langchain_text_splitters import RecursiveCharacterTextSplitter
from pdf_loader import load_pdf


def create_chunks(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    all_chunks = []

    for document in documents:
        chunks = text_splitter.split_text(document["text"])

        for chunk in chunks:
            all_chunks.append({
                "page": document["page"],
                "text": chunk
            })

    return all_chunks


if __name__ == "__main__":
    documents = load_pdf("data/artigo-cientifico.pdf")
    all_chunks = create_chunks(documents)

    print(f"Total de chunks: {len(all_chunks)}")
    print(all_chunks[0])
