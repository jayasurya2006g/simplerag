import hashlib 
import pdfplumber
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import heapq

model=SentenceTransformer("all-MiniLM-L6-v2")
text=""
with pdfplumber.open('/content/js.pdf') as pdf:
  for page in pdf.pages:
    tex=page.extract_text()
    if tex:
      text+=tex
def chunk_text(text, chunk_size, overlap):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks
chunkss=chunk_text(text,500,100)
# sample_embeddings=model.encode(["poola jaya surya"])
# print(sample_embeddings[0:10])
# print(len(chunkss))


def meta_data():

    metadata = []

    for index, chunk in enumerate(chunkss):

        chunk_id = hashlib.sha256(
            chunk.encode("utf-8")
        ).hexdigest()

        data = {
            "content": chunk,
            "metadata": {
                "id": chunk_id,
                "chunk_number": index
            }
        }

        metadata.append(data)

    return metadata


documents = meta_data()


# print(documents)
text=[do["content"] for do in documents]
embeddings=model.encode(text,normalize_embeddings=True,convert_to_numpy=True)
# print(embeddings)
for i,do in enumerate(documents):
  do["embeddings"]=embeddings[i]
# print(documents)

# user query
user_query=input("Enter your query to search")
user_embeddings=model.encode([user_query],normalize_embeddings=True,convert_to_numpy=True)
cosine=[]

for i,doc in enumerate(documents):
  score=cosine_similarity(doc["embeddings"].reshape(1,-1),user_embeddings.reshape(1,-1))[0][0]
  cosine.append([i,score])
# print(cosine)

top_queries_num=3
top_queries=[]
for x,y in cosine:
  heapq.heappush(top_queries,(y,x))
  if len(top_queries)>top_queries_num:
    heapq.heappop(top_queries)

for i in range(len(top_queries)):
  print(top_queries[i][-1])

# print(documents[top_queries[0][1]]["content"])
top_queries.sort(reverse=True)

for score, index in top_queries:

    print("Score:", score)
    print("Content:", documents[index]["content"])
    print("--------------------")





