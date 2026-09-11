import chromadb


COLLECTION_NAME = "ebook_chunks"


def get_vector_store():
    client = chromadb.PersistentClient(
        path="chroma_db"
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME
    )

    return collection
