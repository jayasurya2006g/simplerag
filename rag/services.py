from django.db import connection
from pgvector.django import CosineDistance

from documents.models import DocumentChunk
from .generator import generate_answer
from documents.services.embeddings import generate_embedding


def search_similar_chunks(query, user, limit=3):
    query_embedding = generate_embedding(query)

    results = (
        DocumentChunk.objects
        .filter(document__user=user)
        .annotate(
            distance=CosineDistance("embedding", query_embedding)
        )
        .order_by("distance")[:limit]
    )

    return results



def answer_question(question, user):
    results = search_similar_chunks(question, user, limit=3)

    context = "\n\n".join(
        [chunk.content for chunk in results]
    )

    if not context:
        return {
            "answer": "No relevant document content found.",
            "sources": []
        }

    answer = generate_answer(question, context)

    sources = [
        {
            "document": chunk.document.title,
            "chunk_number": chunk.chunk_number,
            "content": chunk.content,
            "distance": chunk.distance
        }
        for chunk in results
    ]

    return {
        "answer": answer,
        "sources": sources
    }