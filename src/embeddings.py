from sentence_transformers import SentenceTransformer


MODEL_NAME = "all-MiniLM-L6-v2"


def get_embedding_model():
    return SentenceTransformer(MODEL_NAME)


def embed_text(text, model):
    return model.encode(text)
