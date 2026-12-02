
import chromadb

from rag.document_manager import (
    load_registry,
    delete_document
)


CHROMA_PATH = "./chroma_db"

COLLECTION_NAME = "university_regulations"


client = chromadb.PersistentClient(
    path=CHROMA_PATH
)

collection = client.get_collection(
    name=COLLECTION_NAME
)


documents = load_registry()

print("\nRegistered documents:\n")

for index, document in enumerate(documents, start=1):

    print(f"{index}. {document['file_name']}")
    print(f"   ID: {document['document_id']}")


document_id = input("\nEnter document ID to delete: ").strip()

document = next(
    (
        item for item in documents
        if item["document_id"] == document_id
    ),
    None
)

if document is None:
    print("Document not found.")
    raise SystemExit


confirmation = input(
    f"Delete '{document['file_name']}'? (yes/no): "
).strip().lower()

if confirmation != "yes":
    print("Deletion cancelled.")
    raise SystemExit


collection.delete(
    where={
        "document_id": document_id
    }
)

deleted = delete_document(document_id)

if deleted:
    print("Document deleted successfully.")
else:
    print("Document registry deletion failed.")

print("Remaining chunks:", collection.count())
