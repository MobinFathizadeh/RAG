
import pymupdf
from pathlib import Path
from chunking import create_chunks


def load_pdf_chunks(file_path, document_id):

    pdf = pymupdf.open(file_path)

    all_chunks = []

    file_name = Path(file_path).name

    global_chunk_index = 0

    for page_number, page in enumerate(pdf):

        text = page.get_text("text")

        chunks = create_chunks(
            text,
            chunk_size=500,
            overlap=50
        )

        for chunk in chunks:

            all_chunks.append({
                "document_id": document_id,
                "file_name": file_name,
                "page": page_number + 1,
                "chunk_index": global_chunk_index,
                "text": chunk
            })

            global_chunk_index += 1

    pdf.close()

    return all_chunks


if __name__ == "__main__":

    all_chunks = load_pdf_chunks(
        "sample.pdf",
        "doc_001"
    )

    print("Total chunks:", len(all_chunks))

    for index, chunk in enumerate(all_chunks[:5]):

        print("\n" + "=" * 50)
        print("Chunk:", index + 1)
        print("Document ID:", chunk["document_id"])
        print("File name:", chunk["file_name"])
        print("Page:", chunk["page"])
        print("Chunk index:", chunk["chunk_index"])
        print(chunk["text"])
