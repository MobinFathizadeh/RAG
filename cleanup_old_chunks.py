
import chromadb


client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="university_regulations"
)


old_ids = [
    f"chunk_{index}"
    for index in range(769)
]


collection.delete(
    ids=old_ids
)


print("Remaining chunks:", collection.count())
