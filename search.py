import chromadb
from sentence_transformers import SentenceTransformer


model_name = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"

model = SentenceTransformer(model_name)


client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="university_regulations"
)


query = "تحلیل و طراحی شیءگرا چیست؟"
query_embedding = model.encode(query).tolist()


results = collection.query(
    query_embeddings=[query_embedding],
    n_results=5
)


for index in range(len(results["documents"][0])):

    print("\n" + "=" * 50)

    print("Result:", index + 1)

    print("Page:", results["metadatas"][0][index]["page"])

    print("Distance:", results["distances"][0][index])

    print("Text:")

    print(results["documents"][0][index])