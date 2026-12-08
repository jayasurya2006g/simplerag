import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url=os.getenv("NVIDIA_BASE_URL"),
    api_key=os.getenv("NVIDIA_API_KEY")
)


def generate_answer(question, context):

    prompt = f"""
You are a helpful document assistant.

Answer the user's question using only the context below.

Rules:
1. Do not invent information.
2. If the answer is unavailable, say so.
3. Give a clear and concise answer.

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model=os.getenv("NVIDIA_MODEL"),
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=700
    )

    return response.choices[0].message.content