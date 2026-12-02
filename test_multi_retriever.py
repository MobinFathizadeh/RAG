
from rag.retriever import retrieve


question = "What is object orientation?"


results = retrieve(
    question=question
)


if not results:

    print("No relevant information found.")

else:

    for index, result in enumerate(results):

        print("\n" + "=" * 50)

        print("Result:", index + 1)

        print("Document ID:", result["document_id"])

        print("File name:", result["file_name"])

        print("Page:", result["page"])

        print("Chunk index:", result["chunk_index"])

        print("Distance:", result["distance"])

        print("Text:")

        print(result["text"])
