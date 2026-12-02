
import chromadb


client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_collection(
    name="university_regulations"
)


print("Total documents:", collection.count())


results = collection.get(
    where={
        "document_id": "doc_002"
    },
    limit=3,
    include=[
        "documents",
        "metadatas"
    ]
)


for index in range(len(results["documents"])):

    print("\n" + "=" * 50)

    print("Document ID:", results["metadatas"][index]["document_id"])

    print("File name:", results["metadatas"][index]["file_name"])

    print("Page:", results["metadatas"][index]["page"])

    print("Chunk index:", results["metadatas"][index]["chunk_index"])

    print("Text:")

    print(results["documents"][index][:300])
