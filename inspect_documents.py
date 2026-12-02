
import chromadb

from rag.document_manager import load_registry


client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="university_regulations"
)


documents = load_registry()


print("Total chunks:", collection.count())


for document in documents:

    document_id = document["document_id"]

    results = collection.get(
        where={
            "document_id": document_id
        },
        include=[
            "documents",
            "metadatas"
        ]
    )

    print("\n" + "=" * 50)

    print("Document ID:", document_id)

    print("File name:", document["file_name"])

    print("Chunks:", len(results["ids"]))

    if results["ids"]:

        print("First Chunk ID:", results["ids"][0])

        print("First Chunk Page:", results["metadatas"][0]["page"])

        print("First Chunk Text:")
        print(results["documents"][0][:200])
