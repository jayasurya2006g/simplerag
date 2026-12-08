from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embedding(text):
    embedding = model.encode(
        text,
        normalize_embeddings=True
    )

    return embedding.tolist()


def generate_embeddings(texts):
    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        batch_size=32
    )

    return embeddings.tolist()