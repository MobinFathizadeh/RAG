from rag.ingestion import ingest_document


DOCUMENTS_TO_INGEST = [
    "Computer Networking A Top-Down Approach, Global Edition, 8th Edition-James Kurose, Keith Ross-9781292405469-Pearson-EBooksWorld.ir.pdf"
]


for file_path in DOCUMENTS_TO_INGEST:

    print(f"\nProcessing: {file_path}")

    try:

        result = ingest_document(file_path)

        print("Status:", result["status"])
        print("Document ID:", result["document_id"])
        print("Message:", result["message"])

        if "chunk_count" in result:
            print("Chunks:", result["chunk_count"])

    except Exception as error:

        print("Error:", str(error))