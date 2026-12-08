import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from rag.services import search_similar_chunks

query = "What is machine learning?"

results = search_similar_chunks(query, limit=3)

for chunk in results:
    print("\n-------------------")
    print("Chunk:", chunk.chunk_number)
    print("Distance:", chunk.distance)
    print("Content:", chunk.content)