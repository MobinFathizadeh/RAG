import chromadb


client = chromadb.PersistentClient(
    path="./chroma_db"
)


collection = client.get_or_create_collection(
    name="university_regulations"
)


print("ChromaDB connected successfully!")

print("Collection name:", collection.name)