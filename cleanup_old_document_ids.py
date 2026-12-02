
import chromadb


client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="university_regulations"
)


old_document_ids = [
    "doc_001",
    "doc_002"
]


for document_id in old_document_ids:

    collection.delete(
        where={
            "document_id": document_id
        }
    )

    print("Deleted old document:", document_id)


print("Remaining chunks:", collection.count())
