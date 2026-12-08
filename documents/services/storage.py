from .chunker import chunk_text
from .embeddings import generate_embeddings
from ..models import DocumentChunk


def store_document_chunks(document, extracted_text):

    # Step 1: Divide text into chunks
    chunks = chunk_text(
        extracted_text,
        chunk_size=500,
        overlap=100
    )

    # Step 2: Generate embeddings in batches
    embeddings = generate_embeddings(chunks)

    # Step 3: Prepare database records
    chunk_objects = []

    for index, (content, embedding) in enumerate(
        zip(chunks, embeddings)
    ):
        chunk_objects.append(
            DocumentChunk(
                document=document,
                content=content,
                chunk_number=index,
                embedding=embedding
            )
        )

    # Step 4: Save all records in one database operation
    DocumentChunk.objects.bulk_create(chunk_objects)

    return len(chunk_objects)