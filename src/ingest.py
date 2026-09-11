from src.pdf_processor import extract_text_from_pdf
from src.chunker import chunk_pages
from src.embeddings import get_embedding_model
from src.vector_store import get_vector_store


PDF_PATH = "data/AI PM interview prep.pdf"


def ingest_pdf():
    print("Extracting PDF...")

    pages = extract_text_from_pdf(PDF_PATH)

    print(f"Pages extracted: {len(pages)}")

    print("Creating chunks...")

    chunks = chunk_pages(pages)

    print(f"Chunks created: {len(chunks)}")

    print("Loading embedding model...")

    model = get_embedding_model()

    collection = get_vector_store()

    print("Generating embeddings and storing chunks...")

    for chunk in chunks:
        embedding = model.encode(
            chunk["text"]
        ).tolist()

        collection.add(
            ids=[chunk["chunk_id"]],
            documents=[chunk["text"]],
            embeddings=[embedding],
            metadatas=[{
                "page_numbers": ",".join(
                    map(str, chunk["page_numbers"])
                )
            }]
        )

    print(
        f"Documents stored: {collection.count()}"
    )


if __name__ == "__main__":
    ingest_pdf()
