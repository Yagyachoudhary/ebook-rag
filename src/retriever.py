from src.embeddings import get_embedding_model
from src.vector_store import get_vector_store


def retrieve(query, top_k=5):
    model = get_embedding_model()
    collection = get_vector_store()

    query_embedding = model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    retrieved_chunks = []

    for i in range(len(results["documents"][0])):
        retrieved_chunks.append({
            "text": results["documents"][0][i],
            "page_numbers": results["metadatas"][0][i]["page_numbers"],
            "distance": results["distances"][0][i]
        })

    return retrieved_chunks
