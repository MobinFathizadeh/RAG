
import json
import urllib.request

import chromadb
from sentence_transformers import SentenceTransformer


model_name = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

embedding_model = SentenceTransformer(model_name)


client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="university_regulations"
)


question = "What is the capital of France?"

question_embedding = embedding_model.encode(question).tolist()


results = collection.query(
    query_embeddings=[question_embedding],
    n_results=5
)


print("\nRetrieved distances:")

for distance in results["distances"][0]:
    print(distance)


DISTANCE_THRESHOLD = 25.0

distances = results["distances"][0]

relevant_results = [
    index
    for index, distance in enumerate(distances)
    if distance <= DISTANCE_THRESHOLD
]


if not relevant_results:
    print("اطلاعات کافی در سند برای پاسخ به این سؤال وجود ندارد.")
    raise SystemExit


context = ""

for index in relevant_results:

    text = results["documents"][0][index]

    page = results["metadatas"][0][index]["page"]

    context += f"""
Source page: {page}

{text}

"""


prompt = f"""
You are a university educational assistant.

Answer the user's question using only the provided context.

Rules:
1. Answer in Persian.
2. Do not use information outside the context.
3. If the answer is not available in the context,
   clearly say that the document does not contain
   enough information to answer.
4. Do not invent facts.
5. Do not mention source page numbers in your answer.

Context:
{context}

Question:
{question}

Answer:
"""


data = {
    "model": "qwen3.5:4b",
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
    ],
    "think": False,
    "stream": False,
    "options": {
        "num_predict": 512
    }
}


request_data = json.dumps(data).encode("utf-8")


request = urllib.request.Request(
    "http://localhost:11434/api/chat",
    data=request_data,
    headers={"Content-Type": "application/json"},
    method="POST"
)


with urllib.request.urlopen(request, timeout=600) as response:

    result = json.loads(response.read().decode("utf-8"))


answer = result["message"]["content"]


print("\nRaw response:")
print(result)

print("\nQuestion:")
print(question)

print("\nAnswer:")
print(answer)


source_pages = set()

for index in relevant_results:

    page = results["metadatas"][0][index]["page"]

    source_pages.add(page)


print("\nSources:")

for page in sorted(source_pages):

    print(f"- Page {page}")
