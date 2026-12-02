
import chromadb

from rag.document_manager import load_registry


CHROMA_PATH = "./chroma_db"

COLLECTION_NAME = "university_regulations"


client = chromadb.PersistentClient(
    path=CHROMA_PATH
)

collection = client.get_collection(
    name=COLLECTION_NAME
)


documents = load_registry()


for document in documents:

    old_document_id = None

    if document["file_name"] == "sample.pdf":
        old_document_id = "doc_001"

    elif document["file_name"].startswith("Computer Networking"):
        old_document_id = "doc_002"

    if old_document_id is None:
        continue

    results = collection.get(
        where={
            "document_id": old_document_id
        },
        include=[
            "documents",
            "metadatas",
            "embeddings"
        ]
    )

    if not results["ids"]:
        continue

    new_document_id = document["document_id"]

    new_ids = [
        f'{new_document_id}_chunk_{metadata["chunk_index"]}'
        for metadata in results["metadatas"]
    ]

    new_metadatas = []

    for metadata in results["metadatas"]:

        new_metadata = metadata.copy()

        new_metadata["document_id"] = new_document_id

        new_metadatas.append(new_metadata)

    collection.upsert(
        ids=new_ids,
        documents=results["documents"],
        embeddings=results["embeddings"],
        metadatas=new_metadatas
    )

    print(
        f'Migrated {document["file_name"]}:',
        len(new_ids),
        "chunks"
    )


print("Total chunks:", collection.count())
